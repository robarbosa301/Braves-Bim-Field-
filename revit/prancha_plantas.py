"""Prancha de PLANTAS E COTAS (A0): planta baixa cotada + planta de cobertura cotada + quadro de ambientes.
So paredes, esquadrias, nomes e cotas (sem mobiliario). Carimbo da Prefeitura. Saida: revit/prancha_plantas.pdf/.png"""
import json, math, runpy, re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Arc, Circle
from PIL import Image

G = runpy.run_path("revit/planta_escola.py")
runpy.run_path("revit/exportar_json.py")
D = json.load(open("revit/projeto_escola.json"))
E = D["espessura_parede"]; CAIXA = G["CAIXA"]
amb = D["ambientes"]; esq = D["esquadrias"]; paredes = D["paredes"]; tetos = D["telhados"]
def f2(v): return f"{v:.2f}".replace(".", ",")
def limpo(n): return re.sub(r"\s*\(.*?\)", "", n).strip()

W, H = 46.81, 33.11
fig = plt.figure(figsize=(W, H), dpi=40); fig.patch.set_facecolor("white")
bd = fig.add_axes([0, 0, 1, 1]); bd.axis("off"); bd.set_xlim(0, 1); bd.set_ylim(0, 1)
bd.add_patch(Rectangle((0.006, 0.008), 0.988, 0.984, fill=False, lw=3, ec="black"))
AZ = "#1b4aa0"

def novo_ax(rect, xl, yl):
    ax = fig.add_axes(rect); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal", adjustable="box"); ax.axis("off")
    ax.set_anchor("NW"); return ax

def titulo(n, x, y, t, esc):
    bd.add_patch(plt.Circle((x + 0.007, y), 0.0055, fill=False, lw=1.4, transform=bd.transAxes))
    bd.text(x + 0.007, y, str(n), ha="center", va="center", fontsize=15)
    bd.text(x + 0.017, y + 0.003, t, fontsize=18, va="center", fontweight="bold")
    bd.text(x + 0.017, y - 0.008, esc, fontsize=10, va="center")

# ---------------- cotas ----------------
def tick(ax, x, y, s=0.16):
    ax.plot([x - s, x + s], [y - s, y + s], color="black", lw=1.0, zorder=9)

def dim_h(ax, x0, x1, y, txt, ext=None, fs=11, up=True):
    ax.plot([x0, x1], [y, y], color="black", lw=0.8, zorder=9)
    tick(ax, x0, y); tick(ax, x1, y)
    if ext is not None:
        for xx in (x0, x1): ax.plot([xx, xx], [ext, y + (0.2 if y > ext else -0.2)], color="#777", lw=0.5, zorder=8)
    ax.text((x0 + x1) / 2, y + (0.22 if up else -0.22), txt, ha="center", va="bottom" if up else "top", fontsize=fs, zorder=10,
            bbox=dict(fc="white", ec="none", pad=0.4))

def dim_v(ax, y0, y1, x, txt, ext=None, fs=11, left=True):
    ax.plot([x, x], [y0, y1], color="black", lw=0.8, zorder=9)
    tick(ax, x, y0); tick(ax, x, y1)
    if ext is not None:
        for yy in (y0, y1): ax.plot([ext, x + (0.2 if x > ext else -0.2)], [yy, yy], color="#777", lw=0.5, zorder=8)
    ax.text(x + (-0.22 if left else 0.22), (y0 + y1) / 2, txt, ha="right" if left else "left", va="center", rotation=90, fontsize=fs, zorder=10,
            rotation_mode="anchor", bbox=dict(fc="white", ec="none", pad=0.4))

# ---------------- planta baixa ----------------
def parede(ax, a, b, lw_m=E, cor="black"):
    (x0, y0), (x1, y1) = a, b
    if abs(y0 - y1) < 1e-6: ax.add_patch(Rectangle((min(x0, x1) - lw_m / 2, y0 - lw_m / 2), abs(x1 - x0) + lw_m, lw_m, fc=cor, ec="none", zorder=5))
    else: ax.add_patch(Rectangle((x0 - lw_m / 2, min(y0, y1) - lw_m / 2), lw_m, abs(y1 - y0) + lw_m, fc=cor, ec="none", zorder=5))

def esquadria(ax, e, fs=8):
    x, y, w, lado, cod, porta = e["x"], e["y"], e["largura"], e["lado"], e["codigo"], e["porta"]
    ok = e["confirmado"]; cor = "#1b4aa0" if ok else "#d9731a"
    horiz = lado in "NS"
    t = E + 0.04
    if horiz: ax.add_patch(Rectangle((x - w / 2, y - t / 2), w, t, fc="white", ec="none", zorder=6))
    else: ax.add_patch(Rectangle((x - t / 2, y - w / 2), t, w, fc="white", ec="none", zorder=6))
    if not porta:                                    # janela: 3 linhas
        for d in (-E / 3, 0, E / 3):
            if horiz: ax.plot([x - w / 2, x + w / 2], [y + d] * 2, color=cor, lw=0.7, zorder=7)
            else: ax.plot([x + d] * 2, [y - w / 2, y + w / 2], color=cor, lw=0.7, zorder=7)
    else:                                            # porta: folha + arco abrindo para dentro do ambiente
        s = {"N": -1, "S": 1, "E": -1, "W": 1}[lado]
        if horiz:
            hx = x - w / 2
            ax.plot([hx, hx], [y, y + s * w], color=cor, lw=1.1, zorder=7)
            th = (0, 90) if s > 0 else (270, 360)
            ax.add_patch(Arc((hx, y), 2 * w, 2 * w, theta1=th[0], theta2=th[1], color=cor, lw=0.7, zorder=7))
        else:
            hy = y - w / 2
            ax.plot([x, x + s * w], [hy, hy], color=cor, lw=1.1, zorder=7)
            th = (0, 90) if s > 0 else (90, 180)
            ax.add_patch(Arc((x, hy), 2 * w, 2 * w, theta1=th[0], theta2=th[1], color=cor, lw=0.7, zorder=7))
    off = {"N": (0, 0.55), "S": (0, -0.55), "E": (0.55, 0), "W": (-0.55, 0)}[lado]
    ax.text(x + off[0] * 0 , y + (0.0), "", fontsize=1)

def planta_baixa(ax, cotas=True):
    for p in paredes: parede(ax, p["a"], p["b"])
    for e in esq: esquadria(ax, e)
    for a in amb:
        w, d = a["x1"] - a["x0"], a["y1"] - a["y0"]
        wi, di = w - E, d - E
        est = a["confianca"] == "estimado"
        nome = limpo(a["nome"]) + ("*" if est or "?" in a["nome"] else "")
        small = w < 3.0 or d < 2.0
        cx, cy = (a["x0"] + a["x1"]) / 2, (a["y0"] + a["y1"]) / 2
        if "BANHEIRO" in a["nome"] and "ADM" not in a["nome"]: cy = a["y0"] + d * 0.36
        txt = f"{nome}\n{f2(wi)} × {f2(di)}\n{f2(wi * di)} m²"
        if "DEPOSITO" in a["nome"]: txt = nome.replace("DEPOSITO ", "DEP. ") + "\n" + f"{f2(wi)} × {f2(di)}"; cy = a["y0"] + d * 0.38
        fs = 8.5 if small else 11.5
        if w < 2.8 and d < 2.0: fs = 6.5
        ax.text(cx, cy, txt, ha="center", va="center", fontsize=fs, zorder=8, linespacing=1.25,
                color="#222", fontweight="normal")
    # banheiros 1 e 2: cabines, vasos, lavatorios (nas paredes laterais), biombo - leitura da planta digitalizada
    rb, CAB = G["rb"], G["CAB"]
    for nome in ("BANHEIRO 1", "BANHEIRO 2"):
        _, bx0, by0, bx1, by1, _c = rb[nome]
        G["desenhar_banheiro"](ax, bx0, by0, nome)
        acc = bx0
        for w_ in CAB[nome]:
            if cotas: dim_h(ax, acc, acc + w_, by1 - 2.15, f2(w_), fs=8, up=False)
            acc += w_
    b1, b2 = rb["BANHEIRO 1"], rb["BANHEIRO 2"]
    ax.plot([b1[1] + 2.12, b2[1] + 1.85], [b1[2] + 1.10] * 2, color="black", lw=2.2, zorder=7)
    ax.text(b1[1] + 0.45, b1[2] + 3.55, "3 lav.", fontsize=7, rotation=90, ha="center", va="center", color="#444", zorder=9)
    ax.text(b2[3] - 0.45, b2[2] + 3.55, "3 lav.", fontsize=7, rotation=90, ha="center", va="center", color="#444", zorder=9)
    # pátio / corredor
    ax.text(17.3, 11.0, "PÁTIO COBERTO / BLOQUETE\n(vão entre blocos 6,00 m*)", ha="center", va="center", fontsize=13, color="#555", style="italic")
    ax.text(35.8, 9.8, "CORREDOR\n2,50", ha="center", va="center", fontsize=11, rotation=90, color="#555")
    # caixa d'agua (referencia)
    cxm, cym = (CAIXA["x0"] + CAIXA["x1"]) / 2, (CAIXA["y0"] + CAIXA["y1"]) / 2
    ax.add_patch(Rectangle((CAIXA["x0"], CAIXA["y0"]), 2.0, 2.0, fill=False, ec="#06c", ls="--", lw=1.0, zorder=7))
    ax.add_patch(Circle((cxm, cym), 0.85, fill=False, ec="#06c", lw=0.9, zorder=7))
    ax.text(cxm, CAIXA["y1"] + 0.3, "CAIXA D'ÁGUA\n(existente)", ha="center", va="bottom", fontsize=9, color="#06c")
    if not cotas: return
    sul = [a for a in amb if a["nome"].startswith("SALA S")]
    nor = [a for a in amb if a["nome"].startswith("SALA N") or a["nome"].startswith("BANHEIRO ") and "ADM" not in a["nome"]]
    adm = [a for a in amb if a["x0"] > 36]
    # chain sul (abaixo)
    ysul = -1.5
    for a in sul: dim_h(ax, a["x0"], a["x1"], ysul, f2(a["x1"] - a["x0"]) + ("*" if a["confianca"] == "estimado" else ""), ext=-0.1, fs=11, up=False)
    dim_h(ax, 0, 34.55, -3.0, "34,55  (bloco sul)", ext=ysul, fs=12, up=False)
    # corredor e ala adm (abaixo)
    dim_h(ax, 34.55, 37.05, ysul, "2,50", ext=-0.1, fs=11, up=False)
    dim_h(ax, 37.05, 41.77, ysul, "4,72", ext=-0.1, fs=11, up=False)
    dim_h(ax, 34.55, 41.77, -3.0, "7,22", ext=ysul, fs=12, up=False)
    dim_h(ax, 0, 41.77, -4.5, "41,77  (total, eixo a eixo)", ext=-3.0, fs=13, up=False)
    # chain norte (acima)
    ynor = 20.9
    for a in nor: dim_h(ax, a["x0"], a["x1"], ynor, f2(a["x1"] - a["x0"]) + ("*" if a["confianca"] == "estimado" else ""), ext=19.45, fs=11)
    dim_h(ax, -2.93, 34.55, 22.3, "37,48  (bloco norte)", ext=ynor, fs=12)
    # lateral esquerda: profundidades
    dim_v(ax, 0, 8.0, -1.4, "8,00", ext=-0.1, fs=11)
    dim_v(ax, 8.0, 14.0, -1.4, "6,00*", ext=7.9, fs=11)
    dim_v(ax, 14.0, 19.35, -4.4, "5,35", ext=-2.83, fs=11)
    dim_v(ax, 0, 19.35, -5.9, "19,35 (total)", ext=-4.4, fs=12)
    # lateral direita: ala adm
    for a in adm:
        if a["nome"].startswith("DEPOSITO 2"): continue
        y1 = a["y1"]
        dim_v(ax, a["y0"], y1, 43.0, f2(y1 - a["y0"]), ext=41.85, fs=10, left=False)
    dim_v(ax, 0, 19.63, 44.4, "19,63 (ala adm.)", ext=43.0, fs=12, left=False)
    # profundidade das salas do bloco norte: espessura
    ax.text(-5.9, -3.5, "", fontsize=1)

# ---------------- cobertura ----------------
def cobertura(ax):
    for p in paredes: parede(ax, p["a"], p["b"], lw_m=0.06, cor="#999999")
    for i, t in enumerate(tetos):
        x0, y0, x1, y1 = t["x0"], t["y0"], t["x1"], t["y1"]
        ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc="#f3d7c9", ec="#a0432c", lw=1.4, zorder=2, alpha=0.9))
        w, d = x1 - x0, y1 - y0
        if w >= d:
            r0, r1 = (x0 + d / 2, (y0 + y1) / 2), (x1 - d / 2, (y0 + y1) / 2)
        else:
            r0, r1 = ((x0 + x1) / 2, y0 + w / 2), ((x0 + x1) / 2, y1 - w / 2)
        ax.plot([r0[0], r1[0]], [r0[1], r1[1]], color="#a0432c", lw=1.6, zorder=3)
        for c, r in (((x0, y0), r0), ((x1, y0), r1 if w >= d else r0), ((x1, y1), r1), ((x0, y1), r0 if w >= d else r1)):
            ax.plot([c[0], r[0]], [c[1], r[1]], color="#a0432c", lw=0.9, zorder=3)
        ax.text((x0 + x1) / 2, (y0 + y1) / 2 + (0.0 if w >= d else 0), f"i = 30%", ha="center", va="center", fontsize=7, color="#a0432c", zorder=4,
                bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.8))
    # cotas das aguas
    t0, t1, t2 = tetos
    dim_h(ax, t0["x0"], t0["x1"], -3.0, f"{f2(t0['x1'] - t0['x0'])}  (telhado sul)", ext=t0["y0"], fs=11, up=False)
    dim_v(ax, t0["y0"], t0["y1"], -1.6, f2(t0["y1"] - t0["y0"]), ext=t0["x0"], fs=11)
    dim_h(ax, t1["x0"], t1["x1"], 23.6, f"{f2(t1['x1'] - t1['x0'])}  (telhado norte)", ext=t1["y1"], fs=11)
    dim_v(ax, t1["y0"], t1["y1"], -5.0, f2(t1["y1"] - t1["y0"]), ext=t1["x0"], fs=11)
    dim_h(ax, t2["x0"], t2["x1"], -3.0, f2(t2["x1"] - t2["x0"]), ext=t2["y0"], fs=11, up=False)
    dim_v(ax, t2["y0"], t2["y1"], 45.0, f"{f2(t2['y1'] - t2['y0'])}  (telhado adm.)", ext=t2["x1"], fs=11, left=False)
    cxm, cym = (CAIXA["x0"] + CAIXA["x1"]) / 2, (CAIXA["y0"] + CAIXA["y1"]) / 2
    ax.add_patch(Circle((cxm, cym), 0.85, fc="#cfe8ff", ec="#06c", lw=1.0, zorder=6))
    ax.text(cxm + 1.2, cym, "cx. d'água", fontsize=7, color="#06c", va="center")
    areas = [(t["x1"] - t["x0"]) * (t["y1"] - t["y0"]) for t in tetos]
    ax.text(18, 12.2, "Área de telhado em projeção: " + f2(sum(areas)).replace(",", ",") + " m²  (sul " + f2(areas[0]) + " | norte " + f2(areas[1]) + " | adm. " + f2(areas[2]) + ")",
            ha="center", fontsize=10, color="#a0432c", fontweight="bold")

# ---------------- layout ----------------
bd.text(0.5, 0.968, "PLANTAS E COTAS - E.M.E.I.F. Prof.ª Izaura Domingos Costa", ha="center", va="center", fontsize=30, fontweight="bold", color=AZ)
bd.plot([0.02, 0.98], [0.953, 0.953], "k", lw=1.5)

XL, YL = (-7.4, 47.4), (-5.6, 24.4)
ax1 = novo_ax([0.015, 0.355, 0.715, 0.575], XL, YL); planta_baixa(ax1)
titulo(1, 0.015, 0.345, "Planta baixa cotada - Nível 0 (térreo)", "Escala 1:100 (equivalente) | cotas em metros, de eixo a eixo das paredes | medidas internas e áreas nos ambientes (descontada a espessura de 0,12 m)")
ax2 = novo_ax([0.015, 0.045, 0.40, 0.265], XL, (-5.6, 24.4)); cobertura(ax2)
titulo(2, 0.015, 0.035, "Planta de cobertura cotada", "Telhado de 4 águas, inclinação 30% (a confirmar) | cotas das águas em projeção horizontal, com beirais")

# legenda
leg = ("LEGENDA\n"
       "- Linha preta grossa: parede (e = 0,12 m)\n"
       "- Azul: esquadria confirmada na planta  |  Laranja: a confirmar em campo\n"
       "- Janela: 3 linhas  |  Porta: folha + arco de abertura\n"
       "- * Medida estimada (N3, S6, pátio) ou ambiente a confirmar\n"
       "- Cotas externas: eixo a eixo  |  Cotas nos ambientes: internas\n"
       "- Banheiros: cabines, vasos, lavatórios e biombo conforme a planta digitalizada\n"
       "- Caixa d'água existente: referência (foto aérea e marcação do cliente)")
bd.text(0.745, 0.335, leg, fontsize=10, va="top", linespacing=1.5)
axb = fig.add_axes([0.435, 0.045, 0.295, 0.275]); axb.axis("off"); axb.imshow(Image.open("revit/banheiro_ampliado.png")); axb.set_anchor("NW")
titulo(3, 0.435, 0.035, "Banheiros 1 e 2 - planta ampliada cotada", "3 cabines com vaso (1,12 / 1,12 / 1,50 m*), 3 lavatórios na parede lateral, biombo e portas EM2 junto à divisória")

# quadro de ambientes
rows = []; tot = 0.0
for a in amb:
    w, d = a["x1"] - a["x0"], a["y1"] - a["y0"]; wi, di = w - E, d - E
    rows.append([limpo(a["nome"]) + ("*" if a["confianca"] == "estimado" or "?" in a["nome"] else ""), f"{f2(w)} × {f2(d)}", f"{f2(wi)} × {f2(di)}", f2(wi * di), a["piso"]])
    tot += wi * di
rows.append(["TOTAL (área interna)", "", "", f2(tot), ""])
axq = fig.add_axes([0.745, 0.355, 0.24, 0.575]); axq.axis("off")
axq.set_title("QUADRO DE AMBIENTES E COTAS", loc="left", fontsize=14, fontweight="bold")
tb = axq.table(cellText=rows, colLabels=["AMBIENTE", "EIXO (m)", "INTERNA (m)", "ÁREA m²", "PISO"], bbox=[0, 0, 1, 0.97], cellLoc="left",
               colWidths=[0.30, 0.17, 0.19, 0.12, 0.22])
tb.auto_set_font_size(False); tb.set_fontsize(9.5)
for (r, c), cell in tb.get_celld().items():
    cell.set_linewidth(0.6)
    if r == 0: cell.set_facecolor("#dfe8f5"); cell.set_text_props(fontweight="bold")
    if r == len(rows): cell.set_facecolor("#eeeeee"); cell.set_text_props(fontweight="bold")

# carimbo
cx, cy, cw, ch = 0.74, 0.015, 0.25, 0.22
bd.add_patch(Rectangle((cx, cy), cw, ch, fill=False, lw=1.5))
hdr = Image.open("revit/carimbo_prefeitura_modelo.png").crop((0, 0, 698, 165))
axl = fig.add_axes([cx, cy + ch * (1 - 165 / 433), cw, ch * 165 / 433]); axl.axis("off"); axl.imshow(hdr)
def lin(y, x0=0.0, x1=1.0): bd.plot([cx + cw * x0, cx + cw * x1], [cy + ch * y] * 2, "k", lw=0.8)
def txt(x, y, t, fs=10, **k): bd.text(cx + cw * x, cy + ch * y, t, fontsize=fs, va="center", **k)
lin(0.61); txt(0.02, 0.57, "TITULO:", 9); txt(0.14, 0.57, "Plantas e cotas: planta baixa e planta de cobertura", 9)
lin(0.52)
txt(0.02, 0.47, "PROPRIETARIO:", 9); txt(0.24, 0.47, "PREFEITURA DE SAO MIGUEL DO GUAMA", 9)
txt(0.02, 0.41, "END. DA OBRA:", 9); txt(0.24, 0.41, "E.M.E.I.F. Prof.a Izaura Domingos Costa", 9)
lin(0.34)
txt(0.02, 0.29, "ARQUITETO:", 9); lin(0.23, 0, 0.75)
txt(0.02, 0.18, "ENGENHEIRO:", 9); lin(0.12, 0, 0.75)
txt(0.02, 0.075, "DESENHISTA:", 9); lin(0.035, 0, 0.75)
txt(0.02, 0.018, "ESCALA: Como indicado", 8); txt(0.50, 0.018, "DATA: 09/12/2026", 8)
txt(0.87, 0.27, "N da PRANCHA", 8, ha="center")
txt(0.87, 0.12, "A1/01/05", 17, ha="center")
fig.savefig("revit/prancha_plantas.pdf")
fig.savefig("revit/prancha_plantas.png", dpi=30)
print("prancha_plantas ok")
