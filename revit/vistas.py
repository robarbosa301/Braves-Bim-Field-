"""Vistas: planta de cobertura, 2 isometricos, cortes AA/BB e elevacao frontal.
Usa a geometria de planta_escola.py (G). Telhado 4 aguas com inclinacao SL (30% a confirmar)."""
import math
from PIL import Image
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
if "G" not in globals():
    import runpy
    G = runpy.run_path("revit/planta_escola.py")
rooms, rb, spec, LARG, PORTAS = G["rooms"], G["rb"], G["spec"], G["LARG"], G["PORTAS"]
tetos, SL, H, E = G["tetos"], G["SL"], G["H"], G["E"]
SILL = {"GM2": (1.70, 1.00), "GM3": (1.70, 1.00), "EAV2": (1.70, 0.60), "EAV1": (2.00, 0.60), "EAV3": (2.00, 0.60)}
BRICK, WALL = "#b5523b", "#f1ede4"
_np_arange = lambda a0, a1, st: [a0 + i * st for i in range(int((a1 - a0) / st + 0.001))]
BRASAO = Image.open("revit/carimbo_prefeitura_modelo.png").crop((338, 5, 478, 160))

def roofz(t, x, y):
    x0, y0, x1, y1 = t
    if not (x0 <= x <= x1 and y0 <= y <= y1):
        return None
    return H + SL * min(x - x0, x1 - x, y - y0, y1 - y)

# ---------------- planta de cobertura ----------------
fig, ax = plt.subplots(figsize=(15, 11), dpi=100)
for n, x0, y0, x1, y1, c in rooms:
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, ec="#999", lw=0.8, ls="--"))
for t in tetos:
    x0, y0, x1, y1 = t
    w, h = x1 - x0, y1 - y0
    d = min(w, h) / 2
    ax.add_patch(Rectangle((x0, y0), w, h, fc="#e9c4b5", ec="#6b2a1c", lw=2.2, alpha=0.8))
    if w >= h:
        r0, r1 = (x0 + d, y0 + d), (x1 - d, y1 - d)
    else:
        r0, r1 = (x0 + d, y0 + d), (x1 - d, y1 - d)
    for cx_, cy_, r in [(x0, y0, r0), (x1, y0, (r1[0], r0[1])), (x1, y1, r1), (x0, y1, (r0[0], r1[1]))]:
        ax.plot([cx_, r[0]], [cy_, r[1]], color="#6b2a1c", lw=1.4)
    ax.plot([r0[0], r1[0]], [r0[1], r0[1]] if w >= h else [r0[1], r1[1]], color="#6b2a1c", lw=2.4) if w >= h else \
        ax.plot([r0[0], r0[0]], [r0[1], r1[1]], color="#6b2a1c", lw=2.4)
    ax.plot([r0[0], r1[0]] if w >= h else [(x0 + x1) / 2] * 2,
            [(y0 + y1) / 2] * 2 if w >= h else [r0[1], r1[1]], color="#6b2a1c", lw=2.4)
    ax.text((x0 + x1) / 2, (y0 + y1) / 2 + 0.8, f"{w * h:.0f} m2 (planta)\ni = {SL * 100:.0f}% (?)", ha="center", fontsize=9)
    ax.text((x0 + x1) / 2, y0 - 0.5, f"{w:.2f}", ha="center", fontsize=8)
    ax.text(x1 + 0.3, (y0 + y1) / 2, f"{h:.2f}", rotation=90, va="center", fontsize=8)
ax.annotate("", xy=(G["cor_x0"] + 1.25, 6), xytext=(G["cor_x0"] + 1.25, 10),
            arrowprops=dict(arrowstyle="-"))
ax.text(G["cor_x0"] + 1.25, 8, "corredor\n2,50\ncobertura\na definir", rotation=90, ha="center", va="center", fontsize=7)
_c = G["CAIXA"]
ax.add_patch(Rectangle((_c["x0"], _c["y0"]), 2.0, 2.0, fc="#cfe8ff", ec="#06c", lw=1.5, zorder=8))
ax.add_patch(plt.Circle(((_c["x0"] + _c["x1"]) / 2, (_c["y0"] + _c["y1"]) / 2), _c["diam"] / 2, fill=False, ec="#06c", zorder=9))
ax.add_patch(plt.Circle(((_c["x0"] + _c["x1"]) / 2, (_c["y0"] + _c["y1"]) / 2), _c["pilar"] / 2, fc="#556", ec="#06c", zorder=10))
ax.text(_c["x1"] + 0.3, _c["y1"] + 0.6, "cx. d'agua existente (foto)", fontsize=7, color="#06c", ha="right")
ax.text(-11, -4.2, "PLANTA DE COBERTURA - telhado 4 aguas (inclinacao 30% e tipo de telha a confirmar). "
        "Tracejado = paredes abaixo.", fontsize=9)
ax.plot(*zip(*G["lote"]), "--", color="gray", lw=1)
ax.set_aspect("equal"); ax.set_xlim(-12, 50); ax.set_ylim(-5, 34); ax.axis("off")
fig.savefig("revit/cobertura.png", bbox_inches="tight")

# ---------------- isometricos ----------------
def telhado_faces(t):
    x0, y0, x1, y1 = t
    w, h = x1 - x0, y1 - y0
    d = min(w, h) / 2
    z = H + SL * d
    if w >= h:
        a, b = (x0 + d, y0 + d, z), (x1 - d, y0 + d, z)
        c4 = [(x0, y0, H), (x1, y0, H), (x1, y1, H), (x0, y1, H)]
        return [[c4[0], c4[1], b, a], [c4[2], c4[3], (x0 + d, y1 - d, z), (x1 - d, y1 - d, z)],
                [c4[3], c4[0], a, (x0 + d, y1 - d, z)], [c4[1], c4[2], (x1 - d, y1 - d, z), b]]
    a, b = (x0 + d, y0 + d, z), (x0 + d, y1 - d, z)
    c4 = [(x0, y0, H), (x1, y0, H), (x1, y1, H), (x0, y1, H)]
    return [[c4[0], c4[1], (x1 - d, y0 + d, z), a], [c4[2], c4[3], b, (x1 - d, y1 - d, z)],
            [c4[3], c4[0], a, b], [c4[1], c4[2], (x1 - d, y1 - d, z), (x1 - d, y0 + d, z)]]

def box(x0, y0, x1, y1, z0, z1):
    v = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
    return [[v[i] for i in f] for f in [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]]

def prisma(cx, cy, r, z0, z1, n=24):
    pts = [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)]
    lados = [[(*pts[i], z0), (*pts[(i + 1) % n], z0), (*pts[(i + 1) % n], z1), (*pts[i], z1)] for i in range(n)]
    return lados + [[(*p, z1) for p in pts]]

def iso(nome, azim):
    f = plt.figure(figsize=(15, 10), dpi=100)
    a3 = f.add_subplot(111, projection="3d")
    a3.set_proj_type("ortho")
    lo = G["lote"]
    a3.plot([p[0] for p in lo], [p[1] for p in lo], [0] * len(lo), color="#4a7", lw=1.5)
    px0, py0, px1, py1 = G["patio"]
    a3.add_collection3d(Poly3DCollection([[(px0, py0, 0.02), (px1, py0, 0.02), (px1, py1, 0.02), (px0, py1, 0.02)]],
                                         fc="#cfd8e6", ec="#7a9cc6"))
    for n, x0, y0, x1, y1, c in rooms:
        if "FOSSA" in n:
            a3.add_collection3d(Poly3DCollection(box(x0, y0, x1, y1, 0, 0.35), fc="#c9a27c", ec="#6b4a2a", lw=0.5))
            continue
        alt = H
        a3.add_collection3d(Poly3DCollection(box(x0, y0, x1, y1, 0, alt), fc=WALL, ec="#666", lw=0.4))
        a3.add_collection3d(Poly3DCollection(box(x0, y0, x1, y1, 0, 0.8), fc="#1b4aa0", ec="#666", lw=0.3))
    d = 0.03
    for nome_r, itens in spec.items():
        _, x0, y0, x1, y1, _c = rb[nome_r]
        for lado, fr, cod, ok in itens:
            w = LARG[cod]
            porta = cod in PORTAS
            s0, hh = (0.0, 2.10) if porta else SILL[cod]
            cor = "#8a5a2b" if porta else "#7fc4ff"
            if lado in "NS":
                cx = x0 + fr * (x1 - x0); y = (y1 + d) if lado == "N" else (y0 - d)
                q = [(cx - w / 2, y, s0), (cx + w / 2, y, s0), (cx + w / 2, y, s0 + hh), (cx - w / 2, y, s0 + hh)]
            else:
                cy = y0 + fr * (y1 - y0); x = (x1 + d) if lado == "E" else (x0 - d)
                q = [(x, cy - w / 2, s0), (x, cy + w / 2, s0), (x, cy + w / 2, s0 + hh), (x, cy - w / 2, s0 + hh)]
            a3.add_collection3d(Poly3DCollection([q], fc=cor, ec="#036", lw=0.4))
    xa, xb, ym = -0.4, 45.08, -2.88
    a3.add_collection3d(Poly3DCollection(box(xa, ym - 0.1, 34.05, ym + 0.1, 0, 1.0), fc="#1b4aa0", ec="#012", lw=0.3))
    a3.add_collection3d(Poly3DCollection(box(38.75, ym - 0.1, xb, ym + 0.1, 0, 1.0), fc="#1b4aa0", ec="#012", lw=0.3))
    a3.add_collection3d(Poly3DCollection(box(xa, ym - 0.03, 34.05, ym + 0.03, 1.0, 1.8), fc="#ffffff", ec="#888", lw=0.3, alpha=0.18))
    a3.add_collection3d(Poly3DCollection(box(38.75, ym - 0.03, xb, ym + 0.03, 1.0, 1.8), fc="#ffffff", ec="#888", lw=0.3, alpha=0.18))
    for qx in (34.05, 37.05):
        a3.add_collection3d(Poly3DCollection(box(qx, ym - .25, qx + .5, ym + .25, 0, 3.2), fc="#1b4aa0", ec="#012", lw=0.3))
    a3.add_collection3d(Poly3DCollection(box(34.05, ym - .25, 37.55, ym + .25, 2.7, 3.2), fc="#1b4aa0", ec="#012", lw=0.3))
    a3.add_collection3d(Poly3DCollection(box(34.55, ym - .03, 37.05, ym + .03, 0, 2.2), fc="#333333", ec="#111", lw=0.3, alpha=0.35))
    a3.add_collection3d(Poly3DCollection(box(37.55, ym - .175, 38.75, ym + .175, 0, 3.2), fc="#a9523d", ec="#5a2417", lw=0.3))
    a3.add_collection3d(Poly3DCollection(box(37.55, ym - .675, 38.75, ym - .175, 0, 0.6), fc="#b86650", ec="#5a2417", lw=0.3))
    for t in tetos:
        a3.add_collection3d(Poly3DCollection(telhado_faces(t), fc=BRICK, ec="#5a2417", lw=0.7, alpha=0.97))
    # caixa d'agua existente (foto aerea)
    C = G["CAIXA"]
    ccx, ccy = (C["x0"] + C["x1"]) / 2, (C["y0"] + C["y1"]) / 2
    a3.add_collection3d(Poly3DCollection(prisma(ccx, ccy, C["pilar"] / 2, 0, C["h_base"]), fc="#e4e4e4", ec="#777", lw=0.3))
    a3.add_collection3d(Poly3DCollection(box(C["x0"], C["y0"], C["x1"], C["y1"], C["h_base"], C["h_base"] + C["laje"]), fc="#9a9a9a", ec="#555", lw=0.4))
    a3.add_collection3d(Poly3DCollection(prisma(ccx, ccy, C["diam"] / 2, C["h_base"] + C["laje"], C["h_base"] + C["laje"] + C["h_cx"]), fc="#8cc4ec", ec="#145", lw=0.3))
    a3.set_xlim(-12, 50); a3.set_ylim(-5, 35); a3.set_zlim(0, 12)
    a3.set_box_aspect((58, 36, 12)); a3.view_init(elev=35.264, azim=azim); a3.axis("off")
    f.savefig(nome, bbox_inches="tight", dpi=200)
    from PIL import Image, ImageChops
    im = Image.open(nome).convert("RGB")
    bb = ImageChops.difference(im, Image.new("RGB", im.size, "white")).getbbox()
    if bb: im.crop(bb).save(nome)
iso("revit/iso_1.png", -45)
iso("revit/iso_2.png", 135)

# ---------------- cortes ----------------
def aberturas(nome, lado, coord, horizontal):
    """aberturas da parede 'lado' de 'nome' que contem a coordenada 'coord' do corte."""
    _, x0, y0, x1, y1, _c = rb[nome]
    res = []
    for ld, fr, cod, ok in spec.get(nome, []):
        if ld != lado:
            continue
        w = LARG[cod]
        c = (x0 + fr * (x1 - x0)) if ld in "NS" else (y0 + fr * (y1 - y0))
        if abs(c - coord) <= w / 2:
            res.append((cod, c - w / 2, c + w / 2))
    return res

def corte(nome, eixo, valor, titulo, rng):
    """eixo='x': corte vertical em x=valor (vista ao longo de y). eixo='y': ao longo de x em y=valor."""
    f, a = plt.subplots(figsize=(16, 5.2), dpi=100)
    a.axhline(0, color="black", lw=2)
    a.add_patch(Rectangle((rng[0], -0.25), rng[1] - rng[0], 0.25, fc="#ddd", ec="#888", lw=0.5))
    for n, x0, y0, x1, y1, c in rooms:
        if "FOSSA" in n:
            continue
        if eixo == "x" and x0 <= valor <= x1:
            lo, hi, bnds = y0, y1, [("S", y0), ("N", y1)]
        elif eixo == "y" and y0 <= valor <= y1:
            lo, hi, bnds = x0, x1, [("W", x0), ("E", x1)]
        else:
            continue
        a.text((lo + hi) / 2, 0.35, n.split(" (")[0], ha="center", fontsize=8)
        a.plot([lo, hi], [3.0, 3.0], color="#999", lw=0.8, ls="--")  # forro
        for ld, pos in bnds:
            ops = aberturas(n, ld, valor, eixo == "x") if True else []
            segs = [(0, H)]
            for cod, p0, p1 in ops:
                if cod in PORTAS:
                    segs = [(2.10, H)]
                elif cod in SILL:
                    s0, hh = SILL[cod]
                    segs = [(0, s0), (s0 + hh, H)]
                a.text(pos, H + 0.15, cod, ha="center", fontsize=7, color="#06c")
            for z0, z1 in segs:
                a.add_patch(Rectangle((pos - E / 2, z0), E, z1 - z0, fc="black"))
    for t in tetos:
        x0, y0, x1, y1 = t
        if eixo == "x" and not (x0 <= valor <= x1):
            continue
        if eixo == "y" and not (y0 <= valor <= y1):
            continue
        lo, hi = (y0, y1) if eixo == "x" else (x0, x1)
        pts = [lo + (hi - lo) * i / 200 for i in range(201)]
        zs = [roofz(t, valor, p) if eixo == "x" else roofz(t, p, valor) for p in pts]
        top = list(zip(pts, zs))
        a.add_patch(Polygon(top + [(p, z - 0.18) for p, z in reversed(top)], fc=BRICK, ec="#5a2417", lw=1))
        zr = max(zs)
        a.annotate("", (lo, H), (lo, 0), arrowprops=dict(arrowstyle="<->"))
        a.text(lo - 0.1, H / 2, f"{H:.2f}", rotation=90, ha="right", va="center", fontsize=7)
        a.text((lo + hi) / 2, zr + 0.2, f"cumeeira +{zr:.2f}", ha="center", fontsize=8)
    a.set_aspect("equal"); a.set_xlim(*rng); a.set_ylim(-0.6, 6.2)
    a.set_title(titulo, loc="left", fontsize=12, fontweight="bold")
    a.axis("off")
    f.savefig(nome, bbox_inches="tight")

corte("revit/corte_AA.png", "x", 10.0, "CORTE AA (transversal, x = 10,0 m) - cotas em metros | pe-direito 3,20 | forro 3,00 | telhado 30% (?)", (-4, 25))
corte("revit/corte_BB.png", "y", 4.0, "CORTE BB (longitudinal bloco sul, y = 4,0 m) - cotas em metros", (-2, 38))

# ---------------- FACHADA NOVA: elevacao frontal (sul) ----------------
AZ, BEGE = "#1b4aa0", "#e8d8c0"
f, a = plt.subplots(figsize=(22, 6.5), dpi=100)
x_ini, x_fim = -0.4, 45.08
a.plot([x_ini - 2, x_fim + 3], [0, 0], color="black", lw=2.5)
t = tetos[1]
d = min(t[2] - t[0], t[3] - t[1]) / 2
a.add_patch(Polygon([(t[0], H), (t[0] + d, H + SL * d), (t[2] - d, H + SL * d), (t[2], H)], fc="#d9b6a8", ec="#7a3a2a", lw=0.8))
a.add_patch(Rectangle((0, 0), G["x_fim_sul"], H, fc="white", ec="black", lw=1.2))
a.add_patch(Rectangle((G["adm_x0"], 0), G["adm_x1"] - G["adm_x0"], H, fc="white", ec="black", lw=1.2))
a.add_patch(Rectangle((0, 0), G["x_fim_sul"], 0.8, fc=AZ, ec="none"))
a.add_patch(Rectangle((G["adm_x0"], 0), G["adm_x1"] - G["adm_x0"], 0.8, fc=AZ, ec="none"))
for n, x0, y0, x1, y1, c in rooms:
    if not n.startswith("SALA S"):
        continue
    for ld, fr, cod, ok in spec[n]:
        if ld != "S" or cod not in SILL:
            continue
        w = LARG[cod]; cx = x0 + fr * (x1 - x0); s0, hh = SILL[cod]
        a.add_patch(Rectangle((cx - w / 2, s0), w, hh, fc="#cfe9ff", ec="#06c", lw=1))
for t2 in (tetos[0], tetos[2]):
    x0, y0, x1, y1 = t2
    d = min(x1 - x0, y1 - y0) / 2
    a.add_patch(Polygon([(x0, H), (x0 + d, H + SL * d), (x1 - d, H + SL * d), (x1, H)], fc=BRICK, ec="#5a2417", lw=1.2))
# caixa d'agua existente (foto aerea)
C = G["CAIXA"]
a.add_patch(Rectangle(((C["x0"] + C["x1"]) / 2 - C["pilar"] / 2, 0), C["pilar"], C["h_base"], fc="#e4e4e4", ec="#777"))
a.add_patch(Rectangle((C["x0"], C["h_base"]), 2.0, C["laje"], fc="#9a9a9a", ec="#555"))
a.add_patch(Rectangle(((C["x0"] + C["x1"]) / 2 - C["diam"] / 2, C["h_base"] + C["laje"]), C["diam"], C["h_cx"], fc="#8cc4ec", ec="#145"))
a.text((C["x0"] + C["x1"]) / 2, C["h_base"] + 1.6, "cx. d'agua existente (foto)", ha="center", fontsize=8, color="#145")
# ---- muro frontal (modelos Prefeitura/Braves): base azul 1,00 + gradil de barras verticais ate 1,80 ----
BASE, TOPO = 1.00, 1.80
PX0, PX1 = 34.05, 37.55           # portal azul
TJ0, TJ1 = 37.55, 38.75           # pilar de tijolo aparente com brasao
for xa, xb in [(x_ini, PX0), (TJ1, x_fim)]:
    a.add_patch(Rectangle((xa, 0), xb - xa, BASE, fc=AZ, ec="#012", lw=0.8, zorder=6))
    xx = xa + 0.05
    while xx < xb - 0.02:
        a.plot([xx, xx], [BASE, TOPO], color="#7a7a7a", lw=0.7, zorder=6); xx += 0.10
    a.plot([xa, xb], [TOPO, TOPO], color="#555555", lw=2.0, zorder=6)
    a.plot([xa, xb], [BASE + 0.06, BASE + 0.06], color="#555555", lw=1.4, zorder=6)
# portal azul + portao (2 folhas de gradil preto + painel central de vidro)
a.add_patch(Rectangle((PX0, 0), .5, 3.2, fc=AZ, ec="#012", zorder=8))
a.add_patch(Rectangle((PX1 - .5, 0), .5, 3.2, fc=AZ, ec="#012", zorder=8))
a.add_patch(Rectangle((PX0, 2.7), PX1 - PX0, .5, fc=AZ, ec="#012", zorder=8))
a.add_patch(Rectangle((PX0 + .5, 0), 2.5, 2.7, fc="white", ec="none", zorder=5))
for lx0 in (PX0 + .5, PX1 - .5 - 1.0):
    a.add_patch(Rectangle((lx0, 0), 1.0, 2.2, fc="white", ec="#111", lw=1.6, zorder=7))
    xx = lx0 + .08
    while xx < lx0 + 1.0 - .04:
        a.plot([xx, xx], [0.05, 2.15], color="#222", lw=1.0, zorder=7); xx += 0.08
a.add_patch(Rectangle((PX0 + 1.5, 0), 0.5, 2.2, fc="#bfe3d3", ec="#445", lw=1, zorder=7))
# pilar de tijolo aparente com brasao e nome da escola
a.add_patch(Rectangle((TJ0, 0), TJ1 - TJ0, 3.2, fc="#a9523d", ec="#5a2417", lw=1, zorder=8))
zz = 0.075
while zz < 3.2:
    a.plot([TJ0, TJ1], [zz, zz], color="#d8c4b8", lw=0.35, zorder=8)
    off = 0.11 if int(zz / 0.075) % 2 else 0.0
    xx = TJ0 + 0.22 + off
    while xx < TJ1:
        a.plot([xx, xx], [zz - 0.075, zz], color="#d8c4b8", lw=0.35, zorder=8); xx += 0.22
    zz += 0.075
a.add_patch(Rectangle((TJ0 - 0.04, 3.2), TJ1 - TJ0 + 0.08, 0.08, fc="#9a9a9a", ec="#555", zorder=9))
_cx = (TJ0 + TJ1) / 2
_im = a.imshow(BRASAO, extent=(_cx - 0.25, _cx + 0.25, 2.55, 3.05), zorder=10, aspect="auto")
_im.set_clip_path(plt.Circle((_cx, 2.80), 0.25, transform=a.transData))
a.text(_cx, 2.15, "E.M.E.I.F.\nPROF.a IZAURA\nDOMINGOS COSTA", ha="center", va="center", fontsize=6.5, color="white", zorder=10)
a.add_patch(Rectangle((_cx - 0.07, 1.55), 0.14, 0.14, fc="black", zorder=10))
# jardineira de tijolo (dentinho de 0,60 m na frente do pilar) com vegetacao
a.add_patch(Rectangle((TJ0 - 0.02, 0), TJ1 - TJ0 + 0.04, 0.60, fc="#b86650", ec="#5a2417", lw=1.2, zorder=11))
for _zz in _np_arange(0.075, 0.60, 0.075):
    a.plot([TJ0 - 0.02, TJ1 + 0.02], [_zz, _zz], color="#d8c4b8", lw=0.35, zorder=11)
a.add_patch(Rectangle((TJ0 - 0.04, 0.60), TJ1 - TJ0 + 0.08, 0.05, fc="#8a4634", ec="#5a2417", lw=0.8, zorder=11))
for _px, _pr in [(0.22, 0.16), (0.45, 0.20), (0.68, 0.17), (0.90, 0.20), (1.12, 0.15)]:
    a.add_patch(plt.Circle((TJ0 + _px, 0.80), _pr, fc="#2f5d2a", ec="#1d3d1a", lw=0.5, zorder=11))
# cotas
a.annotate("", (x_ini, -0.45), (x_fim, -0.45), arrowprops=dict(arrowstyle="<->"))
a.text((x_ini + x_fim) / 2, -0.4, f"{x_fim - x_ini:.2f} (modelo; impresso 45,48)", ha="center", va="bottom", fontsize=9)
for z0, z1, tx in [(0, 1.0, "1,00 base azul"), (1.0, 1.8, "0,80 gradil")]:
    a.annotate("", (x_ini - 1.0, z0), (x_ini - 1.0, z1), arrowprops=dict(arrowstyle="<->"))
    a.text(x_ini - 1.2, (z0 + z1) / 2, tx, fontsize=7, ha="right", va="center")
a.annotate("", (x_fim + 0.75, 0), (x_fim + 0.75, 3.2), arrowprops=dict(arrowstyle="<->"))
a.text(x_fim + 0.55, 1.6, "3,20 pe-direito / portal", fontsize=7, va="center", ha="center", rotation=90)
a.text(17, -1.35, "FACHADA NOVA (proposta) conforme os modelos enviados: base azul, gradil, portal azul com portao e pilar de tijolo aparente com brasao. "
       "Medidas do muro, portal e portao a confirmar.", ha="center", fontsize=9)
a.set_aspect("equal"); a.set_xlim(x_ini - 7, x_fim + 6); a.set_ylim(-1.9, 6.4); a.axis("off")
import numpy as _np
from matplotlib.colors import LinearSegmentedColormap as _LSC
a.imshow(_np.linspace(0, 1, 256).reshape(-1, 1), extent=(x_ini - 7, x_fim + 6, -1.9, 6.4), origin="lower", aspect="auto",
         cmap=_LSC.from_list("ceu", ["#ffffff", "#cfe0ea"]), zorder=-10)
a.add_patch(Rectangle((x_ini - 7, -1.9), x_fim - x_ini + 13, 8.3, fill=False, ec="black", lw=1.2, zorder=20))
a.set_xlim(x_ini - 7, x_fim + 6); a.set_ylim(-1.9, 6.4)
f.savefig("revit/elevacao_frontal.png", bbox_inches="tight")
print("vistas ok")
