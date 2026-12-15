import math
from art import *
from scenes import *
import illust as I
def r08(T):
    def popA(d,im,p,t):
        t0=T('populacional',0,-.3)
        d.line((520,1020,1640,1020),fill=A(WHITE,1),width=8)
        for i,h in enumerate((130,210,300,400)):
            k=bk((t-t0-i*.3)/.6)
            if k>0:
                x0=560+i*260; d.rectangle((x0,1020-h*k,x0+190,1020),fill=A(GRN if i==3 else (34,78,150),1),outline=A(WHITE,1),width=5)
        tp=T('pessoas'); k=ease((t-tp+.3)/.5)
        for i in range(8):
            ks=ease((t-tp-i*.12)/.3)
            if ks>0: person(d,600+i*135+ (1-ks)*(-400),620,0.45*ks,t,"walk" if ks<.98 else "stand",True,[GRN,MAG,BLUE,WHITE][i%4])
    A_=Page(0.1,12.0,"CRESCIMENTO DA CIDADE",[custom(0,0.01,popA),
        counter(T('três'),(1080,270),0,3000,"+{:,.0f}",150,MAG,1.2,anchor="mm"),tag(T('pessoas'),(1080,390),"PESSOAS EM 10 ANOS",58,WHITE,BLACK),
        tag(T('dez'),(1100,1110),"PRÓXIMOS 10 ANOS",50,WHITE,BLACK)])
    def tecB(d,im,p,t):
        tt=T('técnica'); k=ease((t-tt+.8)/.7); kb2=bk((t-tt+.8)/.8); hardhat(d,1080,520-(1-kb2)*420,1.45*max(kb2,.01),alpha=min(1,k))
        kb=ease((t-tt)/.6); 
        if kb>0: blueprint(d,1460-(1-kb)*500,720,420,280,alpha=kb)
        ti=T('ignorar'); 
        if t>=ti: kk=ease((t-ti)/.3); d.line((1460,720,1880,1000),fill=A(RED,kk),width=int(22*kk)); d.line((1880,720,1460,1000),fill=A(RED,kk),width=int(22*kk))
    B_=Page(12.0,14.0,"A TÉCNICA",[custom(0,0.01,tecB),tag(T('ignorar'),(1080,1110),"NÃO DÁ PARA IGNORAR A TÉCNICA",52,WHITE,BLACK),tag(T('crescimento',1),(1080,240),"CRESCIMENTO",54,WHITE,BLACK)])
    def zon(d,im,p,t):
        zs=[((470,260,1050,620),GRN,'residências',"RESIDENCIAL","casa"),((1090,260,1690,620),LB,'indústrias',"INDUSTRIAL","fabrica"),((470,660,1690,1000),(200,170,60),'comercial',"COMERCIAL","obra")]
        for (b,c,w,l,ic) in zs:
            k=ease((t-T(w,0,-.3))/.5)
            if k<=0: continue
            sh=int((1-bk((t-T(w,0,-.3))/.6))*600*(-1 if b[0]<800 else 1))
            d.rectangle((b[0]+sh,b[1],b[2]+sh,b[3]),fill=A(c,.55*k),outline=A(WHITE,k),width=6)
            icn=icon_img(ic,150); im.paste(icn,(int(b[0]+30+sh),int(b[1]+30)),icn.split()[3].point(lambda v:int(v*k)))
        tz=T('zoneamento',1)
        if t>=tz-.2:
            k=ease((t-tz+.2)/.5); d.line((1070,250,1070,640),fill=A(WHITE,k),width=14); d.line((460,640,1700,640),fill=A(WHITE,k),width=14)
    C_=Page(14.0,26.6,"ZONEAMENTO",[custom(0,0.01,zon),tag(T('residências'),(760,690),"RESIDENCIAL",52,WHITE,BLACK),tag(T('indústrias'),(1390,690),"INDUSTRIAL",52,WHITE,BLACK),tag(T('comercial'),(1080,1110),"COMERCIAL",52,WHITE,BLACK)])
    def ind(d,im,p,t):
        for i in range(3):
            k=ease((t-T('setor',0,-.2)-i*.2)/.4)
            if k>0: 
                bx=470+i*150; d.polygon([(bx,560),(bx+60,490),(bx+120,560)],fill=A(GRN,k),outline=A(WHITE,k)); d.rectangle((bx+10,560,bx+110,680),fill=A((20,100,60),k),outline=A(WHITE,k),width=3)
        ks=ease((t-T('serrarias',0,-.3))/.5)
        if ks>0:
            sh2=int((1-bk((t-T('serrarias',0,-.3))/.6))*500)
            d.rectangle((1200+sh2,520,1700+sh2,700),fill=A(LB,ks),outline=A(WHITE,ks),width=5)
            for x in (1260,1400,1540): d.rectangle((x,380,x+60,520),fill=A((120,125,140),ks))
        tc=T('conectar')
        if t>=tc-.2:
            k=ease((t-tc+.2)/.8); d.line((960,610,960+240*k,610),fill=A(RED,1),width=16)
        ta=T('ar')
        if t>=ta-.2:
            for i in range(6):
                ph=((t-ta)*.5+i/6)%1; x=1280+i*90-ph*500; y=380-ph*220; r=30+ph*50; d.ellipse((x-r,y-r,x+r,y+r),fill=A((170,175,190),.6*(1-ph)))
    D_=Page(26.6,35.0,"INDÚSTRIA × BAIRROS",[custom(0,0.01,ind),tag(T('setor',0,-.2),(640,760),"BAIRROS",52,WHITE,BLACK),tag(T('serrarias'),(1450,760),"SERRARIAS",52,WHITE,BLACK),
        tag(T('conectar'),(1080,870),"SE CONECTAM",52,RED,WHITE),tag(T('respira'),(1080,1060),"O AR QUE A GENTE RESPIRA",56,WHITE,BLACK)])
    L1=(780,200,1080,820); L2=(1080,200,1380,820); FOS=(1000,700,1070,760); POC=(1120,700,1190,760)
    def san(d,im,p,t):
        tf=T('fossa',0,-.2); k=ease((t-tf)/.5)
        d.rectangle(L1,fill=A((20,100,60),k),outline=A(WHITE,k),width=8); d.rectangle(L2,fill=A((20,100,60),k),outline=A(WHITE,k),width=8)
        d.rectangle((600,830,1560,930),fill=A((46,48,60),k),outline=A(LB,k),width=4)
        manhole(d,1035,730,34,(150,152,160),k)
        t15=T('15')
        if t>=t15-.2:
            kk=ease((t-t15+.2)/.9); r=500*kk; d.ellipse((1035-r,730-r,1035+r,730+r),outline=A(GRN,1),width=10)
        tp=T('poço',1)
        if t>=tp-.2:
            icn=icon_img("poco",90); im.paste(icn,(1155,685),icn.split()[3])
        tn=T('nbr',0) if False else T('NBR')
        if t>=tn: 
            icn=icon_img("norma",200); im.paste(icn,(560,250),icn.split()[3])
    E_=Page(35.0,49.9,"FOSSA × NORMA NBR",[custom(0,0.01,san),text(T('fossa',0),(930,150),"LOTE 1",44,LB,anchor="mm"),text(T('fossa',0),(1230,150),"LOTE 2",44,LB,anchor="mm"),
        tag(T('NBR'),(660,500),"NORMA NBR",48,WHITE,BLACK),tag(T('metros'),(1500,1000),"MÍNIMO 15 m",56,GRN,WHITE),tag(T('vizinho'),(930,990),"FOSSA DO VIZINHO ≈ MEU POÇO",44,RED,WHITE) if False else tag(T('vizinho'),(1100,1090),"POÇO PERTO DA FOSSA DO VIZINHO",46,RED,WHITE)])
    return Scene([A_,B_,C_,D_,E_])
