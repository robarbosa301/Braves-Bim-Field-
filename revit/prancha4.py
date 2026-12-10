"""Prancha 04 (A0): FACHADA NOVA no padrao dos modelos enviados (Prefeitura / Braves):
muro com base azul + gradil de barras verticais, portal azul com portao (2 folhas pretas + vidro central),
pilar de TIJOLO APARENTE com brasao e nome da escola, cobertura da entrada em telha ceramica.
Elevacao sul, 2 isometricos do lote com muro perimetral, detalhes, planta do portal e quadros. Carimbo da Prefeitura.
Medidas do muro/portal/portao/pilar/cobertura: PROPOSTAS (a confirmar). Rodar da raiz do repo."""
import math, runpy, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Arc
from PIL import Image
sys.path.insert(0, "revit")
import render3d as R3

g = runpy.run_path("revit/planta_escola.py")
V = runpy.run_path("revit/vistas.py", init_globals={"G": g})          # regenera elevacao_frontal.png e demais vistas
rooms, tetos, telhado_faces, vbox = g["rooms"], g["tetos"], V["telhado_faces"], V["box"]

AZ, TIJOLO, JUNTA = "#1b4aa0", "#a9523d", "#d8c4b8"
BASE, TOPO = 1.00, 1.80
W, H = 46.81, 33.11
BRASAO = Image.open("revit/carimbo_prefeitura_modelo.png").crop((338, 5, 478, 160))

# ---------------------------------------------------------------- helpers
def cota_h(a, x0, x1, y, txt, fs=11):
    a.annotate("", (x0, y), (x1, y), arrowprops=dict(arrowstyle="<->", lw=0.9))
    a.text((x0 + x1) / 2, y + 0.05, txt, ha="center", va="bottom", fontsize=fs)

def cota_v(a, x, y0, y1, txt, fs=11, lado="e"):
    a.annotate("", (x, y0), (x, y1), arrowprops=dict(arrowstyle="<->", lw=0.9))
    a.text(x + (-0.08 if lado == "e" else 0.08), (y0 + y1) / 2, txt, ha="right" if lado == "e" else "left", va="center", fontsize=fs)

def fig_ax(wi, xlim, ylim):
    f = plt.figure(figsize=(wi, wi * (ylim[1] - ylim[0]) / (xlim[1] - xlim[0])), dpi=100)
    a = f.add_axes([0, 0, 1, 1]); a.set_aspect("equal"); a.axis("off"); a.set_xlim(*xlim); a.set_ylim(*ylim)
    return f, a

def gradil(a, x0, x1, passo=0.10, zo=5):
    xx = x0 + passo / 2
    while xx < x1 - 0.02:
        a.plot([xx, xx], [BASE, TOPO], color="#7a7a7a", lw=1.0, zorder=zo); xx += passo
    a.plot([x0, x1], [TOPO, TOPO], color="#555555", lw=2.4, zorder=zo)
    a.plot([x0, x1], [BASE + 0.06, BASE + 0.06], color="#555555", lw=1.8, zorder=zo)

def tijolo(a, x0, x1, z1, zo=6, h=0.075, w=0.22):
    a.add_patch(Rectangle((x0, 0), x1 - x0, z1, fc=TIJOLO, ec="#5a2417", lw=1.1, zorder=zo))
    zz = h
    while zz < z1 - 0.001:
        a.plot([x0, x1], [zz, zz], color=JUNTA, lw=0.5, zorder=zo)
        off = int(round(zz / h)) % 2
        xx = x0 + (w / 2 if off else w)
        while xx < x1 - 0.01:
            a.plot([xx, xx], [zz - h, zz], color=JUNTA, lw=0.5, zorder=zo); xx += w
        zz += h

def jardineira_elev(a, x0, x1, zo=11):
    """'dentinho' de tijolo de 0,60 m na frente do pilar, com vegetacao (modelo da Prefeitura)."""
    a.add_patch(Rectangle((x0 - 0.02, 0), x1 - x0 + 0.04, 0.60, fc="#b86650", ec="#5a2417", lw=1.2, zorder=zo))
    for i in range(1, 8): a.plot([x0 - 0.02, x1 + 0.02], [0.075 * i] * 2, color=JUNTA, lw=0.4, zorder=zo)
    a.add_patch(Rectangle((x0 - 0.04, 0.60), x1 - x0 + 0.08, 0.05, fc="#8a4634", ec="#5a2417", lw=0.8, zorder=zo))
    for fx, fr in [(0.18, 0.15), (0.40, 0.19), (0.62, 0.16), (0.84, 0.19), (1.04, 0.14)]:
        a.add_patch(Circle((x0 + fx, 0.80), fr, fc="#2f5d2a", ec="#1d3d1a", lw=0.5, zorder=zo))

def brasao(a, cx, cz, r, zo=9):
    im = a.imshow(BRASAO, extent=(cx - r, cx + r, cz - r, cz + r), zorder=zo, aspect="auto")
    im.set_clip_path(Circle((cx, cz), r, transform=a.transData))

# ---------------------------------------------------------------- D1: portal + portao
def det_portal():
    f, a = fig_ax(15.4, (-3.4, 7.8), (-1.4, 4.1))
    a.plot([-2.6, 6.6], [0, 0], "k", lw=2.5)
    a.add_patch(Rectangle((-2.4, 0), 2.4, BASE, fc=AZ, ec="#012", lw=0.8, zorder=4)); gradil(a, -2.4, 0.0)
    a.add_patch(Rectangle((4.7, 0), 1.7, BASE, fc=AZ, ec="#012", lw=0.8, zorder=4)); gradil(a, 4.7, 6.4)
    a.add_patch(Rectangle((0.5, 0), 2.5, 2.7, fc="white", ec="none", zorder=3))
    a.add_patch(Rectangle((0, 0), 0.5, 3.2, fc=AZ, ec="#012", lw=1, zorder=7))
    a.add_patch(Rectangle((3.0, 0), 0.5, 3.2, fc=AZ, ec="#012", lw=1, zorder=7))
    a.add_patch(Rectangle((0, 2.7), 3.5, 0.5, fc=AZ, ec="#012", lw=1, zorder=7))
    for x0 in (0.5, 2.0):                                   # 2 folhas de 1,00 m, gradil preto
        a.add_patch(Rectangle((x0, 0.0), 1.0, 2.2, fc="white", ec="#111", lw=1.8, zorder=6))
        xx = x0 + 0.08
        while xx < x0 + 0.96:
            a.plot([xx, xx], [0.06, 2.14], color="#222", lw=1.1, zorder=6); xx += 0.08
        for zz in (0.08, 1.1, 2.12): a.plot([x0, x0 + 1.0], [zz, zz], color="#111", lw=2.2, zorder=6)
    a.add_patch(Rectangle((1.5, 0), 0.5, 2.2, fc="#bfe3d3", ec="#445", lw=1.2, zorder=6))     # painel central de vidro
    tijolo(a, 3.5, 4.7, 3.2, zo=7)
    a.add_patch(Rectangle((3.46, 3.2), 1.28, 0.08, fc="#9a9a9a", ec="#555", zorder=9))
    brasao(a, 4.1, 2.8, 0.25, zo=10)
    a.text(4.1, 2.18, "E.M.E.I.F.\nPROF.ª IZAURA\nDOMINGOS COSTA", ha="center", va="center", fontsize=8, color="white", zorder=10)
    a.add_patch(Rectangle((4.03, 1.55), 0.14, 0.14, fc="black", zorder=10))
    jardineira_elev(a, 3.5, 4.7)
    cota_h(a, 0, 0.5, -0.30, "0,50"); cota_h(a, 0.5, 3.0, -0.30, "2,50 (vão livre)", fs=12); cota_h(a, 3.0, 3.5, -0.30, "0,50")
    cota_h(a, 3.5, 4.7, -0.30, "1,20"); cota_h(a, 0, 3.5, -0.85, "3,50 (portal)", fs=13); cota_h(a, 0, 4.7, -1.30, "4,70 (conjunto)", fs=12)
    cota_v(a, -0.35, 0, 3.2, "3,20", fs=12); cota_v(a, 4.95, 0, 3.2, "3,20", fs=12, lado="d"); cota_v(a, 5.55, 0, 0.60, "0,60 jardineira", fs=10, lado="d")
    cota_v(a, -2.6, 0, BASE, "1,00", fs=10); cota_v(a, -2.6, BASE, TOPO, "0,80", fs=10)
    a.text(1.75, 3.55, "Portão: 2 folhas de 1,00 m em gradil metálico preto + painel fixo de vidro de 0,50 m", ha="center", fontsize=11)
    a.set_xlim(-3.4, 7.8); a.set_ylim(-1.4, 4.1)
    f.savefig("revit/fachada_portal.png", bbox_inches="tight"); plt.close(f)

# ---------------------------------------------------------------- D2: pilar de tijolo com brasao
def det_pilar():
    f, a = fig_ax(11.5, (-1.2, 4.6), (-0.8, 4.3))
    a.plot([-0.9, 4.3], [0, 0], "k", lw=2.5)
    tijolo(a, 0, 1.2, 3.2, zo=4)
    a.add_patch(Rectangle((-0.04, 3.2), 1.28, 0.08, fc="#9a9a9a", ec="#555", zorder=9))
    brasao(a, 0.6, 2.75, 0.25, zo=10)
    a.text(0.6, 2.12, "E.M.E.I.F.\nPROF.ª IZAURA\nDOMINGOS COSTA", ha="center", va="center", fontsize=8.5, color="white", zorder=10)
    a.add_patch(Rectangle((0.53, 1.45), 0.14, 0.14, fc="black", zorder=10))
    jardineira_elev(a, 0, 1.2)
    cota_v(a, -0.30, 0, 3.2, "3,20", fs=12); cota_h(a, 0, 1.2, -0.35, "1,20", fs=12)
    cota_v(a, 1.5, 2.5, 3.0, "Ø 0,50 brasão", fs=10, lado="d"); cota_v(a, 1.5, 0, 0.60, "0,60", fs=11, lado="d")
    a.annotate("placa 0,14 × 0,14", (0.67, 1.52), (1.4, 1.5), fontsize=9, arrowprops=dict(arrowstyle="-"))
    a.text(0.6, 3.75, "ELEVAÇÃO", ha="center", fontsize=10)
    # perfil (corte lateral): pilar 0,35 + jardineira 0,50 que avanca para a rua (esquerda)
    ox = 2.9
    a.plot([ox - 0.9, ox + 1.4], [0, 0], "k", lw=2.5)
    a.add_patch(Rectangle((ox + 0.5, 0), 0.35, 3.2, fc=TIJOLO, ec="#5a2417", lw=1.1, zorder=4))
    a.add_patch(Rectangle((ox + 0.46, 3.2), 0.43, 0.08, fc="#9a9a9a", ec="#555", zorder=5))
    a.add_patch(Rectangle((ox, 0), 0.5, 0.60, fc="#b86650", ec="#5a2417", lw=1.2, zorder=6))
    a.add_patch(Rectangle((ox + 0.12, 0.10), 0.26, 0.50, fc="#6b4a2a", ec="none", hatch="....", zorder=7))      # terra
    for fx, fr in [(0.10, 0.10), (0.25, 0.13), (0.41, 0.11)]:
        a.add_patch(Circle((ox + fx, 0.72), fr, fc="#2f5d2a", ec="#1d3d1a", lw=0.5, zorder=8))
    cota_h(a, ox, ox + 0.5, -0.30, "0,50", fs=10); cota_h(a, ox + 0.5, ox + 0.85, -0.30, "0,35", fs=10)
    cota_v(a, ox - 0.12, 0, 0.60, "0,60", fs=10); cota_v(a, ox + 1.1, 0, 3.2, "3,20", fs=11, lado="d")
    a.text(ox - 0.35, 1.5, "RUA", rotation=90, fontsize=11, color="#777777", ha="center", va="center")
    a.text(ox + 0.3, 3.75, "PERFIL", ha="center", fontsize=10)
    a.text(ox + 0.1, 1.05, "jardineira de tijolo\nparedes 0,12 + terra", fontsize=8.5, va="center", ha="right")
    a.set_xlim(-1.2, 4.6); a.set_ylim(-0.8, 4.3)
    f.savefig("revit/fachada_pilar.png", bbox_inches="tight"); plt.close(f)

# ---------------------------------------------------------------- D3: modulo de muro/gradil + corte
def det_modulo():
    f, a = fig_ax(15.2, (-1.5, 8.6), (-1.3, 2.9))
    a.plot([-0.7, 5.3], [0, 0], "k", lw=2.5)
    a.add_patch(Rectangle((0.0, 0), 2.5, BASE, fc=AZ, ec="#012", lw=1, zorder=4)); gradil(a, 0.0, 2.5)
    a.add_patch(Rectangle((2.5, 0), 2.5, BASE, fc=AZ, ec="#012", lw=1, zorder=4)); gradil(a, 2.5, 5.0)
    for x in (0.0, 2.5, 5.0):                                      # postes de metalon
        a.add_patch(Rectangle((x - 0.04, 0), 0.08, TOPO + 0.10, fc="#444444", ec="#111", zorder=7))
    cota_h(a, 0, 2.5, -0.30, "2,50 (módulo, eixo a eixo)", fs=12)
    cota_v(a, -0.35, 0, BASE, "1,00 base", fs=10); cota_v(a, -0.35, BASE, TOPO, "0,80 gradil", fs=10)
    cota_v(a, 5.3, 0, TOPO + 0.10, "1,90 total", fs=10, lado="d")
    a.text(2.5, 2.35, "barras verticais a cada 0,10 m, travessas superior e inferior | postes de metalon 80 × 80 mm", ha="center", fontsize=10)
    ox = 6.6                                                        # corte esquematico
    a.plot([ox - 0.5, ox + 1.7], [0, 0], "k", lw=2.5)
    a.add_patch(Rectangle((ox, 0), 0.15, BASE, fc=AZ, ec="#012", zorder=4))
    a.add_patch(Rectangle((ox + 0.04, BASE), 0.04, 0.8, fc="#999999", ec="#555", zorder=4))
    a.add_patch(Rectangle((ox - 0.12, -0.45), 0.39, 0.45, fc="#d8d8d8", ec="#555", hatch="////", zorder=3))
    cota_h(a, ox, ox + 0.15, -0.65, "0,15", fs=10); cota_h(a, ox - 0.12, ox + 0.27, -0.95, "baldrame a dimensionar", fs=9)
    a.text(ox + 0.07, 2.35, "CORTE\n(esquemático)", ha="center", fontsize=10)
    a.text(ox + 0.4, 0.5, "alvenaria + reboco\ne pintura esmalte azul", fontsize=8.5, va="center")
    a.set_xlim(-1.5, 8.6); a.set_ylim(-1.3, 2.9)
    f.savefig("revit/fachada_modulo.png", bbox_inches="tight"); plt.close(f)

# ---------------------------------------------------------------- D4: planta do portal + cobertura da entrada
def det_planta():
    f, a = fig_ax(14.4, (-3.0, 9.5), (-1.9, 4.8))
    a.add_patch(Rectangle((-2.6, -0.075), 2.6, 0.15, fc=AZ, ec="#012", zorder=3))
    a.add_patch(Rectangle((4.7, -0.075), 4.4, 0.15, fc=AZ, ec="#012", zorder=3))
    a.add_patch(Rectangle((0, -0.25), 0.5, 0.5, fc=AZ, ec="#012", zorder=6)); a.add_patch(Rectangle((3.0, -0.25), 0.5, 0.5, fc=AZ, ec="#012", zorder=6))
    a.add_patch(Rectangle((3.5, -0.175), 1.2, 0.35, fc=TIJOLO, ec="#5a2417", zorder=6))
    a.add_patch(Rectangle((3.5, -0.675), 1.2, 0.5, fc="#b86650", ec="#5a2417", zorder=6))
    a.add_patch(Rectangle((3.62, -0.555), 0.96, 0.26, fc="#6b4a2a", ec="none", hatch="....", zorder=7))
    a.add_patch(Rectangle((0.5, -0.04), 1.0, 0.08, fc="#222222", zorder=6)); a.add_patch(Rectangle((2.0, -0.04), 1.0, 0.08, fc="#222222", zorder=6))
    a.add_patch(Rectangle((1.5, -0.04), 0.5, 0.08, fc="#bfe3d3", ec="#445", zorder=6))
    a.add_patch(Arc((0.5, 0), 2.0, 2.0, theta1=0, theta2=90, color="#888888", lw=0.9, ls="--", zorder=2))
    a.add_patch(Arc((3.0, 0), 2.0, 2.0, theta1=90, theta2=180, color="#888888", lw=0.9, ls="--", zorder=2))
    a.plot([0.5, 0.5], [0, 1.0], color="#222222", lw=3, zorder=6); a.plot([3.0, 3.0], [0, 1.0], color="#222222", lw=3, zorder=6)
    # cobertura da entrada (4 aguas) sobre pilaretes
    a.add_patch(Rectangle((0, 0.3), 3.5, 3.0, fc="#f1b9a5", ec="#c0603f", alpha=0.45, lw=1.4, ls="--", zorder=1))
    for px in (0.1, 3.4): a.add_patch(Rectangle((px - 0.1, 3.1), 0.2, 0.2, fc="#a9523d", ec="#5a2417", zorder=7))
    a.plot([0, 0.5, 3.0, 3.5], [3.3, 1.8, 1.8, 3.3], color="#c0603f", lw=0.8, zorder=2)
    a.plot([0, 0.5, 3.0, 3.5], [0.3, 1.8, 1.8, 0.3], color="#c0603f", lw=0.8, zorder=2)
    a.text(1.75, 2.45, "COBERTURA DA ENTRADA\ntelha cerâmica, 4 águas\n3,50 × 3,00 (proposta)", ha="center", fontsize=10, color="#a0452a")
    a.text(1.75, -0.75, "RUA / PASSEIO", ha="center", fontsize=11, color="#777777")
    cota_h(a, 0, 3.5, -1.55, "3,50", fs=12); cota_h(a, 0.5, 3.0, -1.15, "2,50", fs=11); cota_h(a, 3.5, 4.7, -1.15, "1,20", fs=11)
    cota_v(a, -0.4, 0.3, 3.3, "3,00", fs=11)
    a.text(0.25, 0.55, "0,50\n×0,50", ha="center", fontsize=8); a.text(4.1, 0.65, "pilar tijolo 1,20 × 0,35\n+ jardineira 1,20 × 0,50 (h 0,60)", ha="center", fontsize=8.5)
    a.text(-1.3, 0.55, "muro 0,15\n(base azul)", ha="center", fontsize=9); a.text(7.0, 0.55, "muro 0,15\n(base azul)", ha="center", fontsize=9)
    a.text(1.0, 1.1, "folhas de abrir p/ dentro", ha="center", fontsize=8.5, color="#555555")
    a.set_xlim(-3.0, 9.5); a.set_ylim(-1.9, 4.8)
    f.savefig("revit/fachada_planta.png", bbox_inches="tight"); plt.close(f)

# ---------------------------------------------------------------- 3D: lote com muro perimetral (z-buffer)
def faces(items_box, cor):
    return [(f, cor) for f in items_box]

def prisma_cil(cx, cy, r, z0, z1, n=20):
    pts = [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)]
    out = [[(*pts[i], z0), (*pts[(i + 1) % n], z0), (*pts[(i + 1) % n], z1), (*pts[i], z1)] for i in range(n)]
    return out + [[(*p, z1) for p in pts]]

def cerca(I, p, q, passo=0.22):
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    if L < 0.05: return
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    t = 0.075
    c = [(p[0] + nx * t, p[1] + ny * t), (q[0] + nx * t, q[1] + ny * t), (q[0] - nx * t, q[1] - ny * t), (p[0] - nx * t, p[1] - ny * t)]
    I.append(([(x, y, BASE) for x, y in c], AZ))
    for i in range(4):
        a_, b_ = c[i], c[(i + 1) % 4]
        I.append(([(a_[0], a_[1], 0), (b_[0], b_[1], 0), (b_[0], b_[1], BASE), (a_[0], a_[1], BASE)], AZ))
    for z0, z1 in ((TOPO - 0.04, TOPO), (BASE + 0.05, BASE + 0.09)):
        I.append(([(p[0], p[1], z0), (q[0], q[1], z0), (q[0], q[1], z1), (p[0], p[1], z1)], "#555555"))
    s = passo / 2
    while s < L:
        x, y = p[0] + ux * s, p[1] + uy * s
        w = 0.014
        I.append(([(x - ux * w, y - uy * w, BASE), (x + ux * w, y + uy * w, BASE), (x + ux * w, y + uy * w, TOPO), (x - ux * w, y - uy * w, TOPO)], "#8a8a8a"))
        s += passo

def portal_3d(I):
    ym = -2.88
    I += faces(vbox(34.05, ym - .25, 34.55, ym + .25, 0, 3.2), AZ); I += faces(vbox(37.05, ym - .25, 37.55, ym + .25, 0, 3.2), AZ)
    I += faces(vbox(34.05, ym - .25, 37.55, ym + .25, 2.7, 3.2), AZ)
    xx = 34.6
    while xx < 37.05:
        if not (35.55 < xx < 36.05):
            I.append(([(xx, ym, 0.0), (xx + 0.02, ym, 0.0), (xx + 0.02, ym, 2.2), (xx, ym, 2.2)], "#222222"))
        xx += 0.08
    I.append(([(35.55, ym, 0.0), (36.05, ym, 0.0), (36.05, ym, 2.2), (35.55, ym, 2.2)], "#bfe3d3"))
    for zz in (0.08, 1.1, 2.1): I.append(([(34.55, ym, zz), (37.05, ym, zz), (37.05, ym, zz + 0.05), (34.55, ym, zz + 0.05)], "#222222"))
    I += faces(vbox(37.55, ym - .175, 38.75, ym + .175, 0, 3.2), TIJOLO); I += faces(vbox(37.51, ym - .21, 38.79, ym + .21, 3.2, 3.28), "#9a9a9a")
    I += faces(vbox(37.55, ym - .675, 38.75, ym - .175, 0, 0.60), "#b86650"); I += faces(vbox(37.51, ym - .715, 38.79, ym - .135, 0.60, 0.65), "#8a4634")
    for fx in (37.75, 38.0, 38.25, 38.5):
        I += faces(vbox(fx - .1, ym - .55, fx + .1, ym - .30, 0.65, 0.95), "#2f5d2a")
    n = 26; bx, bz, br = 38.15, 2.8, 0.25
    I.append(([(bx + br * math.cos(2 * math.pi * k / n), ym - 0.178, bz + br * math.sin(2 * math.pi * k / n)) for k in range(n)], "#ffffff"))
    I.append(([(bx + .17 * math.cos(2 * math.pi * k / n), ym - 0.180, bz + .17 * math.sin(2 * math.pi * k / n)) for k in range(n)], "#2a6fd0"))
    # cobertura da entrada (4 aguas, telha ceramica clara) sobre pilaretes
    cx0, cx1, cy0, cy1, ze, zr = 34.05, 37.55, ym + 0.4, ym + 3.4, 2.75, 3.45
    mx = (cx0 + cx1) / 2; ry = (cy0 + cy1) / 2
    I += faces([[(cx0, cy0, ze), (cx1, cy0, ze), (mx + .5, ry, zr), (mx - .5, ry, zr)], [(cx0, cy1, ze), (cx1, cy1, ze), (mx + .5, ry, zr), (mx - .5, ry, zr)],
                [(cx0, cy0, ze), (cx0, cy1, ze), (mx - .5, ry, zr)], [(cx1, cy0, ze), (cx1, cy1, ze), (mx + .5, ry, zr)]], "#e0937a")
    for px in (cx0 + .15, cx1 - .15):
        I += faces(vbox(px - .1, cy1 - .25, px + .1, cy1 - .05, 0, ze), TIJOLO)

def iso_lote(azim, arq):
    I = []
    lote = g["lote"][:-1]
    I.append(([(x, y, 0.0) for x, y in lote], "#dcebd0"))
    for i in range(len(lote)):
        a_, b_ = lote[i], lote[(i + 1) % len(lote)]
        I.append(([(a_[0], a_[1], -0.25), (b_[0], b_[1], -0.25), (b_[0], b_[1], 0), (a_[0], a_[1], 0)], "#b9c9b0"))
    px0, py0, px1, py1 = g["patio"]
    I.append(([(px0, py0, 0.02), (px1, py0, 0.02), (px1, py1, 0.02), (px0, py1, 0.02)], "#c6d0de"))
    I.append(([(34.55, -2.88, 0.02), (37.05, -2.88, 0.02), (37.05, 0.0, 0.02), (34.55, 0.0, 0.02)], "#b5b5b5"))
    I.append(([(-12, -7.0, -0.05), (50, -7.0, -0.05), (50, -2.88, -0.05), (-12, -2.88, -0.05)], "#c9c9c9"))
    for n, x0, y0, x1, y1, c in rooms:
        if "FOSSA" in n:
            I += faces(vbox(x0, y0, x1, y1, 0, 0.35), "#c9a27c"); continue
        I += faces(vbox(x0, y0, x1, y1, 0, g["H"]), "#f1ede4")
        I += faces(vbox(x0 - 0.01, y0 - 0.01, x1 + 0.01, y1 + 0.01, 0, 0.8), AZ)
    for t in tetos:
        I += faces(telhado_faces(t), "#c9654a")
    C = g["CAIXA"]; cx, cy = (C["x0"] + C["x1"]) / 2, (C["y0"] + C["y1"]) / 2
    I += faces(prisma_cil(cx, cy, C["pilar"] / 2, 0, C["h_base"]), "#e4e4e4")
    I += faces(vbox(C["x0"], C["y0"], C["x1"], C["y1"], C["h_base"], C["h_base"] + C["laje"]), "#9a9a9a")
    I += faces(prisma_cil(cx, cy, C["diam"] / 2, C["h_base"] + C["laje"], C["h_base"] + C["laje"] + C["h_cx"], n=24), "#8cc4ec")
    for i in range(len(lote)):
        p, q = lote[i], lote[(i + 1) % len(lote)]
        if abs(p[1] + 2.88) < 1e-6 and abs(q[1] + 2.88) < 1e-6:
            xs = sorted([p[0], q[0]])
            cerca(I, (xs[0], -2.88), (34.05, -2.88)); cerca(I, (38.75, -2.88), (xs[1], -2.88))
        else:
            cerca(I, p, q)
    portal_3d(I)
    R3.render(I, azim=azim, elev=30, px=1700).save(arq)

def iso_entrada(azim, arq, elev=22):
    I = []
    xa, xb = 27.5, 43.5
    I.append(([(xa - 1, -7.0, -0.05), (xb + 1, -7.0, -0.05), (xb + 1, -2.88, -0.05), (xa - 1, -2.88, -0.05)], "#c9c9c9"))
    I.append(([(xa - 1, -2.88, 0.0), (xb + 1, -2.88, 0.0), (xb + 1, 9.0, 0.0), (xa - 1, 9.0, 0.0)], "#dcebd0"))
    I.append(([(34.55, -2.88, 0.02), (37.05, -2.88, 0.02), (37.05, 0.0, 0.02), (34.55, 0.0, 0.02)], "#b5b5b5"))
    cerca(I, (xa - 1, -2.88), (34.05, -2.88)); cerca(I, (38.75, -2.88), (xb + 1, -2.88))
    for x0, x1 in ((xa - 1, 34.55), (37.05, 41.77)):
        I += faces(vbox(x0, 0.0, x1, 9.0, 0, g["H"]), "#f1ede4"); I += faces(vbox(x0 - 0.01, -0.01, x1 + 0.01, 9.0, 0, 0.8), AZ)
        I += faces(telhado_faces((x0 - 0.2, -2.88, x1 + 0.2, 9.4)), "#c9654a")
    portal_3d(I)
    R3.render(I, azim=azim, elev=elev, px=1700).save(arq)

# ---------------------------------------------------------------- tabelas
def tabela(bd, rect, titulo, rows, colw, fs=11, hdr="#dfe6f3"):
    x, y, w, h = rect
    bd.text(x, y + h + 0.006, titulo, fontsize=fs + 3, fontweight="bold", va="bottom")
    rh = h / len(rows)
    for i, row in enumerate(rows):
        xx = x
        for j, cel in enumerate(row):
            cw = w * colw[j]
            bd.add_patch(Rectangle((xx, y + h - (i + 1) * rh), cw, rh, fc=hdr if i == 0 else "white", ec="black", lw=0.7))
            bd.text(xx + 0.003, y + h - (i + 0.5) * rh, str(cel), fontsize=fs, va="center", fontweight="bold" if i == 0 else "normal")
            xx += cw

# ---------------------------------------------------------------- montagem
det_portal(); det_pilar(); det_modulo(); det_planta()
iso_lote(-40, "revit/fachada_iso1.png"); iso_entrada(-60, "revit/fachada_iso2.png", elev=30)

fig = plt.figure(figsize=(W, H), dpi=40); fig.patch.set_facecolor("white")
bd = fig.add_axes([0, 0, 1, 1]); bd.axis("off"); bd.set_xlim(0, 1); bd.set_ylim(0, 1)
bd.add_patch(Rectangle((0.006, 0.008), 0.988, 0.984, fill=False, lw=3, ec="black"))

def img(path, x, ytop, w, h, n, txt, esc="", sz=15):
    im = Image.open(path); ar = im.width / im.height
    bw, bh = w * W, h * H
    dw, dh = (bw, bw / ar) if ar > bw / bh else (bh * ar, bh)
    ax = fig.add_axes([x, ytop - dh / H, dw / W, dh / H]); ax.axis("off"); ax.imshow(im, aspect="auto")
    y = ytop - dh / H
    bd.add_patch(plt.Circle((x + 0.007, y - 0.012), 0.0055, fill=False, lw=1.2, transform=bd.transAxes))
    bd.text(x + 0.007, y - 0.012, str(n), ha="center", va="center", fontsize=13)
    bd.text(x + 0.017, y - 0.010, txt, fontsize=sz, va="center", fontweight="bold")
    if esc: bd.text(x + 0.017, y - 0.0215, esc, fontsize=9, va="center")
    bd.plot([x + 0.017, x + max(dw / W, 0.20) - 0.005], [y - 0.016] * 2, "k", lw=0.6)

img("revit/elevacao_frontal.png", 0.015, 0.972, 0.665, 0.19, 1, "Fachada nova — elevação sul", "1 : 100 (equivalente) | conforme os modelos: base azul, gradil, portal azul com portão e pilar de tijolo com brasão")
img("revit/fachada_iso1.png", 0.695, 0.972, 0.295, 0.30, 2, "Isométrico 1 — lote com muro perimetral", "volumetria da proposta")
img("revit/fachada_iso2.png", 0.695, 0.665, 0.295, 0.30, 3, "Isométrico 2 — entrada em detalhe", "portal, portão, pilar de tijolo com brasão e cobertura da entrada")
img("revit/fachada_portal.png", 0.015, 0.740, 0.335, 0.30, 4, "Detalhe 1 — portal e portão de entrada", "1 : 25 (equivalente)")
img("revit/fachada_pilar.png", 0.360, 0.740, 0.175, 0.30, 5, "Detalhe 2 — pilar de tijolo", "1 : 25 (equivalente)")
img("revit/fachada_planta.png", 0.545, 0.740, 0.140, 0.30, 6, "Planta do portal", "1 : 50 (equivalente)")
img("revit/fachada_modulo.png", 0.015, 0.400, 0.370, 0.27, 7, "Detalhe 3 — módulo de muro e gradil", "1 : 25 (equivalente) | corte esquemático à direita")

L = 45.48 - 3.50 - 1.20
rowsq = [["ITEM", "QTD / ÁREA"],
         ["Muro corrente, comprimento (m)", f"{L:.2f}"],
         ["Base azul h = 1,00 (m²)", f"{L:.1f}"],
         ["Gradil h = 0,80 (m²)", f"{L * 0.8:.1f}"],
         ["Portal azul 3,50 × 3,20 (un)", "1"],
         ["Portão 2 folhas + vidro 2,50 × 2,20 (m²)", "5,5"],
         ["Pilar de tijolo c/ brasão 1,20 × 3,20 (un)", "1"],
         ["Jardineira de tijolo 1,20 × 0,50 × 0,60 (un)", "1"],
         ["Cobertura da entrada 3,50 × 3,00 (un)", "1"],
         ["Placa / identificação (un)", "1"]]
tabela(bd, [0.405, 0.225, 0.245, 0.150], "Quadro de quantitativo — fachada nova", rowsq, [0.68, 0.32], fs=11)
rowsc = [["ELEMENTO", "COR / ACABAMENTO"],
         ["Base do muro e portal", "azul, esmalte — conforme modelos"],
         ["Gradil", "metálico, cinza/branco"],
         ["Portão (folhas)", "gradil metálico preto + vidro"],
         ["Pilar do brasão", "tijolo cerâmico aparente"],
         ["Jardineira", "tijolo aparente + vegetação"],
         ["Cobertura da entrada", "telha cerâmica clara"]]
tabela(bd, [0.405, 0.070, 0.245, 0.095], "Cores e acabamentos (proposta)", rowsc, [0.42, 0.58], fs=11)
notas = ("NOTAS\n"
         "- Fachada nova proposta conforme os modelos enviados: muro de base azul com\n  gradil, portal azul com portão e pilar de tijolo com brasão e nome da escola.\n"
         "- Medidas do muro, portal, portão, pilar e cobertura a confirmar em obra e\n  a validar pelo responsável técnico. Fundação do muro a dimensionar.\n"
         "- Pilar de tijolo com jardineira frontal de 0,60 m, como nos modelos.\n"
         "- Comprimento do muro conforme a cota impressa (45,48 m).\n"
         "- Caixa d'água, fossa e limite do terreno conforme levantamento em foto;\n  posições aproximadas.")
bd.text(0.695, 0.318, notas, fontsize=10, va="top")

cx, cy, cw, ch = 0.74, 0.015, 0.25, 0.22
bd.add_patch(Rectangle((cx, cy), cw, ch, fill=False, lw=1.5))
hdr = Image.open("revit/carimbo_prefeitura_modelo.png").crop((0, 0, 698, 165))
axl = fig.add_axes([cx, cy + ch * (1 - 165 / 433), cw, ch * 165 / 433]); axl.axis("off"); axl.imshow(hdr)
def lin(y, x0=0.0, x1=1.0): bd.plot([cx + cw * x0, cx + cw * x1], [cy + ch * y] * 2, "k", lw=0.8)
def txt(x, y, t, fs=10, **k): bd.text(cx + cw * x, cy + ch * y, t, fontsize=fs, va="center", **k)
lin(0.61); txt(0.02, 0.57, "TITULO:", 9); txt(0.14, 0.57, "Fachada nova - elevação, detalhes e 3D", 9)
lin(0.52)
txt(0.02, 0.47, "PROPRIETARIO:", 9); txt(0.24, 0.47, "PREFEITURA DE SAO MIGUEL DO GUAMA", 9)
txt(0.02, 0.41, "END. DA OBRA:", 9); txt(0.24, 0.41, "E.M.E.I.F. Prof.a Izaura Domingos Costa", 9)
lin(0.34)
txt(0.02, 0.29, "ARQUITETO:", 9); lin(0.23, 0, 0.75)
txt(0.02, 0.18, "ENGENHEIRO:", 9); lin(0.12, 0, 0.75)
txt(0.02, 0.075, "DESENHISTA:", 9); lin(0.035, 0, 0.75)
txt(0.02, 0.018, "ESCALA: Como indicado", 8); txt(0.50, 0.018, "DATA: 09/12/2026", 8)
txt(0.87, 0.27, "N da PRANCHA", 8, ha="center")
txt(0.87, 0.12, "A1/04/04", 17, ha="center")
fig.savefig("revit/prancha_04.pdf")
fig.savefig("revit/prancha_04.png", dpi=30)
print("prancha4 ok")
