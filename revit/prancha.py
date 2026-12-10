"""Prancha de apresentacao (A1 paisagem) no padrao Braves.
Usa os dados de planta_escola.py (rodar antes ou junto). Saida: revit/prancha_01.pdf/.png"""
import runpy
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from PIL import Image

g = runpy.run_path("revit/planta_escola.py")
runpy.run_path("revit/vistas.py", init_globals={"G": g})
quadros = dict(g["quadros"])
W, H = 46.81, 33.11  # A0 em polegadas (paisagem)
fig = plt.figure(figsize=(W, H), dpi=40)
fig.patch.set_facecolor("white")
bd = fig.add_axes([0, 0, 1, 1]); bd.axis("off"); bd.set_xlim(0, 1); bd.set_ylim(0, 1)
bd.add_patch(Rectangle((0.006, 0.008), 0.988, 0.984, fill=False, lw=3, ec="black"))

def img(path, rect, n, txt, esc=""):
    ax = fig.add_axes(rect); ax.axis("off")
    ax.imshow(Image.open(path)); ax.set_anchor("SW")
    x, y = rect[0], rect[1]
    bd.add_patch(plt.Circle((x + 0.007, y - 0.008), 0.0055, fill=False, lw=1.2, transform=bd.transAxes))
    bd.text(x + 0.007, y - 0.008, str(n), ha="center", va="center", fontsize=13)
    bd.text(x + 0.017, y - 0.006, txt, fontsize=15, va="center", fontweight="bold")
    if esc: bd.text(x + 0.017, y - 0.0175, esc, fontsize=9, va="center")
    bd.plot([x + 0.017, x + rect[2] - 0.01], [y - 0.012] * 2, "k", lw=0.6)

img("revit/planta_baixa_escola.png", [0.015, 0.585, 0.39, 0.395], 1, "Planta Baixa", "Escala 1:100 (equivalente) | cotas em metros | esquadrias desenhadas")
img("revit/cobertura.png", [0.415, 0.585, 0.29, 0.395], 2, "Planta de Cobertura", "Telhado 4 aguas | inclinacao 30% (a confirmar)")
img("revit/iso_1.png", [0.715, 0.785, 0.27, 0.195], 3, "Isometrico 1")
img("revit/iso_2.png", [0.715, 0.600, 0.27, 0.17], 4, "Isometrico 2")
img("revit/corte_AA.png", [0.015, 0.435, 0.30, 0.12], 5, "Corte AA")
img("revit/corte_BB.png", [0.33, 0.435, 0.37, 0.12], 6, "Corte BB")
img("revit/banheiro_ampliado.png", [0.715, 0.375, 0.27, 0.19], 7, "Banheiros - planta ampliada")
img("revit/elevacao_frontal.png", [0.015, 0.265, 0.68, 0.14], 8, "Fachada Nova - Elevacao Frontal (Sul)", "Escala 1:100 (equivalente) | proposta no padrao dos modelos")

def tabela(titulo_, rows, rect, fs=9, colw=None):
    ax = fig.add_axes(rect); ax.axis("off")
    ax.set_title(titulo_, loc="left", fontsize=11, fontweight="bold")
    t = ax.table(cellText=rows[1:], colLabels=rows[0], bbox=[0, 0, 1, 1], cellLoc="left", colWidths=colw)
    t.auto_set_font_size(False); t.set_fontsize(fs)
    for (r, c), cell in t.get_celld().items():
        cell.set_linewidth(0.6)
        if r == 0: cell.set_facecolor("#dfe8f5"); cell.set_text_props(fontweight="bold")
        elif "LEVANTAR" in str(rows[r][-1]) or str(rows[r][-1]).startswith("A "):
            cell.set_facecolor("#fff4d6")

rh = 0.0058
q = list(quadros.items())
(k1, p), (k2, pi), (k3, te), (k4, es), (k5, fa), (k6, ins) = q
top = 0.215
tabela(k1, p, [0.015, top - rh * len(p), 0.15, rh * len(p)], colw=[0.52, 0.2, 0.28])
tabela(k2, pi, [0.175, top - rh * len(pi), 0.17, rh * len(pi)], colw=[0.5, 0.2, 0.3])
tabela(k4, es, [0.355, top - rh * len(es), 0.19, rh * len(es)], colw=[0.1, 0.35, 0.18, 0.1, 0.27])
tabela(k3, te, [0.355, top - rh * len(es) - 0.035 - rh * len(te), 0.19, rh * len(te)], colw=[0.62, 0.38])
tabela(k5, fa, [0.56, top - rh * len(fa), 0.17, rh * len(fa)], colw=[0.65, 0.35])
tabela(k6, ins, [0.56, top - rh * len(fa) - 0.035 - rh * len(ins), 0.17, rh * len(ins)], colw=[0.62, 0.38])

notas = ("NOTAS\n"
         "- Eixos de parede, e = 0,12 m. Origem (0,0) = canto SO do bloco sul.\n"
         "- Planta redesenhada a partir de digitalizacao 1/200 (jul/2021) e\n  anotacoes manuscritas. Verde/azul = leitura da planta; laranja e '?' = a\n  confirmar em campo. 'A LEVANTAR' = depende de visita tecnica.\n"
         "- Telhado 4 aguas, i = 30% (suposto). Pe-direito 3,20 m. Areas brutas.\n"
         "- Escopo: piso, pintura, esquadrias, fachada nova, telhado, eletrica,\n  hidraulica e deslocamento da base da caixa d'agua.\n"
         "- Cortes e elevacao sao esquematicos; projeto executivo a validar pelo RT.")
bd.text(0.715, 0.343, notas, fontsize=10, va="top")

# carimbo da Prefeitura (cabecalho copiado do modelo oficial; campos preenchidos aqui)
cx, cy, cw, ch = 0.74, 0.015, 0.25, 0.22
bd.add_patch(Rectangle((cx, cy), cw, ch, fill=False, lw=1.5))
hdr = Image.open("revit/carimbo_prefeitura_modelo.png").crop((0, 0, 698, 165))
axl = fig.add_axes([cx, cy + ch * (1 - 165 / 433), cw, ch * 165 / 433]); axl.axis("off"); axl.imshow(hdr)
def lin(y, x0=0.0, x1=1.0): bd.plot([cx + cw * x0, cx + cw * x1], [cy + ch * y] * 2, "k", lw=0.8)
def txt(x, y, t, fs=10, **k): bd.text(cx + cw * x, cy + ch * y, t, fontsize=fs, va="center", **k)
lin(0.61); txt(0.02, 0.57, "TITULO:", 9); txt(0.14, 0.57, "Planta baixa, 3D e quadros de quantitativo - reforma", 9)
lin(0.52)
txt(0.02, 0.47, "PROPRIETARIO:", 9); txt(0.24, 0.47, "PREFEITURA DE SAO MIGUEL DO GUAMA", 9)
txt(0.02, 0.41, "END. DA OBRA:", 9); txt(0.24, 0.41, "E.M.E.I.F. Prof.a Izaura Domingos Costa", 9)
lin(0.34)
txt(0.02, 0.29, "ARQUITETO:", 9); lin(0.23, 0, 0.75)
txt(0.02, 0.18, "ENGENHEIRO:", 9); lin(0.12, 0, 0.75)
txt(0.02, 0.075, "DESENHISTA:", 9); lin(0.035 + 0.0, 0, 0.75)
txt(0.02, 0.018, "ESCALA: Como indicado", 8); txt(0.50, 0.018, "DATA: 09/12/2026", 8)
txt(0.87, 0.27, "N da PRANCHA", 8, ha="center")
txt(0.87, 0.12, "A1/02/05", 17, ha="center")
fig.savefig("revit/prancha_01.pdf")
fig.savefig("revit/prancha_01.png", dpi=30)
print("prancha ok")
