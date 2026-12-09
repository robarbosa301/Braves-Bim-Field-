"""Planta baixa redesenhada - E.M.E.I.F. Prof.a Izaura Domingos Costa.

Fonte: planta digitalizada (escala 1/200, jul/2021) com anotacoes manuscritas.
Gera:
  planta_baixa_escola.dxf  -> importar no Revit (Inserir > Importar CAD, unidade: metros)
  planta_baixa_escola.png  -> conferencia visual
  medidas_ambientes.csv    -> tabela de medidas (impresso x manuscrito)

Eixos das paredes (espessura real 0,12 m). Cotas em metros.
Origem (0,0) = canto SO (sudoeste) do bloco de salas de baixo.
Itens marcados com "?" nao puderam ser confirmados na digitalizacao.
"""
import csv
import ezdxf
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

E = 0.12  # espessura das paredes

# ---------------- geometria ----------------
# Bloco SUL (6 salas) - cotas impressas 5.15/5.70/5.70/6.00/6.00; 6a sala = 6.00 (?)
sul_w = [5.15, 5.70, 5.70, 6.00, 6.00, 6.00]
sul_y0, sul_y1 = 0.0, 8.00
rooms = []  # (nome, x0, y0, x1, y1, confianca)
x = 0.0
for i, w in enumerate(sul_w, 1):
    conf = "impresso" if i <= 5 else "estimado"
    rooms.append((f"SALA S{i}", x, sul_y0, x + w, sul_y1, conf))
    x += w
x_fim_sul = x  # 34.55

# Bloco NORTE (5 salas + 2 banheiros), profundidade 5.35
nor_w = [7.32, 7.40, 7.40, 3.94, 3.94, 3.74, 3.74]
nor_nome = ["SALA N1", "SALA N2", "SALA N3 (largura ?)", "SALA N4", "SALA N5",
            "BANHEIRO 1", "BANHEIRO 2"]
nor_conf = ["impresso", "impresso", "estimado", "impresso", "impresso",
            "impresso", "impresso"]
nor_y0 = sul_y1 + 6.00      # patio entre blocos ~6,00 (?)
nor_y1 = nor_y0 + 5.35
x = x_fim_sul - sum(nor_w)  # alinha o fim do bloco ao corredor
nor_x0 = x
for n, w, c in zip(nor_nome, nor_w, nor_conf):
    rooms.append((n, x, nor_y0, x + w, nor_y1, c))
    x += w

# Corredor (portao 2,50) e ala administrativa (largura 4,72)
cor_x0, cor_x1 = x_fim_sul, x_fim_sul + 2.50
adm_x0, adm_x1 = cor_x1, cor_x1 + 4.72
adm = [("SECRETARIA (?)", 2.60), ("ALMOXARIFADO (?)", 1.50), ("SALA ADM (?)", 2.80),
       ("DIRECAO (?)", 2.50), ("COORDENACAO (?)", 3.00), ("BANHEIRO ADM", 1.40),
       ("BALCAO / SALA PROF. (?)", 3.37)]
y = 0.0
for n, d in adm:
    rooms.append((n, adm_x0, y, adm_x1, y + d + E, "impresso"))
    y += d + E
# duas pequenas salas no topo (copa?), 1,50 de profundidade
meio = (adm_x0 + adm_x1) / 2
rooms.append(("COPA (?)", adm_x0, y, meio, y + 1.50 + E, "impresso"))
rooms.append(("DEPOSITO (?)", meio, y, adm_x1, y + 1.50 + E, "impresso"))
adm_y1 = y + 1.50 + E  # ~19.8 (impresso: 19.83)

# Anexo "Sala Creche" (posicao esquematica, so manuscrito)
cr_x0, cr_y0 = 25.0, adm_y1 + 3.0
rooms.append(("SALA CRECHE (manuscrito)", cr_x0, cr_y0, cr_x0 + 3.66, cr_y0 + 3.60,
              "manuscrito"))

# Limite do terreno (aproximado)
lote = [(-0.4, -2.88), (-10.3, 26.0), (adm_x1 + 1.5, 21.0), (adm_x1 + 1.5, -2.88),
        (-0.4, -2.88)]
patio = (0.0, sul_y1, x_fim_sul, nor_y0)

# ---------------- DXF ----------------
doc = ezdxf.new("R2010", setup=True)
doc.units = ezdxf.units.M
msp = doc.modelspace()
for nome, cor in [("PAREDES_EIXO", 7), ("AMBIENTES", 3), ("COTAS", 1),
                  ("TERRENO", 8), ("PATIO", 5), ("NOTAS", 2)]:
    doc.layers.add(nome, color=cor)

for n, x0, y0, x1, y1, c in rooms:
    msp.add_lwpolyline([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], close=True,
                       dxfattribs={"layer": "PAREDES_EIXO"})
    msp.add_text(n, height=0.25, dxfattribs={"layer": "AMBIENTES"}).set_placement(
        ((x0 + x1) / 2, (y0 + y1) / 2), align=ezdxf.enums.TextEntityAlignment.MIDDLE_CENTER)
msp.add_lwpolyline(lote, dxfattribs={"layer": "TERRENO", "linetype": "DASHED"})
msp.add_lwpolyline([(patio[0], patio[1]), (patio[2], patio[1]), (patio[2], patio[3]),
                    (patio[0], patio[3])], close=True, dxfattribs={"layer": "PATIO"})
msp.add_text("PATIO - BLOQUETE 10cm (e=9cm)", height=0.3, dxfattribs={"layer": "NOTAS"}
             ).set_placement(((patio[0] + patio[2]) / 2, (patio[1] + patio[3]) / 2),
                             align=ezdxf.enums.TextEntityAlignment.MIDDLE_CENTER)

# cotas parciais (linhas de cota alinhadas)
dim = {"layer": "COTAS"}
x = 0.0
for w in sul_w:
    msp.add_linear_dim(base=(x, -1.2), p1=(x, 0), p2=(x + w, 0), dimstyle="EZDXF",
                       override={"dimtxt": 0.25, "dimasz": 0.15}, dxfattribs=dim).render()
    x += w
x = nor_x0
for w in nor_w:
    msp.add_linear_dim(base=(x, nor_y1 + 1.0), p1=(x, nor_y1), p2=(x + w, nor_y1),
                       dimstyle="EZDXF", override={"dimtxt": 0.25, "dimasz": 0.15},
                       dxfattribs=dim).render()
    x += w
msp.add_linear_dim(base=(-1.5, 0), p1=(0, 0), p2=(0, sul_y1), angle=90, dimstyle="EZDXF",
                   override={"dimtxt": 0.25, "dimasz": 0.15}, dxfattribs=dim).render()
msp.add_linear_dim(base=(nor_x0 - 1.5, nor_y0), p1=(nor_x0, nor_y0), p2=(nor_x0, nor_y1),
                   angle=90, dimstyle="EZDXF", override={"dimtxt": 0.25, "dimasz": 0.15},
                   dxfattribs=dim).render()
msp.add_text("ORIGEM (0,0) = canto SO do bloco sul. Eixos das paredes, e=0,12 m. "
             "'?' = a confirmar em campo.", height=0.3,
             dxfattribs={"layer": "NOTAS"}).set_placement((0, -4.5))
doc.saveas("revit/planta_baixa_escola.dxf")

# ---------------- PNG ----------------
fig, ax = plt.subplots(figsize=(18, 14), dpi=110)
ax.plot(*zip(*lote), "--", color="gray", lw=1)
ax.text(-9, 12, "limite do terreno (aprox.)\n30,57 m (impresso)", rotation=71,
        color="gray", fontsize=8)
ax.add_patch(Rectangle((patio[0], patio[1]), patio[2] - patio[0], patio[3] - patio[1],
                       fc="#eef3fb", ec="#7a9cc6", hatch="..", lw=0.6))
ax.text((patio[0] + patio[2]) / 2, (patio[1] + patio[3]) / 2,
        "PATIO COBERTO / BLOQUETE\n(vao entre blocos ~6,00 m ?)", ha="center", va="center",
        fontsize=10, color="#456")
cores = {"impresso": "#ffffff", "estimado": "#fff4d6", "manuscrito": "#ffe0e0"}
for n, x0, y0, x1, y1, c in rooms:
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=cores[c], ec="black", lw=2.2))
    ax.text((x0 + x1) / 2, (y0 + y1) / 2, f"{n}\n{x1 - x0:.2f} x {y1 - y0:.2f}",
            ha="center", va="center", fontsize=7)
ax.add_patch(Rectangle((cor_x0, 0), cor_x1 - cor_x0, adm_y1, fc="#f4f4f4", ec="gray",
                       lw=0.8, ls=":"))
ax.text((cor_x0 + cor_x1) / 2, adm_y1 / 2, "CORREDOR\n2,50", rotation=90, ha="center",
        va="center", fontsize=8)
# cotas
x = 0.0
for w in sul_w:
    ax.annotate("", (x, -1.2), (x + w, -1.2), arrowprops=dict(arrowstyle="<->", lw=0.8))
    ax.text(x + w / 2, -1.0, f"{w:.2f}", ha="center", fontsize=8)
    x += w
x = nor_x0
for w in nor_w:
    ax.annotate("", (x, nor_y1 + 1.0), (x + w, nor_y1 + 1.0),
                arrowprops=dict(arrowstyle="<->", lw=0.8))
    ax.text(x + w / 2, nor_y1 + 1.15, f"{w:.2f}", ha="center", fontsize=8)
    x += w
ax.text(-1.6, 4, "8,00", rotation=90, ha="center", va="center", fontsize=8)
ax.text(nor_x0 - 1.6, (nor_y0 + nor_y1) / 2, "5,35", rotation=90, ha="center",
        va="center", fontsize=8)
ax.text(adm_x1 + 0.4, adm_y1 / 2, "19,83 (impresso)", rotation=90, va="center", fontsize=8)
ax.text(0, -2.2, "Total sul (5 salas impressas = 28,55 + S6 estimada)  |  frente impressa: 45,48 m",
        fontsize=8)
ax.text(-10, -4.3, "Branco = cota impressa | Amarelo = estimado | Rosa = so manuscrito. "
        "Eixos de parede, e = 0,12 m.", fontsize=9)
ax.set_aspect("equal")
ax.set_xlim(-12, adm_x1 + 3)
ax.set_ylim(-5, 31)
ax.set_title("PLANTA BAIXA REDESENHADA - E.M.E.I.F. Prof.a Izaura Domingos Costa  "
             "(a partir de digitalizacao 1/200, jul/2021)")
ax.grid(alpha=0.15)
fig.savefig("revit/planta_baixa_escola.png", bbox_inches="tight")

# ---------------- CSV ----------------
manus = {  # leituras manuscritas (provaveis; escritas de cabeca para baixo)
    "SALA S1": "5,39 x 7,97", "SALA S2": "5,53 x 7,86", "SALA S3": "5,72 x 7,76",
    "SALA S4": "? x 7,72", "SALA S5": "5,83 x ?", "SALA S6": "5,18 x ?",
    "SALA N1": "5,39 x 7,29", "SALA N2": "5,34 x 7,36", "SALA N4": "5,33 x 3,72",
    "SALA N5": "5,31 x 3,7",
}
with open("revit/medidas_ambientes.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["ambiente", "largura_eixo_m", "profundidade_eixo_m",
                "origem_cota", "manuscrito_provavel", "obs"])
    for n, x0, y0, x1, y1, c in rooms:
        key = n.split(" (")[0]
        w.writerow([n, f"{x1 - x0:.2f}", f"{y1 - y0:.2f}", c, manus.get(key, ""),
                    "confirmar em campo" if c != "impresso" or "?" in n else ""])
print("ok", len(rooms), "ambientes; adm_y1 =", round(adm_y1, 2))
