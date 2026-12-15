import json, subprocess, math, sys, unicodedata
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import illust as I
import defs as DEFS
from scenes import mk as MK
D="/tmp/claude-0/-home-user-Braves-Bim-Field-/3f640666-8982-5ee9-9c23-19b2a7448cf6/scratchpad/plenaria/"
B="/tmp/claude-0/-home-user-Braves-Bim-Field-/3f640666-8982-5ee9-9c23-19b2a7448cf6/scratchpad/edit-ia-pro/"
V=D+"plenaria.mp4"; W,H,FPS=1080,1920,30; k=2
MAG=(236,0,140); GRN=(34,197,94); NAVY=(5,20,48)
BLACK,GREEN,NEON,SILVER,WHITE=I.BLACK,I.GREEN,I.NEON,I.SILVER,I.WHITE
CARDS={"r01_crescimento":[("pessoas","pop",3.4)],"r02_tecnica":[("empirismo","tec",3.6)],"r03_lote10x20":[("10x20","indices",4.6,1,-0.3),("janelas","lote",5.3,0,0.35),("permeável","tp",4.6,0,-0.1)],
 "r04_zoneamento":[("zoneamento","zona",3.8)],"r05_industria":[("industrial","ind",4.0)],"r06_fossa_poco":[("15","fossa",4.2)],"r07_torres":[("torre","torre",4.0)]}
def norm(s): return unicodedata.normalize('NFKD',s.lower()).encode('ascii','ignore').decode().strip(" ,.?!…-")
def fita(t,sz,maxw):
    f=I.AN(sz)
    while f.getlength(t)>maxw and sz>16: sz-=2; f=I.AN(sz)
    return f
def blend(out,lay,x,y,a=1.0):
    h,w=lay.shape[:2]; y0=max(0,y); y1=min(H,y+h)
    if y1<=y0: return
    r=out[y0:y1,x:x+w].astype(np.float32); l=lay[y0-y:y1-y]; al=l[...,3:4].astype(np.float32)/255*a
    out[y0:y1,x:x+w]=(r*(1-al)+l[...,:3]*al).astype(np.uint8)
def layer_title(t):
    im=Image.new("RGBA",(W*k,230*k),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((70*k,22*k,1010*k,142*k),30*k,fill=(MAG)+(255,)); d.rounded_rectangle((70*k,6*k,1010*k,126*k),30*k,fill=(255,255,255,255))
    f=fita(t,84*k,860*k); w=d.textlength(t,font=f); d.text(((W*k-w)/2,(66*k)-f.size*0.58),t,font=f,fill=NAVY+(255,))
    tg="PLANO DIRETOR DE SÃO MIGUEL DO GUAMÁ"; f2=fita(tg,50*k,820*k); w2=d.textlength(tg,font=f2)
    x0=(W*k-w2)/2-34*k; d.rounded_rectangle((x0,150*k,x0+w2+68*k,214*k),22*k,fill=MAG+(255,)); d.text(((W*k-w2)/2,(182*k)-f2.size*0.58),tg,font=f2,fill=(255,255,255,255))
    return np.array(im.resize((W,230),Image.LANCZOS))
def layer_sectors(secs,active):
    im=Image.new("RGBA",(W*k,230*k),(0,0,0,0)); d=ImageDraw.Draw(im)
    ic=Image.fromarray(I.icon(I.ICON_OF.get(secs[active],"mapa"),200)).resize((190*k,190*k),Image.LANCZOS); im.alpha_composite(ic,(60*k,14*k))
    X0=290*k; MAXW=720*k
    f0=I.MO(26*k,800); d.text((X0,0),"SETORES ABORDADOS",font=f0,fill=NEON+(255,))
    f=I.AN(38*k); pads=22*k; gap=14*k; rows=[[]]; wid=[0]
    for i,s_ in enumerate(secs):
        pw=d.textlength(s_,font=f)+2*pads
        if wid[-1]+pw+(gap if rows[-1] else 0)>MAXW: rows.append([]); wid.append(0)
        wid[-1]+=pw+(gap if rows[-1] else 0); rows[-1].append((i,s_,pw))
    y=44*k
    for r in rows:
        x=X0
        for (i,s_,pw) in r:
            on=(i==active)
            d.rounded_rectangle((x,y,x+pw,y+64*k),22*k,fill=MAG+(255,) if on else (5,20,48,240),outline=(NEON if on else SILVER)+(255,),width=4*k)
            d.text((x+pads,y+8*k),s_,font=f,fill=WHITE+(255,)); x+=pw+gap
        y+=76*k
    return np.array(im.resize((W,230),Image.LANCZOS))
def layer_plate():
    im=Image.new("RGBA",(W*k,170*k),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((90*k,6*k,990*k,162*k),28*k,fill=(5,20,48,244),outline=GREEN+(255,),width=5*k)
    f=fita("ROGÉRIO OTÁVIO",58*k,780*k); w=d.textlength("ROGÉRIO OTÁVIO",font=f); d.text(((W*k-w)/2,10*k),"ROGÉRIO OTÁVIO",font=f,fill=WHITE+(255,))
    f2=I.MO(30*k,800); t2="ENGENHEIRO CIVIL · SETOR DE PROJETOS"; w2=d.textlength(t2,font=f2); d.text(((W*k-w2)/2,78*k),t2,font=f2,fill=GRN+(255,))
    t3="SEMIU · SECRETARIA MUNICIPAL DE INFRAESTRUTURA E URBANISMO"; f3=I.MO(24*k,700)
    while f3.getlength(t3)>840*k: f3=I.MO(f3.size-1,700)
    w3=d.textlength(t3,font=f3); d.text(((W*k-w3)/2,118*k),t3,font=f3,fill=SILVER+(255,))
    return np.array(im.resize((W,170),Image.LANCZOS))
import os
LI=Image.open(B+'logos/icon_white.png').convert('RGBA'); LOGO=np.array(LI.resize((int(LI.width*72/LI.height),72),Image.LANCZOS))   # B discreto no canto
BR_PATH=D+'brasao.png'; AZUL=(0,86,166)
if os.path.exists(BR_PATH):
    BI=Image.open(BR_PATH).convert('RGBA'); hh=112; ww=int(BI.width*hh/BI.height); BI=BI.resize((ww,hh),Image.LANCZOS)
    blue=Image.new('RGBA',BI.size,AZUL+(255,)); blue.putalpha(BI.getchannel('A'))
    pan=Image.new('RGBA',(ww+56,hh+34),(0,0,0,0)); ImageDraw.Draw(pan).rounded_rectangle((0,0,ww+55,hh+33),24,fill=(255,255,255,255)); pan.alpha_composite(blue,(28,17)); BRASAO=np.array(pan)
else: BRASAO=None
CAPF=I.MO(66,800); MAP=I.city_map(W,2400)
def groups(words):
    G=[]; i=0
    while i<len(words):
        n=1
        while i+n<len(words) and n<3 and sum(CAPF.getlength(x['w'].upper()) for x in words[i:i+n+1])+22*n<=900: n+=1
        G.append(words[i:i+n]); i+=n
    return G
SPLIT=set()
CIRC={'r08_resumo'}
BIG={'r03_lote10x20':(955,480,1960),'r00_apresentacao':(955,393,1766)}
for _r in ('r01_crescimento','r02_tecnica','r04_zoneamento','r05_industria','r06_fossa_poco','r07_torres','r08_resumo'): BIG[_r]=(955,None,None)

def layer_title_s(t):
    im=Image.new("RGBA",(W*k,200*k),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((70*k,16*k,1010*k,106*k),26*k,fill=MAG+(255,)); d.rounded_rectangle((70*k,4*k,1010*k,94*k),26*k,fill=(255,255,255,255))
    f=fita(t,66*k,860*k); w=d.textlength(t,font=f); d.text(((W*k-w)/2,(49*k)-f.size*0.58),t,font=f,fill=NAVY+(255,))
    tg="PLANO DIRETOR DE SÃO MIGUEL DO GUAMÁ"; f2=fita(tg,40*k,780*k); w2=d.textlength(tg,font=f2); x0=(W*k-w2)/2-28*k
    d.rounded_rectangle((x0,118*k,x0+w2+56*k,172*k),20*k,fill=MAG+(255,)); d.text(((W*k-w2)/2,(146*k)-f2.size*0.58),tg,font=f2,fill=(255,255,255,255))
    return np.array(im.resize((W,200),Image.LANCZOS))
def layer_chips_s(secs,active):
    im=Image.new("RGBA",(W*k,70*k),(0,0,0,0)); d=ImageDraw.Draw(im); fs=34*k; pads=18*k; gap=10*k
    while True:
        f=I.AN(fs); ws=[d.textlength(s_,font=f)+2*pads for s_ in secs]
        if sum(ws)+gap*(len(ws)-1)<=1020*k or fs<20*k: break
        fs-=2*k
    x=(W*k-(sum(ws)+gap*(len(ws)-1)))/2
    for i,(s_,pw) in enumerate(zip(secs,ws)):
        on=i==active; d.rounded_rectangle((x,4*k,x+pw,64*k),22*k,fill=(MAG+(255,)) if on else (5,20,48,240),outline=((255,255,255) if on else SILVER)+(255,),width=3*k)
        d.text((x+pads,12*k),s_,font=f,fill=WHITE+(255,)); x+=pw+gap
    return np.array(im.resize((W,70),Image.LANCZOS))

_CROP={}
def auto_crop(rid,sc):
    if rid in _CROP: return _CROP[rid]
    import scenes as _S; _amb=_S.ambient; _S.ambient=lambda d,t:None
    xs0,xs1=2160,0
    for pg in sc.pages:
        ts=np.linspace(pg.t_in+0.3,pg.t_out-0.05,9)
        for t in ts:
            a=pg.render(t,full=True).astype(np.int16); b=np.array(pg.base).astype(np.int16)
            diff=(np.abs(a-b).sum(2)>60); diff[:200,:1500]=False; diff[:230,2000:]=False; diff[:,:60]=False; diff[:,2100:]=False
            cols=np.where(diff.sum(0)>0)[0]
            if len(cols): xs0=min(xs0,cols[0]); xs1=max(xs1,cols[-1])
    _S.ambient=_amb
    if xs1<=xs0: xs0,xs1=393,1766
    xs0=max(0,xs0-50); xs1=min(2160,xs1+50); cw=min(1800,max(1373,xs1-xs0)); cx=(xs0+xs1)/2
    x0=int(max(0,min(2160-cw,cx-cw/2))); _CROP[rid]=(x0,x0+cw); return _CROP[rid]
def run(rid,R):
    subs=R['subs']; words=R['words']; TOTAL=subs[-1]['o1']; PLATE=layer_plate(); TITLE=layer_title(R['title'])
    SEC=[layer_sectors(R['sectors'],i) for i in range(len(R['sectors']))]; GR=groups(words)
    TITLE_S=layer_title_s(R['title']); CHIPS_S=[layer_chips_s(R['sectors'],i) for i in range(len(R['sectors']))]
    gstart=[g[0]['s'] for g in GR]; gend=[(GR[i+1][0]['s'] if i+1<len(GR) else g[-1]['e']+0.15) for i,g in enumerate(GR)]
    gend=[min(e,gstart[i]+(g[-1]['e']-g[0]['s'])+0.5) for i,(e,g) in enumerate(zip(gend,GR))]
    cards=[]
    sc=DEFS.SCENES[rid](MK(words)) if rid in DEFS.SCENES else None
    for ent in CARDS.get(rid,[]):
        trig,name,dur=ent[:3]; occ=ent[3] if len(ent)>3 else 0; dl=ent[4] if len(ent)>4 else 0.0
        ts_=[w['s'] for w in words if norm(w['w'])==norm(trig)]
        if len(ts_)>occ: cards.append((max(0.4,ts_[occ]-0.2+dl),dur,I.card(name)))
    def caption(out,t,y=1395):
        if rid in BIG: y=335+BIG[rid][0]+20
        elif rid in SPLIT and sc and sc.at(t) is not None: y=1370
        gi=next((i for i,g in enumerate(GR) if gstart[i]<=t<gend[i]),None)
        if gi is None: return
        g=GR[gi]; sp=22; ws=[CAPF.getlength(x['w'].upper()) for x in g]; tot=sum(ws)+sp*(len(g)-1)
        im=Image.new("RGBA",(W,150),(0,0,0,0)); d=ImageDraw.Draw(im); x=(W-tot)/2
        for j,(wd,wi) in enumerate(zip(g,ws)):
            nxt=g[j+1]['s'] if j+1<len(g) else gend[gi]; on=wd['s']<=t<nxt
            if on: d.rounded_rectangle((x-16,18,x+wi+16,112),24,fill=NEON+(255,))
            d.text((x,26),wd['w'].upper(),font=CAPF,fill=(BLACK if on else WHITE)+(255,),stroke_width=0 if on else 5,stroke_fill=BLACK+(255,)); x+=wi+sp
        blend(out,np.array(im),0,y)
    def secat(t):
        cur=words[0]['sec']
        for w in words:
            if w['s']<=t: cur=w['sec']
            else: break
        return cur
    out_path=D+f"{rid}_v2_semaudio.mp4"
    wr=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","18","-pix_fmt","yuv420p",out_path],stdin=subprocess.PIPE)
    fsz=1080*607*3; n=0
    for pi,c in enumerate(subs):
        n_target=int(round(c['o1']*FPS)); nfr=max(1,n_target-int(round(c['o0']*FPS)))
        rd=subprocess.Popen(["ffmpeg","-loglevel","error","-ss",str(c['s']),"-t",str(c['e']-c['s']+0.3),"-i",V,"-vf","crop=576:324:0:462,scale=1080:607:flags=lanczos,unsharp=5:5:0.7:5:5:0.0,fps=30","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
        last=None; z0=1.0 if pi%2==0 else 1.07
        while n<n_target:
            buf=rd.stdout.read(fsz)
            if len(buf)==fsz: last=np.frombuffer(buf,np.uint8).reshape(607,1080,3)
            if last is None: last=np.zeros((607,1080,3),np.uint8)
            f=last.astype(np.float32); f[...,2]*=0.97; f[...,1]*=1.05; f[...,0]*=0.99; fr=np.clip(f,0,255).astype(np.uint8)
            frac=(n-int(round(c['o0']*FPS)))/nfr; z=z0+0.025*frac
            if z>1.001:
                hh,ww=fr.shape[:2]; ch,cw=int(hh/z),int(ww/z); y0=max(0,(hh-ch)//2-int(0.03*hh)); x0=(ww-cw)//2
                fr=cv2.resize(fr[y0:y0+ch,x0:x0+cw],(ww,hh),interpolation=cv2.INTER_CUBIC)
            rgb=cv2.cvtColor(fr,cv2.COLOR_BGR2RGB); t=n/FPS
            off=int(t*14)%(2400-H); bg=MAP[off:off+H].astype(np.float32)
            out=(bg*0.40+np.array(BLACK,np.float32)*0.60).astype(np.uint8)
            pg=sc.at(t) if sc else None
            ea=0.0
            if pg is not None: ea=max(0,min(1,(t-pg.t_in)/0.25,(pg.t_out-t)/0.25))
            split=(rid in SPLIT) and pg is not None and ea>0
            base=out.copy()
            # layout normal (orador em tela cheia / ilustração no lugar dele)
            out[700:700+607]=rgb
            if pg is not None and not split:
                out[700:700+607]=(out[700:700+607].astype(np.float32)*(1-ea)+pg.render(t).astype(np.float32)*ea).astype(np.uint8)
            for (ct,cd,cim) in ([] if sc else cards):
                if ct<=t<ct+cd:
                    e=max(0,min(1,(t-ct)/0.25,(ct+cd-t)/0.25)); win=out[700:700+607].astype(np.float32); out[700:700+607]=(win*(1-e)+cim[...,:3].astype(np.float32)*e).astype(np.uint8)
            cv2.rectangle(out,(0,696),(W,700),NEON,-1); cv2.rectangle(out,(0,1307),(W,1311),NEON,-1)
            blend(out,TITLE,0,150,min(1,t/0.4)); blend(out,SEC[secat(t)],0,378,1.0)
            if split:
                # tela dividida: raciocínio em cima, orador embaixo
                o2=base
                face=cv2.resize(rgb,(1080,607))[30:550]
                pill=cv2.resize(pg.render(t),(815,460),interpolation=cv2.INTER_AREA)
                o2[1000:1000+520]=face; o2[520:520+460,132:132+815]=pill
                cv2.rectangle(o2,(0,996),(W,1000),NEON,-1); cv2.rectangle(o2,(0,1520),(W,1524),NEON,-1)
                cv2.rectangle(o2,(128,516),(951,520),NEON,-1)
                blend(o2,TITLE,0,60,min(1,t/0.4)); blend(o2,SEC[secat(t)],0,282,1.0)
                out=(out.astype(np.float32)*(1-ea)+o2.astype(np.float32)*ea).astype(np.uint8)
            big=rid in BIG
            if big:
                SH,cx0,cx1=BIG[rid]
                if cx0 is None and sc is not None: cx0,cx1=auto_crop(rid,sc)
                o3=base.copy(); slot=np.zeros((SH,1080,3),np.uint8)
                cw=int(607*1080/SH); sx=(1080-cw)//2; slot[:]=cv2.resize(rgb[:,sx:sx+cw],(1080,SH),interpolation=cv2.INTER_CUBIC)
                if pg is not None:
                    fa_=pg.render(t,full=True).copy(); fa_[40:178,0:1500]=BLACK
                    ch=int(round((cx1-cx0)*SH/1080)) if False else None
                    wcrop=cx1-cx0; hh=int(round(1214*1080/wcrop))
                    ill=cv2.resize(fa_[:,cx0:cx1],(1080,hh),interpolation=cv2.INTER_AREA)
                    if hh>=SH: ill=ill[(hh-SH)//2:(hh-SH)//2+SH]
                    else:
                        pad=np.zeros((SH,1080,3),np.uint8); pad[:]=BLACK; pad[(SH-hh)//2:(SH-hh)//2+hh]=ill; ill=pad
                    slot=(slot.astype(np.float32)*(1-ea)+ill.astype(np.float32)*ea).astype(np.uint8)
                if rid in CIRC and pg is not None:
                    u=max(0,min(1,(t-pg.t_in)/max(0.1,pg.t_out-pg.t_in))); pi_=sc.pages.index(pg); dirn=1 if pi_%2==0 else -1
                    bts=[e.t0 for e in pg.els if e.dur>0.02 and e.t0<=t]
                    pulse=max([0.045*math.exp(-(t-b)*7) for b in bts] or [0.0])
                    s_=1.0+0.08*u+pulse; wcrop=cx1-cx0; ww=wcrop/s_; ccx=(cx0+cx1)/2+dirn*40*u+6*math.sin(t*2.1); hh2=1214/s_
                    x0_=int(max(0,min(2160-ww,ccx-ww/2))); y0_=int(max(0,min(1214-hh2,(1214-hh2)/2+dirn*20*u)))
                    win=fa_[y0_:y0_+int(hh2),x0_:x0_+int(ww)]; hhh=int(round(win.shape[0]*1080/win.shape[1]))
                    ill=cv2.resize(win,(1080,hhh),interpolation=cv2.INTER_AREA)
                    if hhh>=SH: ill=ill[(hhh-SH)//2:(hhh-SH)//2+SH]
                    ang=1.3*math.sin(t*0.9+pi_); Mr=cv2.getRotationMatrix2D((540,ill.shape[0]/2),ang,1.05); ill=cv2.warpAffine(ill,Mr,(1080,ill.shape[0]),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
                    for q in range(14):
                        px=(q*173+t*(30+q*6))%1180-50; py=(SH-((q*97+t*(60+q*9))%(SH+80)))
                        cv2.drawMarker(ill,(int(px),int(py)),(236,0,140) if q%3==0 else (255,255,255),cv2.MARKER_CROSS,18+q%3*8,3)
                    else:
                        pad=np.zeros((SH,1080,3),np.uint8); pad[:]=BLACK; pad[(SH-hhh)//2:(SH-hhh)//2+hhh]=ill; ill=pad
                    slot=(slot.astype(np.float32)*(1-ea)+ill.astype(np.float32)*ea).astype(np.uint8)
                    # varredura magenta na troca de assunto
                    kw=(t-pg.t_in)/0.45
                    if 0<=kw<1: 
                        xb=int(-200+1480*kw); cv2.rectangle(slot,(max(0,xb),0),(min(1080,xb+120),SH),(236,0,140),-1)
                    # orador em círculo no canto superior direito
                    zz=1.08 if (int(t*1.0)//3)%2 else 1.0; DD=330
                    ch_=int(540/zz); fx=(1080-ch_)//2; face=rgb[20:20+ch_,fx:fx+ch_]; face=cv2.resize(face,(DD,DD),interpolation=cv2.INTER_CUBIC)
                    yy,xx=np.mgrid[0:DD,0:DD]; mk_=((xx-DD/2)**2+(yy-DD/2)**2)<=(DD/2-6)**2
                    cy_,cx_=190,1080-DD-30
                    reg=slot[cy_:cy_+DD,cx_:cx_+DD]; reg[mk_]=face[mk_]
                    cv2.circle(slot,(cx_+DD//2,cy_+DD//2),DD//2-3,(255,255,255),8,cv2.LINE_AA); cv2.circle(slot,(cx_+DD//2,cy_+DD//2),DD//2+6,(236,0,140),8,cv2.LINE_AA)
                o3[335:335+SH]=slot; cv2.rectangle(o3,(0,331),(W,335),NEON,-1); cv2.rectangle(o3,(0,335+SH),(W,339+SH),NEON,-1)
                blend(o3,TITLE_S,0,50,min(1,t/0.4)); blend(o3,CHIPS_S[secat(t)],0,254,1.0); out=o3
            pyy=(335+BIG[rid][0]+155) if big else 1530; byy=(335+BIG[rid][0]+330) if big else 1722
            blend(out,PLATE,0,pyy,1.0); blend(out,LOGO,W-LOGO.shape[1]-40,H-72-40,0.85)
            if BRASAO is not None: blend(out,BRASAO,(W-BRASAO.shape[1])//2,byy,1.0)
            caption(out,t)
            wr.stdin.write(out.tobytes()); n+=1
        rd.stdout.close(); rd.wait()
    wr.stdin.close(); wr.wait()
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i",out_path,"-i",D+f"{rid}.wav","-c:v","copy","-c:a","aac","-b:a","160k","-ar","44100","-movflags","+faststart","-shortest",D+f"Reel2_{rid}.mp4"],check=True)
    print(rid,"ok",round(TOTAL,1),"s",len(cards),"cartões")
if __name__=="__main__":
    ALL=json.load(open(D+"cortes_all.json"))
    for rid in sys.argv[1:] or ALL: run(rid,ALL[rid])
