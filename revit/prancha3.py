"""Prancha 03 (A0): salas administrativas, copa e almoxarifado mobiliadas - planta + isometrico em corte. Carimbo da Prefeitura."""
import json, runpy
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from PIL import Image

g = runpy.run_path("revit/planta_escola.py")
runpy.run_path("revit/vistas2.py", init_globals={"G": g})
import sys; sys.path.insert(0, "revit")
import blocos as BL
cont = json.load(open("revit/blocos_contagem.json"))
W, H = 46.81, 33.11
fig = plt.figure(figsize=(W, H), dpi=40); fig.patch.set_facecolor("white")
bd = fig.add_axes([0, 0, 1, 1]); bd.axis("off"); bd.set_xlim(0, 1); bd.set_ylim(0, 1)
bd.add_patch(Rectangle((0.006, 0.008), 0.988, 0.984, fill=False, lw=3, ec="black"))

def img(path, rect, n, txt, esc="", sz=14):
    ax = fig.add_axes(rect); ax.axis("off"); ax.imshow(Image.open(path)); ax.set_anchor("SW")
    x, y = rect[0], rect[1]
    bd.add_patch(plt.Circle((x + 0.007, y - 0.008), 0.0055, fill=False, lw=1.2, transform=bd.transAxes))
    bd.text(x + 0.007, y - 0.008, str(n), ha="center", va="center", fontsize=12)
    bd.text(x + 0.016, y - 0.006, txt, fontsize=sz, va="center", fontweight="bold")
    if esc: bd.text(x + 0.016, y - 0.0165, esc, fontsize=8.5, va="center")
    bd.plot([x + 0.016, x + rect[2] - 0.005], [y - 0.012] * 2, "k", lw=0.6)

SAL = [("secretaria", "Secretaria (?)"), ("direcao", "Direcao (?)"), ("coordenacao", "Coordenacao (?)"),
       ("sala_prof", "Balcao / Sala dos professores (?)"), ("copa", "Copa (?)"), ("almox", "Almoxarifado (?)")]
for i, (slug, nome) in enumerate(SAL):
    col, row = i % 3, i // 3
    x = 0.015 + col * 0.328
    y = 0.665 - row * 0.325
    img(f"revit/adm_{slug}_3d.png", [x, y, 0.205, 0.285], 2 * i + 1, nome, "isometrico em corte", sz=12)
    img(f"revit/adm_{slug}_planta.png", [x + 0.21, y, 0.11, 0.285], 2 * i + 2, "Planta", "layout ilustrativo", sz=11)
img("revit/biblioteca_mobiliario.png", [0.015, 0.045, 0.46, 0.255], 13, "Biblioteca - mobiliario e bancada", "blocos solidos exportados em OBJ / DXF 3D / JSON")

ordem = ["mesa_escritorio", "cadeira_giratoria", "cadeira_visitante", "armario_alto", "arquivo_gaveteiro", "estante_livros",
         "bancada_pia", "armario_aereo", "geladeira", "mesa_reuniao", "balcao_atendimento", "prateleira_aco", "mesa_professor", "carteira", "vaso_sanitario", "lavatorio_coluna"]
rows = [["BLOCO", "QTD", "DIMENSOES (m)"]] + [[BL.ROTULO[k][0], str(cont.get(k, 0)), BL.ROTULO[k][1]] for k in ordem]
ax = fig.add_axes([0.49, 0.045, 0.22, 0.25]); ax.axis("off")
ax.set_title("QUADRO DE BLOCOS (todos os ambientes)", loc="left", fontsize=11, fontweight="bold")
tb = ax.table(cellText=rows[1:], colLabels=rows[0], bbox=[0, 0, 1, 1], cellLoc="left", colWidths=[0.58, 0.12, 0.3])
tb.auto_set_font_size(False); tb.set_fontsize(9)
for (r, c), cell in tb.get_celld().items():
    cell.set_linewidth(0.6)
    if r == 0: cell.set_facecolor("#dfe8f5"); cell.set_text_props(fontweight="bold")

notas = ("NOTAS\n- Mobiliario e bancada em blocos solidos (layout ilustrativo; ajustar ao uso real).\n"
         "- Nomes dos ambientes da ala administrativa: a confirmar em campo.\n"
         "- Cortes isometricos a 1,20 m. Janelas altas (peitoril 1,70 m) nao aparecem no corte.\n"
         "- Armario aereo da copa a 1,40 m do piso; bancada com pia de inox e espelho de 0,12 m.")
bd.text(0.725, 0.30, notas, fontsize=9, va="top")

cx, cy, cw_, ch = 0.74, 0.015, 0.25, 0.22
hdr = Image.open("revit/carimbo_prefeitura_modelo.png").crop((0, 0, 698, 165))
bd.add_patch(Rectangle((cx, cy), cw_, ch, fill=False, lw=1.5))
axl = fig.add_axes([cx, cy + ch * (1 - 165 / 433), cw_, ch * 165 / 433]); axl.axis("off"); axl.imshow(hdr)
def lin(y, x0=0.0, x1=1.0): bd.plot([cx + cw_ * x0, cx + cw_ * x1], [cy + ch * y] * 2, "k", lw=0.8)
def txt(x, y, t, fs=10, **k): bd.text(cx + cw_ * x, cy + ch * y, t, fontsize=fs, va="center", **k)
lin(0.61); txt(0.02, 0.57, "TITULO:", 9); txt(0.14, 0.57, "Salas administrativas, copa e almoxarifado - mobiliario", 9)
lin(0.52)
txt(0.02, 0.47, "PROPRIETARIO:", 9); txt(0.24, 0.47, "PREFEITURA DE SAO MIGUEL DO GUAMA", 9)
txt(0.02, 0.41, "END. DA OBRA:", 9); txt(0.24, 0.41, "E.M.E.I.F. Prof.a Izaura Domingos Costa", 9)
lin(0.34)
txt(0.02, 0.29, "ARQUITETO:", 9); lin(0.23, 0, 0.75)
txt(0.02, 0.18, "ENGENHEIRO:", 9); lin(0.12, 0, 0.75)
txt(0.02, 0.075, "DESENHISTA:", 9); lin(0.035, 0, 0.75)
txt(0.02, 0.018, "ESCALA: Como indicado", 8); txt(0.50, 0.018, "DATA: 09/12/2026", 8)
txt(0.87, 0.27, "N da PRANCHA", 8, ha="center")
txt(0.87, 0.12, "A1/03/03", 17, ha="center")
fig.savefig("revit/prancha_03.pdf"); fig.savefig("revit/prancha_03.png", dpi=30)
print("prancha3 ok", cont)
