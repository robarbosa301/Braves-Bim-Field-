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

# =====================================================================
# MOBILIARIO ADMINISTRATIVO E COPA
# =====================================================================
BRANCO_MDF, CINZA, PRETO, GRANITO, INOX = "#ece9e1", "#9aa3ad", "#2c2f36", "#4a4f55", "#c8ccd0"

def mesa_escritorio(w=1.40, d=0.70):
    """Mesa com painel frontal e gaveteiro; usuario sentado em -y (lado de origem), olhando +y."""
    tampo = box(-w / 2, 0, 0.72, w / 2, d, 0.75)
    lat = box(-w / 2 + .02, .03, 0, -w / 2 + .04, d - .03, .72)
    gav = box(w / 2 - .47, .03, .12, w / 2 - .02, d - .03, .72)
    puxa = box(w / 2 - .30, .025, .62, w / 2 - .18, .03, .64) + box(w / 2 - .30, .025, .42, w / 2 - .18, .03, .44) + box(w / 2 - .30, .025, .22, w / 2 - .18, .03, .24)
    pnl = box(-w / 2 + .04, d - .05, .30, w / 2 - .47, d - .03, .72)
    return [(tampo, MDF), (lat, MDF), (gav, MDF), (pnl, MDF), (puxa, CROMO)]

def cadeira_giratoria():
    assento = box(-.25, -.25, .44, .25, .25, .48)
    encosto = box(-.23, -.29, .48, .23, -.25, .88)
    coluna = cyl(0, 0, .03, .12, .44)
    estrela = box(-.30, -.03, .08, .30, .03, .12) + box(-.03, -.30, .08, .03, .30, .12)
    rodas = []
    for dx, dy in ((-.30, 0), (.30, 0), (0, -.30), (0, .30)):
        rodas += box(dx - .025, dy - .025, .02, dx + .025, dy + .025, .08)
    return [(assento, PRETO), (encosto, PRETO), (coluna, CINZA), (estrela, CINZA), (rodas, PRETO)]

def cadeira_visitante():
    ass = box(-.22, -.22, .44, .22, .22, .47) + box(-.22, -.24, .47, .22, -.21, .85)
    pernas = []
    for x in (-.20, .17):
        for y in (-.22, .19):
            pernas += box(x, y, 0, x + .03, y + .03, .44)
    return [(ass, AZULP), (pernas, METAL)]

def armario_alto(w=0.90, d=0.45, h=2.0):
    corpo = box(-w / 2, 0, 0, w / 2, d, h)
    portas = box(-w / 2 + .01, d, .02, -.005, d + .02, h - .02) + box(.005, d, .02, w / 2 - .01, d + .02, h - .02)
    puxa = box(-.05, d + .02, 1.0, -.03, d + .04, 1.2) + box(.03, d + .02, 1.0, .05, d + .04, 1.2)
    return [(corpo, BRANCO_MDF), (portas, "#d9d5ca"), (puxa, CROMO)]

def arquivo_gaveteiro(w=0.47, d=0.60, h=1.32):
    corpo = box(-w / 2, 0, 0, w / 2, d, h)
    fr = []
    for k in range(4):
        z0 = .04 + k * (h - .08) / 4
        fr += box(-w / 2 + .015, d, z0, w / 2 - .015, d + .015, z0 + (h - .08) / 4 - .015)
    puxa = []
    for k in range(4):
        z = .04 + k * (h - .08) / 4 + (h - .08) / 8
        puxa += box(-.07, d + .015, z, .07, d + .03, z + .02)
    return [(corpo, CINZA), (fr, "#aab3bd"), (puxa, CROMO)]

def estante_livros(w=0.90, d=0.30, h=1.80):
    lados = box(-w / 2, 0, 0, -w / 2 + .02, d, h) + box(w / 2 - .02, 0, 0, w / 2, d, h) + box(-w / 2, 0, h - .02, w / 2, d, h)
    fundo = box(-w / 2, 0, 0, w / 2, .01, h)
    pr = []
    for k in range(5):
        pr += box(-w / 2 + .02, .01, .05 + k * .40, w / 2 - .02, d, .07 + k * .40)
    livros = []
    cores = ["#b5523b", "#2a5db0", "#e0b030", "#3b8f5a", "#7a4aa0"]
    for k in range(4):
        x = -w / 2 + .05
        for j in range(7):
            lw = .03 + .005 * ((j + k) % 3)
            livros.append((box(x, .06, .07 + k * .40, x + lw, .24, .07 + k * .40 + .22 + .02 * (j % 2)), cores[(j + k) % 5]))
            x += lw + .01
    return [(lados, BRANCO_MDF), (fundo, "#cfcabd"), (pr, BRANCO_MDF)] + livros

def bancada_pia(w=1.60, d=0.60):
    """Bancada de copa: armario baixo, tampo de granito com cuba de inox, espelho e torneira gourmet."""
    base = box(-w / 2, 0.02, 0, w / 2, d - .02, .85)
    portas = box(-w / 2 + .01, d - .02, .06, -.005, d, .82) + box(.005, d - .02, .06, w / 2 - .01, d, .82)
    cx, cw, cd = -0.25, 0.50, 0.40
    y0, y1 = (d - cd) / 2 + .02, (d + cd) / 2 + .02
    tampo = (box(-w / 2, 0, .85, cx - cw / 2, d, .88) + box(cx + cw / 2, 0, .85, w / 2, d, .88) +
             box(cx - cw / 2, 0, .85, cx + cw / 2, y0, .88) + box(cx - cw / 2, y1, .85, cx + cw / 2, d, .88))
    cuba = (box(cx - cw / 2, y0, .70, cx + cw / 2, y0 + .02, .86) + box(cx - cw / 2, y1 - .02, .70, cx + cw / 2, y1, .86) +
            box(cx - cw / 2, y0, .70, cx - cw / 2 + .02, y1, .86) + box(cx + cw / 2 - .02, y0, .70, cx + cw / 2, y1, .86) +
            box(cx - cw / 2, y0, .70, cx + cw / 2, y1, .72))
    esp = box(-w / 2, 0, .88, w / 2, .02, 1.00)
    torn = cyl(cx, .04, .02, .88, 1.10) + box(cx - .012, .04, 1.08, cx + .012, .20, 1.11)
    return [(base, BRANCO_MDF), (portas, "#d9d5ca"), (tampo, GRANITO), (cuba, INOX), (esp, GRANITO), (torn, CROMO)]

def armario_aereo(w=1.20, d=0.35, h=0.70, z=1.40):
    corpo = box(-w / 2, 0, z, w / 2, d, z + h)
    portas = box(-w / 2 + .01, d, z + .02, -.005, d + .015, z + h - .02) + box(.005, d, z + .02, w / 2 - .01, d + .015, z + h - .02)
    return [(corpo, BRANCO_MDF), (portas, "#d9d5ca")]

def geladeira(w=0.70, d=0.70, h=1.75):
    corpo = box(-w / 2, 0, 0, w / 2, d, h)
    porta = box(-w / 2 + .01, d, .04, w / 2 - .01, d + .03, h - .03)
    puxa = box(w / 2 - .09, d + .03, .90, w / 2 - .06, d + .05, 1.45) + box(w / 2 - .09, d + .03, 1.55, w / 2 - .06, d + .05, 1.70)
    return [(corpo, "#e8eaec"), (porta, "#f4f5f6"), (puxa, CROMO)]

def mesa_reuniao(w=1.80, d=0.90):
    tampo = box(-w / 2, -d / 2, 0.72, w / 2, d / 2, 0.75)
    pernas = []
    for x in (-w / 2 + .05, w / 2 - .08):
        for y in (-d / 2 + .05, d / 2 - .08):
            pernas += box(x, y, 0, x + .03, y + .03, .72)
    return [(tampo, MDF), (pernas, METAL)]

def balcao_atendimento(w=2.00, d=0.55):
    corpo = box(-w / 2, 0, 0, w / 2, d, 1.05)
    tampo = box(-w / 2 - .03, -.05, 1.05, w / 2 + .03, d + .10, 1.08)
    friso = box(-w / 2, d, .05, w / 2, d + .01, 1.00)
    return [(corpo, MDF), (tampo, GRANITO), (friso, "#8a6a3a")]

def prateleira_aco(w=1.00, d=0.40, h=2.00):
    mont = []
    for x in (-w / 2, w / 2 - .04):
        for y in (0, d - .04):
            mont += box(x, y, 0, x + .04, y + .04, h)
    pr = []
    for k in range(5):
        pr += box(-w / 2, 0, .05 + k * .46, w / 2, d, .07 + k * .46)
    return [(mont, "#5c6f8c"), (pr, "#8fa0b8")]

BLOCOS.update({"mesa_escritorio": mesa_escritorio, "cadeira_giratoria": cadeira_giratoria,
               "cadeira_visitante": cadeira_visitante, "armario_alto": armario_alto,
               "arquivo_gaveteiro": arquivo_gaveteiro, "estante_livros": estante_livros,
               "bancada_pia": bancada_pia, "armario_aereo": armario_aereo, "geladeira": geladeira,
               "mesa_reuniao": mesa_reuniao, "balcao_atendimento": balcao_atendimento,
               "prateleira_aco": prateleira_aco})

ROTULO = {"vaso_sanitario": ("Vaso sanitario c/ caixa acoplada", "0,38 x 0,59 x 0,83"),
          "lavatorio_coluna": ("Lavatorio de louca c/ coluna", "0,50 x 0,40 x 0,92"),
          "carteira": ("Carteira escolar (mesa + cadeira)", "0,60 x 0,92 x 0,75"),
          "mesa_professor": ("Mesa do professor + cadeira", "1,20 x 1,10 x 0,75"),
          "mesa_escritorio": ("Mesa de escritorio c/ gaveteiro", "1,40 x 0,70 x 0,75"),
          "cadeira_giratoria": ("Cadeira giratoria", "0,60 x 0,60 x 0,88"),
          "cadeira_visitante": ("Cadeira de visitante", "0,44 x 0,46 x 0,85"),
          "armario_alto": ("Armario alto 2 portas", "0,90 x 0,45 x 2,00"),
          "arquivo_gaveteiro": ("Arquivo 4 gavetas", "0,47 x 0,60 x 1,32"),
          "estante_livros": ("Estante de livros", "0,90 x 0,30 x 1,80"),
          "bancada_pia": ("Bancada de copa c/ pia inox", "1,60 x 0.60 x 0,88"),
          "armario_aereo": ("Armario aereo de copa", "1,20 x 0,35 x 0,70"),
          "geladeira": ("Geladeira", "0,70 x 0,70 x 1,75"),
          "mesa_reuniao": ("Mesa de reuniao", "1,80 x 0,90 x 0,75"),
          "balcao_atendimento": ("Balcao de atendimento", "2,00 x 0,55 x 1,08"),
          "prateleira_aco": ("Prateleira de aco 5 niveis", "1,00 x 0,40 x 2,00")}

_simb_old = simbolo
def simbolo(nome):
    rc = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    ell = lambda cx, cy, a, b, p=2.0: [(x, y) for x, y, _ in ring(cx, cy, a, b, 0, 36, p)]
    if nome == "mesa_escritorio":
        return [(rc(-.70, 0, .70, .70), "#e3c590"), (rc(.23, 0, .68, .70), "#cfae72")]
    if nome == "cadeira_giratoria":
        return [(ell(0, 0, .26, .26), "#2c2f36"), (rc(-.23, -.29, .23, -.25), "#111")]
    if nome == "cadeira_visitante":
        return [(rc(-.22, -.22, .22, .22), "#7ea1d8"), (rc(-.22, -.24, .22, -.21), "#2a5db0")]
    if nome == "armario_alto":
        return [(rc(-.45, 0, .45, .45), "#ece9e1")]
    if nome == "arquivo_gaveteiro":
        return [(rc(-.235, 0, .235, .60), "#aab3bd")]
    if nome == "estante_livros":
        return [(rc(-.45, 0, .45, .30), "#ece9e1")]
    if nome == "bancada_pia":
        return [(rc(-.80, 0, .80, .60), "#6b7078"), (rc(-.50, .10, 0, .50), "#dfe3e6"), (ell(-.25, .08, .02, .02), "#999")]
    if nome == "armario_aereo":
        return [(rc(-.60, 0, .60, .35), "#f1efe9")]
    if nome == "geladeira":
        return [(rc(-.35, 0, .35, .70), "#e8eaec")]
    if nome == "mesa_reuniao":
        return [(rc(-.90, -.45, .90, .45), "#e3c590")]
    if nome == "balcao_atendimento":
        return [(rc(-1.0, -.05, 1.0, .65), "#c9a36b"), (rc(-1.0, -.05, 1.0, .10), "#6b7078")]
    if nome == "prateleira_aco":
        return [(rc(-.50, 0, .50, .40), "#8fa0b8")]
    return _simb_old(nome)

def adm_instancias(nome, x0, y0, x1, y1, t=0.06):
    """Mobiliario das salas administrativas/copa/almoxarifado (layout ilustrativo)."""
    xw, xe, ys, yn = x0 + t, x1 - t, y0 + t, y1 - t
    yc = (y0 + y1) / 2
    W, D = xe - xw, yn - ys
    I = []
    def add(b, x, y, rot): I.append(dict(bloco=b, x=round(x, 3), y=round(y, 3), rot=rot))
    def mesa_leste(y, w=1.40):      # mesa encostada na parede leste, usuario olhando a janela
        add("mesa_escritorio", xe - 0.70, y, -90)
        add("cadeira_giratoria", xe - 0.70 - 0.50, y, -90)
    key = nome.split(" (")[0]
    if key == "SECRETARIA":
        mesa_leste(yc)
        for i in range(3): add("arquivo_gaveteiro", xw + 1.6 + i * 0.5, yn, 180)
        add("armario_alto", xw + 0.6, yn, 180)
        add("cadeira_visitante", xe - 1.9, yc - 0.45, -90); add("cadeira_visitante", xe - 1.9, yc + 0.45, -90)
    elif key == "DIRECAO":
        add("mesa_escritorio", xe - 0.85, yc, 90); add("cadeira_giratoria", xe - 0.85 + 0.50, yc, 90)
        add("cadeira_visitante", xe - 2.1, yc - 0.45, -90); add("cadeira_visitante", xe - 2.1, yc + 0.45, -90)
        add("estante_livros", xw + 1.0, yn, 180); add("estante_livros", xw + 2.0, yn, 180); add("armario_alto", xw + 3.1, yn, 180)
    elif key == "COORDENACAO":
        mesa_leste(yc + 0.5)
        add("mesa_reuniao", xw + 1.6, yc - 0.55, 0)
        for dx in (-0.45, 0.45): add("cadeira_visitante", xw + 1.6 + dx, yc - 0.55 - 0.65, 0); add("cadeira_visitante", xw + 1.6 + dx, yc - 0.55 + 0.65, 180)
        add("armario_alto", xw + 0.6, yn, 180); add("estante_livros", xw + 1.6, yn, 180); add("arquivo_gaveteiro", xw + 2.4, yn, 180)
    elif key == "SALA ADM":
        mesa_leste(yc); add("armario_alto", xw + 0.6, yn, 180); add("arquivo_gaveteiro", xw + 1.5, yn, 180)
        add("arquivo_gaveteiro", xw + 2.0, yn, 180)
    elif key == "BALCAO / SALA PROF.":
        add("balcao_atendimento", xw, yc + 0.55, -90)
        add("mesa_reuniao", xw + 2.4, yc + 0.3, 90)
        for dy in (-0.55, 0.0, 0.55): add("cadeira_visitante", xw + 2.4 - 0.75, yc + 0.3 + dy, -90); add("cadeira_visitante", xw + 2.4 + 0.75, yc + 0.3 + dy, 90)
        add("armario_alto", xw + 1.0, yn, 180); add("armario_alto", xw + 2.0, yn, 180); add("armario_alto", xw + 3.0, yn, 180)
    elif key == "COPA":
        add("bancada_pia", xw + 0.85, yn, 180); add("armario_aereo", xw + 0.85 - 0.0, yn, 180)
        add("geladeira", xe - 0.40, yn, 180)
    elif key == "DEPOSITO":
        add("prateleira_aco", xw + 0.55, yn, 180); add("prateleira_aco", xw + 1.55, yn, 180)
    elif key == "ALMOXARIFADO":
        for i in range(4): add("prateleira_aco", xw + 0.9 + i * 1.0, yn, 180)
    return [i for i in I if i]
