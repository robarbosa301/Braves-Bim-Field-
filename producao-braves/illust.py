import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont
B="/tmp/claude-0/-home-user-Braves-Bim-Field-/3f640666-8982-5ee9-9c23-19b2a7448cf6/scratchpad/edit-ia-pro/"
BLACK=(5,20,48); GREEN=(0,102,204); DKGREEN=(0,52,112); NEON=(255,255,255); SILVER=(160,196,238); WHITE=(255,255,255); GRID=(14,44,92)
def AN(sz): return ImageFont.truetype(B+"fontes/Anton-Regular.ttf",sz)
def MO(sz,w=800):
    f=ImageFont.truetype(B+"fontes/Montserrat.ttf",sz)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
# ---------------- fundo: planta de cidade (zoneamento)
def city_map(W=1080,H=2400,seed=7):
    rnd=random.Random(seed); im=Image.new("RGB",(W,H),BLACK); d=ImageDraw.Draw(im,"RGBA")
    for x in range(0,W,60): d.line((x,0,x,H),fill=GRID+(255,),width=1)
    for y in range(0,H,60): d.line((0,y,W,y),fill=GRID+(255,),width=1)
    xs=[0]; 
    while xs[-1]<W: xs.append(xs[-1]+rnd.choice([150,190,230,270]))
    ys=[0]
    while ys[-1]<H: ys.append(ys[-1]+rnd.choice([150,190,230,270]))
    zones=[(GREEN,0.30),(NEON,0.16),(SILVER,0.22),(DKGREEN,0.32)]
    for i in range(len(xs)-1):
        for j in range(len(ys)-1):
            x0,x1,y0,y1=xs[i]+16,xs[i+1]-16,ys[j]+16,ys[j+1]-16
            col=rnd.choices([z[0] for z in zones],[z[1] for z in zones])[0]
            d.rectangle((x0,y0,x1,y1),fill=col+(46,),outline=col+(120,),width=2)
            if col==GREEN or col==DKGREEN:    # lotes residenciais
                for lx in range(x0+14,x1-10,34):
                    d.line((lx,y0+4,lx,y1-4),fill=col+(70,),width=1)
            elif col==SILVER:                 # galpões industriais
                d.rectangle((x0+22,y0+22,x1-22,y1-22),outline=col+(130,),width=2)
    for x in xs: d.line((x,0,x,H),fill=SILVER+(110,),width=3)
    for y in ys: d.line((0,y,W,y),fill=SILVER+(110,),width=3)
    return np.array(im)
# ---------------- ícones (branco sobre disco verde)
def icon(name,S=200):
    k=3; im=Image.new("RGBA",(S*k,S*k),(0,0,0,0)); d=ImageDraw.Draw(im); c=S*k//2; u=S*k/200
    d.ellipse((4*u,4*u,196*u,196*u),fill=GREEN+(255,),outline=NEON+(255,),width=int(7*u))
    w=WHITE+(255,); n=NEON+(255,); lw=int(8*u)
    def P(pts,fill=w): d.polygon([(x*u,y*u) for x,y in pts],fill=fill)
    def R(x0,y0,x1,y1,fill=w,r=0): d.rounded_rectangle((x0*u,y0*u,x1*u,y1*u),r*u,fill=fill)
    def E(x0,y0,x1,y1,fill=w): d.ellipse((x0*u,y0*u,x1*u,y1*u),fill=fill)
    def L(pts,fill=w,wd=lw): d.line([(x*u,y*u) for x,y in pts],fill=fill,width=wd,joint="curve")
    if name=="pop":
        for cx,sz in ((100,1.0),(62,0.8),(138,0.8)):
            E(cx-16*sz,62+(1-sz)*30,cx+16*sz,94+(1-sz)*30); R(cx-26*sz,100+(1-sz)*30,cx+26*sz,146,r=14)
    elif name=="casa":
        P([(100,40),(160,92),(40,92)]); R(56,92,144,152); R(88,114,112,152,fill=GREEN+(255,))
    elif name=="agua":
        P([(100,36),(142,104),(100,100),(58,104)]); E(58,86,142,164)
    elif name=="via":
        P([(86,40),(114,40),(158,160),(42,160)],fill=(60,66,60,255))
        for y in (56,86,116,146): R(96,y-8,104,y+8,fill=n)
        L([(86,40),(42,160)],fill=w,wd=int(5*u)); L([(114,40),(158,160)],fill=w,wd=int(5*u))
    elif name=="tecnica":
        L([(60,150),(100,48),(140,150)],wd=int(10*u)); L([(76,112),(124,112)],wd=int(8*u)); E(92,38,108,54)
        P([(52,160),(52,136),(76,160)],fill=n)
    elif name=="tijolo":
        for r_,y in enumerate((52,80,108,136)):
            off=0 if r_%2==0 else 24
            for x in range(36-off,170,48): R(max(30,x),y,min(170,x+44),y+22,r=3)
    elif name=="mapa":
        P([(40,60),(80,50),(120,64),(160,52),(160,148),(120,160),(80,146),(40,158)]); L([(80,50),(80,146)],fill=GREEN+(255,),wd=int(4*u)); L([(120,64),(120,160)],fill=GREEN+(255,),wd=int(4*u))
        E(88,70,112,94,fill=n)
    elif name=="lotes":
        for i in range(3):
            for j in range(2): R(40+i*42,52+j*52,40+i*42+36,52+j*52+44,r=3)
    elif name=="fossa":
        R(48,84,152,148,r=10); R(60,66,140,88,r=6); R(92,40,108,70); E(84,32,116,50,fill=n)
    elif name=="folha":
        P([(100,40),(150,70),(150,120),(100,160),(50,120),(50,70)]); L([(100,50),(100,170)],fill=GREEN+(255,),wd=int(5*u))
    elif name=="zonas":
        R(40,44,100,100,fill=w); R(106,44,160,84,fill=n); R(106,90,160,156,fill=SILVER+(255,)); R(40,106,100,156,fill=(205,228,255,255))
    elif name=="fabrica":
        R(40,100,160,160); R(52,56,72,100); R(88,44,108,100); P([(120,100),(160,100),(120,70)]); E(46,34,76,56,fill=SILVER+(255,)); E(82,22,112,44,fill=SILVER+(255,))
    elif name=="ar":
        E(52,84,108,132); E(84,64,140,128); E(110,88,156,132); R(54,108,152,132,r=12); L([(40,148),(150,148)],fill=n,wd=int(6*u)); L([(60,164),(130,164)],fill=n,wd=int(6*u))
    elif name=="norma":
        R(56,38,144,162,r=8); L([(72,70),(128,70)],fill=GREEN+(255,),wd=int(6*u)); L([(72,92),(128,92)],fill=GREEN+(255,),wd=int(6*u)); L([(76,130),(94,148),(124,114)],fill=n,wd=int(9*u))
    elif name=="aprov":
        E(44,44,156,156,fill=None); d.ellipse((44*u,44*u,156*u,156*u),outline=w,width=int(10*u)); L([(70,102),(92,126),(134,76)],fill=n,wd=int(12*u))
    elif name=="torre":
        L([(100,32),(60,166)],wd=int(8*u)); L([(100,32),(140,166)],wd=int(8*u)); L([(76,98),(124,98)],wd=int(6*u)); L([(66,132),(134,132)],wd=int(6*u)); L([(76,98),(134,132)],wd=int(4*u)); L([(124,98),(66,132)],wd=int(4*u))
        L([(52,58),(148,58)],fill=n,wd=int(7*u)); L([(64,76),(136,76)],fill=n,wd=int(7*u))
    elif name=="obra":
        R(52,76,112,160); R(118,104,156,160); L([(60,40),(160,40)],fill=n,wd=int(7*u)); L([(60,40),(60,76)],wd=int(6*u)); L([(150,40),(150,72)],fill=n,wd=int(4*u))
        for yy in (92,114,136): R(64,yy,76,yy+10,fill=GREEN+(255,)); R(88,yy,100,yy+10,fill=GREEN+(255,))
    elif name=="cresc":
        for i,h in enumerate((36,62,92,122)): R(44+i*26,160-h,64+i*26,160,r=3)
        L([(44,100),(100,70),(150,36)],fill=n,wd=int(7*u)); P([(158,30),(132,38),(152,56)],fill=n)
    elif name=="poco":
        E(44,70,100,126); E(112,70,168,126); d.ellipse((44*u,70*u,100*u,126*u),outline=w,width=int(7*u)); R(120,80,160,118,fill=n,r=8); L([(60,150),(150,150)],fill=n,wd=int(6*u))
    im=im.resize((S,S),Image.LANCZOS); return np.array(im)
ICON_OF={"APRESENTAÇÃO":"pop","PRÓXIMOS 10 ANOS":"cresc","POPULAÇÃO":"pop","MORADIA":"casa","SANEAMENTO":"agua","MOBILIDADE":"via","TÉCNICA":"tecnica","EMPIRISMO":"tijolo","PLANO DIRETOR":"mapa",
 "LOTEAMENTO":"lotes","FOSSA":"fossa","ÁREA PERMEÁVEL":"folha","ZONEAMENTO":"zonas","INDÚSTRIA":"fabrica","CRESCIMENTO":"cresc","SETOR INDUSTRIAL":"fabrica",
 "QUALIDADE DO AR":"ar","FOSSA E POÇO":"poco","NORMA NBR":"norma","APROVAÇÃO":"aprov","TORRES DE TRANSMISSÃO":"torre","GRANDES OBRAS":"obra"}
# ---------------- cartões ilustrados (1080x607)
def _card_base(title):
    im=Image.new("RGB",(1080*2,607*2),BLACK); d=ImageDraw.Draw(im,"RGBA")
    for x in range(0,2160,80): d.line((x,0,x,1214),fill=GRID+(255,),width=2)
    for y in range(0,1214,80): d.line((0,y,2160,y),fill=GRID+(255,),width=2)
    d.rounded_rectangle((20,20,2140,1194),30,outline=SILVER+(255,),width=5)
    f=AN(70); d.rectangle((60,50,60+int(f.getlength(title))+60,150),fill=NEON+(255,)); d.text((90,58),title,font=f,fill=BLACK+(255,))
    return im,d
def _dim(d,x0,y0,x1,y1,label,f,vertical=False):
    d.line((x0,y0,x1,y1),fill=NEON+(255,),width=6)
    for (x,y) in ((x0,y0),(x1,y1)):
        if vertical: d.line((x-16,y,x+16,y),fill=NEON+(255,),width=6)
        else: d.line((x,y-16,x,y+16),fill=NEON+(255,),width=6)
    tw=f.getlength(label)
    if vertical: d.text((x0-210,(y0+y1)/2-40),label,font=f,fill=NEON+(255,))
    else: d.text(((x0+x1)/2-tw/2,y0-70),label,font=f,fill=NEON+(255,))

def _wrap(d,t,f,maxw):
    words=t.split(); lines=[]; cur=""
    for w in words:
        trial=(cur+" "+w).strip()
        if d.textlength(trial,font=f)<=maxw: cur=trial
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
def _col(d,x0,x1,title,formula,example,drawfn):
    cw=x1-x0
    d.rounded_rectangle((x0,200,x1,1150),24,fill=(0,52,112,120),outline=SILVER+(255,),width=5)
    drawfn(d,x0+30,250,cw-60,330)
    y=610
    for ln in _wrap(d,title,AN2(66),cw-50): d.text((x0+28,y),ln,font=AN2(66),fill=WHITE+(255,)); y+=78
    y+=8
    for ln in _wrap(d,formula,MO(38,700),cw-50): d.text((x0+28,y),ln,font=MO(38,700),fill=WHITE+(255,)); y+=50
    d.rounded_rectangle((x0+20,1020,x1-20,1125),18,fill=WHITE+(255,)); d.text((x0+44,1034),example,font=AN2(66),fill=BLACK+(255,))
def AN2(sz): return AN(sz)
_AN0=AN
def card(name):
    AN=lambda sz:_AN0(int(sz*1.3))
    if name=="lote":
        im,d=_card_base("LOTE 10x20")
        L0,L1,T,Bt=700,1900,270,1090          # nosso lote (20 m x 10 m)
        d.rectangle((L0,T,L1,Bt),outline=WHITE+(255,),width=8,fill=(0,52,112,110))
        d.rectangle((L0,T,L1,T+190),fill=(255,255,255,40))                                   # área permeável (frente)
        d.text((L0+340,T+55),"ÁREA PERMEÁVEL",font=AN(46),fill=WHITE+(255,))
        d.rectangle((120,T,L0,Bt),outline=SILVER+(255,),width=6,fill=(160,196,238,25))       # lote vizinho
        d.text((170,T+20),"VIZINHO",font=AN(44),fill=SILVER+(255,))
        d.line((L0,T,L0,Bt),fill=WHITE+(255,),width=10)
        # casas
        d.rectangle((900,560,1560,990),outline=WHITE+(255,),width=7,fill=(160,196,238,50)); d.text((1090,740),"CASA",font=AN(60),fill=WHITE+(255,))
        d.rectangle((300,560,620,990),outline=SILVER+(255,),width=7,fill=(160,196,238,30)); d.text((380,740),"CASA",font=AN(52),fill=SILVER+(255,))
        # janelas EMBUTIDAS nas paredes que se enfrentam
        for y0 in (620,860): d.rectangle((888,y0,912,y0+90),fill=WHITE+(255,)); d.rectangle((608,y0,632,y0+90),fill=WHITE+(255,))
        d.line((632,720,888,720),fill=WHITE+(255,),width=5); d.polygon([(632,720),(660,704),(660,736)],fill=WHITE+(255,)); d.polygon([(888,720),(860,704),(860,736)],fill=WHITE+(255,))
        d.text((560,1108),"JANELAS FRENTE A FRENTE",font=AN(44),fill=WHITE+(255,))
        # fossa
        d.rectangle((1640,780,1800,920),fill=SILVER+(255,),outline=WHITE+(255,),width=5); d.text((1630,935),"FOSSA",font=AN(44),fill=WHITE+(255,))
        _dim(d,L0,215,L1,215,"20 m",AN(60)); _dim(d,L1+60,T,L1+60,Bt,"",AN(10),vertical=True); d.text((L1-10,Bt+14),"10 m",font=AN(52),fill=WHITE+(255,))
    elif name=="zona":
        im,d=_card_base("ZONEAMENTO"); f=AN(52)
        zones=[((160,230,820,660),GREEN,"RESIDENCIAL"),((860,230,1500,660),NEON,"COMERCIAL"),((1540,230,2020,1090),SILVER,"INDUSTRIAL"),((160,700,1500,1090),DKGREEN,"RESIDENCIAL")]
        for (b,c,t) in zones:
            d.rectangle(b,fill=c+(90,),outline=c+(255,),width=6); d.text((b[0]+30,b[1]+30),t,font=f,fill=WHITE+(255,) if c!=NEON else NEON+(255,))
        for x in (840,1520): d.line((x,200,x,1110),fill=WHITE+(255,),width=14)
        d.line((140,680,2040,680),fill=WHITE+(255,),width=14)
    elif name=="pop":
        im,d=_card_base("+3 MIL PESSOAS"); 
        for i,h in enumerate((140,210,300,400)):
            x=280+i*330; d.rectangle((x,1050-h,x+220,1050),fill=GREEN+(255,),outline=WHITE+(255,),width=5)
            for j in range(int(h//90)): d.rectangle((x+30+j*0,1050-h+25+j*80,x+80,1050-h+65+j*80),fill=NEON+(255,))
        d.text((300,200),"EM 10 ANOS",font=AN(80),fill=WHITE+(255,)); d.text((1500,980),"3 mil",font=AN(120),fill=NEON+(255,))
    elif name=="tec":
        im,d=_card_base("EMPIRISMO + TÉCNICA"); f=AN(70)
        for x,t,c in ((330,"EMPIRISMO",SILVER),(1130,"TÉCNICA",NEON)):
            d.rounded_rectangle((x-140,420,x+620,820),40,fill=c+(40,),outline=c+(255,),width=8); d.text((x+40,560),t,font=AN(90),fill=c+(255,))
        d.text((1050,500),"+",font=AN(180),fill=WHITE+(255,)); d.text((560,900),"MAIS DIREÇÃO PARA CRESCER",font=f,fill=WHITE+(255,))
    elif name=="ind":
        im,d=_card_base("INDÚSTRIA × BAIRRO"); 
        d.rectangle((140,820,1000,1090),fill=SILVER+(70,),outline=SILVER+(255,),width=6)
        for x in (260,520,780): d.rectangle((x,500,x+90,820),fill=SILVER+(255,))
        for x in (260,520,780):
            for r,dy in ((60,-30),(80,-110),(100,-210)): d.ellipse((x-r+45,500+dy-r,x+r+45,500+dy+r),fill=(150,160,155,110))
        d.text((200,880),"SETOR INDUSTRIAL",font=AN(60),fill=WHITE+(255,))
        for i in range(4):
            x=1180+i*230; d.polygon([(x,900),(x+90,800),(x+180,900)],fill=GREEN+(255,)); d.rectangle((x+14,900,x+166,1090),fill=GREEN+(160,),outline=WHITE+(255,),width=4)
        d.text((1180,610),"BAIRRO RESIDENCIAL",font=AN(60),fill=WHITE+(255,)); d.text((1030,470),"AR QUE A GENTE RESPIRA",font=AN(54),fill=NEON+(255,))
        d.line((1020,600,1140,700),fill=NEON+(255,),width=8)
    elif name=="fossa":
        im,d=_card_base("FOSSA × POÇO"); f=AN(56)
        d.rectangle((240,300,1000,1080),outline=WHITE+(255,),width=7,fill=(0,52,112,100)); d.rectangle((1160,300,1920,1080),outline=WHITE+(255,),width=7,fill=(0,52,112,100))
        d.ellipse((780,620,900,740),fill=GREEN+(255,),outline=WHITE+(255,),width=6); d.text((690,760),"POÇO",font=f,fill=WHITE+(255,))
        d.rectangle((1180,620,1300,740),fill=SILVER+(255,),outline=WHITE+(255,),width=6); d.text((1150,760),"FOSSA",font=f,fill=WHITE+(255,))
        d.text((300,330),"LOTE 1",font=AN(50),fill=SILVER+(255,)); d.text((1220,330),"LOTE 2",font=AN(50),fill=SILVER+(255,))
        _dim(d,900,560,1180,560,"≥ 15 m (NBR)",AN(56)); d.text((820,980),"NÃO DÁ EM LOTE 10x20",font=AN(52),fill=NEON+(255,))
    elif name=="torre":
        im,d=_card_base("TORRE × CASAS"); 
        d.polygon([(1450,280),(1270,1080),(1630,1080)],outline=SILVER+(255,),fill=None,width=10)
        for y in (480,640,820): d.line((1450-(y-280)*0.2,y,1450+(y-280)*0.2,y),fill=SILVER+(255,),width=8)
        d.line((1300,360,1600,360),fill=NEON+(255,),width=10); d.line((1340,430,1560,430),fill=NEON+(255,),width=10)
        for i in range(3):
            x=240+i*250; d.polygon([(x,880),(x+90,790),(x+180,880)],fill=GREEN+(255,)); d.rectangle((x+14,880,x+166,1080),fill=GREEN+(170,),outline=WHITE+(255,),width=4)
        d.text((220,390),"CASAS",font=AN(72),fill=WHITE+(255,)); d.text((1100,1100-40),"",font=AN(10)); d.text((1160,200),"TORRE DE TRANSMISSÃO",font=AN(56),fill=NEON+(255,))
        d.line((1000,860,1260,860),fill=NEON+(255,),width=7); d.text((980,770),"QUEM RESOLVE?",font=AN(54),fill=NEON+(255,))
    elif name=="indices":
        im,d=_card_base("ÍNDICES: EXEMPLO DE UM LOTE 10x20 (200 m²)")
        def to(d,x,y,w,h):
            d.rectangle((x,y,x+w,y+h),outline=WHITE+(255,),width=6,fill=(0,52,112,160)); d.rectangle((x+w*0.12,y+h*0.30,x+w*0.80,y+h*0.86),fill=WHITE+(190,),outline=WHITE+(255,),width=4); d.text((x+w*0.30,y+h*0.52),"CASA",font=AN(50),fill=BLACK+(255,))
        def ca(d,x,y,w,h):
            for i in range(2):
                d.rectangle((x+w*0.16,y+h*(0.58-i*0.30),x+w*0.84,y+h*(0.88-i*0.30)),fill=WHITE+(190,),outline=WHITE+(255,),width=4); d.text((x+w*0.30,y+h*(0.64-i*0.30)),f"{i+1}º PAV.",font=AN(44),fill=BLACK+(255,))
            d.rectangle((x,y,x+w,y+h),outline=WHITE+(255,),width=6)
        def tp(d,x,y,w,h):
            d.rectangle((x,y,x+w,y+h),outline=WHITE+(255,),width=6,fill=(0,52,112,160)); d.rectangle((x+w*0.12,y+h*0.20,x+w*0.80,y+h*0.62),fill=SILVER+(120,),outline=WHITE+(255,),width=4)
            d.rectangle((x+w*0.12,y+h*0.70,x+w*0.80,y+h*0.92),fill=(205,228,255,230),outline=WHITE+(255,),width=4); d.text((x+w*0.2,y+h*0.745),"PERMEÁVEL",font=AN(32),fill=BLACK+(255,))
        _col(d,50,720,"TAXA DE OCUPAÇÃO","área que a casa ocupa no terreno ÷ área do lote","120 ÷ 200 = 60%",to)
        _col(d,745,1415,"COEF. DE APROVEITAMENTO","área construída total (todos os pavimentos) ÷ área do lote","240 ÷ 200 = 1,2",ca)
        _col(d,1440,2110,"TAXA DE PERMEABILIDADE","área livre que deixa a água infiltrar ÷ área do lote","40 ÷ 200 = 20%",tp)
        d.text((60,1160),"VALORES DE EXEMPLO PARA EXPLICAR. NÃO SÃO OS ÍNDICES DO PLANO.",font=MO(28,700),fill=SILVER+(255,))
    elif name=="tp":
        im,d=_card_base("TAXA DE PERMEABILIDADE")
        d.rectangle((260,260,1100,1080),outline=WHITE+(255,),width=8,fill=(0,52,112,120)); d.rectangle((340,320,1020,720),fill=SILVER+(110,),outline=WHITE+(255,),width=5); d.text((540,480),"CONSTRUÍDO",font=AN(56),fill=WHITE+(255,))
        d.rectangle((340,780,1020,1010),fill=(205,228,255,225),outline=WHITE+(255,),width=5); d.text((470,860),"ÁREA PERMEÁVEL",font=AN(60),fill=BLACK+(255,))
        for i in range(5):
            x=1280+i*150; d.polygon([(x,400),(x+40,470),(x-40,470)],fill=WHITE+(255,)); d.ellipse((x-40,430,x+40,510),fill=WHITE+(255,))
            d.line((x,540,x,700),fill=SILVER+(255,),width=6)
        d.text((1230,760),"A ÁGUA DA CHUVA INFILTRA",font=AN(58),fill=WHITE+(255,)); d.text((1230,850),"NO TERRENO",font=AN(58),fill=WHITE+(255,))
        d.rounded_rectangle((1210,950,2120,1100),20,fill=WHITE+(255,)); d.text((1240,968),"40 ÷ 200 = 20%",font=AN(60),fill=BLACK+(255,)); d.text((1240,1050),"EXEMPLO ILUSTRATIVO",font=MO(26,700),fill=BLACK+(255,))
    elif name=="resumo":
        im,d=_card_base("O QUE O PLANO PREVÊ"); 
    return np.array(im.convert('RGBA').resize((1080,607),Image.LANCZOS))
