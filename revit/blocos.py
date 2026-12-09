"""Biblioteca de blocos arquitetonicos solidos (malhas 3D parametricas, metros).
Origem local: centro da face traseira (encostada na parede); +y = frente do bloco; z = altura.
Cada bloco = lista de partes (faces, cor). Face = lista de vertices (x, y, z) planares (tri/quad)."""
import math

def _sp(c, p):
    return math.copysign(abs(c) ** (2.0 / p), c)

def ring(cx, cy, a, b, z, n=28, p=2.0):
    return [(cx + a * _sp(math.cos(2 * math.pi * i / n), p), cy + b * _sp(math.sin(2 * math.pi * i / n), p), z) for i in range(n)]

def loft(rings, cap_bot=True, cap_top=True):
    f, n = [], len(rings[0])
    for r0, r1 in zip(rings, rings[1:]):
        for i in range(n):
            j = (i + 1) % n
            f.append([r0[i], r0[j], r1[j]]); f.append([r0[i], r1[j], r1[i]])
    def cap(r):
        c = (sum(p[0] for p in r) / n, sum(p[1] for p in r) / n, r[0][2])
        return [[c, r[i], r[(i + 1) % n]] for i in range(n)]
    if cap_bot: f += cap(rings[0])
    if cap_top: f += cap(rings[-1])
    return f

def box(x0, y0, z0, x1, y1, z1):
    v = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
    return [[v[i] for i in q] for q in [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]]

def cyl(cx, cy, r, z0, z1, n=16):
    return loft([ring(cx, cy, r, r, z0, n), ring(cx, cy, r, r, z1, n)])

CER, CROMO, MDF, BRANCO, AZULP, METAL = "#f7f7f5", "#b9bfc6", "#c9a36b", "#ffffff", "#2a5db0", "#8a9099"

def vaso_sanitario():
    """Vaso com caixa acoplada: bacia em perfil afunilado, tampa e caixa com botao."""
    cy, a, b = 0.32, 0.18, 0.27
    bacia = loft([ring(0, cy, a * .45, b * .55, 0.00), ring(0, cy, a * .62, b * .72, 0.10), ring(0, cy, a * .90, b * .93, 0.25),
                  ring(0, cy, a, b, 0.38), ring(0, cy, a * 1.03, b * 1.02, 0.385), ring(0, cy, a * 1.03, b * 1.02, 0.42)])
    caixa = box(-0.19, 0.0, 0.38, 0.19, 0.20, 0.80) + box(-0.20, -0.005, 0.80, 0.20, 0.215, 0.83)
    botao = box(-0.04, 0.07, 0.83, 0.04, 0.13, 0.845)
    return [(bacia, CER), (caixa, CER), (botao, CROMO)]

def lavatorio_coluna():
    """Lavatorio de louca com coluna, cuba rebaixada e torneira."""
    cy = 0.20
    cuba = loft([ring(0, cy, .17, .13, .72, 32, 3), ring(0, cy, .24, .19, .80, 32, 3), ring(0, cy, .25, .20, .85, 32, 3),
                 ring(0, cy, .20, .15, .85, 32, 3), ring(0, cy, .14, .09, .79, 32, 3)])
    coluna = cyl(0, 0.12, 0.06, 0.0, 0.72) + cyl(0, 0.12, 0.11, 0.0, 0.03)
    torneira = cyl(0, 0.05, 0.02, 0.85, 0.89) + box(-0.012, 0.05, 0.89, 0.012, 0.17, 0.915) + box(-0.07, 0.03, 0.85, -0.05, 0.07, 0.89) + box(0.05, 0.03, 0.85, 0.07, 0.07, 0.89)
    return [(cuba, CER), (coluna, CER), (torneira, CROMO)]

def carteira():
    """Mesa de aluno + cadeira (aluno sentado em -y, olhando para +y)."""
    tampo = box(-0.30, 0.0, 0.72, 0.30, 0.45, 0.75)
    pernas = []
    for x in (-0.28, 0.26):
        for y in (0.02, 0.40):
            pernas += box(x, y, 0.0, x + 0.03, y + 0.03, 0.72)
    assento = box(-0.19, -0.45, 0.42, 0.19, -0.07, 0.45)
    encosto = box(-0.19, -0.47, 0.45, 0.19, -0.44, 0.72)
    cp = []
    for x in (-0.18, 0.15):
        for y in (-0.44, -0.10):
            cp += box(x, y, 0.0, x + 0.03, y + 0.03, 0.42)
    return [(tampo, MDF), (pernas, METAL), (assento, AZULP), (encosto, AZULP), (cp, METAL)]

def mesa_professor():
    tampo = box(-0.60, 0.0, 0.72, 0.60, 0.60, 0.75)
    lados = box(-0.58, 0.02, 0.0, -0.55, 0.58, 0.72) + box(0.55, 0.02, 0.0, 0.58, 0.58, 0.72) + box(-0.55, 0.02, 0.30, 0.55, 0.05, 0.72)
    cad = box(-0.20, -0.50, 0.42, 0.20, -0.10, 0.45) + box(-0.20, -0.52, 0.45, 0.20, -0.49, 0.75)
    return [(tampo, MDF), (lados, MDF), (cad, METAL)]

def porta_madeira(w=0.86, h=2.10):
    folha = box(-w / 2 + .03, 0, 0, w / 2 - .03, 0.04, h - .03)
    batente = box(-w / 2, -0.02, 0, -w / 2 + .03, 0.06, h) + box(w / 2 - .03, -0.02, 0, w / 2, 0.06, h) + box(-w / 2, -0.02, h - .03, w / 2, 0.06, h)
    macaneta = box(w / 2 - .12, 0.04, 1.0, w / 2 - .06, 0.07, 1.03)
    return [(folha, MDF), (batente, "#8a6a3a"), (macaneta, CROMO)]

def janela_correr(w=2.0, h=1.0):
    quadro = box(-w / 2, 0, 0, w / 2, 0.06, .04) + box(-w / 2, 0, h - .04, w / 2, 0.06, h) + box(-w / 2, 0, .04, -w / 2 + .04, 0.06, h - .04) + box(w / 2 - .04, 0, .04, w / 2, 0.06, h - .04) + box(-.02, 0, .04, .02, 0.06, h - .04)
    vidro = box(-w / 2 + .04, 0.02, .04, -.02, 0.035, h - .04) + box(.02, 0.03, .04, w / 2 - .04, 0.045, h - .04)
    return [(quadro, METAL), (vidro, "#a9d6f5")]

BLOCOS = {"vaso_sanitario": vaso_sanitario, "lavatorio_coluna": lavatorio_coluna, "carteira": carteira,
          "mesa_professor": mesa_professor, "porta_madeira": porta_madeira, "janela_correr": janela_correr}

# ---- simbolos 2D (planta) a partir dos mesmos parametros ----
def simbolo(nome):
    """Lista de (pontos, cor_preenchimento) em coordenadas locais."""
    ell = lambda cx, cy, a, b, p=2.0: [(x, y) for x, y, _ in ring(cx, cy, a, b, 0, 40, p)]
    rc = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    if nome == "vaso_sanitario":
        return [(rc(-.19, 0, .19, .20), "#ffffff"), (ell(0, .32, .185, .275), "#ffffff"), (ell(0, .33, .125, .205), "#dff1ff")]
    if nome == "lavatorio_coluna":
        return [(ell(0, .20, .25, .20, 3), "#ffffff"), (ell(0, .21, .17, .12, 3), "#dff1ff"), (ell(0, .05, .025, .025), "#9aa")]
    if nome == "carteira":
        return [(rc(-.30, 0, .30, .45), "#e3c590"), (rc(-.19, -.45, .19, -.07), "#7ea1d8")]
    if nome == "mesa_professor":
        return [(rc(-.60, 0, .60, .60), "#e3c590"), (rc(-.20, -.50, .20, -.10), "#7ea1d8")]
    return []

def xf(pts, x, y, rot_deg, z=0.0):
    t = math.radians(rot_deg); c, s = math.cos(t), math.sin(t)
    out = []
    for p in pts:
        px, py = p[0], p[1]
        q = (x + px * c - py * s, y + px * s + py * c)
        out.append(q if len(p) == 2 else (q[0], q[1], z + p[2]))
    return out

# ---- instancias (posicionamento) ----
def banheiro_instancias(ox, oy, nome, cab, L=3.74, Hh=5.35, t=0.06):
    ins, acc = [], 0.0
    for w in cab:  # vasos encostados na parede norte, olhando para o sul
        ins.append(dict(bloco="vaso_sanitario", x=ox + acc + w / 2, y=oy + Hh - t, rot=180)); acc += w
    xl, rot = (ox + t, -90) if nome == "BANHEIRO 1" else (ox + L - t, 90)   # lavatorios na parede externa
    for yy in (3.2, 3.9, 4.6):
        ins.append(dict(bloco="lavatorio_coluna", x=xl, y=oy + Hh - yy, rot=rot))
    return ins

def sala_instancias(x0, y0, x1, y1, t=0.06):
    """Carteiras em grade, quadro na parede oeste: alunos olham para -x (rot=90)."""
    w, d = x1 - x0 - 2 * t, y1 - y0 - 2 * t
    ins = [dict(bloco="mesa_professor", x=x0 + t + 0.30, y=(y0 + y1) / 2, rot=90)]
    nc, nr = int((d - 1.4) // 0.9), int((w - 2.4) // 1.1)
    if nc < 2 or nr < 1:
        return []
    y_ini = (y0 + y1) / 2 - (nc - 1) * 0.9 / 2
    for r in range(nr):
        for c in range(nc):
            ins.append(dict(bloco="carteira", x=x0 + t + 2.1 + r * 1.1, y=y_ini + c * 0.9, rot=90))
    return ins
