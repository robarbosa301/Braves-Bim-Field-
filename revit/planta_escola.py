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
x_leste = adm_x1 + 1.5
SL = 0.30  # inclinacao do telhado 30% (A CONFIRMAR)
# Caixa d'agua 3000 L em torre (base nova) - PROPOSTA junto aos banheiros norte (A CONFIRMAR)
CAIXA = dict(x0=31.6, y0=10.0, x1=33.6, y1=12.0, h_base=5.0, diam=1.8, h_cx=1.6, litros=3000)
tetos = [(-0.4, -2.88, x_fim_sul, sul_y1 + 0.3),
         (nor_x0 - 0.3, nor_y0 - 0.3, x_fim_sul, nor_y1 + 3.0),
         (adm_x0, 0.0, x_leste, adm_y1 + 0.7)]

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

# =====================================================================
# QUADROS DE QUANTITATIVO (desenhados no DXF e em PNG proprio)
# Premissas: pe-direito H=3,20 m; areas brutas (sem descontar vaos);
# piso = area liquida (faces internas). "A LEVANTAR" = depende de campo.
# =====================================================================
H = 3.20
ESQ = {  # codigo: (descricao, largura, altura, peitoril)
    "EM1": ("Esq. madeira", 0.88, 1.80, ""), "EM2": ("Porta madeira", 0.86, 2.10, ""),
    "GM1": ("Porta grade Metalon", 1.00, 2.10, ""), "GM2": ("Janela grade Metalon", 2.00, 1.00, 1.70),
    "GM3": ("Janela grade Metalon", 2.50, 1.00, 1.70), "EVT1": ("Porta vidro temperado", "?", 2.10, ""),
    "EAV1": ("Janela alum./vidro", 0.80, 0.60, 2.00), "EAV2": ("Janela alum./vidro", 2.00, 0.60, 1.70),
    "EAV3": ("Janela alum./vidro", 3.74, 0.60, 2.00),
}
# contagem preliminar (somente o que foi lido com seguranca na digitalizacao)
esq_qtd = {"GM2": 10, "GM3": 5, "GM1": 5, "EAV2": 2, "EVT1": 1}

q_piso, q_pint = [["AMBIENTE", "AREA (m2)", "PISO"]], [["AMBIENTE", "PERIM. (m)", "PINTURA INT. (m2)"]]
t40 = t30 = tp = 0.0
for n, x0, y0, x1, y1, c in rooms:
    if "CRECHE" in n:
        continue
    w, d = x1 - x0 - E, y1 - y0 - E
    a, per = w * d, 2 * (w + d)
    tipo = "CER 30x30" if "BANHEIRO" in n else "CER 40x40"
    if "BANHEIRO" in n: t30 += a
    else: t40 += a
    tp += per * H
    q_piso.append([n, f"{a:.2f}", tipo])
    q_pint.append([n, f"{per:.2f}", f"{per * H:.1f}"])
q_piso += [["TOTAL CER 40x40", f"{t40:.1f}", ""], ["TOTAL CER 30x30", f"{t30:.1f}", ""],
           ["PATIO BLOQUETE 10cm", f"{x_fim_sul * 6.0:.1f}", "BLOQUETE"],
           ["CORREDOR 2,50 (tipo ?)", f"{2.5 * adm_y1:.1f}", "A DEFINIR"]]
perim_ext = (x_fim_sul + 16.0) + (sum(nor_w) + 10.7) + (9.44 + 2 * adm_y1)
q_pint += [["TOTAL INTERNA (bruta)", "", f"{tp:.1f}"],
           ["EXTERNA (bruta) perim.~%.0f m" % perim_ext, f"{perim_ext:.1f}", f"{perim_ext * H:.1f}"],
           ["Descontar vaos (~15-20%)", "", "A CONFERIR"]]
_ta = [(t[2] - t[0]) * (t[3] - t[1]) for t in tetos]
roof_s, roof_n, roof_a = _ta
q_telh = [["TRECHO", "PROJECAO (m2)"], ["Bloco sul (beiral sul 2,88)", f"{roof_s:.1f}"],
          ["Bloco norte (beiral norte 3,0 ?)", f"{roof_n:.1f}"],
          ["Ala adm. (beiral leste 1,50)", f"{roof_a:.1f}"],
          ["TOTAL EM PLANTA", f"{sum(_ta):.1f}"],
          ["Area inclinada (30% ?)", f"{sum(_ta) * (1 + SL**2) ** 0.5:.1f}"],
          ["Tipo de telha / madeiramento", "A LEVANTAR"]]
q_esq = [["COD", "DESCRICAO", "LxA (m)", "PEIT.", "QTD"]]
for k, (dsc, l, a_, p) in ESQ.items():
    q_esq.append([k, dsc, f"{l}x{a_}", str(p), str(esq_qtd.get(k, "?")) if k in esq_qtd else "A LEVANTAR"])
q_fach = [["FACHADA NOVA (frontal sul - a confirmar)", "VALOR"],
          ["Comprimento impresso (m)", "45.48"], ["Altura anotada (m)", "3.57"],
          ["Area bruta (m2)", f"{45.48 * 3.57:.1f}"],
          ["Descontar esquadrias (m2)", "A LEVANTAR"], ["Area liquida estimada (m2)", "~120 a 135"]]
q_inst = [["INSTALACOES", "SITUACAO"],
          ["Eletrica: pontos, quadro, eletrodutos, fiacao", "A LEVANTAR EM CAMPO"],
          ["Hidraulica: tubulacao, registros, loucas", "A LEVANTAR EM CAMPO"],
          ["Banheiros (3): 2 norte + 1 adm.", "do desenho"],
          ["Sala creche: 3 pontos de agua", "manuscrito"],
          ["Caixa d'agua 3000 L: base nova (proposta) 2,0x2,0 m", "x 31,6-33,6 / y 10,0-12,0"],
          ["Caixa d'agua: base atual / demolicao", "A LEVANTAR EM CAMPO"]]
quadros = [("QUADRO 1 - PISO", q_piso), ("QUADRO 2 - PINTURA", q_pint),
           ("QUADRO 3 - TELHADO", q_telh), ("QUADRO 4 - ESQUADRIAS", q_esq),
           ("QUADRO 5 - FACHADA", q_fach), ("QUADRO 6 - ELETRICA / HIDRO / CAIXA D'AGUA", q_inst)]

# --- desenha no DXF (a direita da planta) ---
doc = ezdxf.readfile("revit/planta_baixa_escola.dxf")
msp = doc.modelspace()
if "QUADROS" not in doc.layers:
    doc.layers.add("QUADROS", color=4)
at = {"layer": "QUADROS"}
RH, TH = 0.55, 0.28
def widths(rows):
    n = len(rows[0])
    return [max(len(str(r[i])) for r in rows) * 0.24 + 0.5 for i in range(n)]
def tabela(titulo, rows, x0, y0):
    ws = widths(rows)
    W = sum(ws)
    msp.add_text(titulo, height=0.4, dxfattribs=at).set_placement((x0, y0 + 0.4))
    for i, r in enumerate(rows):
        yy = y0 - i * RH
        msp.add_lwpolyline([(x0, yy), (x0 + W, yy), (x0 + W, yy - RH), (x0, yy - RH)],
                           close=True, dxfattribs=at)
        cx = x0
        for j, cel in enumerate(r):
            if j:
                msp.add_line((cx, yy), (cx, yy - RH), dxfattribs=at)
            msp.add_text(str(cel), height=TH, dxfattribs=at).set_placement(
                (cx + 0.2, yy - RH / 2), align=ezdxf.enums.TextEntityAlignment.MIDDLE_LEFT)
            cx += ws[j]
    return y0 - len(rows) * RH - 1.5
xq = adm_x1 + 6
yq = 30.0
col2 = xq + 17
ys = yq
for t, r in quadros[:2]:
    ys = tabela(t, r, xq, ys)
ys2 = yq
for t, r in quadros[2:]:
    ys2 = tabela(t, r, col2, ys2)
doc.saveas("revit/planta_baixa_escola.dxf")

# --- PNG dos quadros ---
fig, axs = plt.subplots(2, 3, figsize=(24, 15), dpi=100)
for ax_, (t, r) in zip(axs.flat, quadros):
    ax_.axis("off")
    ax_.set_title(t, fontweight="bold", fontsize=11, loc="left")
    tb = ax_.table(cellText=r[1:], colLabels=r[0], loc="upper left", cellLoc="left")
    tb.auto_set_font_size(False)
    tb.set_fontsize(8)
    tb.auto_set_column_width(list(range(len(r[0]))))
    tb.scale(1, 1.25)
fig.suptitle("QUADROS DE QUANTITATIVO - REFORMA E.M.E.I.F. Prof.a Izaura Domingos Costa  "
             f"(pe-direito {H:.2f} m; areas brutas; 'A LEVANTAR' = depende de campo)", fontsize=13)
fig.tight_layout()
fig.savefig("revit/quadros_quantitativo.png")
for t, r in quadros:
    nome = t.split(" - ")[0].replace("QUADRO ", "q") + ".csv"
    with open("revit/quadros_" + nome, "w", newline="", encoding="utf-8") as f:
        csv.writer(f, delimiter=";").writerows(r)
print("quadros ok")

# =====================================================================
# 3D (volumetria): paredes extrudadas (H) + laje de beiral. PNG + DXF 3D
# =====================================================================
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

def caixa(x0, y0, x1, y1, z0, z1):
    v = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
         (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
    f = [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    return v, f

# coberturas (retangulos em planta): bloco + beirais
x_leste = adm_x1 + 1.5
tetos = [(-0.4, -2.88, x_fim_sul, sul_y1 + 0.3),
         (nor_x0 - 0.3, nor_y0 - 0.3, x_fim_sul, nor_y1 + 3.0),
         (adm_x0, 0.0, x_leste, adm_y1 + 0.7)]
fig = plt.figure(figsize=(16, 11), dpi=110)
ax3 = fig.add_subplot(111, projection="3d")
ax3.add_collection3d(Poly3DCollection(
    [[(patio[0], patio[1], 0), (patio[2], patio[1], 0), (patio[2], patio[3], 0),
      (patio[0], patio[3], 0)]], fc="#cfd8e6", ec="#7a9cc6", alpha=0.9))
for n, x0, y0, x1, y1, c in rooms:
    alt = 2.6 if "CRECHE" in n else H
    v, f = caixa(x0, y0, x1, y1, 0, alt)
    ax3.add_collection3d(Poly3DCollection([[v[i] for i in fc] for fc in f],
                         fc="#f1ede4", ec="#555", lw=0.5, alpha=0.95))
for x0, y0, x1, y1 in tetos:
    v, f = caixa(x0, y0, x1, y1, H, H + 0.25)
    ax3.add_collection3d(Poly3DCollection([[v[i] for i in fc] for fc in f],
                         fc="#b5523b", ec="#6b2a1c", lw=0.6, alpha=0.55))
# caixa d'agua: local a definir (marcador)
ax3.text(cr_x0, cr_y0 + 1.8, 3.2, "caixa d'agua: local a definir", fontsize=8, color="navy")
ax3.set_xlim(-12, 46); ax3.set_ylim(-5, 31); ax3.set_zlim(0, 12)
ax3.set_box_aspect((58, 36, 12))
ax3.view_init(elev=32, azim=-58)
ax3.set_title("VOLUMETRIA 3D - E.M.E.I.F. Prof.a Izaura Domingos Costa (esquematica, pe-direito 3,20 m)")
ax3.set_xlabel("x (m)"); ax3.set_ylabel("y (m)"); ax3.set_zlabel("z (m)")
fig.savefig("revit/escola_3d.png", bbox_inches="tight")

# DXF 3D (malha) -> Revit: Inserir > Importar CAD
d3 = ezdxf.new("R2010", setup=True)
d3.units = ezdxf.units.M
m3 = d3.modelspace()
d3.layers.add("PAREDES_3D", color=7); d3.layers.add("COBERTURA_3D", color=1)
def malha(x0, y0, x1, y1, z0, z1, layer):
    v, f = caixa(x0, y0, x1, y1, z0, z1)
    for fc in f:
        m3.add_3dface([v[i] for i in fc], dxfattribs={"layer": layer})
for n, x0, y0, x1, y1, c in rooms:
    malha(x0, y0, x1, y1, 0, 2.6 if "CRECHE" in n else H, "PAREDES_3D")
for x0, y0, x1, y1 in tetos:
    malha(x0, y0, x1, y1, H, H + 0.25, "COBERTURA_3D")
d3.saveas("revit/escola_3d.dxf")
print("3d ok")

# =====================================================================
# ESQUADRIAS DESENHADAS (portas e janelas) + BANHEIROS
# Posicoes = leitura preliminar da digitalizacao. Laranja/"?" = a confirmar.
# =====================================================================
from matplotlib.patches import Arc
LARG = {"EM1": 0.88, "EM2": 0.86, "GM1": 1.00, "GM2": 2.00, "GM3": 2.50, "EVT1": 0.90,
        "EAV1": 0.80, "EAV2": 2.00, "EAV3": 3.74}
PORTAS = {"EM1", "EM2", "GM1", "EVT1"}
S = ["SALA S%d" % i for i in range(1, 6)]
spec = {}
for n in S:
    spec[n] = [("S", 0.25, "GM2", 1), ("S", 0.72, "GM2", 1), ("N", 0.35, "GM3", 1), ("N", 0.88, "GM1", 1)]
spec["SALA S6"] = [("S", 0.25, "EAV2", 1), ("S", 0.72, "EAV2", 1), ("N", 0.88, "EVT1", 1)]
spec["SALA N1"] = [("N", 0.75, "EAV2", 1), ("S", 0.92, "EVT1", 1)]
spec["SALA N2"] = [("N", 0.25, "GM3", 1), ("N", 0.72, "GM3", 1), ("S", 0.25, "GM2", 1), ("S", 0.55, "GM2", 1), ("S", 0.92, "GM1", 1)]
spec["SALA N3 (largura ?)"] = [("N", 0.25, "GM3", 0), ("N", 0.72, "GM3", 0), ("S", 0.25, "GM2", 0), ("S", 0.55, "GM2", 0), ("S", 0.92, "GM1", 0)]
for n in ("SALA N4", "SALA N5"):
    spec[n] = [("N", 0.5, "EAV2", 1), ("S", 0.85, "EM2", 1)]
for n in ("BANHEIRO 1", "BANHEIRO 2"):
    spec[n] = [("S", 0.5, "EM2", 0), ("N", 0.5, "EAV1", 0)]
spec["COPA (?)"] = [("N", 0.5, "EAV1", 1), ("S", 0.5, "EM2", 1)]
spec["DEPOSITO (?)"] = [("N", 0.5, "EAV1", 1), ("S", 0.5, "EM2", 1)]
spec["BALCAO / SALA PROF. (?)"] = [("W", 0.15, "EM2", 1), ("E", 0.5, "EAV2", 0)]
spec["BANHEIRO ADM"] = [("W", 0.5, "EM2", 0), ("E", 0.5, "EAV1", 0)]
spec["COORDENACAO (?)"] = [("W", 0.15, "EVT1", 1), ("E", 0.5, "EAV2", 1)]
spec["DIRECAO (?)"] = [("W", 0.15, "EVT1", 0), ("E", 0.5, "EAV2", 0)]
spec["SALA ADM (?)"] = [("W", 0.15, "EVT1", 1), ("E", 0.5, "EAV2", 1)]
spec["ALMOXARIFADO (?)"] = [("W", 0.5, "EM2", 1), ("E", 0.5, "EAV1", 1)]
spec["SECRETARIA (?)"] = [("W", 0.15, "EVT1", 1), ("E", 0.5, "EAV2", 1)]

rb = {r[0]: r for r in rooms}
doc = ezdxf.readfile("revit/planta_baixa_escola.dxf")
msp = doc.modelspace()
for nome, cor in [("PORTAS", 6), ("JANELAS", 5), ("BANHEIROS", 3)]:
    if nome not in doc.layers:
        doc.layers.add(nome, color=cor)
conta = {}
for nome, itens in spec.items():
    _, x0, y0, x1, y1, _c = rb[nome]
    for lado, fr, cod, ok in itens:
        w = LARG[cod]
        if lado in "NS":
            cx, wy = x0 + fr * (x1 - x0), (y1 if lado == "N" else y0)
            seg = ((cx - w / 2, wy), (cx + w / 2, wy)); into = -1 if lado == "N" else 1
        else:
            wx, cy = (x1 if lado == "E" else x0), y0 + fr * (y1 - y0)
            seg = ((wx, cy - w / 2), (wx, cy + w / 2)); into = -1 if lado == "E" else 1
        porta = cod in PORTAS
        cor = "#2a7" if ok else "#e80"
        lay = "PORTAS" if porta else "JANELAS"
        conta[cod] = conta.get(cod, 0) + 1
        (ax_, ay_), (bx_, by_) = seg
        if porta:
            hx, hy = ax_, ay_
            if lado in "NS":
                lf = (hx, hy + into * w)
                a0, a1 = (0, 90) if into == 1 else (270, 360)
            else:
                lf = (hx + into * w, hy)
                a0, a1 = (0, 90) if into == 1 else (90, 180)
            msp.add_line((hx, hy), lf, dxfattribs={"layer": lay})
            msp.add_arc((hx, hy), w, a0, a1, dxfattribs={"layer": lay})
            ax.plot([hx, lf[0]], [hy, lf[1]], color=cor, lw=1.4)
            ax.add_patch(Arc((hx, hy), 2 * w, 2 * w, theta1=a0, theta2=a1, color=cor, lw=0.9))
            ax.plot([ax_, bx_], [ay_, by_], color="white", lw=3.2, zorder=5)
        else:
            d = E / 2
            if lado in "NS":
                pts = [(ax_, ay_ - d), (bx_, ay_ - d), (bx_, ay_ + d), (ax_, ay_ + d)]
            else:
                pts = [(ax_ - d, ay_), (ax_ + d, ay_), (ax_ + d, by_), (ax_ - d, by_)]
            msp.add_lwpolyline(pts, close=True, dxfattribs={"layer": lay})
            ax.add_patch(plt.Polygon(pts, fc="#9fd3ff" if ok else "#ffd9a0", ec="#06c", lw=0.9, zorder=6))
        tx, ty = (ax_ + bx_) / 2, (ay_ + by_) / 2
        off = 0.55 * into
        tx2, ty2 = (tx, ty + off) if lado in "NS" else (tx + off, ty)
        tag = cod + ("" if ok else " ?")
        msp.add_text(tag, height=0.2, dxfattribs={"layer": lay}).set_placement(
            (tx2, ty2), align=ezdxf.enums.TextEntityAlignment.MIDDLE_CENTER)
        ax.text(tx2, ty2, tag, fontsize=5.5, ha="center", va="center", color=cor, zorder=7)

# banheiros: cabines (3 por banheiro, 1,70 m de profundidade) - largura de cada cabine = a confirmar
for nome in ("BANHEIRO 1", "BANHEIRO 2"):
    _, x0, y0, x1, y1, _c = rb[nome]
    yc = y1 - 1.70
    cab = [((x0, yc), (x1, yc))] + [((x0 + i * (x1 - x0) / 3, yc), (x0 + i * (x1 - x0) / 3, y1)) for i in (1, 2)]
    for p, q in cab:
        msp.add_line(p, q, dxfattribs={"layer": "BANHEIROS"})
        ax.plot([p[0], q[0]], [p[1], q[1]], color="#a50", lw=1, ls="--")
    ax.text((x0 + x1) / 2, yc - 0.35, "cabines 3x ?\nprof. 1,70", fontsize=5.5, ha="center", color="#a50")
    msp.add_text("CABINES 3x(?) prof. 1,70", height=0.18, dxfattribs={"layer": "BANHEIROS"}).set_placement(
        ((x0 + x1) / 2, yc - 0.4), align=ezdxf.enums.TextEntityAlignment.MIDDLE_CENTER)
ax.text(-10, -3.4, "Esquadrias: verde/azul = leitura da planta | laranja e '?' = a confirmar em campo. "
        "Cabines dos banheiros: 3 por banheiro (largura a confirmar).", fontsize=8)
doc.saveas("revit/planta_baixa_escola.dxf")
ax.figure.savefig("revit/planta_baixa_escola.png", bbox_inches="tight")

# ---- banheiros ampliados (1:50 equivalente) com cotas ----
fb, bx = plt.subplots(figsize=(14, 8), dpi=100)
for k, nome in enumerate(("BANHEIRO 1", "BANHEIRO 2")):
    ox = k * (3.74 + 0.6)
    bx.add_patch(Rectangle((ox, 0), 3.74, 5.35, fc="#f4f4f4", ec="black", lw=3))
    yc = 5.35 - 1.70
    bx.plot([ox, ox + 3.74], [yc, yc], color="#a50", lw=1.5)
    for i in (1, 2):
        bx.plot([ox + i * 3.74 / 3] * 2, [yc, 5.35], color="#a50", lw=1.5, ls="--")
    bx.text(ox + 1.87, 5.35 - 0.85, "3 cabines\n(larg. a confirmar)", ha="center", va="center", fontsize=8, color="#a50")
    bx.text(ox + 1.87, 2.2, nome + "\nCER 30x30 | forro PVC\ncotas internas impressas:\n1,62 e 1,00 (local a confirmar)",
            ha="center", va="center", fontsize=8)
    bx.add_patch(Rectangle((ox + 1.2, -0.06), 0.86, 0.12, fc="white", ec="#e80", lw=1.5, zorder=5))
    bx.text(ox + 1.63, -0.35, "PORTA ? (EM2 0,86x2,10)", ha="center", fontsize=7, color="#e80")
    bx.annotate("", (ox, -0.9), (ox + 3.74, -0.9), arrowprops=dict(arrowstyle="<->"))
    bx.text(ox + 1.87, -0.85, "3,74", ha="center", va="bottom", fontsize=10)
bx.annotate("", (-0.5, 0), (-0.5, 5.35), arrowprops=dict(arrowstyle="<->"))
bx.text(-0.7, 2.7, "5,35", rotation=90, va="center", ha="right", fontsize=10)
bx.annotate("", (-0.25, yc), (-0.25, 5.35), arrowprops=dict(arrowstyle="<->"))
bx.text(-0.15, 4.5, "1,70", rotation=90, va="center", ha="left", fontsize=9)
bx.set_aspect("equal"); bx.set_xlim(-1.5, 9.3); bx.set_ylim(-1.6, 6.2); bx.axis("off")
bx.set_title("BANHEIROS 1 e 2 - PLANTA AMPLIADA (esquematica) - cotas em metros", fontsize=12)
fb.savefig("revit/banheiro_ampliado.png", bbox_inches="tight")
print("esquadrias:", conta)


# ---- caixa d'agua na planta (PNG + DXF) ----
_c = CAIXA
doc = ezdxf.readfile("revit/planta_baixa_escola.dxf")
msp = doc.modelspace()
if "CAIXA_DAGUA" not in doc.layers:
    doc.layers.add("CAIXA_DAGUA", color=4)
pts = [(_c["x0"], _c["y0"]), (_c["x1"], _c["y0"]), (_c["x1"], _c["y1"]), (_c["x0"], _c["y1"])]
msp.add_lwpolyline(pts, close=True, dxfattribs={"layer": "CAIXA_DAGUA"})
msp.add_line(pts[0], pts[2], dxfattribs={"layer": "CAIXA_DAGUA"})
msp.add_line(pts[1], pts[3], dxfattribs={"layer": "CAIXA_DAGUA"})
msp.add_circle(((_c["x0"] + _c["x1"]) / 2, (_c["y0"] + _c["y1"]) / 2), _c["diam"] / 2, dxfattribs={"layer": "CAIXA_DAGUA"})
msp.add_text("BASE CX. D'AGUA 3000L (proposta) 2,00x2,00", height=0.2, dxfattribs={"layer": "CAIXA_DAGUA"}
             ).set_placement((_c["x0"] - 0.5, _c["y0"] - 0.45))
doc.saveas("revit/planta_baixa_escola.dxf")
ax.add_patch(Rectangle((_c["x0"], _c["y0"]), 2.0, 2.0, fc="#cfe8ff", ec="#06c", lw=1.8, zorder=8))
ax.plot([_c["x0"], _c["x1"]], [_c["y0"], _c["y1"]], color="#06c", lw=1, zorder=9)
ax.plot([_c["x0"], _c["x1"]], [_c["y1"], _c["y0"]], color="#06c", lw=1, zorder=9)
ax.add_patch(plt.Circle(((_c["x0"] + _c["x1"]) / 2, (_c["y0"] + _c["y1"]) / 2), _c["diam"] / 2, fill=False, ec="#06c", zorder=9))
ax.annotate("CAIXA D'AGUA 3000 L\nbase nova 2,0 x 2,0 (proposta)", xy=(_c["x1"], _c["y0"]), xytext=(24.5, 8.4),
            fontsize=6.5, color="#06c", arrowprops=dict(arrowstyle="-", color="#06c"), zorder=10)
ax.figure.savefig("revit/planta_baixa_escola.png", bbox_inches="tight")
