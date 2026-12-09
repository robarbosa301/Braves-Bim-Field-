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

# ---------------- biblioteca de blocos ----------------
f = plt.figure(figsize=(18, 11), dpi=90)
dim = {"vaso_sanitario": "0,38 x 0,59 x 0,83 m", "lavatorio_coluna": "0,50 x 0,40 x 0,92 m", "carteira": "0,60 x 0,92 x 0,75 m",
       "mesa_professor": "1,20 x 1,10 x 0,75 m", "porta_madeira": "0,86 x 2,10 m (EM2)", "janela_correr": "2,00 x 1,00 m (GM2/EAV2)"}
for i, nome in enumerate(BL.BLOCOS):
    a = f.add_subplot(2, 3, i + 1)
    a.imshow(render(colocar(nome, 0, 0, 0), azim=-50 if nome != "vaso_sanitario" else 130, elev=26, px=900)); a.axis("off")
    a.set_title(nome.replace("_", " ").upper() + "\n" + dim[nome], fontsize=12)
f.suptitle("BIBLIOTECA DE BLOCOS 3D (solidos) - geometria proxima da real", fontsize=15)
f.savefig("revit/biblioteca_blocos.png", bbox_inches="tight"); plt.close(f)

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
