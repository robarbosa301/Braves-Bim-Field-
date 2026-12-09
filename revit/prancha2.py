"""Prancha 02 (A0): blocos arquitetonicos - banheiros, sala tipo, biblioteca de blocos. Carimbo da Prefeitura."""
import json, runpy
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from PIL import Image

g = runpy.run_path("revit/planta_escola.py")
runpy.run_path("revit/vistas2.py", init_globals={"G": g})
cont = json.load(open("revit/blocos_contagem.json"))
W, H = 46.81, 33.11
fig = plt.figure(figsize=(W, H), dpi=40); fig.patch.set_facecolor("white")
bd = fig.add_axes([0, 0, 1, 1]); bd.axis("off"); bd.set_xlim(0, 1); bd.set_ylim(0, 1)
bd.add_patch(Rectangle((0.006, 0.008), 0.988, 0.984, fill=False, lw=3, ec="black"))

def img(path, rect, n, txt, esc=""):
    ax = fig.add_axes(rect); ax.axis("off"); ax.imshow(Image.open(path)); ax.set_anchor("SW")
    x, y = rect[0], rect[1]
    bd.add_patch(plt.Circle((x + 0.007, y - 0.008), 0.0055, fill=False, lw=1.2, transform=bd.transAxes))
    bd.text(x + 0.007, y - 0.008, str(n), ha="center", va="center", fontsize=13)
    bd.text(x + 0.017, y - 0.006, txt, fontsize=15, va="center", fontweight="bold")
    if esc: bd.text(x + 0.017, y - 0.0175, esc, fontsize=9, va="center")
    bd.plot([x + 0.017, x + rect[2] - 0.01], [y - 0.012] * 2, "k", lw=0.6)

img("revit/banheiro_ampliado.png", [0.015, 0.545, 0.33, 0.43], 1, "Banheiros 1 e 2 - Planta ampliada", "Escala 1:25 (equivalente) | vasos e lavatorios em bloco")
img("revit/banheiro_3d.png", [0.355, 0.545, 0.34, 0.43], 2, "Banheiros - Isometrico em corte", "blocos solidos: vaso c/ caixa acoplada, lavatorio c/ coluna, divisorias, portas")
img("revit/sala_planta.png", [0.705, 0.545, 0.28, 0.43], 3, "Sala de aula tipo - Planta", "carteiras + mesa do professor (layout ilustrativo)")
img("revit/sala_3d.png", [0.015, 0.075, 0.30, 0.40], 4, "Sala de aula tipo - Isometrico em corte")
img("revit/biblioteca_blocos.png", [0.325, 0.075, 0.38, 0.40], 5, "Biblioteca de blocos 3D", "geometria proxima da real; exportados em OBJ/DXF 3D/JSON")

# quadro de blocos
rows = [["BLOCO", "QTD", "DIMENSOES (m)"],
        ["Vaso sanitario c/ caixa acoplada", str(cont.get("vaso_sanitario", 0)), "0,38 x 0,59 x 0,83"],
        ["Lavatorio de louca c/ coluna", str(cont.get("lavatorio_coluna", 0)), "0,50 x 0,40 x 0,92"],
        ["Carteira escolar (mesa + cadeira)", str(cont.get("carteira", 0)), "0,60 x 0,92 x 0,75"],
        ["Mesa do professor + cadeira", str(cont.get("mesa_professor", 0)), "1,20 x 1,10 x 0,75"],
        ["Porta de madeira EM2", "ver quadro 4", "0,86 x 2,10"],
        ["Janela de correr GM2/EAV2", "ver quadro 4", "2,00 x 1,00"]]
ax = fig.add_axes([0.72, 0.30, 0.265, 0.12]); ax.axis("off")
ax.set_title("QUADRO DE BLOCOS (mobiliario e loucas)", loc="left", fontsize=12, fontweight="bold")
tb = ax.table(cellText=rows[1:], colLabels=rows[0], bbox=[0, 0, 1, 1], cellLoc="left", colWidths=[0.55, 0.15, 0.3])
tb.auto_set_font_size(False); tb.set_fontsize(10)
for (r, c), cell in tb.get_celld().items():
    cell.set_linewidth(0.6)
    if r == 0: cell.set_facecolor("#dfe8f5"); cell.set_text_props(fontweight="bold")
notas = ("NOTAS\n- Blocos modelados como solidos parametricos (vaso, lavatorio, carteira, mesa, porta, janela).\n"
         "- Posicao e cotas dos banheiros: leitura da planta digitalizada (cabines 1,12/1,12/1,50 m a confirmar).\n"
         "- Mobiliario das salas: layout ilustrativo (quadro na parede oeste); ajustar a necessidade da escola.\n"
         "- Arquivos para o Revit: blocos.json + criar_projeto_revit.py (cria os solidos como DirectShape).")
bd.text(0.72, 0.27, notas, fontsize=10, va="top")

cx, cy, cw, ch = 0.74, 0.015, 0.25, 0.22
bd.add_patch(Rectangle((cx, cy), cw, ch, fill=False, lw=1.5))
hdr = Image.open("revit/carimbo_prefeitura_modelo.png").crop((0, 0, 698, 165))
axl = fig.add_axes([cx, cy + ch * (1 - 165 / 433), cw, ch * 165 / 433]); axl.axis("off"); axl.imshow(hdr)
def lin(y, x0=0.0, x1=1.0): bd.plot([cx + cw * x0, cx + cw * x1], [cy + ch * y] * 2, "k", lw=0.8)
def txt(x, y, t, fs=10, **k): bd.text(cx + cw * x, cy + ch * y, t, fontsize=fs, va="center", **k)
lin(0.61); txt(0.02, 0.57, "TITULO:", 9); txt(0.14, 0.57, "Blocos: banheiros, sala tipo e biblioteca de louças e mobiliario", 9)
lin(0.52)
txt(0.02, 0.47, "PROPRIETARIO:", 9); txt(0.24, 0.47, "PREFEITURA DE SAO MIGUEL DO GUAMA", 9)
txt(0.02, 0.41, "END. DA OBRA:", 9); txt(0.24, 0.41, "E.M.E.I.F. Prof.a Izaura Domingos Costa", 9)
lin(0.34)
txt(0.02, 0.29, "ARQUITETO:", 9); lin(0.23, 0, 0.75)
txt(0.02, 0.18, "ENGENHEIRO:", 9); lin(0.12, 0, 0.75)
txt(0.02, 0.075, "DESENHISTA:", 9); lin(0.035, 0, 0.75)
txt(0.02, 0.018, "ESCALA: Como indicado", 8); txt(0.50, 0.018, "DATA: 09/12/2026", 8)
txt(0.87, 0.27, "N da PRANCHA", 8, ha="center")
txt(0.87, 0.12, "A1/02/02", 17, ha="center")
fig.savefig("revit/prancha_02.pdf")
fig.savefig("revit/prancha_02.png", dpi=30)
print("prancha2 ok")
