"""Prancha de apresentacao (A1 paisagem) no padrao Braves.
Usa os dados de planta_escola.py (rodar antes ou junto). Saida: revit/prancha_01.pdf/.png"""
import runpy
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from PIL import Image

g = runpy.run_path("revit/planta_escola.py")
quadros = dict(g["quadros"])
W, H = 33.11, 23.39  # A1 em polegadas
fig = plt.figure(figsize=(W, H), dpi=60)
fig.patch.set_facecolor("white")
bd = fig.add_axes([0, 0, 1, 1]); bd.axis("off"); bd.set_xlim(0, 1); bd.set_ylim(0, 1)
bd.add_patch(Rectangle((0.008, 0.012), 0.984, 0.976, fill=False, lw=2.5, ec="black"))

def titulo(x, y, n, txt, esc=""):
    bd.add_patch(plt.Circle((x + 0.008, y), 0.0065, fill=False, lw=1.2, transform=bd.transAxes))
    bd.text(x + 0.008, y, str(n), ha="center", va="center", fontsize=14)
    bd.text(x + 0.02, y + 0.003, txt, fontsize=16, va="center", fontweight="bold")
    if esc: bd.text(x + 0.02, y - 0.011, esc, fontsize=10, va="center")
    bd.plot([x + 0.02, x + 0.02 + 0.2], [y - 0.002, y - 0.002], color="black", lw=0.6)

def img(path, rect):
    ax = fig.add_axes(rect); ax.axis("off")
    ax.imshow(Image.open(path)); ax.set_anchor("NW")

img("revit/planta_baixa_escola.png", [0.025, 0.40, 0.55, 0.56])
titulo(0.025, 0.44, 1, "Planta Baixa", "Escala 1:100 (equivalente) | cotas em metros")
img("revit/escola_3d.png", [0.60, 0.56, 0.385, 0.40])
titulo(0.60, 0.605, 2, "Volumetria 3D", "Esquematica | pe-direito 3,20 m")

def tabela(titulo_, rows, rect, fs=11, colw=None):
    ax = fig.add_axes(rect); ax.axis("off")
    ax.set_title(titulo_, loc="left", fontsize=13, fontweight="bold")
    t = ax.table(cellText=rows[1:], colLabels=rows[0], bbox=[0, 0, 1, 1], cellLoc="left",
                 colWidths=colw)
    t.auto_set_font_size(False); t.set_fontsize(fs)
    for (r, c), cell in t.get_celld().items():
        cell.set_linewidth(0.6)
        if r == 0: cell.set_facecolor("#dfe8f5"); cell.set_text_props(fontweight="bold")
        elif str(rows[r][-1]).startswith("A ") or "LEVANTAR" in str(rows[r][-1]):
            cell.set_facecolor("#fff4d6")

rh = 0.0105  # altura de linha (fracao da prancha)
q = list(quadros.items())
(k1, p), (k2, pi), (k3, te), (k4, es), (k5, fa), (k6, ins) = q
top = 0.335
tabela(k1, p, [0.025, top - rh * len(p), 0.16, rh * len(p)], colw=[0.52, 0.2, 0.28])
tabela(k2, pi, [0.205, top - rh * len(pi), 0.18, rh * len(pi)], colw=[0.5, 0.2, 0.3])
tabela(k4, es, [0.405, top - rh * len(es), 0.20, rh * len(es)], colw=[0.1, 0.35, 0.18, 0.1, 0.27])
tabela(k3, te, [0.405, top - rh * len(es) - 0.05 - rh * len(te), 0.20, rh * len(te)], colw=[0.6, 0.4])
tabela(k5, fa, [0.405, 0.025 + 0.0, 0.20, rh * len(fa)], colw=[0.65, 0.35])
tabela(k6, ins, [0.62, 0.225, 0.2, rh * len(ins)], fs=10, colw=[0.62, 0.38])

# notas
notas = ("NOTAS\n"
         "- Eixos de parede, e = 0,12 m. Origem (0,0) = canto SO do bloco sul.\n"
         "- Planta redesenhada a partir de digitalizacao 1/200 (jul/2021) com\n  anotacoes manuscritas; itens com ? ou 'A LEVANTAR' dependem de campo.\n"
         "- Areas de pintura e fachada sao brutas (sem descontar vaos).\n"
         "- Escopo: piso, pintura, esquadrias, fachada nova, telhado, eletrica,\n  hidraulica e deslocamento da base da caixa d'agua.")
bd.text(0.62, 0.50, notas, fontsize=12, va="top", family="DejaVu Sans")

# carimbo Braves
cx, cy, cw, ch = 0.70, 0.025, 0.285, 0.17
bd.add_patch(Rectangle((cx, cy), cw, ch, fill=False, lw=1.5))
logo = Image.open("revit/carimbo_braves_modelo.png").crop((0, 0, 671, 98))
axl = fig.add_axes([cx, cy + ch * 0.70, cw, ch * 0.30]); axl.axis("off"); axl.imshow(logo)
bd.plot([cx, cx + cw], [cy + ch * 0.70] * 2, "k", lw=1)
bd.plot([cx + cw * 0.5, cx + cw * 0.5], [cy, cy + ch * 0.70], "k", lw=1)
bd.text(cx + 0.006, cy + ch * 0.64, "PROJETO:", fontsize=12)
bd.text(cx + 0.006, cy + ch * 0.58, "Reforma EMEIF Prof.a Izaura Domingos Costa", fontsize=9)
bd.text(cx + 0.006, cy + ch * 0.47, "ENDERECO:", fontsize=12)
bd.text(cx + 0.006, cy + ch * 0.41, "Sao Miguel do Guama - PA", fontsize=9)
bd.plot([cx, cx + cw * 0.5], [cy + ch * 0.33] * 2, "k", lw=0.8)
bd.text(cx + 0.006, cy + ch * 0.26, "Proprietario", fontsize=8)
bd.text(cx + 0.006, cy + ch * 0.05, "Responsavel tecnico", fontsize=8)
bd.text(cx + cw * 0.75, cy + ch * 0.50, "01", fontsize=44, ha="center", va="center")
bd.plot([cx + cw * 0.5, cx + cw], [cy + ch * 0.36] * 2, "k", lw=0.8)
bd.text(cx + cw * 0.51, cy + ch * 0.28, "ESCALA: Como indicado", fontsize=10)
bd.text(cx + cw * 0.51, cy + ch * 0.20, "DATA: 09/12/2026", fontsize=10)
bd.plot([cx + cw * 0.5, cx + cw], [cy + ch * 0.17] * 2, "k", lw=0.8)
bd.text(cx + cw * 0.51, cy + ch * 0.11, "STATUS: Em elaboracao", fontsize=9)
bd.text(cx + cw * 0.51, cy + ch * 0.04, "CONTEUDO: Planta, 3D e quantitativos", fontsize=9)
fig.savefig("revit/prancha_01.pdf")
fig.savefig("revit/prancha_01.png", dpi=40)
print("prancha ok")
