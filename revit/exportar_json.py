"""Exporta a geometria da escola para revit/projeto_escola.json (metros) - usado por criar_projeto_revit.py"""
import json, runpy
G = runpy.run_path("revit/planta_escola.py")
rooms, rb, spec, LARG, PORTAS = G["rooms"], G["rb"], G["spec"], G["LARG"], G["PORTAS"]
H, E, SL, tetos = G["H"], G["E"], G["SL"], G["tetos"]
SILL = {"GM2": (1.70, 1.00), "GM3": (1.70, 1.00), "EAV2": (1.70, 0.60), "EAV1": (2.00, 0.60), "EAV3": (2.00, 0.60)}
segs = set()
def seg(a, b):
    a, b = (round(a[0], 3), round(a[1], 3)), (round(b[0], 3), round(b[1], 3))
    segs.add(tuple(sorted([a, b])))
for n, x0, y0, x1, y1, c in rooms:
    if "FOSSA" in n: continue
    seg((x0, y0), (x1, y0)); seg((x1, y0), (x1, y1)); seg((x1, y1), (x0, y1)); seg((x0, y1), (x0, y0))
aber = []
for nome, itens in spec.items():
    _, x0, y0, x1, y1, _c = rb[nome]
    for lado, fr, cod, ok in itens:
        if lado in "NS":
            cx, cy = x0 + fr * (x1 - x0), (y1 if lado == "N" else y0)
        else:
            cx, cy = (x1 if lado == "E" else x0), y0 + fr * (y1 - y0)
        porta = cod in PORTAS
        sill, h = (0.0, 2.10) if porta else SILL[cod]
        aber.append(dict(ambiente=nome, lado=lado, x=round(cx, 3), y=round(cy, 3), codigo=cod,
                         largura=LARG[cod], altura=h, peitoril=sill, porta=porta, confirmado=bool(ok)))
out = dict(
    unidade="m", pe_direito=H, espessura_parede=E, inclinacao_telhado=SL,
    niveis=[dict(nome="Nivel 0 - Terreo", elev=0.0), dict(nome="Cobertura", elev=H)],
    paredes=[dict(a=list(a), b=list(b)) for a, b in sorted(segs)],
    ambientes=[dict(nome=n, x0=x0, y0=y0, x1=x1, y1=y1, piso="CER 30x30" if "BANHEIRO" in n else "CER 40x40",
                    confianca=c) for n, x0, y0, x1, y1, c in rooms if "FOSSA" not in n],
    esquadrias=aber,
    telhados=[dict(x0=t[0], y0=t[1], x1=t[2], y1=t[3]) for t in tetos],
    # elementos externos (referencia; o script do Revit os ignora): posicoes lidas da foto aerea, +-1,5 a 3 m
    fossa=[dict(x0=x0, y0=y0, x1=x1, y1=y1, obs="foto aerea; posicao +-3 m") for n, x0, y0, x1, y1, c in rooms if "FOSSA" in n],
    caixa_dagua={k: v for k, v in G["CAIXA"].items()},
)
json.dump(out, open("revit/projeto_escola.json", "w"), indent=1, ensure_ascii=False)
print("json:", len(out["paredes"]), "paredes,", len(out["ambientes"]), "ambientes,", len(aber), "esquadrias,", len(tetos), "telhados")
