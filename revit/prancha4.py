"""Prancha 04 (A0): FACHADA NOVA - elevacao geral, detalhes (portal/portao, pilar do letreiro, modulo de muro e gradil),
planta do portal, isometrico 3D, quadros de quantitativo e de cores/materiais. Carimbo da Prefeitura.
Medidas do muro/portal/portao/letreiro: PROPOSTAS no padrao dos modelos enviados (a confirmar). Rodar da raiz do repo."""
import math, runpy, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Arc, Polygon
from PIL import Image
sys.path.insert(0, "revit")
import render3d as R3

g = runpy.run_path("revit/planta_escola.py")
runpy.run_path("revit/vistas.py", init_globals={"G": g})      # regenera elevacao_frontal.png e demais vistas

AZ, BEGE, CINZA = "#1b4aa0", "#e8d8c0", "#8a8a8a"
W, H = 46.81, 33.11

# ---------------------------------------------------------------- helpers de cota
def cota_h(a, x0, x1, y, txt, off=0.0, fs=11):
    a.annotate("", (x0, y), (x1, y), arrowprops=dict(arrowstyle="<->", lw=0.9))
    a.text((x0 + x1) / 2, y + 0.05 + off, txt, ha="center", va="bottom", fontsize=fs)

def cota_v(a, x, y0, y1, txt, fs=11, lado="e"):
    a.annotate("", (x, y0), (x, y1), arrowprops=dict(arrowstyle="<->", lw=0.9))
    d = -0.08 if lado == "e" else 0.08
    a.text(x + d, (y0 + y1) / 2, txt, ha="right" if lado == "e" else "left", va="center", fontsize=fs)

def fig_ax(wi, xlim, ylim):
    f = plt.figure(figsize=(wi, wi * (ylim[1] - ylim[0]) / (xlim[1] - xlim[0])), dpi=100)
    a = f.add_axes([0, 0, 1, 1]); a.set_aspect("equal"); a.axis("off")
    a.set_xlim(*xlim); a.set_ylim(*ylim)
    return f, a

def gradil(a, x0, x1, z0=0.9, z1=2.2, passo=0.12, zo=5):
    xx = x0 + passo / 2
    while xx < x1 - 0.02:
        a.plot([xx, xx], [z0, z1], color="#9a9a9a", lw=1.0, zorder=zo); xx += passo
    a.plot([x0, x1], [z1, z1], color="#555", lw=2.4, zorder=zo)
    a.plot([x0, x1], [z0 + 0.05, z0 + 0.05], color="#555", lw=2.0, zorder=zo)

# brasao (recorte do cabecalho da prefeitura)
BRASAO = Image.open("revit/carimbo_prefeitura_modelo.png").crop((338, 5, 478, 160))

# ---------------------------------------------------------------- D1: portal + portao (elevacao)
def det_portal():
    f, a = fig_ax(15.2, (-3.2, 6.3), (-1.3, 3.9))
    a.plot([-2.4, 5.9], [0, 0], "k", lw=2.5)
    # trechos de muro (esq/dir)
    for xa, xb in [(-2.2, 0.0), (3.5, 5.7)]:
        a.add_patch(Rectangle((xa, 0), xb - xa, 0.9, fc=AZ, ec="#012", lw=0.8, zorder=4))
        gradil(a, xa, xb)
    a.add_patch(Rectangle((-2.35, 0), 0.30, 2.4, fc=BEGE, ec="#776", zorder=6))
    a.add_patch(Rectangle((5.55, 0), 0.30, 2.4, fc=BEGE, ec="#776", zorder=6))
    # portal
    a.add_patch(Rectangle((0, 0), 0.5, 3.2, fc=AZ, ec="#012", lw=1, zorder=7))
    a.add_patch(Rectangle((3.0, 0), 0.5, 3.2, fc=AZ, ec="#012", lw=1, zorder=7))
    a.add_patch(Rectangle((0, 2.7), 3.5, 0.5, fc=AZ, ec="#012", lw=1, zorder=7))
    a.text(1.75, 2.95, "ENTRADA", ha="center", va="center", color="white", fontsize=17, fontweight="bold", zorder=9)
    # portao: 2 folhas de 1,25 em gradil de metalon
    a.add_patch(Rectangle((0.5, 0), 2.5, 2.2, fc="#fafafa", ec="#222", lw=1.6, zorder=5))
    for x0 in (0.5, 1.75):
        a.add_patch(Rectangle((x0, 0.0), 1.25, 2.2, fc="none", ec="#222", lw=1.4, zorder=6))
        xx = x0 + 0.1
        while xx < x0 + 1.2:
            a.plot([xx, xx], [0.1, 2.1], color="#444", lw=1.0, zorder=6); xx += 0.10
        for zz in (0.1, 1.1, 2.1): a.plot([x0, x0 + 1.25], [zz, zz], color="#222", lw=1.8, zorder=6)
    a.plot([1.75, 1.75], [0, 2.2], "k", lw=2.2, zorder=8)
    # cotas
    cota_h(a, 0, 0.5, -0.30, "0,50", fs=11); cota_h(a, 0.5, 3.0, -0.30, "2,50 (vão livre)", fs=12); cota_h(a, 3.0, 3.5, -0.30, "0,50", fs=11)
    cota_h(a, 0, 3.5, -0.80, "3,50 (portal)", fs=13)
    cota_v(a, -0.35, 0, 3.2, "3,20", fs=12); cota_v(a, 3.85, 0, 2.2, "2,20 portão", fs=11, lado="d")
    cota_v(a, 3.85, 2.7, 3.2, "0,50 viga", fs=11, lado="d")
    cota_v(a, -2.55, 0, 0.9, "0,90", fs=10); cota_v(a, -2.55, 0.9, 2.2, "1,30", fs=10)
    a.text(1.75, 3.55, "Folhas de abrir 2 × 1,25 m em gradil de metalon (barras a cada 0,10) — tipo a confirmar",
           ha="center", fontsize=11)
    a.set_xlim(-3.2, 6.3); a.set_ylim(-1.3, 3.9)
    f.savefig("revit/fachada_portal.png", bbox_inches="tight"); plt.close(f)

# ---------------------------------------------------------------- D2: pilar do letreiro
def det_letreiro():
    f, a = fig_ax(8.2, (-0.9, 2.1), (-0.7, 4.2))
    a.plot([-1.2, 2.2], [0, 0], "k", lw=2.5)
    a.add_patch(Rectangle((0, 0), 0.9, 3.6, fc=BEGE, ec="#776", lw=1.3, zorder=4))
    a.add_patch(Rectangle((-0.04, 3.6), 0.98, 0.10, fc="#9a9a9a", ec="#555", zorder=5))            # capa
    a.add_patch(Rectangle((0, 0), 0.9, 0.30, fc=AZ, ec="#012", zorder=5))                            # rodape azul
    c = Circle((0.45, 3.05), 0.28, fc="white", ec=AZ, lw=1.5, zorder=8); a.add_patch(c)
    im = a.imshow(BRASAO, extent=(0.17, 0.73, 2.77, 3.33), zorder=9, aspect="auto"); im.set_clip_path(Circle((0.45, 3.05), 0.28, transform=a.transData))
    a.text(0.45, 2.30, "ESCOLA MUNICIPAL DE\nEDUCAÇÃO INFANTIL\nE ENSINO FUNDAMENTAL", ha="center", va="center", fontsize=8.5, zorder=9)
    a.text(0.45, 1.70, "PROF.ª IZAURA\nDOMINGOS COSTA", ha="center", va="center", fontsize=11, fontweight="bold", color=AZ, zorder=9)
    a.text(0.45, 1.10, "S. MIGUEL DO GUAMÁ - PA", ha="center", va="center", fontsize=7.5, zorder=9)
    cota_v(a, -0.30, 0, 3.6, "3,60", fs=12); cota_v(a, 1.25, 2.77, 3.33, "Ø 0,56 brasão", fs=10, lado="d")
    cota_v(a, 1.25, 0, 0.30, "0,30", fs=10, lado="d")
    cota_h(a, 0, 0.9, -0.35, "0,90", fs=12)
    a.annotate("letras em relevo\n(chapa ACM/inox - a definir)", (0.7, 1.7), (1.0, 1.9), fontsize=9, arrowprops=dict(arrowstyle="-"))
    a.text(0.45, 3.95, "brasão: oficial da Prefeitura (a confirmar)", ha="center", fontsize=9)
    a.set_xlim(-0.9, 2.1); a.set_ylim(-0.7, 4.2)
    f.savefig("revit/fachada_letreiro.png", bbox_inches="tight"); plt.close(f)

# ---------------------------------------------------------------- D3: modulo de muro/gradil + corte
def det_modulo():
    f, a = fig_ax(15.2, (-1.4, 8.4), (-1.2, 3.1))
    a.plot([-0.7, 5.2], [0, 0], "k", lw=2.5)
    a.add_patch(Rectangle((0.15, 0), 4.2, 0.9, fc=AZ, ec="#012", lw=1, zorder=4))
    gradil(a, 0.15, 4.35)
    for x in (0.0, 4.5):
        a.add_patch(Rectangle((x - 0.15, 0), 0.30, 2.4, fc=BEGE, ec="#776", lw=1.2, zorder=7))
        a.add_patch(Rectangle((x - 0.18, 2.4), 0.36, 0.07, fc="#9a9a9a", ec="#555", zorder=8))
    cota_h(a, 0, 4.5, -0.30, "4,50 (eixo a eixo)", fs=12)
    cota_h(a, -0.15, 0.15, 2.65, "0,30", fs=10)
    cota_v(a, -0.55, 0, 0.9, "0,90 base", fs=10); cota_v(a, -0.55, 0.9, 2.2, "1,30 gradil", fs=10); cota_v(a, 5.0, 0, 2.4, "2,40 pilar", fs=10, lado="d")
    a.text(2.25, 2.60, "barras de metalon 20 × 20 mm a cada 0,12 m | travessas 40 × 40 mm", ha="center", fontsize=10)
    # corte transversal esquematico
    ox = 6.2
    a.plot([ox - 0.4, ox + 1.6], [0, 0], "k", lw=2.5)
    a.add_patch(Rectangle((ox, 0), 0.15, 0.9, fc=AZ, ec="#012", zorder=4))
    a.add_patch(Rectangle((ox + 0.04, 0.9), 0.07, 1.3, fc="#bbb", ec="#555", zorder=4))
    a.add_patch(Rectangle((ox - 0.12, -0.45), 0.39, 0.45, fc="#d8d8d8", ec="#555", hatch="////", zorder=3))
    cota_h(a, ox, ox + 0.15, -0.65, "0,15", fs=10); cota_h(a, ox - 0.12, ox + 0.27, -0.95, "baldrame a dimensionar", fs=9)
    a.text(ox + 0.07, 2.6, "CORTE\n(esquemático)", ha="center", fontsize=10)
    a.text(ox + 0.35, 0.45, "alvenaria + reboco\ne pintura esmalte azul", fontsize=8.5, va="center")
    a.set_xlim(-1.4, 8.4); a.set_ylim(-1.2, 3.1)
    f.savefig("revit/fachada_modulo.png", bbox_inches="tight"); plt.close(f)

# ---------------------------------------------------------------- D4: planta do trecho do portal
def det_planta():
    f, a = fig_ax(14.4, (-2.2, 9.9), (-1.7, 2.5))
    x_l, x_r = -1.6, 9.4
    a.add_patch(Rectangle((x_l, -0.075), x_r - x_l, 0.15, fc=AZ, ec="#012", zorder=3))
    for x in (-1.45, 5.05 + 4.0):
        pass
    for x in (-1.3, 8.95):
        a.add_patch(Rectangle((x - 0.15, -0.15), 0.3, 0.3, fc=BEGE, ec="#776", zorder=5))
    a.add_patch(Rectangle((0, -0.25), 0.5, 0.5, fc=AZ, ec="#012", zorder=6))
    a.add_patch(Rectangle((3.0, -0.25), 0.5, 0.5, fc=AZ, ec="#012", zorder=6))
    a.add_patch(Rectangle((3.65, -0.25), 0.9, 0.5, fc=BEGE, ec="#776", zorder=6))
    a.add_patch(Rectangle((0.5, -0.30), 2.5, 0.0001, fc="none"))
    # folhas do portao abertas p/ dentro (norte = +y)
    for xp, sinal in ((0.5, 1), (3.0, -1)):
        a.plot([xp, xp], [0, 1.25], color="#222", lw=3, zorder=6)
        a.add_patch(Arc((xp, 0), 2.5, 2.5, theta1=90 if sinal == 1 else 0, theta2=180 if sinal == 1 else 90 if False else 90,
                        color="#888", lw=0.8, ls="--")) if False else None
    a.add_patch(Arc((0.5, 0), 2.5, 2.5, theta1=0, theta2=90, color="#888", lw=0.9, ls="--", zorder=2))
    a.add_patch(Arc((3.0, 0), 2.5, 2.5, theta1=90, theta2=180, color="#888", lw=0.9, ls="--", zorder=2))
    a.text(1.75, 1.45, "folhas de abrir p/ dentro", ha="center", fontsize=10, color="#555555")
    a.text(1.75, -0.65, "RUA / PASSEIO", ha="center", fontsize=11, color="#777")
    a.text(1.75, 2.15, "TERRENO", ha="center", fontsize=11, color="#777")
    cota_h(a, 0, 3.5, -1.30, "3,50", fs=12); cota_h(a, 0.5, 3.0, -1.0, "2,50", fs=11)
    cota_h(a, -1.3, 3.25 + 0.0, 1.95, "", fs=1) if False else None
    cota_h(a, 3.65, 4.55, -1.0, "0,90", fs=11)
    a.text(4.1, 0.55, "pilar letreiro\n0,90 × 0,50", ha="center", fontsize=9)
    a.text(-1.3, 0.45, "pilar\n0,30", ha="center", fontsize=9); a.text(8.95, 0.45, "pilar\n0,30", ha="center", fontsize=9)
    a.text(0.25, 0.55, "0,50×0,50", ha="center", fontsize=8.5); a.text(3.25, 0.55, "0,50×0,50", ha="center", fontsize=8.5)
    a.text(6.6, 0.25, "muro 0,15 (base azul)", ha="center", fontsize=9)
    a.set_xlim(-2.2, 9.9); a.set_ylim(-1.7, 2.5)
    f.savefig("revit/fachada_planta.png", bbox_inches="tight"); plt.close(f)

# ---------------------------------------------------------------- 3D: entrada, muro e gradil (z-buffer)
def box(x0, y0, z0, x1, y1, z1, cor):
    P = lambda x, y, z: (x, y, z)
    return [([P(x0, y0, z0), P(x1, y0, z0), P(x1, y1, z0), P(x0, y1, z0)], cor),
            ([P(x0, y0, z1), P(x1, y0, z1), P(x1, y1, z1), P(x0, y1, z1)], cor),
            ([P(x0, y0, z0), P(x1, y0, z0), P(x1, y0, z1), P(x0, y0, z1)], cor),
            ([P(x0, y1, z0), P(x1, y1, z0), P(x1, y1, z1), P(x0, y1, z1)], cor),
            ([P(x0, y0, z0), P(x0, y1, z0), P(x0, y1, z1), P(x0, y0, z1)], cor),
            ([P(x1, y0, z0), P(x1, y1, z0), P(x1, y1, z1), P(x1, y0, z1)], cor)]

def iso_entrada(azim=-40, elev=24, arq="revit/fachada_3d.png"):
    I = []
    xa, xb = 29.0, 43.3                      # trecho da fachada (coordenadas do projeto); muro em y = 0 (local)
    I += box(xa - 1.5, -3.0, -0.05, xb + 1.0, 9.0, 0.0, "#d9d6cc")        # terreno / passeio
    I += box(xa - 1.5, -3.0, -0.05, xb + 1.0, -1.2, 0.0, "#c9c9c9")        # calcada
    I += box(xa, -0.075, 0, xb, 0.075, 0.9, AZ)                              # base azul
    # vao do portal sem muro
    xx = xa + 0.06
    while xx < xb:
        if not (34.05 - 0.02 <= xx <= 38.6):
            I += box(xx - 0.01, -0.01, 0.9, xx + 0.01, 0.01, 2.2, "#bdbdbd")
        xx += 0.12
    I += box(xa, -0.02, 0.92, xb, 0.02, 0.97, "#555555"); I += box(xa, -0.02, 2.17, xb, 0.02, 2.22, "#555555")
    for px in (31.1, 40.1):
        I += box(px - 0.15, -0.15, 0, px + 0.15, 0.15, 2.4, BEGE)
    # portal azul + viga
    I += box(34.05, -0.25, 0, 34.55, 0.25, 3.2, AZ); I += box(37.05, -0.25, 0, 37.55, 0.25, 3.2, AZ)
    I += box(34.05, -0.25, 2.7, 37.55, 0.25, 3.2, AZ)
    # portao (folhas) - barras
    xx = 34.6
    while xx < 37.0:
        I += box(xx - 0.012, -0.012, 0.0, xx + 0.012, 0.012, 2.2, "#3a3a3a"); xx += 0.10
    for zz in (0.08, 1.1, 2.1):
        I += box(34.55, -0.02, zz, 37.05, 0.02, zz + 0.05, "#2b2b2b")
    # pilar do letreiro + brasao (disco)
    I += box(37.70, -0.25, 0, 38.60, 0.25, 3.6, BEGE); I += box(37.66, -0.28, 3.6, 38.64, 0.28, 3.7, "#9a9a9a")
    I += box(37.70, -0.26, 0, 38.60, 0.26, 0.30, AZ)
    n = 28; cx, cz, r = 38.15, 3.05, 0.28
    I.append(([(cx + r * math.cos(2 * math.pi * k / n), -0.262, cz + r * math.sin(2 * math.pi * k / n)) for k in range(n)], "#ffffff"))
    r2 = 0.18
    I.append(([(cx + r2 * math.cos(2 * math.pi * k / n), -0.264, cz + r2 * math.sin(2 * math.pi * k / n)) for k in range(n)], "#2a6fd0"))
    # edificacao ao fundo (bloco sul e ala adm.) + telhado
    for x0, x1 in ((xa - 1.0, 34.55), (37.05, 41.77)):
        I += box(x0, 2.88, 0, x1, 11.0, 3.2, "#f1ede4"); I += box(x0, 2.86, 0, x1, 2.90, 0.8, AZ)
        I += box(x0 - 0.3, 0.9, 3.2, x1 + 0.3, 11.3, 3.45, "#b5523b")
    im = R3.render(I, azim=azim, elev=elev, px=1500)
    im.save(arq)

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
            bd.text(xx + 0.003, y + h - (i + 0.5) * rh, str(cel), fontsize=fs if i else fs, va="center",
                    fontweight="bold" if i == 0 else "normal")
            xx += cw

# ---------------------------------------------------------------- montagem
det_portal(); det_letreiro(); det_modulo(); det_planta(); iso_entrada()

fig = plt.figure(figsize=(W, H), dpi=40); fig.patch.set_facecolor("white")
bd = fig.add_axes([0, 0, 1, 1]); bd.axis("off"); bd.set_xlim(0, 1); bd.set_ylim(0, 1)
bd.add_patch(Rectangle((0.006, 0.008), 0.988, 0.984, fill=False, lw=3, ec="black"))

def img(path, x, ytop, w, h, n, txt, esc="", sz=15):
    """Imagem encaixada na caixa (x, ytop, w, h) ancorada no topo-esq.; titulo logo abaixo da imagem."""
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

img("revit/elevacao_frontal.png", 0.015, 0.972, 0.665, 0.17, 1, "Fachada nova — elevação frontal (sul)", "Escala 1:100 (equivalente) | proposta no padrão dos modelos enviados")
img("revit/fachada_3d.png", 0.695, 0.972, 0.295, 0.30, 2, "Isométrico — entrada, muro e gradil", "volumetria da proposta | portal azul, pilar com letreiro, gradil branco")
img("revit/fachada_portal.png", 0.015, 0.735, 0.370, 0.28, 3, "Detalhe 1 — portal e portão de entrada", "Escala 1:25 (equivalente)")
img("revit/fachada_letreiro.png", 0.405, 0.735, 0.190, 0.28, 4, "Detalhe 2 — pilar do letreiro", "Escala 1:25 (equivalente)")
img("revit/fachada_planta.png", 0.615, 0.605, 0.375, 0.20, 5, "Planta do trecho do portal", "Escala 1:50 (equivalente)")
img("revit/fachada_modulo.png", 0.015, 0.385, 0.370, 0.28, 6, "Detalhe 3 — módulo de muro e gradil", "Escala 1:25 (equivalente) | corte esquemático à direita")

L = 45.48 - 3.50
rowsq = [["ITEM", "QTD / ÁREA"],
         ["Muro frontal, comprimento (sem portal) (m)", f"{L:.2f}"],
         ["Base azul h = 0,90 (m²)", f"{L * 0.9:.1f}"],
         ["Gradil branco h = 1,30 (m²)", f"{L * 1.3:.1f}"],
         ["Pilares bege 0,30 × 0,30 × 2,40 (un)", "10"],
         ["Portal azul 3,50 × 3,20 (un)", "1"],
         ["Portão 2 folhas 2,50 × 2,20 (m²)", "5,5"],
         ["Pilar do letreiro 0,90 × 3,60 (un)", "1"],
         ["Letreiro + brasão", "a definir"]]
tabela(bd, [0.405, 0.230, 0.220, 0.135], "Quadro de quantitativo — fachada nova", rowsq, [0.68, 0.32], fs=11)
rowsc = [["ELEMENTO", "COR / ACABAMENTO"],
         ["Base do muro, portal", "azul (esmalte) — conforme modelos"],
         ["Gradil e portão", "metalon, esmalte branco"],
         ["Pilares e pilar do letreiro", "bege, textura/pintura acrílica"],
         ["Capas dos pilares", "concreto aparente / cinza"],
         ["Letreiro", "ACM / inox — a definir"]]
tabela(bd, [0.405, 0.075, 0.220, 0.085], "Cores e acabamentos (proposta)", rowsc, [0.42, 0.58], fs=11)
notas = ("NOTAS\n"
         "- Fachada nova proposta no padrão dos modelos enviados (base azul, gradil\n  branco, pilares bege, portal azul e pilar com letreiro/brasão).\n"
         "- Medidas do muro, portal, portão e letreiro a confirmar em obra e a\n  validar pelo responsável técnico. Fundação do muro a dimensionar.\n"
         "- Comprimento do muro conforme cota impressa (45,48 m). Pilares a cada\n  4,50 m; o pilar sob o portal foi suprimido.\n"
         "- Cores indicadas são referência; definir paleta com a Secretaria.")
bd.text(0.645, 0.365, notas, fontsize=10, va="top")

# carimbo da Prefeitura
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
