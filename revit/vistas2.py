"""Vistas dos blocos: banheiro e sala em corte 3D (solidos sombreados), sala em planta, biblioteca de blocos,
exportacao OBJ / DXF 3D / JSON (para o Revit). Usa G (planta_escola.py) e blocos.py."""
import json, math, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
sys.path.insert(0, "revit")
import blocos as BL
if "G" not in globals():
    import runpy
    G = runpy.run_path("revit/planta_escola.py")
rb, CAB, INST_SALAS = G["rb"], G["CAB"], G["INST_SALAS"]

LUZ = (0.45, -0.55, 0.70)
def sombra(face, cor):
    (x0, y0, z0), (x1, y1, z1), (x2, y2, z2) = face[0], face[1], face[2]
    ux, uy, uz, vx, vy, vz = x1 - x0, y1 - y0, z1 - z0, x2 - x0, y2 - y0, z2 - z0
    nx, ny, nz = uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx
    m = math.sqrt(nx * nx + ny * ny + nz * nz) or 1
    d = abs((nx * LUZ[0] + ny * LUZ[1] + nz * LUZ[2]) / m)
    k = 0.55 + 0.45 * d
    r, g, b = [int(cor[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return (min(1, r * k), min(1, g * k), min(1, b * k))

def colocar(nome, x, y, rot, z=0.0):
    out = []
    for faces, cor in BL.BLOCOS[nome]():
        for f in faces:
            out.append((BL.xf(f, x, y, rot, z), cor))
    return out

def parede(x0, y0, x1, y1, z0, z1, cor="#f4f1ea"):
    return [(f, cor) for f in BL.box(x0, y0, z0, x1, y1, z1)]

from render3d import render
def cena(itens, nome, lim, titulo, azim=-55, elev=36, size=None):
    im = render(itens, azim=azim, elev=elev, px=1300)
    from PIL import ImageDraw
    im.save(nome)

# ---------------- banheiros em corte ----------------
t = 0.12
PISO, PAR = "#cfd8e0", "#f4f1ea"
it = [(f, PISO) for f in BL.box(-0.06, -0.06, -0.06, 7.48 + 0.06, 5.35 + 0.06, 0)]
H_CORTE = 1.2
it += parede(-t / 2, -t / 2, 7.48 + t / 2, 5.35 + t / 2 - t, 0, 0, PAR)[:0]
it += parede(-t / 2, 5.35 - t / 2, 7.48 + t / 2, 5.35 + t / 2, 0, H_CORTE)      # norte
it += parede(-t / 2, -t / 2, -t / 2 + t, 5.35 + t / 2, 0, H_CORTE)               # oeste
it += parede(7.48 - t / 2, -t / 2, 7.48 + t / 2, 5.35 + t / 2, 0, H_CORTE)       # leste
it += parede(3.74 - t / 2, -t / 2, 3.74 + t / 2, 5.35 + t / 2, 0, H_CORTE)       # divisoria
# sul com vaos de porta (WC1: 2,82-3,68 | WC2: 3,80-4,66)
for a_, b_ in [(-t / 2, 2.82), (3.68, 3.80), (4.66, 7.48 + t / 2)]:
    it += parede(a_, -t / 2, b_, t / 2, 0, H_CORTE)
it += parede(2.82, -t / 2, 3.68, t / 2, 2.10, H_CORTE + 0.0)[:0]
it += parede(2.12, 1.10 - t / 2, 3.74 + 1.85, 1.10 + t / 2, 0, H_CORTE)          # biombo
yc = 5.35 - 1.70
for k in (0, 1):
    ox = k * 3.74
    acc = 0.0
    for i, w in enumerate(CAB["BANHEIRO %d" % (k + 1)]):
        if i:
            it += parede(ox + acc - 0.02, yc, ox + acc + 0.02, 5.35 - t / 2, 0.15, 1.20, "#9fb4c7")
        # frente da cabine com vao de porta de 0,60 m
        c = ox + acc + w / 2
        it += parede(ox + acc, yc - 0.02, c - 0.30, yc + 0.02, 0.15, 1.20, "#9fb4c7")
        it += parede(c + 0.30, yc - 0.02, ox + acc + w, yc + 0.02, 0.15, 1.20, "#9fb4c7")
        acc += w
    for ins in BL.banheiro_instancias(ox, 0.0, "BANHEIRO %d" % (k + 1), CAB["BANHEIRO %d" % (k + 1)]):
        it += colocar(ins["bloco"], ins["x"], ins["y"], ins["rot"])
for cx in (3.25, 3.74 + 0.49):
    it += colocar("porta_madeira", cx, -0.02, 0, 0)
cena(it, "revit/banheiro_3d.png", (-0.5, 8.0, -0.5, 5.9, 2.3), "BANHEIROS 1 e 2 - isometrico em corte (blocos solidos)", azim=-78, elev=50)

# ---------------- sala tipo (S4) em corte ----------------
_, sx0, sy0, sx1, sy1, _c = rb["SALA S4"]
W, D = sx1 - sx0, sy1 - sy0
its = [(f, "#d9d4c7") for f in BL.box(-0.06, -0.06, -0.06, W + 0.06, D + 0.06, 0)]
Hs = 1.7
its += parede(-t / 2, -t / 2, W + t / 2, t / 2, 0, Hs)                 # sul (janelas)
its += parede(-t / 2, D - t / 2, W + t / 2, D + t / 2, 0, Hs)          # norte (porta/janela)
its += parede(-t / 2, -t / 2, t / 2, D + t / 2, 0, Hs)                 # oeste (quadro)
its += parede(W - t / 2, -t / 2, W + t / 2, D + t / 2, 0, Hs)          # leste
its += parede(t / 2, 1.8, t / 2 + 0.03, 4.8, 1.0, 2.2, "#ffffff")      # quadro branco
for fr in (0.25, 0.72):                                                  # janelas sul (GM2)
    its += colocar("janela_correr", fr * W, 0.0, 0, 1.70)
its += colocar("porta_madeira", 0.88 * W, D, 180, 0)
loc = BL.sala_instancias(0, 0, W, D)
for ins in loc:
    its += colocar(ins["bloco"], ins["x"], ins["y"], ins["rot"])
cena(its, "revit/sala_3d.png", (-0.5, W + 0.5, -0.5, D + 0.5, 3.0), "SALA DE AULA TIPO (S4) - isometrico em corte (blocos solidos)", azim=-50, size=(12, 9))
n_carteiras = sum(1 for i in loc if i["bloco"] == "carteira")

# ---------------- sala em planta ----------------
f, a = plt.subplots(figsize=(8, 10), dpi=100)
a.add_patch(Rectangle((0, 0), W, D, fc="white", ec="black", lw=3))
for ins in loc:
    for pts, fc in BL.simbolo(ins["bloco"]):
        a.add_patch(Polygon(BL.xf(pts, ins["x"], ins["y"], ins["rot"]), fc=fc, ec="#222", lw=0.7))
a.plot([0.06, 0.06], [1.8, 4.8], color="#222", lw=5)
a.text(0.35, D / 2 + 1.8, "quadro", rotation=90, fontsize=8)
a.annotate("", (0, -0.7), (W, -0.7), arrowprops=dict(arrowstyle="<->")); a.text(W / 2, -0.6, f"{W:.2f}", ha="center", va="bottom")
a.annotate("", (W + 0.7, 0), (W + 0.7, D), arrowprops=dict(arrowstyle="<->")); a.text(W + 0.8, D / 2, f"{D:.2f}", rotation=90, va="center")
a.set_aspect("equal"); a.axis("off")
a.set_title(f"SALA TIPO (S4) - planta com mobiliario ({n_carteiras} carteiras + mesa do professor)", fontsize=10)
f.savefig("revit/sala_planta.png", bbox_inches="tight"); plt.close(f)

# ---------------- bibliotecas de blocos ----------------
def biblioteca(nomes, arq, titulo, cols):
    linhas = (len(nomes) + cols - 1) // cols
    f = plt.figure(figsize=(6 * cols, 5.6 * linhas), dpi=90)
    for i, nome in enumerate(nomes):
        a = f.add_subplot(linhas, cols, i + 1)
        a.imshow(render(colocar(nome, 0, 0, 0), azim=-50 if nome != "vaso_sanitario" else 130, elev=26, px=700)); a.axis("off")
        r = BL.ROTULO.get(nome, (nome.replace("_", " "), ""))
        a.set_title(r[0].upper() + "\n" + r[1] + " m" if r[1] else r[0].upper(), fontsize=11)
    f.suptitle(titulo, fontsize=15)
    f.savefig(arq, bbox_inches="tight"); plt.close(f)
biblioteca(["vaso_sanitario", "lavatorio_coluna", "carteira", "mesa_professor", "porta_madeira", "janela_correr"],
           "revit/biblioteca_blocos.png", "BIBLIOTECA DE BLOCOS 3D (solidos) - geometria proxima da real", 3)
biblioteca(["mesa_escritorio", "cadeira_giratoria", "cadeira_visitante", "armario_alto", "arquivo_gaveteiro", "estante_livros",
            "bancada_pia", "armario_aereo", "geladeira", "mesa_reuniao", "balcao_atendimento", "prateleira_aco"],
           "revit/biblioteca_mobiliario.png", "BIBLIOTECA - MOBILIARIO ADMINISTRATIVO E COPA (blocos solidos)", 4)

# ---------------- salas administrativas: corte 3D e planta ----------------
from matplotlib.patches import Arc
PORTAS_ = G["PORTAS"]; LARG_ = G["LARG"]; spec_ = G["spec"]
def paredes_com_vaos(x0, y0, x1, y1, nome, z1):
    out = []
    gaps = {"S": [], "N": [], "W": [], "E": []}
    for ld, fr, cod, ok in spec_.get(nome, []):
        if cod in PORTAS_:
            c = (x0 + fr * (x1 - x0)) if ld in "NS" else (y0 + fr * (y1 - y0))
            gaps[ld].append((c - LARG_[cod] / 2, c + LARG_[cod] / 2))
    def segs(a, b, g):
        pts, cur = [], a
        for g0, g1 in sorted(g):
            if g0 > cur: pts.append((cur, g0))
            cur = g1
        if cur < b: pts.append((cur, b))
        return pts
    for lado, y in (("S", y0), ("N", y1)):
        for a_, b_ in segs(x0 - t / 2, x1 + t / 2, gaps[lado]):
            out += parede(a_, y - t / 2, b_, y + t / 2, 0, z1)
    for lado, x in (("W", x0), ("E", x1)):
        for a_, b_ in segs(y0 - t / 2, y1 + t / 2, gaps[lado]):
            out += parede(x - t / 2, a_, x + t / 2, b_, 0, z1)
    return out

def sala_adm_corte(nome, arq, azim=-78, elev=50):
    _, x0, y0, x1, y1, _c = rb[nome]
    itens = [(f, "#d9d4c7") for f in BL.box(x0 - 0.12, y0 - 0.12, -0.06, x1 + 0.12, y1 + 0.12, 0)]
    itens += paredes_com_vaos(x0, y0, x1, y1, nome, 1.2)
    for ld, fr, cod, ok in spec_.get(nome, []):
        if cod in PORTAS_:
            if ld in "NS":
                itens += colocar("porta_madeira", x0 + fr * (x1 - x0), (y1 if ld == "N" else y0) - 0.02, 0)
            else:
                itens += colocar("porta_madeira", (x1 if ld == "E" else x0) - 0.02, y0 + fr * (y1 - y0), 90)
    for ins in G["INST_ADM"][nome]:
        itens += colocar(ins["bloco"], ins["x"], ins["y"], ins["rot"], 0)
    render(itens, azim=azim, elev=elev, px=1100).save(arq)

def sala_adm_planta(nome, arq):
    _, x0, y0, x1, y1, _c = rb[nome]
    f, a = plt.subplots(figsize=(6, 6), dpi=100)
    a.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc="white", ec="black", lw=3))
    for ins in G["INST_ADM"][nome]:
        for pts, fc in BL.simbolo(ins["bloco"]):
            a.add_patch(Polygon(BL.xf(pts, ins["x"], ins["y"], ins["rot"]), fc=fc, ec="#222", lw=0.7))
    for ld, fr, cod, ok in spec_.get(nome, []):
        w = LARG_[cod]
        if ld in "NS":
            cx, cy = x0 + fr * (x1 - x0), (y1 if ld == "N" else y0); p0, p1 = (cx - w / 2, cy), (cx + w / 2, cy)
        else:
            cx, cy = (x1 if ld == "E" else x0), y0 + fr * (y1 - y0); p0, p1 = (cx, cy - w / 2), (cx, cy + w / 2)
        if cod in PORTAS_:
            a.plot([p0[0], p1[0]], [p0[1], p1[1]], color="white", lw=4, zorder=5)
            hx, hy = p0
            if ld in "NS":
                s_ = 1 if ld == "S" else -1
                a.plot([hx, hx], [hy, hy + s_ * w], color="#06c", lw=1.4, zorder=6)
                a.add_patch(Arc((hx, hy), 2 * w, 2 * w, theta1=0 if s_ == 1 else 270, theta2=90 if s_ == 1 else 360, color="#06c", lw=0.9, zorder=6))
            else:
                s_ = 1 if ld == "W" else -1
                a.plot([hx, hx + s_ * w], [hy, hy], color="#06c", lw=1.4, zorder=6)
                a.add_patch(Arc((hx, hy), 2 * w, 2 * w, theta1=0 if s_ == 1 else 90, theta2=90 if s_ == 1 else 180, color="#06c", lw=0.9, zorder=6))
            a.text((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 - 0.25, cod, fontsize=7, color="#06c", ha="center")
        else:
            a.plot([p0[0], p1[0]], [p0[1], p1[1]], color="#4da6ff", lw=5, zorder=6)
    a.annotate("", (x0, y0 - 0.35), (x1, y0 - 0.35), arrowprops=dict(arrowstyle="<->")); a.text((x0 + x1) / 2, y0 - 0.3, f"{x1 - x0:.2f}", ha="center", va="bottom")
    a.annotate("", (x1 + 0.35, y0), (x1 + 0.35, y1), arrowprops=dict(arrowstyle="<->")); a.text(x1 + 0.45, (y0 + y1) / 2, f"{y1 - y0:.2f}", rotation=90, va="center")
    a.set_aspect("equal"); a.axis("off"); a.set_title(nome.replace(" (?)", ""), fontsize=11)
    f.savefig(arq, bbox_inches="tight"); plt.close(f)

SAL_ADM = [("SECRETARIA (?)", "secretaria"), ("DIRECAO (?)", "direcao"), ("COORDENACAO (?)", "coordenacao"),
           ("BALCAO / SALA PROF. (?)", "sala_prof"), ("COPA (?)", "copa"), ("ALMOXARIFADO (?)", "almox")]
for nome_, slug in SAL_ADM:
    sala_adm_corte(nome_, f"revit/adm_{slug}_3d.png")
    sala_adm_planta(nome_, f"revit/adm_{slug}_planta.png")

# ---------------- exportacao: OBJ, DXF 3D, JSON ----------------
import ezdxf
for nome in BL.BLOCOS:
    v, fcs = [], []
    for faces, cor in BL.BLOCOS[nome]():
        for fc in faces:
            idx = []
            for p in fc:
                v.append(p); idx.append(len(v))
            fcs.append(idx)
    with open(f"revit/blocos/{nome}.obj", "w") as o:
        o.write(f"# {nome} (metros)\n")
        for p in v: o.write("v %.4f %.4f %.4f\n" % p)
        for fc in fcs: o.write("f " + " ".join(map(str, fc)) + "\n")
instancias = []
for k in (1, 2):
    nome = "BANHEIRO %d" % k
    _, x0, y0, x1, y1, _c = rb[nome]
    instancias += BL.banheiro_instancias(x0, y0, nome, CAB[nome])
for n, lst in INST_SALAS.items():
    instancias += lst
for n, lst in G["INST_ADM"].items():
    instancias += lst
d3 = ezdxf.new("R2010", setup=True); d3.units = ezdxf.units.M
m3 = d3.modelspace()
for nome in BL.BLOCOS:
    d3.layers.add("BLOCO_" + nome.upper())
for ins in instancias:
    for faces, cor in BL.BLOCOS[ins["bloco"]]():
        for fc in faces:
            q = BL.xf(fc, ins["x"], ins["y"], ins["rot"], 0.0)
            if len(q) == 3: q = q + [q[2]]
            m3.add_3dface(q, dxfattribs={"layer": "BLOCO_" + ins["bloco"].upper()})
d3.saveas("revit/blocos_instancias_3d.dxf")
lib = {n: [dict(cor=c, faces=[[list(map(lambda z: round(z, 4), p)) for p in fc] for fc in faces]) for faces, c in BL.BLOCOS[n]()] for n in BL.BLOCOS}
json.dump(dict(blocos=lib, instancias=instancias), open("revit/blocos.json", "w"))
cont = {}
for ins in instancias:
    cont[ins["bloco"]] = cont.get(ins["bloco"], 0) + 1
json.dump(cont, open("revit/blocos_contagem.json", "w"))
print("vistas2 ok:", cont)
