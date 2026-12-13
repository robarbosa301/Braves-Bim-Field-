import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
import illust as I
B="/tmp/claude-0/-home-user-Braves-Bim-Field-/3f640666-8982-5ee9-9c23-19b2a7448cf6/scratchpad/edit-ia-pro/"
PH="/root/.claude/uploads/3f640666-8982-5ee9-9c23-19b2a7448cf6/d018c449-image.jpg"
W,H=1080,1920; NAVY=(5,20,48); WHITE=(255,255,255); MAG=(236,0,140); GRN=(34,197,94); BLUE=(0,102,204)
def make(title,sub,out,tag=None):
    ph=Image.open(PH).convert("RGB"); ph=ph.resize((1440,1920),Image.LANCZOS).crop((180,0,1260,1920)).convert("RGBA")
    g=np.zeros((H,W,4),np.uint8); g[...,:3]=NAVY
    y=np.arange(H)[:,None]; a=np.clip(np.maximum((520-y)/520,(y-1150)/700),0,1)**1.2*235+20
    g[...,3]=a.astype(np.uint8).repeat(W,1); ph.alpha_composite(Image.fromarray(g)); d=ImageDraw.Draw(ph)
    k=2; box=Image.new("RGBA",(W*k,330*k),(0,0,0,0)); bd=ImageDraw.Draw(box)
    f=I.AN(190*k)
    while f.getlength(title)>900*k: f=I.AN(f.size-6)
    bd.rounded_rectangle((60*k,30*k,1020*k,200*k),34*k,fill=NAVY+(255,)); bd.rounded_rectangle((60*k,10*k,1020*k,180*k),34*k,fill=WHITE+(255,))
    w=bd.textlength(title,font=f); bd.text(((W*k-w)/2,95*k),title,font=f,fill=NAVY+(255,),anchor="lm")
    f2=I.AN(70*k)
    while f2.getlength(sub)>880*k: f2=I.AN(f2.size-3)
    w2=bd.textlength(sub,font=f2); x0=(W*k-w2)/2-40*k
    bd.rounded_rectangle((x0,216*k,x0+w2+80*k,316*k),26*k,fill=MAG+(255,)); bd.text(((W*k-w2)/2,266*k),sub,font=f2,fill=WHITE+(255,),anchor="lm")
    ph.alpha_composite(box.resize((W,330),Image.LANCZOS),(0,300))
    plate=Image.new("RGBA",(W*k,230*k),(0,0,0,0)); pd=ImageDraw.Draw(plate)
    pd.rounded_rectangle((70*k,10*k,1010*k,220*k),34*k,fill=NAVY+(245,),outline=BLUE+(255,),width=6*k)
    fn=I.AN(104*k); pd.text((W*k/2,62*k),"ROGÉRIO OTÁVIO",font=fn,fill=WHITE+(255,),anchor="mm")
    pd.text((W*k/2,132*k),"ENGENHEIRO CIVIL · SETOR DE PROJETOS",font=I.AN(50*k),fill=GRN+(255,),anchor="mm")
    t3="SEMIU · SECRETARIA MUNICIPAL DE INFRAESTRUTURA E URBANISMO"; f3=I.MO(26*k,800)
    while f3.getlength(t3)>860*k: f3=I.MO(f3.size-1,800)
    pd.text((W*k/2,184*k),t3,font=f3,fill=(160,196,238,255),anchor="mm")
    ph.alpha_composite(plate.resize((W,230),Image.LANCZOS),(0,1330))
    br=Image.open("brasao.png").convert("RGBA"); bh=130; bw=int(br.width*bh/br.height); br=br.resize((bw,bh),Image.LANCZOS)
    blue=Image.new("RGBA",br.size,(0,86,166,255)); blue.putalpha(br.getchannel("A"))
    pan=Image.new("RGBA",(bw+56,bh+30),(0,0,0,0)); ImageDraw.Draw(pan).rounded_rectangle((0,0,bw+55,bh+29),24,fill=WHITE+(255,)); pan.alpha_composite(blue,(28,15))
    ph.alpha_composite(pan,((W-pan.width)//2,1620))
    ic=Image.open(B+"logos/icon_white.png").convert("RGBA"); ic=ic.resize((int(ic.width*76/ic.height),76),Image.LANCZOS); ph.alpha_composite(ic,(W-ic.width-40,H-76-40))
    ph.convert("RGB").save(out)
if __name__=="__main__": make("QUEM SOU EU","PLANO DIRETOR DE SÃO MIGUEL DO GUAMÁ","Capa_r00_apresentacao.png")
