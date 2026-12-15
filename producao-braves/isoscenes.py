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
        kr=ease((t-tr)/.6); ki=ease((t-ti)/.6); kc=ease((t-tc)/.6)
        if kr>0: I_.tile(d,0,0,12,20,(30,120,80,int(255*kr)),0.03,(255,255,255,255),4)
        if ki>0: I_.tile(d,16,0,30,9,(110,116,134,int(255*ki)),0.03,(255,255,255,255),4)
        if kc>0: I_.tile(d,16,11,30,20,(236,170,40,int(255*kc)),0.03,(255,255,255,255),4)
        items=[]
        if kr>0:
            for i in range(3):
                for j in range(3): items.append((i*4+j*4, 'h',(1+i*3.8,1.2+j*6.2,3.4+i*3.8,3.4+j*6.2)))
            for (x,y) in ((11,1),(11,8),(11,15)): items.append((x+y,'t',(x,y)))
        if ki>0: items+= [(16+1.5+ 4,'f',(17,1,23,6)),(25,'f',(24.5,2.5,29,8))]
        if kc>0: items+= [(16+13+2,'b',(17.5,12,20.5,15,5.5)),(24+16+1,'b',(21.5,16,24.5,19,8.5)),(40,'b',(26,12,29,15,4.5))]
        items.sort(key=lambda a:a[0]+ (a[2][0]+a[2][1] if a[1] in 'hfb' else 0)*.001)
        for _,kind,g in sorted(items,key=lambda a:(a[2][0]+a[2][2]*0 if len(a[2])>2 else a[2][0])+(a[2][1])):
            if kind=='h': I_.house(d,*g,k=kr)
            elif kind=='t': I_.tree(d,*g,k=kr)
            elif kind=='f': I_.factory(d,*g,k=ki,t=t)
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
    return L
