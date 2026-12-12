import math
from scenes import *
MO=I.MO
def house(t0,box,label="CASA",fill=LB,dur=.6,size=56):
    x0,y0,x1,y1=box
    return [rect(t0,box,fill=fill,fa=.35,line=WHITE,w=6,dur=dur),text(t0+.2,((x0+x1)/2,(y0+y1)/2),label,size,WHITE,anchor="mm")]
def win(t0,x,y0,y1): return rect(t0,(x-12,y0,x+12,y1),fill=WHITE,line=None,dur=.3,wipe=False)
def tankico(t0,xy,size=130): return icon(t0,xy,"fossa",size)
def r01(T):
    A=Page(1.2,12.8,"CRESCIMENTO DA CIDADE",[
      line(T('crescimento'),(200,1000),(2000,1000),WHITE,8,.6),line(T('crescimento'),(200,1000),(200,300),WHITE,8,.6),
      rect(T('crescimento',0,.3),(380,820,620,1000),fill=BLUE,fa=.9,line=WHITE,w=5,dur=.6),
      rect(T('populacional',0,.1),(700,700,940,1000),fill=BLUE,fa=.9,line=WHITE,w=5,dur=.6),
      rect(T('previsão',0,.2),(1020,540,1260,1000),fill=BLUE,fa=.9,line=WHITE,w=5,dur=.6),
      rect(T('dez',0),(1340,340,1580,1000),fill=WHITE,fa=.95,line=WHITE,w=5,dur=.8),
      text(T('anos'),(1460,300),"10 ANOS",54,WHITE,anchor="mm"),
      ring(T('mil'),(1460,620),300,2.4),
      counter(T('três'),(1060,420),0,3000,"+{:,.0f}",150,WHITE,1.2,anchor="mm") if False else counter(T('três'),(1780,520),0,3000,"+{:,.0f}",120,WHITE,1.2,anchor="mm"),
      text(T('pessoas')+.2,(1780,640),"PESSOAS",78,ICE,anchor="mm"),
      icon(T('pessoas'),(1780,800),"pop",230),
      tag(T('emprego'),(520,200),"EMPREGO",58,WHITE,BLACK),
      icon(T('moradia'),(1000,200),"casa",150),tag(T('moradia'),(1000,330),"MORADIA",58,WHITE,BLACK),
    ])
    B=Page(12.8,18.8,"O QUE PRECISA ACOMPANHAR",[
      icon(T('saneamento'),(500,520),"agua",330),tag(T('saneamento'),(500,820),"SANEAMENTO",66,WHITE,BLACK),ring(T('sobrecarregado'),(500,520),230,2.2),
      text(T('sobrecarregado'),(500,950),"SOBRECARREGADO",60,ICE,anchor="mm"),
      icon(T('mobilidade'),(1660,520),"via",330),tag(T('mobilidade'),(1660,820),"MOBILIDADE URBANA",66,WHITE,BLACK),ring(T('urbana'),(1660,520),230,1.8),
      icon(T('moradia'),(1080,520),"casa",250),tag(T('moradia'),(1080,780),"MORADIA",58,WHITE,BLACK),
    ])
    C=Page(19.0,25.2,"SÓ O AGORA OU O FUTURO?",[
      text(T('agora'),(1080,420),"SÓ O AGORA?",140,WHITE,anchor="mm"),
      line(T('olhar')-.2,(300,720),(1800,720),WHITE,10,1.0,head=True),
      text(T('olhar'),(300,880),"CRESCIMENTO DA POPULAÇÃO",66,ICE),
      icon(T('população'),(1700,560),"pop",260),ring(T('população'),(1700,560),210,1.8),
      tag(T('município'),(1080,1050),"E DO NOSSO MUNICÍPIO",64,WHITE,BLACK),
    ])
    return Scene([A,B,C])
def r02(T):
    A=Page(1.6,9.0,"TÉCNICA",[
      icon(T('técnica',0),(1080,520),"tecnica",380),ring(T('técnica',0),(1080,520),240,2.0),
      tag(T('técnica',0,.2),(1080,880),"NÃO DÁ PARA IGNORAR A TÉCNICA",62,WHITE,BLACK),
      text(T('crescimento',0),(1080,170),"CRESCIMENTO",90,ICE,anchor="mm"),
    ])
    B=Page(9.0,14.3,"EMPIRISMO + TÉCNICA",[
      icon(T('empirismo',0),(560,500),"tijolo",340),tag(T('empirismo',0),(560,800),"EMPIRISMO",70,WHITE,BLACK),
      text(T('importante'),(560,940),"MUITO IMPORTANTE",58,ICE,anchor="mm"),ring(T('importante'),(560,500),240,1.8),
      icon(T('técnica',1),(1600,500),"tecnica",340),tag(T('técnica',1),(1600,800),"TÉCNICA",70,WHITE,BLACK),
      line(T('começou'),(760,500),(1380,500),WHITE,10,.9,head=True),text(T('começou'),(1070,430),"1º ➜ 2º",60,WHITE,anchor="mm"),
      text(T('primeiro'),(560,1040),"COMEÇOU PRIMEIRO",54,WHITE,anchor="mm"),
    ])
    C=Page(14.4,26.8,"INTEGRAR A TÉCNICA",[
      *[rect(T('nível',0,-.4+.25*i),(300+i*420,900-i*170,700+i*420,1100),fill=BLUE,fa=.9,line=WHITE,w=5,dur=.5) for i in range(4)],
      tag(T('nível'),(1080,300),"CHEGA UM CERTO NÍVEL DE DESENVOLVIMENTO",54,WHITE,BLACK),
      icon(T('integre',0,-.3),(560,560),"tijolo",260),icon(T('integre',0,-.1),(1600,560),"tecnica",260),
      text(T('integre'),(1080,560),"+",230,WHITE,anchor="mm"),
      tag(T('integre',0,.4),(1080,760),"INTEGRAR TÉCNICA E EMPIRISMO",58,WHITE,BLACK),
      ring(T('empírico'),(560,560),190,1.8),
      text(T('direção'),(1080,160),"MAIS DIREÇÃO",110,WHITE,anchor="mm"),
    ])
    D=Page(26.9,35.0,"PLANO DIRETOR",[
      icon(T('plano'),(560,520),"mapa",360),tag(T('diretor'),(560,820),"PLANO DIRETOR",66,WHITE,BLACK),ring(T('diretor'),(560,520),250,1.6),
      line(T('implementar'),(780,520),(1260,520),WHITE,10,.8,head=True),text(T('técnica',3,.0),(1080,430),"TÉCNICA",56,ICE,anchor="mm"),
      icon(T('mobilidade'),(1560,330),"via",240),tag(T('mobilidade'),(1560,520),"MOBILIDADE",58,WHITE,BLACK),
      icon(T('crescimento',1),(1560,740),"cresc",240),tag(T('crescimento',1),(1560,930),"CRESCIMENTO",58,WHITE,BLACK),
    ])
    return Scene([A,B,C,D])
def r03(T):
    LOT=(900,330,2020,900); NB=(120,330,900,900)
    lot=lambda t0=0:rect(t0,LOT,fill=DK,fa=.8,line=WHITE,w=8,dur=.9)
    t10=T('10x20',0)
    A=Page(2.4,7.0,"LOTE 10x20",[
      rect(T('lote'),LOT,fill=DK,fa=.8,line=WHITE,w=8,dur=.9),
      line(t10,(900,260),(2020,260),WHITE,8,.6),text(t10+.3,(1460,210),"20 m",84,WHITE,anchor="mm"),
      line(t10+.1,(830,330),(830,900),WHITE,8,.6),text(t10+.4,(700,615),"10 m",84,WHITE,anchor="mm"),
      ring(t10,(1460,210),120,1.6),
      text(T('previ'),(1460,615),"200 m²",190,WHITE,anchor="mm"),
    ])
    c0=T('10x20',1)+.05
    def column(t0,x0,title,f1,f2,eq,val,fmt,dia):
        x1=x0+660
        return [rect(t0,(x0,200,x1,1130),fill=DK,fa=.7,line=LB,w=5,dur=.5)]+dia(t0+.2,x0)+[
          text(t0+.3,(x0+330,640),title,56,WHITE,anchor="mm"),
          text(t0+.4,(x0+330,730),f1,34,ICE,anchor="mm",font=MO(34,700)),text(t0+.4,(x0+330,776),f2,34,ICE,anchor="mm",font=MO(34,700)),
          text(t0+.6,(x0+330,880),eq,64,LB,anchor="mm"),counter(t0+.7,(x0+330,1010),0,val,fmt,130,WHITE,1.0,anchor="mm")]
    def d1(t,x0): return [rect(t,(x0+60,260,x0+600,580),fill=None,line=WHITE,w=6,dur=.3),rect(t+.3,(x0+110,340,x0+420,540),fill=WHITE,fa=.7,line=WHITE,w=4,dur=.8),text(t+.9,(x0+265,440),"CASA",54,BLACK,anchor="mm")]
    def d2(t,x0): return [rect(t,(x0+110,420,x0+550,570),fill=WHITE,fa=.7,line=WHITE,w=4,dur=.5),text(t+.3,(x0+330,495),"1º PAV.",46,BLACK,anchor="mm"),rect(t+.6,(x0+110,260,x0+550,410),fill=WHITE,fa=.7,line=WHITE,w=4,dur=.5),text(t+.9,(x0+330,335),"2º PAV.",46,BLACK,anchor="mm")]
    def d3(t,x0): return [rect(t,(x0+60,260,x0+600,580),fill=None,line=WHITE,w=6,dur=.3),rect(t+.2,(x0+110,300,x0+420,470),fill=LB,fa=.5,line=WHITE,w=4,dur=.5),rect(t+.5,(x0+110,490,x0+550,560),fill=ICE,fa=.95,line=WHITE,w=4,dur=.6),drops(t+.9,x0+120,x0+540,260,500,5)]
    B=Page(7.0,11.0,"ÍNDICES: EXEMPLO (200 m²)",
      column(c0,80,"TAXA DE OCUPAÇÃO","ÁREA DA CASA NO TERRENO","÷ ÁREA DO LOTE","120 ÷ 200 =",60,"{:.0f}%",d1)+
      column(c0+1.2,750,"COEF. APROVEITAMENTO","ÁREA CONSTRUÍDA TOTAL","÷ ÁREA DO LOTE","240 ÷ 200 =",1.2,"{:.1f}",d2)+
      column(c0+2.4,1420,"TAXA PERMEABILIDADE","ÁREA PERMEÁVEL","÷ ÁREA DO LOTE","40 ÷ 200 =",20,"{:.0f}%",d3)+
      [text(c0+.2,(90,1160),"VALORES DE EXEMPLO. NÃO SÃO OS ÍNDICES DO PLANO.",30,LB,font=MO(30,700))])
    tj=T('janelas',0)
    C=Page(11.0,20.0,"LOTE 10x20",[
      lot(0),rect(tj,NB,fill=LB,fa=.15,line=LB,w=6,dur=.7),text(tj+.2,(200,370),"VIZINHO",54,LB),
      *house(T('casa',0,-.5),(1100,470,1700,820),"CASA",dur=.7),*house(T('casa',0,-.4),(330,470,700,820),"CASA",LB,.7,48),
      win(T('casa',0),1100,520,610),win(T('casa',0),1100,680,770),win(T('casa',0),700,520,610),win(T('casa',0),700,680,770),
      ring(T('casa',0,.3),(900,645),140,2.4),line(T('um',1) if False else T('casa',0,.4),(730,645),(1070,645),WHITE,8,.6,head=True),
      line(T('casa',0,.4),(1070,645),(730,645),WHITE,8,.6,head=True),
      tag(T('outro'),(900,985),"JANELAS FRENTE A FRENTE",56,WHITE,BLACK),
      rect(T('fossa',0),(1830,760,1990,880),fill=LB,fa=.9,line=WHITE,w=5,dur=.4),ring(T('fossa',0),(1910,820),130,1.8),tag(T('fossa',0,.1),(1910,960),"FOSSA",50,WHITE,BLACK),
      rect(T('terreno',1),(150,760,310,880),fill=LB,fa=.9,line=WHITE,w=5,dur=.4),tag(T('terreno',1),(230,960),"FOSSA",46,LB,BLACK),
      text(T('terreno',1,.7),(1560,1060),"?",160,WHITE,anchor="mm"),
      tag(T('vender',0),(1700,260),"À VENDA",64,WHITE,BLACK),
    ])
    D=Page(20.0,29.0,"USAR 100% DO TERRENO?",[
      rect(T('utilizar',1),LOT,fill=DK,fa=.8,line=WHITE,w=8,dur=.3,wipe=False),
      text(T('100'),(1460,615),"100%",330,WHITE,anchor="mm"),
      line(T('dele'),(1000,830),(1920,400),WHITE,16,.5),
      tag(T('vale'),(1460,1010),"VALE O TODO?",70,WHITE,BLACK),
      text(T('posso'),(1460,230),"NÃO POSSO UTILIZAR",70,ICE,anchor="mm"),
    ])
    tp=T('permeável',0)
    E=Page(29.0,34.0,"ÁREA PERMEÁVEL",[
      lot(0),rect(tp,(900,330,2020,520),fill=ICE,fa=.8,line=WHITE,w=6,dur=.8),text(tp+.5,(1460,425),"PARCELA PERMEÁVEL",64,BLACK,anchor="mm"),
      drops(tp+.6,960,1960,170,360,8),
      *[line(tp+1.0+i*.15,(1000+i*240,520),(1000+i*240,720),WHITE,8,.5,head=True) for i in range(5)],
      text(tp+1.6,(1460,800),"A ÁGUA INFILTRA",70,WHITE,anchor="mm"),
      tag(tp+2.0,(1460,1010),"TAXA DE PERMEABILIDADE  (EXEMPLO: 40 ÷ 200 = 20%)",44,WHITE,BLACK),
    ])
    tf=T('caminhão',0)
    def truck(d,im,p,t):
        x=-340+(tf+1.2-0+(-tf) )*0
        prog=min(1,max(0,(t-tf+.2)/1.8)); x=-300+(1500-(-300))*ease(prog); y=1040
        d.rounded_rectangle((x,y-150,x+330,y),14,fill=col(LB,1),outline=col(WHITE,1),width=6); d.rectangle((x+330,y-110,x+450,y),fill=col(WHITE,1)); d.polygon([(x+330,y-110),(x+400,y-110),(x+450,y-40),(x+330,y-40)],fill=col(ICE,1))
        for cx in (x+70,x+250,x+390): d.ellipse((cx-42,y-34,cx+42,y+50),fill=col(BLACK,1),outline=col(WHITE,1),width=7)
        if prog>=1: d.line((x+190,y-150,x+190,y-290),fill=col(WHITE,1),width=10); d.polygon([(x+190,y-330),(x+160,y-280),(x+220,y-280)],fill=col(WHITE,1))
    F=Page(34.0,40.4,"FOSSA",[
      lot(0),*house(0,(1100,430,1700,780),"CASA",dur=.1),
      rect(T('fossa',2),(1830,560,1990,680),fill=LB,fa=.9,line=WHITE,w=5,dur=.4),tag(T('fossa',2),(1910,760),"FOSSA",50,WHITE,BLACK),ring(T('fossa',2),(1910,620),130,1.6),
      custom(tf-.3,0.01,truck),tag(tf+1.0,(1100,1130),"CAMINHÃO DE FOSSA",56,WHITE,BLACK),
      icon(T('tipo',0),(1000,240),"fossa",150),icon(T('tipo',0,.15),(1300,240),"fossa",150),icon(T('tipo',0,.3),(1600,240),"fossa",150),
      text(T('tipo',0,.5),(1300,100),"QUAL TIPO DE FOSSA?",72,WHITE,anchor="mm"),
    ])
    return Scene([A,B,C,D,E,F])
def r04(T):
    A=Page(1.8,12.6,"ZONEAMENTO",[
      rect(T('zoneamento',0,.2),(160,260,1000,720),fill=BLUE,fa=.55,line=WHITE,w=6,dur=.6),
      rect(T('indústrias'),(1040,260,2000,720),fill=LB,fa=.55,line=WHITE,w=6,dur=.6),
      rect(T('comercial'),(160,760,2000,1100),fill=WHITE,fa=.4,line=WHITE,w=6,dur=.6),
      icon(T('residências'),(330,400),"casa",190),tag(T('residências'),(580,610),"RESIDENCIAL",58,WHITE,BLACK),
      icon(T('indústrias'),(1200,400),"fabrica",190),tag(T('indústrias'),(1500,610),"INDUSTRIAL",58,WHITE,BLACK),
      icon(T('fábricas'),(1700,400),"fabrica",150),
      icon(T('comercial'),(330,930),"obra",190),tag(T('comercial'),(1080,930),"COMERCIAL",62,WHITE,BLACK),
      line(T('zoneamento',1),(1020,260),(1020,720),WHITE,16,.5),line(T('zoneamento',1),(160,740),(2000,740),WHITE,16,.6),
    ])
    B=Page(12.6,26.4,"MAGALHÃES BARATA",[
      rect(T('Magalhães'),(100,520,2060,800),fill=LB,fa=.25,line=WHITE,w=6,dur=.8),
      text(T('Magalhães'),(1080,560),"AV. MAGALHÃES BARATA",50,WHITE,anchor="mm"),
      *[rect(T('estacionar',0,.1*i),(240+i*220,330,420+i*220,470),fill=WHITE,fa=.8,line=WHITE,w=4,dur=.3,wipe=False) for i in range(8)],
      *[rect(T('estacionar',0,.1*i),(240+i*220,850,420+i*220,990),fill=LB,fa=.9,line=WHITE,w=4,dur=.3,wipe=False) for i in range(8)],
      tag(T('estacionar'),(1080,230),"NÃO TEM COMO ESTACIONAR",62,WHITE,BLACK),
      rect(T('caminhão'),(700,580,1250,740),fill=WHITE,fa=.95,line=WHITE,w=6,dur=.6),text(T('caminhão'),(975,660),"CAMINHÃO DESCARREGANDO",44,BLACK,anchor="mm"),
      ring(T('impossível'),(975,660),340,2.4),tag(T('impossível'),(1080,1100),"TRÂNSITO IMPOSSÍVEL",66,WHITE,BLACK),
    ])
    return Scene([A,B])
def r05(T):
    A=Page(1.2,11.8,"SETOR INDUSTRIAL × BAIRROS",[
      rect(T('bairros'),(100,420,900,1000),fill=BLUE,fa=.55,line=WHITE,w=6,dur=.6),tag(T('bairros'),(500,360),"BAIRROS",58,WHITE,BLACK),
      *[icon(T('bairros',0,.1*i),(230+i*230,720),"casa",150) for i in range(3)],
      rect(T('setor'),(1260,420,2060,1000),fill=LB,fa=.45,line=WHITE,w=6,dur=.6),tag(T('industrial'),(1660,360),"SETOR INDUSTRIAL",58,WHITE,BLACK),
      icon(T('serrarias'),(1660,720),"fabrica",260),text(T('serrarias'),(1660,900),"SERRARIAS",54,WHITE,anchor="mm"),
      line(T('conectar'),(1240,700),(920,700),WHITE,14,.9,head=True),line(T('conectar'),(920,700),(1240,700),WHITE,14,.9,head=True),
      ring(T('conectar'),(1080,700),130,2.0),text(T('conectar',0,.3),(1080,600),"CONECTAM",60,WHITE,anchor="mm"),
      custom(T('ar'),0.01,lambda d,im,p,t:[d.ellipse((1150-r*0.5+dx*(t-T('ar')),420-dy*(t-T('ar'))-r*0.5, 1150+r*0.5+dx*(t-T('ar')),420-dy*(t-T('ar'))+r*0.5),fill=col(ICE,0.5)) for (r,dx,dy) in ((120,-60,30),(160,-90,50),(100,-120,20))]),
    ])
    B=Page(11.8,17.8,"O AR QUE A GENTE RESPIRA",[
      icon(T('ar'),(1080,480),"ar",420),ring(T('respira'),(1080,480),320,2.2),
      tag(T('respira'),(1080,820),"O AR QUE A GENTE RESPIRA",70,WHITE,BLACK),
      icon(T('residencial'),(500,980),"casa",170),text(T('residencial'),(500,1110),"RESIDENCIAL",46,WHITE,anchor="mm"),
      icon(T('industrial',1),(1660,980),"fabrica",170),text(T('industrial',1),(1660,1110),"INDUSTRIAL",46,WHITE,anchor="mm"),
      line(T('industrial',1),(720,980),(1440,980),WHITE,10,.8,head=True),
    ])
    C=Page(17.8,22.8,"CRESCER DESORDENADAMENTE",[
      icon(T('técnica',0),(1080,420),"tecnica",300),line(T('ignorando'),(780,420),(1380,420),WHITE,16,.5),
      text(T('ignorando'),(1080,640),"IGNORAR A TÉCNICA",70,WHITE,anchor="mm"),
      *[line(T('crescer',0,.2*i),(1080,900),(1080+dx,900+dy),WHITE,10,.5,head=True) for i,(dx,dy) in enumerate(((-620,-160),(620,-160),(-440,120),(440,120),(0,170)))],
      tag(T('desordenadamente'),(1080,1100),"CRESCER SEM ORDEM",64,WHITE,BLACK),
    ])
    return Scene([A,B,C])
def r06(T):
    LA=(240,330,1000,1000); LB2=(1160,330,1920,1000)
    A=Page(0.2,5.0,"FOSSA × NORMA NBR",[
      rect(T('fossa',0),LA,fill=DK,fa=.8,line=WHITE,w=8,dur=.6),text(T('fossa',0),(300,380),"MEU LOTE",50,LB),
      rect(T('fossa',0,.3),(600,740,760,860),fill=LB,fa=.9,line=WHITE,w=5,dur=.4),tag(T('fossa',0,.3),(680,930),"FOSSA",50,WHITE,BLACK),ring(T('frente'),(680,800),150,1.6),
      icon(T('norma'),(1500,500),"norma",360),tag(T('NBR'),(1500,820),"NORMA NBR",70,WHITE,BLACK),ring(T('NBR'),(1500,500),260,2.0),
      text(T('sobre'),(1500,950),"SANEAMENTO",56,ICE,anchor="mm"),
    ])
    B=Page(5.0,15.7,"15 METROS DE DISTÂNCIA",[
      rect(0,LA,fill=DK,fa=.8,line=WHITE,w=8,dur=.1),rect(0,LB2,fill=DK,fa=.8,line=WHITE,w=8,dur=.1),
      text(0,(300,380),"LOTE 1",50,LB),text(0,(1220,380),"LOTE 2",50,LB),
      rect(0,(600,740,760,860),fill=LB,fa=.9,line=WHITE,w=5,dur=.1),text(0,(680,930),"FOSSA",46,WHITE,anchor="mm"),
      line(T('15',0),(680,640),(1400,640),WHITE,10,.9,head=True),line(T('15',0),(1400,640),(680,640),WHITE,10,.9,head=True),
      tag(T('metros',0,.2),(1040,570),"MÍNIMO 15 m",64,WHITE,BLACK),
      icon(T('poço',0),(1400,800),"poco",190),tag(T('poço',0),(1400,960),"POÇO / CAIXA D'ÁGUA",44,WHITE,BLACK),
    ])
    C=Page(15.7,24.6,"NÃO DÁ 15 METROS",[
      rect(0,LA,fill=DK,fa=.8,line=WHITE,w=8,dur=.1),rect(0,LB2,fill=DK,fa=.8,line=WHITE,w=8,dur=.1),
      text(0,(300,380),"MEU LOTE",50,LB),text(0,(1220,380),"LOTE VIZINHO",50,LB),
      icon(0,(560,800),"poco",190),text(0,(560,930),"MEU POÇO",44,WHITE,anchor="mm"),
      rect(T('fossa',1),(1240,740,1400,860),fill=LB,fa=.9,line=WHITE,w=5,dur=.4),tag(T('fossa',1),(1320,930),"FOSSA DO VIZINHO",44,WHITE,BLACK),
      line(T('Não'),(620,640),(1300,640),WHITE,10,.6,head=True),tag(T('Não',0,.2),(960,570),"MENOS DE 15 m",64,WHITE,BLACK),
      tag(T('10x20',0),(1080,1100),"LOTE 10x20: NÃO CABE",58,WHITE,BLACK),
      ring(T('prejudicando'),(560,800),180,2.2),text(T('prejudicando'),(1080,230),"PREJUDICANDO O VIZINHO",70,WHITE,anchor="mm"),
    ])
    D=Page(24.6,28.4,"APROVAÇÃO E REGULARIZAÇÃO",[
      icon(T('aprovação'),(700,540),"aprov",380),tag(T('aprovação'),(700,860),"APROVAÇÃO",70,WHITE,BLACK),
      icon(T('regularização'),(1500,540),"norma",380),tag(T('regularização'),(1500,860),"REGULARIZAÇÃO",70,WHITE,BLACK),
      text(T('setor'),(1080,280),"SETOR DE ANÁLISE",90,WHITE,anchor="mm"),
    ])
    return Scene([A,B,C,D])
def r07(T):
    A=Page(1.6,9.0,"TORRE DE TRANSMISSÃO",[
      *[icon(T('casas',0,-.3+.15*i),(380+i*330,820),"casa",230) for i in range(3)],
      tag(T('casas'),(640,1020),"BAIRRO RESIDENCIAL",54,WHITE,BLACK),
      icon(T('torres',0),(1700,520),"torre",420),tag(T('transmissão'),(1700,880),"TORRE DE TRANSMISSÃO",52,WHITE,BLACK),
      line(T('torre'),(1480,380),(1100,640),WHITE,10,.8,head=True),ring(T('torre'),(1700,520),300,2.0),
      text(T('acontecer?'),(1080,250),"COMO EVITAR?",110,WHITE,anchor="mm"),
    ])
    B=Page(9.0,21.0,"INFORMAR QUEM VAI CONSTRUIR",[
      icon(T('construir'),(560,540),"obra",340),tag(T('construir'),(560,840),"QUEM VAI CONSTRUIR",56,WHITE,BLACK),
      icon(T('investir'),(1080,540),"cresc",260),tag(T('investir'),(1080,780),"QUER INVESTIR",56,WHITE,BLACK),
      rect(T('aonde'),(1460,360,2060,860),fill=BLUE,fa=.5,line=WHITE,w=6,dur=.6),text(T('aonde'),(1760,610),"ONDE?",170,WHITE,anchor="mm"),
      line(T('aonde'),(1380,540),(1440,540),WHITE,10,.3,head=True),
      tag(T('informar'),(1080,1040),"EU PRECISO INFORMAR",62,WHITE,BLACK),
    ])
    B2=Page(21.0,33.0,"PRÉDIO AO LADO DE CASA",[
      *[rect(0,(160+i*300,780,420+i*300,1000),fill=BLUE,fa=.6,line=WHITE,w=5,dur=.1) for i in range(3)],
      rect(T('prédios'),(1180,300,1760,1000),fill=LB,fa=.5,line=WHITE,w=6,dur=.9),tag(T('padrão'),(1470,230),"PRÉDIO DE ALTO PADRÃO",50,WHITE,BLACK),
      *[rect(T('prédios',0,.5+.12*i),(1230+(i%3)*160,360+(i//3)*140,1330+(i%3)*160,440+(i//3)*140),fill=WHITE,fa=.8,line=None,dur=.3,wipe=False) for i in range(12)],
      rect(T('fundação'),(1180,1000,1760,1130),fill=WHITE,fa=.8,line=WHITE,w=6,dur=.7),text(T('fundação'),(1470,1065),"FUNDAÇÃO",52,BLACK,anchor="mm"),
      line(T('influenciar'),(1180,1060),(500,1060),WHITE,12,.9,head=True),ring(T('influenciar'),(500,860),170,2.4),
      tag(T('casa',1),(500,700),"A CASA SOFRE",58,WHITE,BLACK),
    ])
    C=Page(33.0,40.8,"QUEM RESOLVE? / CIDADE DESORDENADA",[
      text(T('responsável',0,-.3),(1080,300),"QUEM RESOLVE?",160,WHITE,anchor="mm"),icon(T('somos'),(1080,640),"pop",260),tag(T('somos'),(1080,880),"SOMOS NÓS",64,WHITE,BLACK),
      *[line(T('desordenadamente',0,.1*i),(1080,1030),(1080+dx,1030+dy),WHITE,10,.5,head=True) for i,(dx,dy) in enumerate(((-700,-60),(700,-60),(-460,80),(460,80)))],
      tag(T('desordenadamente'),(1080,1130),"CIDADE CRESCENDO SEM ORDEM",56,WHITE,BLACK),
    ])
    return Scene([A,B,B2,C])
SCENES={"r01_crescimento":r01,"r02_tecnica":r02,"r03_lote10x20":r03,"r04_zoneamento":r04,"r05_industria":r05,"r06_fossa_poco":r06,"r07_torres":r07}
