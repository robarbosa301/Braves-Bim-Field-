from art import *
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
      rect(T('dez',0),(1340,340,1580,1000),fill=GRN,fa=.95,line=WHITE,w=5,dur=.8),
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
    A=Page(1.6,6.5,"TÉCNICA",[
      icon(T('técnica',0),(1080,520),"tecnica",380),ring(T('técnica',0),(1080,520),240,2.0),
      tag(T('técnica',0,.2),(1080,880),"NÃO DÁ PARA IGNORAR A TÉCNICA",62,WHITE,BLACK),
      text(T('crescimento',0),(1080,170),"CRESCIMENTO",90,ICE,anchor="mm"),
    ])
    B=Page(6.5,12.0,"EMPIRISMO + TÉCNICA",[
      icon(T('empirismo',0),(560,500),"tijolo",340),tag(T('empirismo',0),(560,800),"EMPIRISMO",70,WHITE,BLACK),
      text(T('importante'),(560,940),"MUITO IMPORTANTE",58,ICE,anchor="mm"),ring(T('importante'),(560,500),240,1.8),
      icon(T('técnica',1),(1600,500),"tecnica",340),tag(T('técnica',1),(1600,800),"TÉCNICA",70,WHITE,BLACK),
      line(T('começou'),(760,500),(1380,500),WHITE,10,.9,head=True),text(T('começou'),(1070,430),"1º ➜ 2º",60,WHITE,anchor="mm"),
      text(T('primeiro'),(560,1040),"COMEÇOU PRIMEIRO",54,WHITE,anchor="mm"),
    ])
    C1=Page(11.9,16.0,"NÍVEL DE DESENVOLVIMENTO",[
      *[rect(T('nível',0,-1.2+.35*i),(300+i*420,900-i*170,700+i*420,1100),fill=BLUE,fa=.9,line=WHITE,w=5,dur=.5) for i in range(4)],
      tag(T('nível'),(1080,300),"CHEGA UM CERTO NÍVEL DE DESENVOLVIMENTO",54,WHITE,BLACK),
      ring(T('desenvolvimento'),(1620,560),170,1.5),
    ])
    def merge(d,im,p,t):
        age=max(0,t-T('integre')); k=ease(age/1.4)
        for name,x0 in (("tijolo",420),("tecnica",1740)):
            x=x0+(1080-x0)*k*0.78; ic=icon_img(name,300); im.paste(ic,(int(x-150),int(560-150)),ic.split()[3])
        if k>0.95:
            r=170+20*math.sin(t*8); d.ellipse((1080-r,560-r,1080+r,560+r),outline=col(GRN,1),width=10)
    C2=Page(16.0,19.3,"INTEGRAR A TÉCNICA",[
      custom(T('integre'),0.01,merge),
      tag(T('integre',0,.6),(1080,960),"TÉCNICA + EMPIRISMO",64,WHITE,BLACK),
      text(T('integre'),(420,760),"EMPIRISMO",56,WHITE,anchor="mm"),text(T('integre'),(1740,760),"TÉCNICA",56,WHITE,anchor="mm"),
    ])
    def compass(d,im,p,t):
        cx,cy,R=1080,640,300; d.ellipse((cx-R,cy-R,cx+R,cy+R),outline=col(WHITE,1),width=10,fill=col(DK,.7))
        for i in range(12):
            a=i*math.pi/6; d.line((cx+(R-30)*math.cos(a),cy+(R-30)*math.sin(a),cx+R*math.cos(a),cy+R*math.sin(a)),fill=col(WHITE,1),width=6)
        tk=T('direção'); ang=(t*2.2)%6.28 if t<tk else -math.pi/2+0.05*math.sin(t*9)
        d.polygon([(cx+250*math.cos(ang),cy+250*math.sin(ang)),(cx+30*math.cos(ang+1.6),cy+30*math.sin(ang+1.6)),(cx-120*math.cos(ang),cy-120*math.sin(ang)),(cx+30*math.cos(ang-1.6),cy+30*math.sin(ang-1.6))],fill=col(MAG if t>=tk else WHITE,1))
        d.ellipse((cx-22,cy-22,cx+22,cy+22),fill=col(WHITE,1))
    C3=Page(19.3,25.0,"EVOLUIR E CRESCER COM DIREÇÃO",[
      custom(T('evoluir',0,-.2),0.01,compass),
      tag(T('evoluir'),(420,300),"EVOLUIR",60,WHITE,BLACK),tag(T('crescer'),(1740,300),"CRESCER",60,WHITE,BLACK),
      tag(T('noção'),(420,1000),"MAIS NOÇÃO",60,WHITE,BLACK),tag(T('direção'),(1740,1000),"MAIS DIREÇÃO",60,GRN,WHITE),
      ring(T('direção'),(1080,640),340,1.8),
    ])
    def gauge(d,im,p,t):
        tp=T('profissional'); k=ease((t-tp)/1.6)
        d.rounded_rectangle((300,600,1860,700),30,outline=col(WHITE,1),width=8,fill=col(DK,.7))
        d.rounded_rectangle((310,610,310+1540*k,690),24,fill=col(GRN,1))
        x=310+1540*k; d.polygon([(x,590),(x-26,545),(x+26,545)],fill=col(MAG,1))
    C4=Page(25.0,28.8,"MAIS PROFISSIONAL NA TÉCNICA",[
      text(T("seja"),(300,440),"EMPÍRICO",60,WHITE),text(T("seja"),(1860,440),"PROFISSIONAL",60,GRN,anchor="ra"),
      custom(T('profissional'),0.01,gauge),
      icon(T('utilização'),(1080,880),"tecnica",260),tag(T('técnica',1) if False else T('utilização'),(1080,1080),"USO DA TÉCNICA",56,WHITE,BLACK),
    ])
    D=Page(28.8,33.5,"PLANO DIRETOR",[
      icon(T('plano'),(560,520),"mapa",360),tag(T('diretor'),(560,820),"PLANO DIRETOR",66,WHITE,BLACK),ring(T('diretor'),(560,520),250,1.6),
      line(T('implementar'),(780,520),(1260,520),WHITE,10,.8,head=True),text(T('técnica',3,.0),(1080,430),"TÉCNICA",56,ICE,anchor="mm"),
      icon(T('mobilidade'),(1560,330),"via",240),tag(T('mobilidade'),(1560,520),"MOBILIDADE",58,WHITE,BLACK),
      icon(T('crescimento',1),(1560,740),"cresc",240),tag(T('crescimento',1),(1560,930),"CRESCIMENTO",58,WHITE,BLACK),
    ])
    return Scene([A,B,C1,C2,C3,C4,D])
def U(e,t): e.until=t; return e
def r03(T):
    LOT=(1120,170,1480,890); NB=(760,170,1120,890); STRIP=(1120,780,1480,890)
    HX=(1120,330,1440,620); HN=(780,330,1020,620)
    t10=T('10x20',0); t10b=T('10x20',1); tj=T('janelas',0); tp=T('permeável',0); tf=T('caminhão',0)
    tcut=tj-.3
    def street(t0): return [rect(t0,(600,895,1940,1005),fill=LB,fa=.25,line=LB,w=5,dur=.6),text(t0+.2,(1900,950),"RUA",44,WHITE,anchor="rm")]
    def chip(t0,x,l1,l2):
        def fn(d,im,p,t):
            f1=I.AN(36); f2=I.AN(56); w=max(f1.getlength(l1),f2.getlength(l2))+60; x0=x-w/2; y0=1040+(1-p)*30
            d.rounded_rectangle((x0,y0,x0+w,y0+140),24,fill=col(WHITE,p)); d.text((x,y0+10),l1,font=f1,fill=col(BLACK,p),anchor="ma"); d.text((x,y0+60),l2,font=f2,fill=col(MAG,p),anchor="ma")
        return El(t0,.5,fn)
    def truck(d,im,p,t):
        prog=min(1,max(0,(t-tf+.2)/1.8)); x=-460+(1000-(-460))*ease(prog); truck_top(d,x,950)
        if prog>=1:
            d.line((1405,895,1405,820),fill=col(WHITE,1),width=10); d.polygon([(1405,780),(1375,830),(1435,830)],fill=col(WHITE,1))
    def pulse_strip(d,im,p,t):
        age=t-tp
        if 0<=age<=3.2: d.rectangle(STRIP,outline=col(WHITE,.4+.6*(0.5+0.5*math.sin(age*8))),width=10)
    world=[
      custom(T('lote'),0.01,lambda dd,im,p,t:(grass(dd,LOT,min(1,(t-T('lote'))/.8),True,3),dd.rectangle(LOT,outline=col(WHITE,1),width=8))),
      custom(T('lote')+.2,0.01,lambda dd,im,p,t:asphalt(dd,(600,895,1940,1005),t,min(1,(t-T('lote')-.2)/.5))),text(T('lote')+.3,(1880,950),'RUA',44,WHITE,anchor='rm'),
      U(line(t10,(1120,120),(1480,120),WHITE,8,.6),tcut),U(text(t10+.3,(1300,62),"10 m (FRENTE)",64,WHITE,anchor="mm"),tcut),
      U(line(t10+.1,(1540,170),(1540,890),WHITE,8,.6),tcut),U(text(t10+.5,(1650,530),"20 m",84,WHITE,anchor="mm"),tcut),
      U(ring(t10,(1300,62),150,1.6),tcut),
      U(text(T('previ'),(1300,520),"200 m²",100,WHITE,anchor="mm"),t10b+.1),
      custom(t10b+.2,0.01,lambda dd,im,p,t:house_top(dd,HX,(205,210,222),min(1,(t-t10b-.2)/.7),'CASA')),
      rect(t10b+1.3,(HX[0]+20,HX[1]-60,HX[2]-20,HX[1]),fill=WHITE,fa=.4,line=WHITE,w=5,dur=.6),text(t10b+1.6,(1280,HX[1]-30),"2º PAV.",38,WHITE,anchor="mm"),
      custom(T('terreno',0),0.01,lambda dd,im,p,t:(grass(dd,STRIP,min(1,(t-T('terreno',0))/.6),False,7),[tree(dd,1160+i*90,835,40,min(1,(t-T('terreno',0)-.3-i*.1)/.3)) for i in range(4) if t>T('terreno',0)+.3+i*.1])),
      custom(tp,0.01,pulse_strip),tag(tp+.4,(1730,835),"PARCELA PERMEÁVEL",44,WHITE,BLACK),
      drops(tp+.5,1140,1460,640,780,6),
      *[line(tp+1.0+i*.15,(1160+i*70,700),(1160+i*70,775),GRN,8,.5,head=True) for i in range(5)],
      rect(tj,NB,fill=LB,fa=.15,line=LB,w=6,dur=.8),text(tj+.3,(940,225),"VIZINHO",50,LB,anchor="mm"),
      custom(tj+.2,0.01,lambda dd,im,p,t:house_top(dd,HN,(150,175,215),min(1,(t-tj-.2)/.7),'CASA',I.AN(50))),
      custom(T('casa',0),0.01,lambda dd,im,p,t:(window_v(dd,1120,380,450,1,RED),window_v(dd,1120,490,560,1,RED))),
      ring(T('casa',0,.3),(1120,470),120,2.6,RED),
      line(T('casa',0,.4),(1100,415),(1030,415),RED,10,.6,head=True),line(T('casa',0,.5),(1100,525),(1030,525),RED,10,.6,head=True),
      U(tag(T('outro'),(1000,830),"JANELA PARA O VIZINHO",42,WHITE,BLACK),tf-.2),
      custom(T('fossa',0),0.01,lambda dd,im,p,t:manhole(dd,1405,735,46,(150,152,160),min(1,(t-T('fossa',0))/.4))),ring(T('fossa',0),(1405,735),100,1.8),tag(T('fossa',0,.1),(1405,668),"FOSSA",38,WHITE,BLACK),
      custom(T('terreno',1),0.01,lambda dd,im,p,t:manhole(dd,835,735,46,(150,152,160),min(1,(t-T('terreno',1))/.4))),tag(T('terreno',1),(835,668),"FOSSA",34,LB,BLACK),
      U(text(T('terreno',1,.7),(1120,735),"?",110,WHITE,anchor="mm"),tp-.1),
      U(custom(T('100',0,-.2),0.01,lambda dd,im,p,t:dd.rectangle(LOT,outline=col(RED,.4+.6*(0.5+0.5*math.sin(t*9))),width=12)),tp-.2),
      U(text(T('100'),(1700,300),"100%",120,WHITE,anchor="mm"),tp-.1),U(line(T('dele'),(1560,230),(1860,370),RED,16,.5),tp-.1),
      U(tag(T('vale'),(1720,430),"VALE O TODO?",50,WHITE,BLACK),tp-.1),
      custom(tf-.3,0.01,truck),tag(tf+1.0,(1700,800),"CAMINHÃO DE FOSSA",38,WHITE,BLACK),
      icon(T('tipo',0),(1520,200),"fossa",120),icon(T('tipo',0,.15),(1660,200),"fossa",120),icon(T('tipo',0,.3),(1800,200),"fossa",120),
      text(T('tipo',0,.5),(1660,90),"QUAL TIPO DE FOSSA?",50,WHITE,anchor="mm"),
    ]
    hud=[
      chip(t10b+.6,770,"TAXA DE OCUPAÇÃO (EXEMPLO)","120 ÷ 200 = 60%"),
      chip(t10b+1.9,1235,"COEF. DE APROVEITAMENTO","240 ÷ 200 = 1,2"),
      chip(T('terreno',0,.4),1700,"TAXA DE PERMEABILIDADE","40 ÷ 200 = 20%"),
    ]
    cam=[(0,1.3,1300,300),(tj-.4,1.3,1300,300),(tj+.8,1.0,1300,560),(tf+.5,1.0,1300,560)]
    return Scene([CamPage(3.2,40.4,"LOTE 10x20",world,hud,cam)])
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
      rect(T('caminhão'),(700,580,1250,740),fill=RED,fa=.95,line=WHITE,w=6,dur=.6),text(T('caminhão'),(975,660),"CAMINHÃO DESCARREGANDO",44,WHITE,anchor="mm"),
      ring(T('impossível'),(975,660),340,2.4,RED),tag(T('impossível'),(1080,1100),"TRÂNSITO IMPOSSÍVEL",66,WHITE,BLACK),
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
    L1=(760,170,1120,890); L2=(1120,170,1480,890); FOS=(1000,760,1090,830); POC=(1150,760,1240,830)
    def lots(t0,dur=.5):
        return [rect(t0,L1,fill=DK,fa=.8,line=WHITE,w=8,dur=dur),rect(t0,L2,fill=DK,fa=.8,line=WHITE,w=8,dur=dur),
                rect(t0,(600,895,1640,1005),fill=LB,fa=.25,line=LB,w=5,dur=dur),text(t0+.2,(1300,950),"RUA",44,WHITE,anchor="mm"),
                text(t0+.2,(940,225),"LOTE 1",46,LB,anchor="mm"),text(t0+.2,(1300,225),"LOTE 2",46,LB,anchor="mm"),
                text(t0+.3,(700,530),"20 m",60,LB,anchor="mm"),text(t0+.3,(940,130),"10 m",50,LB,anchor="mm")]
    def static(): return lots(0,.1)
    A=Page(0.2,5.2,"FOSSA × NORMA NBR",[
      *lots(T('fossa',0),.6),
      rect(T('fossa',0,.5),FOS,fill=LB,fa=.9,line=WHITE,w=5,dur=.4),tag(T('fossa',0,.5),(1045,725),"FOSSA",38,WHITE,BLACK),ring(T('frente'),(1045,795),110,1.6),
      icon(T('norma'),(1780,480),"norma",260),tag(T('NBR'),(1780,720),"NBR 17076:2024",46,WHITE,BLACK),ring(T('NBR'),(1780,480),190,2.0),
    ])
    B=Page(5.2,14.2,"15 METROS DE DISTÂNCIA",[
      *static(),rect(0,FOS,fill=LB,fa=.9,line=WHITE,w=5,dur=.1),tag(0,(930,725),"FOSSA",38,WHITE,BLACK),
      custom(T('15',0),1.0,lambda d,im,p,t:d.ellipse((1045-540*p,795-540*p,1045+540*p,795+540*p),outline=col(GRN,1),width=10)),
      tag(T('metros',0,.2),(1800,170),"MÍNIMO 15 m (NBR 17076)",44,WHITE,BLACK),
      icon(T('poço',0),(1195,795),"poco",100),tag(T('poço',0),(1380,720),"POÇO / CAIXA D'ÁGUA",36,WHITE,BLACK),
    ])
    C=Page(14.2,24.0,"FOSSA AO LADO DO POÇO",[
      *static(),rect(0,FOS,fill=LB,fa=.9,line=WHITE,w=5,dur=.1),
      icon(T('poço',1),(1195,795),"poco",100),tag(T('poço',1),(1400,720),"MEU POÇO",38,WHITE,BLACK),
      tag(T('fossa',1),(900,720),"FOSSA DO VIZINHO",38,WHITE,BLACK),
      line(T('Não'),(1095,880),(1145,880),RED,10,.4,head=True),line(T('Não'),(1145,880),(1095,880),RED,10,.4,head=True),
      tag(T('Não',0,.2),(1800,170),"MENOS DE 15 m",56,WHITE,BLACK),
      ring(T('prejudicando'),(1120,795),150,2.4,RED),
      tag(T('10x20',0),(1850,640),"LOTE 10x20: NÃO CABE",42,WHITE,BLACK),
    ])
    D=Page(24.0,27.3,"APROVAÇÃO E REGULARIZAÇÃO",[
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
      line(T('torre'),(1480,380),(1100,640),RED,10,.8,head=True),ring(T('torre'),(1700,520),300,2.0,RED),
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
      line(T('influenciar'),(1180,1060),(500,1060),RED,12,.9,head=True),ring(T('influenciar'),(500,860),170,2.4,RED),
      tag(T('casa',1),(500,700),"A CASA SOFRE",58,WHITE,BLACK),
    ])
    C=Page(33.0,40.8,"QUEM RESOLVE? / CIDADE DESORDENADA",[
      text(T('responsável',0,-.3),(1080,300),"QUEM RESOLVE?",160,WHITE,anchor="mm"),icon(T('somos'),(1080,640),"pop",260),tag(T('somos'),(1080,880),"SOMOS NÓS",64,WHITE,BLACK),
      *[line(T('desordenadamente',0,.1*i),(1080,1030),(1080+dx,1030+dy),WHITE,10,.5,head=True) for i,(dx,dy) in enumerate(((-700,-60),(700,-60),(-460,80),(460,80)))],
      tag(T('desordenadamente'),(1080,1130),"CIDADE CRESCENDO SEM ORDEM",56,WHITE,BLACK),
    ])
    return Scene([A,B,B2,C])
SCENES={"r01_crescimento":r01,"r02_tecnica":r02,"r03_lote10x20":r03,"r04_zoneamento":r04,"r05_industria":r05,"r06_fossa_poco":r06,"r07_torres":r07}

def r00(T):
    def badge(d,im,p,t):
        t0=0.2; k=ease((t-t0)/.6); 
        if k<=0: return
        x0=480-int((1-k)*900); d.rounded_rectangle((x0,330,x0+1200,830),50,fill=col(DK,.95),outline=col(WHITE,1),width=8)
        ic=icon_img("tecnica",260); im.paste(ic,(x0+50,480),ic.split()[3])
        f1=I.AN(100); f2=I.AN(60); f3=I.MO(23,800)
        d.text((x0+340,380),"OLÁ, EU SOU",font=I.AN(52),fill=col(MAG,1)); d.text((x0+340,440),"ROGÉRIO OTÁVIO",font=f1,fill=col(WHITE,1)); d.text((x0+340,570),"ENGENHEIRO CIVIL",font=f2,fill=col(GRN,1))
        d.text((x0+340,655),"SETOR DE PROJETOS",font=f2,fill=col(WHITE,1)); d.text((x0+340,745),"SECRETARIA MUNICIPAL DE INFRAESTRUTURA E URBANISMO",font=f3,fill=col(LB,1))
    A=Page(0.4,T('peço',0,-.5),"APRESENTAÇÃO",[custom(0.2,0.01,badge),ring(T('projetos'),(1500,480),260,2.0)])
    def tl(d,im,p,t):
        t0=T('dez'); k=ease((t-t0+1.5)/2.0)
        d.line((560,700,560+1040*k,700),fill=col(WHITE,1),width=12)
        for i,(lab,xx) in enumerate((("HOJE",560),("5 ANOS",1080),("10 ANOS",1600))):
            if k>=(xx-560)/1040-0.02: d.ellipse((xx-34,666,xx+34,734),fill=col(GRN if i==2 else MAG,1)); d.text((xx,800),lab,font=I.AN(78),fill=col(WHITE,1),anchor="mm")
    B=Page(T('dez',0,-1.6),T('dez',0,3.2),"PLANO PARA OS PRÓXIMOS 10 ANOS",[custom(T('dez',0,-1.6),0.01,tl),tag(T('dez'),(1080,420),"ESCRITO PELOS TÉCNICOS",64,WHITE,BLACK)])
    return Scene([A,B])
SCENES["r00_apresentacao"]=r00

import r02new
SCENES['r02_tecnica']=r02new.r02

import r08new
SCENES['r08_resumo']=r08new.r08

import r06new
SCENES['r06_fossa_poco']=r06new.r06

import r04new
SCENES['r04_zoneamento']=r04new.r04
