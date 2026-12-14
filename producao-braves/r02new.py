import math
from art import *
from scenes import *
import illust as I
def r02(T):
    def A_(): 
        def fn(d,im,p,t):
            skyline(d,160,2000,1090,t,T('crescimento',0,-.2),maxh=560); crane(d,1700,1090,380)
            tb=T('técnica',0,-.3)
            if t>=tb:
                k=ease((t-tb)/.6); blueprint(d,760-(1-k)*900+0,300,640,420,alpha=k)
            tx=T('ignorar')
            if t>=tx:
                k=ease((t-tx)/.35); d.line((760,300,1400+0,720),fill=A(RED,k),width=int(26*k)); d.line((1400,300,760,720),fill=A(RED,k),width=int(26*k))
        return custom(0,0.01,fn)
    PA=Page(1.6,6.5,"CRESCIMENTO SEM TÉCNICA",[A_(),text(T('crescimento'),(1080,185),"CIDADE CRESCENDO",70,WHITE,anchor="mm") if False else tag(T('crescimento'),(1080,1150),"CIDADE CRESCENDO",52,WHITE,BLACK),tag(T('ignorar'),(1080,790),"NÃO PODE IGNORAR A TÉCNICA",56,WHITE,BLACK)])
    def B_():
        def fn(d,im,p,t):
            t0=T('empirismo',0); n=int(max(0,(t-t0))*7)
            d.line((140,1100,2020,1100),fill=A(LB,1),width=8)
            bricks(d,330,1096,6,6,bw=110,bh=50,n=n)
            person(d,200,1096,1.15,t,"stack")
            tt=T('técnica',1,-.2)
            if t>=tt:
                k=ease((t-tt)/.6); blueprint(d,1280+(1-k)*500,420,560,380,alpha=k)
                d.line((1000,700,1230,620),fill=A(MAG,k),width=12); d.polygon([(1240,616),(1190,596),(1196,650)],fill=A(MAG,k))
        return custom(0,0.01,fn)
    PB=Page(6.5,12.0,"EMPIRISMO → TÉCNICA",[B_(),tag(T('empirismo',0),(560,330),"1º EMPIRISMO",58,WHITE,BLACK),tag(T('importante'),(760,470),"MUITO IMPORTANTE",50,GRN,WHITE),tag(T('técnica',1,-.2),(1560,330),"2º TÉCNICA",58,WHITE,BLACK)])
    def C1_():
        def fn(d,im,p,t):
            t0=T('nível',0,-.9); steps=5
            for i in range(steps):
                k=ease((t-t0-i*.25)/.4)
                if k<=0: continue
                x0=260+i*340; h=(i+1)*150*k; d.rectangle((x0,1100-h,x0+340,1100),fill=A((34,78,150),1),outline=A(WHITE,1),width=6)
            tp=T('nível',0,-.4); prog=min(1,max(0,(t-tp)/(T('desenvolvimento')-tp+.8)))
            sx=260+170+prog*(4*340); si=min(4,int(prog*5)); sy=1100-(si+1)*150
            person(d,sx,sy,1.1,t,"walk")
            if prog>=.97: flag(d,1900,1100-5*150,170); 
        return custom(0,0.01,fn)
    PC1=Page(11.9,16.0,"NÍVEL DE DESENVOLVIMENTO",[C1_(),tag(T('nível'),(1080,310),"CHEGOU A UM CERTO NÍVEL",56,WHITE,BLACK)])
    def C2_():
        def fn(d,im,p,t):
            ti=T('integre'); k=ease((t-ti+.6)/1.4)
            xa=160+(620-160)*k; xb=1700-(1700-1080)*k
            puzzle(d,xa,420,460,300,BLUE,"r"); puzzle(d,xb,420,460,300,WHITE,"l")
            ic=icon_img("tijolo",150); im.paste(ic,(int(xa+120),495),ic.split()[3]); ic2=icon_img("tecnica",150); im.paste(ic2,(int(xb+190),495),ic2.split()[3])
            if k>=.98:
                fl=min(1,(t-ti-.8)/.3); r=300+80*fl; d.ellipse((1080-r,570-r,1080+r,570+r),outline=A(GRN,1),width=12)
        return custom(0,0.01,fn)
    PC2=Page(16.0,19.3,"INTEGRAR",[C2_(),tag(T('integre',0,-.4),(560,880),"EMPIRISMO",56,WHITE,BLACK),tag(T('integre',0,-.4),(1600,880),"TÉCNICA",56,WHITE,BLACK),tag(T('integre',0,.9),(1080,1030),"TÉCNICA + EXPERIÊNCIA",58,GRN,WHITE)])
    def C3_():
        def fn(d,im,p,t):
            hz=420
            d.polygon([(900,hz),(1260,hz),(1900,1150),(260,1150)],fill=A((40,44,60),1),outline=A(WHITE,1))
            off=(t*260)%160
            for i in range(8):
                yy=hz+ (i*160+off)*(730/1280)*1.0; w=6+yy*0.04; d.rectangle((1080-w/2,yy,1080+w/2,yy+40+yy*0.05),fill=A(WHITE,1))
            flag(d,1080,hz+8,150,1,GRN)
            te=T('evoluir'); tc=T('crescer'); td=T('direção')
            pos=ease((t-te)/ (td-te+.8)); py=1100-pos*600; ps=1.0-pos*.55
            d.ellipse((1080-40*ps,py-20*ps,1080+40*ps,py+20*ps),fill=A((0,0,0),.4)); d.polygon([(1080,py),(1080-34*ps,py-80*ps),(1080+34*ps,py-80*ps)],fill=A(MAG,1)); d.ellipse((1080-34*ps,py-130*ps,1080+34*ps,py-62*ps),fill=A(MAG,1),outline=A(WHITE,1),width=5)
            cx,cy,R=1800,330,150; d.ellipse((cx-R,cy-R,cx+R,cy+R),outline=A(WHITE,1),width=8,fill=A(DK,.8)); ang=-math.pi/2+(0.0 if t>=td else t*3)
            d.polygon([(cx+120*math.cos(ang),cy+120*math.sin(ang)),(cx+18*math.cos(ang+1.6),cy+18*math.sin(ang+1.6)),(cx-60*math.cos(ang),cy-60*math.sin(ang)),(cx+18*math.cos(ang-1.6),cy+18*math.sin(ang-1.6))],fill=A(MAG if t>=td else WHITE,1))
        return custom(0,0.01,fn)
    PC3=Page(19.3,25.0,"EVOLUIR E CRESCER COM DIREÇÃO",[C3_(),tag(T('evoluir'),(500,1000),"EVOLUIR",58,WHITE,BLACK),tag(T('crescer'),(500,860),"CRESCER",58,WHITE,BLACK),tag(T('noção'),(500,720),"MAIS NOÇÃO",58,WHITE,BLACK),tag(T('direção'),(1800,560),"MAIS DIREÇÃO",56,GRN,WHITE)])
    def C4_():
        def fn(d,im,p,t):
            tp=T('profissional'); k=ease((t-tp+.4)/.7); hardhat(d,1080,560,1.35*k if k>0 else 0.01,alpha=min(1,k))
            for i in range(5):
                ks=ease((t-tp-.5-i*.25)/.3); star(d,560+i*260,980,70,(255,196,0) if ks>0 else (60,90,140)) if True else None
                if ks>0: star(d,560+i*260,980,70+10*(1-ks),(255,196,0))
        return custom(0,0.01,fn)
    PC4=Page(25.0,28.8,"MAIS PROFISSIONAL",[C4_(),tag(T('profissional'),(1080,1130),"PROFISSIONAL NA TÉCNICA",56,GRN,WHITE)])
    def D_():
        def fn(d,im,p,t):
            t0=T('plano',0,-.2)
            d.rectangle((140,330,2020,1130),fill=A((22,50,92),1),outline=A(WHITE,1),width=6)
            for x in (560,1080,1560): d.rectangle((x,330,x+90,1130),fill=A((60,66,84),1))
            for y in (560,860): d.rectangle((140,y,2020,y+90),fill=A((60,66,84),1))
            for x in (560,1080,1560): d.line((x+45,330,x+45,1130),fill=A(WHITE,.6),width=4)
            tm=T('mobilidade'); cxp=(t-tm)*340; 
            if t>=tm-.3: car(d,(160+max(0,cxp))%2000,610,1.0,MAG)
            tc=T('crescimento',1)
            skyline(d,160,540,560,t,tc,seed=9,maxh=190) if t>=tc else None
            skyline(d,1590,2000,860,t,tc+.3,seed=4,maxh=160) if t>=tc else None
            ik=ease((t-t0)/.5); 
        return custom(0,0.01,fn)
    PD=Page(28.8,33.5,"PLANO DIRETOR",[D_(),icon(T('plano'),(200,250),"mapa",150),tag(T('diretor'),(560,250),"PLANO DIRETOR",58,WHITE,BLACK),tag(T('mobilidade'),(1100,250),"MOBILIDADE",52,WHITE,BLACK),tag(T('crescimento',1),(1700,250),"CRESCIMENTO",52,WHITE,BLACK)])
    return Scene([PA,PB,PC1,PC2,PC3,PC4,PD])
