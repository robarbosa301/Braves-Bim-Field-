# -*- coding: utf-8 -*-
"""Cria no Revit: niveis, paredes, pisos, ambientes, portas, janelas e telhado da escola.

COMO USAR (nao testado aqui - sem Revit neste ambiente; rode e me envie as mensagens de erro):
  1. Abra o Revit (2022 ou mais novo) com um projeto de template Arquitetonico, em metros.
  2. Coloque este arquivo, projeto_escola.json e blocos.json na mesma pasta.
  3. Rode no pyRevit (Run Script) ou no RevitPythonShell (IronPython).
Tudo roda numa unica transacao: se algo falhar, nada fica pela metade (Ctrl+Z desfaz).
Itens 'confirmado = false' no JSON (esquadrias com ?) sao criados mesmo assim: confira em campo.
"""
import os, json, clr
clr.AddReference("RevitAPI")
clr.AddReference("RevitAPIUI")
from System.Collections.Generic import List
from Autodesk.Revit.DB import *
from Autodesk.Revit.DB.Structure import StructuralType

try:
    uidoc = __revit__.ActiveUIDocument
except NameError:
    from pyrevit import revit
    uidoc = revit.uidoc
doc = uidoc.Document
M = 1.0 / 0.3048  # metros -> pes (unidade interna do Revit)
aqui = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.getcwd()
D = json.load(open(os.path.join(aqui, "projeto_escola.json")))
log = []

def P(x, y, z=0.0):
    return XYZ(x * M, y * M, z * M)

def por_nome(cls, trecho=None):
    itens = list(FilteredElementCollector(doc).OfClass(cls))
    if trecho:
        for i in itens:
            if trecho.lower() in i.Name.lower():
                return i
    return itens[0] if itens else None

t = Transaction(doc, "Criar escola EMEIF - geometria")
t.Start()
try:
    # ---- niveis ----
    niveis = {n.Name: n for n in FilteredElementCollector(doc).OfClass(Level)}
    lv = {}
    for i, n in enumerate(D["niveis"]):
        if i == 0 and niveis:
            base = sorted(niveis.values(), key=lambda l: l.Elevation)[0]
            base.Name = n["nome"]; lv[i] = base
        else:
            novo = Level.Create(doc, n["elev"] * M); novo.Name = n["nome"]; lv[i] = novo
    nv0, nvc = lv[0], lv[1]

    # ---- tipo de parede de 12 cm ----
    wt0 = por_nome(WallType, "generic") or por_nome(WallType)
    wt = wt0.Duplicate("Alvenaria 12cm - EMEIF")
    cs = wt.GetCompoundStructure()
    cs.SetLayerWidth(0, D["espessura_parede"] * M)
    wt.SetCompoundStructure(cs)

    # ---- paredes ----
    paredes = []
    for s in D["paredes"]:
        a, b = s["a"], s["b"]
        if abs(a[0] - b[0]) < 1e-6 and abs(a[1] - b[1]) < 1e-6:
            continue
        w = Wall.Create(doc, Line.CreateBound(P(*a), P(*b)), wt.Id, nv0.Id, D["pe_direito"] * M, 0, False, False)
        paredes.append(w)
    doc.Regenerate()

    # ---- pisos e ambientes ----
    ft = por_nome(FloorType)
    for r in D["ambientes"]:
        pts = [(r["x0"], r["y0"]), (r["x1"], r["y0"]), (r["x1"], r["y1"]), (r["x0"], r["y1"])]
        loop = CurveLoop()
        for i in range(4):
            loop.Append(Line.CreateBound(P(*pts[i]), P(*pts[(i + 1) % 4])))
        try:
            Floor.Create(doc, List[CurveLoop]([loop]), ft.Id, nv0.Id)
        except Exception as e:
            log.append("piso %s: %s" % (r["nome"], e))
        try:
            ru = doc.Create.NewRoom(nv0, UV((r["x0"] + r["x1"]) / 2 * M, (r["y0"] + r["y1"]) / 2 * M))
            ru.get_Parameter(BuiltInParameter.ROOM_NAME).Set(r["nome"])
        except Exception as e:
            log.append("ambiente %s: %s" % (r["nome"], e))

    # ---- portas e janelas ----
    def simbolo(cat, prefer):
        syms = [s for s in FilteredElementCollector(doc).OfClass(FamilySymbol).OfCategory(cat)]
        for s in syms:
            if prefer.lower() in (s.Family.Name + s.Name).lower():
                return s
        return syms[0] if syms else None
    sp, sj = simbolo(BuiltInCategory.OST_Doors, "single"), simbolo(BuiltInCategory.OST_Windows, "fixed")
    for s in (sp, sj):
        if s is not None and not s.IsActive:
            s.Activate()
    doc.Regenerate()
    def hospedeira(x, y):
        pt = P(x, y)
        melhor, dmin = None, 1e9
        for w in paredes:
            d = w.Location.Curve.Distance(pt)
            if d < dmin:
                melhor, dmin = w, d
        return melhor
    for e in D["esquadrias"]:
        sym = sp if e["porta"] else sj
        if sym is None:
            log.append("sem familia para %s" % e["codigo"]); continue
        w = hospedeira(e["x"], e["y"])
        try:
            fi = doc.Create.NewFamilyInstance(P(e["x"], e["y"]), sym, w, nv0, StructuralType.NonStructural)
            fi.get_Parameter(BuiltInParameter.INSTANCE_SILL_HEIGHT_PARAM).Set(e["peitoril"] * M)
            for nome, val in (("Largura", e["largura"]), ("Width", e["largura"]), ("Altura", e["altura"]), ("Height", e["altura"])):
                p = fi.LookupParameter(nome) or sym.LookupParameter(nome)
                if p is not None and not p.IsReadOnly:
                    p.Set(val * M)
            c = fi.LookupParameter("Comentarios") or fi.LookupParameter("Comments")
            if c is not None:
                c.Set(e["codigo"] + ("" if e["confirmado"] else " (a confirmar)"))
        except Exception as ex:
            log.append("esquadria %s em %s: %s" % (e["codigo"], e["ambiente"], ex))

    # ---- telhado 4 aguas ----
    rt = por_nome(RoofType)
    for r in D["telhados"]:
        pts = [(r["x0"], r["y0"]), (r["x1"], r["y0"]), (r["x1"], r["y1"]), (r["x0"], r["y1"])]
        ca = CurveArray()
        for i in range(4):
            ca.Append(Line.CreateBound(P(*pts[i]), P(*pts[(i + 1) % 4])))
        try:
            mapa = clr.Reference[ModelCurveArray]()
            roof = doc.Create.NewFootPrintRoof(ca, nvc, rt, mapa)
            for mc in mapa.Value:
                roof.set_DefinesSlope(mc, True)
                roof.set_SlopeAngle(mc, D["inclinacao_telhado"])
        except Exception as ex:
            log.append("telhado: %s" % ex)
    # ---- blocos solidos (vasos, lavatorios, carteiras, mesas) como DirectShape ----
    import math
    arq = os.path.join(aqui, "blocos.json")
    if os.path.exists(arq):
        B = json.load(open(arq))
        FORN = ("carteira", "mesa_professor")
        def girar(p, ins):
            a = math.radians(ins["rot"]); c, s_ = math.cos(a), math.sin(a)
            return (ins["x"] + p[0] * c - p[1] * s_, ins["y"] + p[0] * s_ + p[1] * c, p[2])
        n_ok = 0
        for ins in B["instancias"]:
            try:
                cat = ElementId(BuiltInCategory.OST_Furniture if ins["bloco"] in FORN else BuiltInCategory.OST_PlumbingFixtures)
                b = TessellatedShapeBuilder()
                b.OpenConnectedFaceSet(False)
                for parte in B["blocos"][ins["bloco"]]:
                    for face in parte["faces"]:
                        pts = List[XYZ]([P(*girar(p, ins)) for p in face])
                        b.AddFace(TessellatedFace(pts, ElementId.InvalidElementId))
                b.CloseConnectedFaceSet()
                b.Target = TessellatedShapeBuilderTarget.AnyGeometry
                b.Fallback = TessellatedShapeBuilderFallback.Mesh
                b.Build()
                ds = DirectShape.CreateElement(doc, cat)
                ds.SetShape(b.GetBuildResult().GetGeometricalObjects())
                ds.Name = ins["bloco"]
                n_ok += 1
            except Exception as ex:
                log.append("bloco %s: %s" % (ins["bloco"], ex))
        print("blocos solidos criados: %d de %d" % (n_ok, len(B["instancias"])))
    else:
        log.append("blocos.json nao encontrado: vasos, lavatorios e carteiras nao foram criados")
    t.Commit()
except Exception as ex:
    t.RollBack()
    raise
print("OK: %d paredes, %d ambientes, %d esquadrias, %d telhados" % (
    len(D["paredes"]), len(D["ambientes"]), len(D["esquadrias"]), len(D["telhados"])))
for l in log:
    print("AVISO:", l)
