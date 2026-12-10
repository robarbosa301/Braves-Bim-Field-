"""Caderno de pranchas (A0 paisagem): capa + sumario/notas + pranchas 01..05, num unico PDF com marcadores.
Uso (da raiz do repositorio):  python3 revit/caderno.py            -> regenera as pranchas e monta o caderno
                               python3 revit/caderno.py --rapido   -> usa os PDFs das pranchas ja gerados
"""
import runpy, sys, io
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from PIL import Image
from pypdf import PdfReader, PdfWriter

W, H = 46.81, 33.11
AZUL = "#1b4aa0"
DATA = "09/12/2026"
OBRA = "E.M.E.I.F. Prof.ª Izaura Domingos Costa"

PRANCHAS = [
    ("01/05", "revit/prancha_plantas.pdf", "revit/prancha_plantas.png",
     "Plantas e cotas",
     "Planta baixa cotada (cotas de eixo, medidas internas e areas por ambiente, esquadrias), planta de cobertura cotada "
     "e quadro de ambientes. Somente plantas e cotas.",
     "1/100 (equivalente)"),
    ("02/05", "revit/prancha_01.pdf", "revit/prancha_01.png",
     "Planta baixa, cobertura, 3D, cortes e fachada",
     "Planta baixa com esquadrias, banheiros e caixa d'agua; planta de cobertura; isometricos 1 e 2; cortes AA e BB; "
     "elevacao da fachada nova; quadros de quantitativo (piso, pintura, telhado, esquadrias, fachada, instalacoes).",
     "1/200 e como indicado"),
    ("03/05", "revit/prancha_02.pdf", "revit/prancha_02.png",
     "Banheiros e sala de aula tipo - blocos solidos",
     "Banheiros em planta ampliada e isometrico em corte (vasos e lavatorios); sala de aula tipo em planta e 3D; "
     "biblioteca de blocos; quadro de blocos.",
     "Como indicado"),
    ("04/05", "revit/prancha_03.pdf", "revit/prancha_03.png",
     "Ala administrativa, copa e almoxarifado mobiliados",
     "Secretaria, direcao, coordenacao, sala dos professores, copa e almoxarifado: isometrico em corte e planta com mobiliario; "
     "biblioteca de mobiliario e bancada; quadro de blocos.",
     "Como indicado"),
    ("05/05", "revit/prancha_04.pdf", "revit/prancha_04.png",
     "Fachada nova - elevacao, detalhes e 3D",
     "Elevacao frontal; isometrico da entrada; detalhes do portal e portao, do pilar do letreiro e do modulo de muro e gradil; "
     "planta do portal; quadros de quantitativo e de cores/acabamentos.",
     "1/100 e 1/25 (equiv.)"),
]

PENDENCIAS = [
    "Telhado: inclinacao (i = 30%) e tipo de telha adotados como premissa; confirmar na vistoria para fechar area real e madeiramento.",
    "Banheiros: larguras das cabines (1,12 / 1,12 / 1,50 m) e esquadrias dos banheiros e da coordenacao a conferir em obra.",
    "Salas N3 (7,40 m) e S6 (6,00 m) e vao do patio (6,00 m): cotas estimadas, pois estao ilegiveis na planta digitalizada.",
    "Ala administrativa: copa, sala dos professores, coordenacao, direcao, almoxarifado e secretaria conforme indicado em campo; as 2 salas do topo (depositos) a nomear.",
    "Caixa d'agua existente: reservatorio circular sobre laje ~2,0x2,0 m com pilar central, ao norte da ala administrativa. Posicao e alturas lidas de fotos; deslocamento da base conforme novo local a definir.",
    "Fossa (3,66 x 3,60 m): posicao lida de foto aerea (+-3 m); confirmar em campo, assim como o limite do terreno.",
    "Fachada nova: muro, portal, portao e letreiro propostos no padrao dos modelos; texto do letreiro e brasao a definir.",
    "Eletrica e hidraulica: quantitativos marcados 'A LEVANTAR' dependem de vistoria tecnica.",
    "Layout do mobiliario ilustrativo (nao faz parte do escopo de obra).",
]

NOTAS = [
    "Planta redesenhada a partir da digitalizacao 1/200 (jul/2021) com anotacoes manuscritas de campo; cotas impressas prevalecem.",
    "Eixos de parede, espessura 0,12 m. Pe-direito 3,20 m. Origem (0,0) = canto SO do bloco sul. Unidades em metros.",
    "Areas de piso liquidas; pintura e telhado em areas brutas (sem descontar vaos; telhado em projecao, beirais incluidos).",
    "Escopo da reforma: piso, pintura, esquadrias, fachada nova, telhado, eletrica, hidraulica e deslocamento da base da caixa d'agua.",
    "Blocos 3D (vaso, lavatorio, carteira, mesas, armarios...) exportados em OBJ / DXF 3D / JSON; nao sao familias .rfa.",
    "Cortes, elevacoes e 3D esquematicos. Projeto executivo, estrutural e instalacoes a validar pelo responsavel tecnico.",
]


def nova():
    fig = plt.figure(figsize=(W, H), dpi=40)
    fig.patch.set_facecolor("white")
    bd = fig.add_axes([0, 0, 1, 1]); bd.axis("off"); bd.set_xlim(0, 1); bd.set_ylim(0, 1)
    bd.add_patch(Rectangle((0.006, 0.008), 0.988, 0.984, fill=False, lw=3, ec="black"))
    return fig, bd


def imagem(fig, img, rect, anchor="C"):
    ax = fig.add_axes(rect); ax.axis("off"); ax.imshow(img); ax.set_anchor(anchor)
    return ax


def cabecalho(fig, bd, y0, w):
    """Faixa azul de ponta a ponta (x 0..1, ate o topo da folha) com o brasao/nomes centralizados."""
    hdr = Image.open("revit/carimbo_prefeitura_modelo.png").convert("RGB").crop((14, 9, 691, 161))
    h = w * (W / H) * 152 / 677
    bd.add_patch(Rectangle((0, y0), 1, 1 - y0, fc="#0066b1", ec="none", zorder=5))
    yc = y0 + (1 - y0 - h) / 2
    ax = imagem(fig, hdr, [0.5 - w / 2, yc, w, h]); ax.set_zorder(6)
    return h


def capa():
    fig, bd = nova()
    cabecalho(fig, bd, 0.855, 0.40)
    bd.text(0.5, 0.78, "CADERNO DE PRANCHAS", ha="center", fontsize=84, fontweight="bold", color=AZUL)
    bd.text(0.5, 0.735, "PROJETO DE REFORMA", ha="center", fontsize=44)
    bd.text(0.5, 0.700, OBRA, ha="center", fontsize=40, fontweight="bold")
    bd.text(0.5, 0.672, "São Miguel do Guaámá - PA", ha="center", fontsize=28)
    bd.plot([0.15, 0.85], [0.655, 0.655], "k", lw=2)
    iso = Image.open("revit/iso_1.png")
    imagem(fig, iso, [0.12, 0.17, 0.76, 0.47])
    esc = ("ESCOPO: piso, pintura, esquadrias, fachada nova, telhado, eletrica, hidraulica\n"
           "e deslocamento da base da caixa d'agua")
    bd.text(0.5, 0.135, esc, ha="center", va="center", fontsize=24)
    # rodape: sem marca da empresa (so Prefeitura)
    bd.plot([0.03, 0.97], [0.11, 0.11], "k", lw=1.5)
    bd.text(0.03, 0.083, "PREFEITURA MUNICIPAL DE SÃO MIGUEL DO GUAMÁ", fontsize=22, fontweight="bold", va="center")
    bd.text(0.03, 0.052, "SECRETARIA MUNICIPAL DE EDUCAÇÃO", fontsize=18, va="center")
    bd.text(0.97, 0.083, "DATA: " + DATA, fontsize=20, ha="right", va="center")
    bd.text(0.97, 0.052, "STATUS: Para an\u00e1lise", fontsize=20, ha="right", va="center")
    bd.text(0.97, 0.025, "5 pranchas A0", fontsize=17, ha="right", va="center")
    buf = io.BytesIO(); fig.savefig(buf, format="pdf"); plt.close(fig)
    return PdfReader(io.BytesIO(buf.getvalue()))


def sumario():
    fig, bd = nova()
    cabecalho(fig, bd, 0.918, 0.25)
    bd.text(0.5, 0.875, "SUMÁRIO DO CADERNO", ha="center", fontsize=56, fontweight="bold", color=AZUL)
    bd.text(0.5, 0.845, OBRA + "  -  São Miguel do Guaámá - PA", ha="center", fontsize=26)

    # tabela de pranchas com miniaturas
    x0, y_top, w = 0.03, 0.82, 0.94
    cols = [0.07, 0.20, 0.30, 0.29, 0.14]        # fracoes de w: n, miniatura, titulo, conteudo, escala
    heads = ["PRANCHA", "MINIATURA", "TÍTULO", "CONTEÚDO", "ESCALA"]
    rh = 0.086
    xs = [x0]
    for c in cols: xs.append(xs[-1] + c * w)
    bd.add_patch(Rectangle((x0, y_top - 0.03), w, 0.03, fc=AZUL, ec="black", lw=1.5))
    for i, hd in enumerate(heads):
        bd.text(xs[i] + 0.008, y_top - 0.015, hd, color="white", fontsize=20, fontweight="bold", va="center")
    def quebrar(t, n):
        pal, lin, cur = t.split(), [], ""
        for p in pal:
            if len(cur) + len(p) + 1 > n: lin.append(cur); cur = p
            else: cur = (cur + " " + p).strip()
        lin.append(cur); return "\n".join(lin)
    for k, (num, pdf, png, tit, cont, esc) in enumerate(PRANCHAS):
        yt = y_top - 0.03 - k * rh
        bd.add_patch(Rectangle((x0, yt - rh), w, rh, fill=False, ec="black", lw=1.2))
        for xv in xs[1:-1]: bd.plot([xv, xv], [yt, yt - rh], "k", lw=0.8)
        bd.text(xs[0] + cols[0] * w / 2, yt - rh / 2, num, ha="center", va="center", fontsize=30, fontweight="bold")
        im = Image.open(png)
        imagem(fig, im, [xs[1] + 0.004, yt - rh + 0.006, cols[1] * w - 0.008, rh - 0.012])
        bd.text(xs[2] + 0.008, yt - rh / 2, quebrar(tit, 28), va="center", fontsize=28, fontweight="bold")
        bd.text(xs[3] + 0.008, yt - rh / 2, quebrar(cont, 42), va="center", fontsize=21)
        bd.text(xs[4] + 0.008, yt - rh / 2, quebrar(esc, 12), va="center", fontsize=22)

    # notas e pendencias
    yb = y_top - 0.03 - len(PRANCHAS) * rh - 0.03
    bd.text(0.03, yb, "NOTAS GERAIS", fontsize=26, fontweight="bold", color=AZUL, va="top")
    bd.plot([0.03, 0.485], [yb - 0.015, yb - 0.015], "k", lw=1)
    t = "\n".join(f"{i}. " + quebrar(n, 72).replace("\n", "\n    ") for i, n in enumerate(NOTAS, 1))
    bd.text(0.03, yb - 0.025, t, fontsize=19, va="top", linespacing=1.55)

    bd.text(0.515, yb, "OBSERVA\u00c7\u00d5ES E VERIFICA\u00c7\u00d5ES EM OBRA", fontsize=26, fontweight="bold", color="#b25b00", va="top")
    bd.plot([0.515, 0.97], [yb - 0.015, yb - 0.015], "k", lw=1)
    t = "\n".join(f"{i}. " + quebrar(n, 72).replace("\n", "\n    ") for i, n in enumerate(PENDENCIAS, 1))
    bd.text(0.515, yb - 0.025, t, fontsize=19, va="top", linespacing=1.55)

    # legenda de cores
    bd.text(0.03, 0.045, "Legenda:  verde / azul = leitura da planta  |  laranja e '?' = a confirmar em campo  |  amarelo / 'A LEVANTAR' = depende de visita tecnica",
            fontsize=16, va="center")
    bd.text(0.97, 0.045, "Prefeitura Municipal de São Miguel do Guamá  -  " + DATA, fontsize=16, va="center", ha="right")
    buf = io.BytesIO(); fig.savefig(buf, format="pdf"); plt.close(fig)
    return PdfReader(io.BytesIO(buf.getvalue()))


def main():
    if "--rapido" not in sys.argv:
        for s in ("revit/prancha_plantas.py", "revit/prancha.py", "revit/prancha2.py", "revit/prancha3.py", "revit/prancha4.py"):
            runpy.run_path(s)
            plt.close("all")
    w = PdfWriter()
    for rd, nome in ((capa(), "Capa"), (sumario(), "Sumário, notas e observações")):
        w.add_page(rd.pages[0]); w.add_outline_item(nome, len(w.pages) - 1)
    for num, pdf, png, tit, cont, esc in PRANCHAS:
        w.add_page(PdfReader(pdf).pages[0])
        w.add_outline_item(f"Prancha {num} - {tit}", len(w.pages) - 1)
    w.add_metadata({"/Title": "Caderno de Pranchas - " + OBRA, "/Author": "Prefeitura Municipal de São Miguel do Guamá",
                    "/Subject": "Projeto de reforma - Prefeitura Municipal de São Miguel do Guaámá"})
    with open("revit/caderno_de_pranchas.pdf", "wb") as f:
        w.write(f)
    print("caderno ok:", len(w.pages), "paginas")


if __name__ == "__main__":
    main()
