import math
from iso import *
from art import *
FOS=Iso(30,1160,330)
ZON=Iso(32,950,250)
def scene_fossa(T,t0=36.2,t1=51.4):
    I_=FOS
    def fn(d,im,p,t):
        k=bk((t-t0)/.8)
        # lotes (2 de 10x20) e rua
        for (xa,xb,c) in ((0,10,(30,104,70,255)),(10,20,(26,92,62,255))): I_.tile(d,xa,0,xb,20,c)
        I_.tile(d,-3,20,23,25,(46,48,60,255))
        for i in range(-2,22,3): I_.tile(d,i,22.3,i+1.6,22.7,(255,255,255,230),0.01,(0,0,0,0),0)
        # casas
        tf=T('fossa',0,-.2); kh=bk((t-t0-.5)/.8)
        I_.house(d,1.5,2.5,8.5,9.5,k=kh)
        I_.house(d,11.5,2.5,18.5,9.5,k=kh,wall=(215,225,240,255))
        # fossa (lote 1, perto da divisa)
        kf=bk((t-tf)/.7); I_.cyl(d,8.6,15,.95,0,.35*max(kf,.01),(150,152,160,255),(110,112,120,255)); 
        if kf>.3:
            sx,sy=I_.P(8.6,15,.4*kf); d.ellipse((sx-8,sy-8,sx+8,sy+8),outline=(90,92,100,255),width=3)
        # norma / 15 m
        t15=T('15')
        if t>=t15-.2:
            rk=ease((t-t15+.2)/1.0); I_.ring(d,8.6,15,15*rk,(34,197,94,255),1.0,10)
        tp=T('poço',1)
        kp=bk((t-tp)/.7)
        if kp>0:
            I_.box(d,10.2,14.0,0,12.2,16.0,0.6*kp,(150,110,70,255),(120,86,54,255),(96,68,42,255)); I_.cyl(d,11.2,15,.9,0.6*kp,0.6*kp+1.0*kp,(120,170,230,255),(60,110,180,255))
            ax,ay=I_.P(8.6,15,1.2); bx,by=I_.P(11.2,15,1.8)
            kk=ease((t-tp-.4)/.5)
            if kk>0:
                d.line((ax,ay,ax+(bx-ax)*kk,ay+(by-ay)*kk),fill=(239,45,66,255),width=10)
        # selo "caixa d'água" / poço rótulos desenhados via tags na Page
    return custom(0,0.01,fn)
def scene_zon(T,t0=14.0):
    I_=ZON
    def fn(d,im,p,t):
        k=ease((t-t0)/.8)
        I_.tile(d,0,0,30,20,(36,40,58,255),0,(255,255,255,120),3)
        # ruas
        I_.tile(d,12,0,16,20,(46,48,60,255),0.02,(120,125,140,255),2); I_.tile(d,16,9,30,11,(46,48,60,255),0.02,(120,125,140,255),2)
        tr=T('residências',0,-.3); ti=T('indústrias',0,-.3); tc=T('comercial',0,-.4)
        # zonas
        kr=ease((t-tr)/.6); ki=ease((t-ti)/.6); kc=ease((t-tc)/.6); kf=bk((t-T('fábricas',0,-.2))/.7)
        if kr>0: I_.tile(d,0,0,12,20,(30,120,80,int(255*kr)),0.03,(255,255,255,255),4)
        if ki>0: I_.tile(d,16,0,30,9,(110,116,134,int(255*ki)),0.03,(255,255,255,255),4)
        if kc>0: I_.tile(d,16,11,30,20,(236,170,40,int(255*kc)),0.03,(255,255,255,255),4)
        items=[]
        if kr>0:
            for i in range(3):
                for j in range(3): items.append((i*4+j*4, 'h',(1+i*3.8,1.2+j*6.2,3.4+i*3.8,3.4+j*6.2)))
            for (x,y) in ((11,1),(11,8),(11,15)): items.append((x+y,'t',(x,y)))
        if ki>0: items+= [(16+1.5+ 4,'f',(17,1,23,6))]
        if kf>0: items+= [(25,'g',(24.5,2.5,29,8))]
        if kc>0: items+= [(16+13+2,'b',(17.5,12,20.5,15,5.5)),(24+16+1,'b',(21.5,16,24.5,19,8.5)),(40,'b',(26,12,29,15,4.5))]
        items.sort(key=lambda a:a[0]+ (a[2][0]+a[2][1] if a[1] in 'hfb' else 0)*.001)
        for _,kind,g in sorted(items,key=lambda a:(a[2][0]+a[2][2]*0 if len(a[2])>2 else a[2][0])+(a[2][1])):
            if kind=='h': I_.house(d,*g,k=kr)
            elif kind=='t': I_.tree(d,*g,k=kr)
            elif kind=='f': I_.factory(d,*g,k=ki,t=t)
            elif kind=='g': I_.factory(d,*g,k=kf,t=t)
            elif kind=='b': I_.tower(d,*g[:4],g[4],k=kc,tint=(196,206,226),t=t)
    return custom(0,0.01,fn)

def labels_fossa(T):
    I_=FOS; L=[]
    p=I_.P(8.6,15,1.2); q=I_.P(11.2,15,1.2)
    L.append(tag(T('fossa',0,.1),(p[0]-190,p[1]+90),"FOSSA",46,WHITE,BLACK))
    L.append(tag(T('poço',1,.1),(q[0]+210,q[1]+95),"POÇO / CAIXA D'ÁGUA",44,WHITE,BLACK))
    L.append(tag(T('NBR'),(1080,230),"ABNT NBR 17076:2024",54,WHITE,BLACK))
    L.append(tag(T('metros',0,.2),(1700,980),"DISTÂNCIA MÍNIMA: 15 m",52,GRN,WHITE))
    L.append(tag(T('vizinho'),(1000,1130),"POÇO A ~2 m DA FOSSA DO VIZINHO",46,RED,WHITE))
    L.append(tag(T('vizinho',0,.3),(1500,1040),"POÇO EM COTA MAIS ALTA QUE A FOSSA",36,GRN,WHITE))
    return L
def labels_zon(T):
    I_=ZON; L=[]
    r=I_.P(6,10,3); i=I_.P(23,4.5,7); c=I_.P(23,15.5,6)
    L.append(tag(T('zoneamento',1,.1),(1000,230),"ZONEAMENTO: CADA ÁREA COM O SEU USO",44,WHITE,BLACK))
    L.append(tag(T('residências'),(r[0]-40,r[1]+250),"RESIDENCIAL",50,WHITE,BLACK))
    L.append(tag(T('indústrias'),(i[0]+40,i[1]+330),"INDUSTRIAL",50,WHITE,BLACK))
    L.append(tag(T('comercial'),(c[0]+120,c[1]+250),"COMERCIAL",50,WHITE,BLACK))
    L.append(tag(T('fábricas',0,.0),(i[0]+170,i[1]+20),"FÁBRICAS",46,WHITE,BLACK))
    return L

MAG_=Iso(34,1050,300)
def carbox(I_,d,x,y,L=3.2,Wd=1.7,col=(236,0,140),k=1.0):
    c=tuple(col); l=tuple(int(v*.85) for v in c)+(255,); r=tuple(int(v*.65) for v in c)+(255,)
    I_.box(d,x,y,0,x+L,y+Wd,.7*k,c+(255,),l,r); 
    if k>.6: I_.box(d,x+.7,y+.12,.7*k,x+L-.7,y+Wd-.12,1.2*k,(190,225,255,255),(160,205,240,255),(120,170,210,255))
def scene_mag(T,t0):
    I_=MAG_
    def fn(d,im,p,t):
        I_.tile(d,0,0,26,5,(30,104,70,255),0); I_.tile(d,0,13,26,18,(30,104,70,255),0)
        I_.tile(d,0,5,26,13,(46,48,60,255),0.01,(150,155,170,255),3)
        for i in range(0,26,4): I_.tile(d,i,8.85,i+2,9.15,(255,255,255,235),0.02,(0,0,0,0),0)
        for (x0,y0,x1,y1) in ((1,1,7,4),(9,1,15,4),(17,1,23,4)): I_.house(d,x0,y0,x1,y1,k=ease((t-t0-.3)/.6),wall=(215,225,240,255))
        for (x0,y0,x1,y1) in ((1,14,7,17),(9,14,15,17),(17,14,23,17)): I_.house(d,x0,y0,x1,y1,k=ease((t-t0-.5)/.6),wall=(228,232,242,255))
        te=T('estacionar',0,-.4); cols=[(60,150,230),(240,240,245),(34,197,94),(255,196,0),(120,120,140),(236,0,140)]
        for i in range(6):
            k=bk((t-te-i*.18)/.5)
            if k>0: carbox(I_,d,1.5+i*4,5.2,k=k,col=cols[i%6]); 
        for i in range(5):
            k=bk((t-te-.2-i*.18)/.5)
            if k>0: carbox(I_,d,2+i*4.2,11.0,k=k,col=cols[(i+2)%6])
        tc=T('caminhão',0)
        if t>=tc-.3:
            kx=ease((t-tc+.3)/1.0); x=-5+kx*14
            I_.box(d,x,9.2,0,x+6.5,11.0,2.2,(235,238,245,255),(220,224,236,255),(170,176,196,255)); I_.box(d,x+6.5,9.4,0,x+8,10.9,1.4,(236,0,140,255),(200,0,120,255),(150,0,100,255))
        ti=T('impossível')
        if t>=ti-.3:
            kk=ease((t-ti+.3)/.6)
            for i in range(4): 
                xx=14.5+i*3.4; carbox(I_,d,xx,9.35+0,k=1.0,col=[(255,196,0),(60,150,230),(240,240,245),(34,197,94)][i])
            sx,sy=I_.P(11.5,10,3.2); d.ellipse((sx-34,sy-34,sx+34,sy+34),fill=(239,45,66,int(255*kk)),outline=(255,255,255,255),width=5); d.line((sx-18,sy,sx+18,sy),fill=(255,255,255,255),width=9)
    return custom(0,0.01,fn)
def labels_mag(T):
    I_=MAG_; L=[]
    L.append(tag(T('Magalhães'),(900,240),"AV. MAGALHÃES BARATA",50,WHITE,BLACK))
    L.append(tag(T('estacionar',0,.1),(1100,1010),"NÃO TEM ONDE ESTACIONAR",50,RED,WHITE))
    L.append(tag(T('caminhão',0,.3),(1180,330),"CAMINHÃO DESCARREGANDO",42,WHITE,BLACK))
    L.append(tag(T('impossível',0,.2),(1100,1110),"TRÂNSITO IMPOSSÍVEL",56,RED,WHITE))
    return L
