import math, unicodedata
import numpy as np, cv2
from PIL import Image, ImageDraw
import illust as I
W2,H2=2160,1214
BLACK,BLUE,DK,WHITE,LB=I.BLACK,I.GREEN,I.DKGREEN,(255,255,255),I.SILVER
RED=(239,45,66); GRN=(34,197,94); MAG=(236,0,140)
BAD=('NÃO','MENOS','IMPOSSÍVEL','PREJUD','SOFRE','VALE O TODO','SEM ORDEM','SOBRECARREGADO','JANELA PARA')
GOOD=('PERMEÁVEL','PERMEABILIDADE','APROVAÇÃO','REGULARIZAÇÃO','INFILTRA','MÍNIMO','INTEGRAR','TÉCNICA E')
ICE=(205,228,255)
def norm(s): return unicodedata.normalize('NFKD',s.lower()).encode('ascii','ignore').decode().strip(" ,.?!…-'")
def ease(p): p=max(0.0,min(1.0,p)); return 1-(1-p)**3
def bk(p):
    p=max(0.0,min(1.0,p)); c1=2.2; return 1+(c1+1)*(p-1)**3+c1*(p-1)**2
_ic={}
def icon_img(name,size):
    k=(name,size)
    if k not in _ic: _ic[k]=Image.fromarray(I.icon(name,200)).resize((size,size),Image.LANCZOS)
    return _ic[k]
def col(c,a): return tuple(c)+(int(max(0,min(1,a))*255),)
# ---------------- elementos (t0, dur, fn(d,im,p,t))
class El:
    def __init__(s,t0,dur,fn): s.t0=t0; s.dur=dur; s.fn=fn
def rect(t0,box,fill=None,line=WHITE,w=6,dur=.5,wipe=True,fa=1.0):
    def fn(d,im,p,t):
        x0,y0,x1,y1=box; xx=x0+(x1-x0)*(p if wipe else 1)
        if fill is not None: d.rectangle((x0,y0,xx,y1),fill=col(fill,fa*(0.4+0.6*p)))
        if line is not None: d.rectangle((x0,y0,xx,y1),outline=col(line,min(1,p*2)),width=w)
    return El(t0,dur,fn)
def text(t0,xy,s,size=70,color=WHITE,dur=.4,anchor="la",font=None):
    if color==WHITE and any(k in s for k in ('NÃO POSSO','SOBRECARREGADO','COMO EVITAR','QUEM RESOLVE','PREJUDICANDO')): color=RED
    elif color==WHITE and any(k in s for k in ('MAIS DIREÇÃO','INFILTRA')): color=GRN
    def fn(d,im,p,t):
        f=font or I.AN(int(size*1.3)); x,y=xy
        d.text((x,y+(1-p)*24),s,font=f,fill=col(color,p),anchor=anchor)
    return El(t0,dur,fn)
def tag(t0,xy,s,size=54,bg=WHITE,fg=BLACK,dur=.4,anchor="mm"):
    if bg==WHITE:
        if any(k in s for k in BAD): bg,fg=RED,WHITE
        elif any(k in s for k in GOOD): bg,fg=GRN,WHITE
    fsz=int(size*1.3)
    def fn(d,im,p,t):
        p=min(1.0,bk((t-t0)/dur)) if False else p
        f=I.AN(fsz); tw=f.getlength(s); x,y=xy
        x0=x-tw/2 if anchor=="mm" else x
        yy=(1-p)*20; box=(x0-26,y-fsz*0.75-6+yy,x0+tw+26,y+fsz*0.45+yy+10)
        if bg==WHITE: d.rounded_rectangle((box[0],box[1]+10,box[2],box[3]+10),22,fill=col(MAG,p))
        d.rounded_rectangle(box,22,fill=col(bg,p))
        d.text((x0,y+(1-p)*20),s,font=f,fill=col(fg,p),anchor="lm")
    return El(t0,dur,fn)
def line(t0,p0,p1,color=WHITE,w=8,dur=.6,head=False,dash=False):
    if head and color==WHITE: color=MAG
    def fn(d,im,p,t):
        x=p0[0]+(p1[0]-p0[0])*p; y=p0[1]+(p1[1]-p0[1])*p
        d.line((p0[0],p0[1],x,y),fill=col(color,1),width=w)
        if head and p>=.9:
            a=math.atan2(p1[1]-p0[1],p1[0]-p0[0]); L=42
            d.polygon([(p1[0],p1[1]),(p1[0]-L*math.cos(a-.45),p1[1]-L*math.sin(a-.45)),(p1[0]-L*math.cos(a+.45),p1[1]-L*math.sin(a+.45))],fill=col(color,1))
    return El(t0,dur,fn)
def ring(t0,c,r,hold=2.0,color=None):
    color=color or MAG
    def fn(d,im,p,t):
        age=t-t0
        if age>hold: return
        a=min(1,age/.15)*max(0,min(1,(hold-age)/.5)); rr=r*(1+0.12*math.sin(age*9))
        d.ellipse((c[0]-rr,c[1]-rr,c[0]+rr,c[1]+rr),outline=col(color,a),width=9)
    return El(t0,0.01,fn)
def icon(t0,xy,name,size=200,dur=.45):
    def fn(d,im,p,t):
        p=bk((t-t0)/dur); s=int(size*(0.3+0.7*p)); ic=icon_img(name,max(8,s)); im.paste(ic,(int(xy[0]-s/2),int(xy[1]-s/2)),ic.split()[3].point(lambda v:int(v*min(1,p*1.6))))
    return El(t0,dur,fn)
def counter(t0,xy,a,b,fmt,size=110,color=WHITE,dur=1.0,anchor="la"):
    if color==WHITE: color=MAG
    def fn(d,im,p,t):
        v=a+(b-a)*p; d.text(xy,fmt.format(v),font=I.AN(size),fill=col(color,min(1,p*3)),anchor=anchor)
    return El(t0,dur,fn)
def custom(t0,dur,f): return El(t0,dur,f)
def drops(t0,x0,x1,y0,y1,n=7,color=ICE):
    def fn(d,im,p,t):
        for i in range(n):
            ph=((t-t0)*0.9+i/n)%1.0; x=x0+(x1-x0)*(i+0.5)/n; y=y0+(y1-y0)*ph
            d.ellipse((x-14,y-14,x+14,y+14),fill=col(color,1-ph*0.6)); d.polygon([(x,y-44),(x-12,y-12),(x+12,y-12)],fill=col(color,1-ph*0.6))
    return El(t0,0.01,fn)

def ambient(d,t):
    x=int((t*520)%(W2+400))-200; d.rectangle((x,40,x+10,H2-40),fill=(255,255,255,26))
    r=16+7*math.sin(t*6); d.ellipse((2070-r,100-r,2070+r,100+r),fill=MAG+(255,))
    for i in range(3):
        a=(t*1.2+i/3)%1.0; rr=20+60*a; d.ellipse((2070-rr,100-rr,2070+rr,100+rr),outline=MAG+(int(200*(1-a)),),width=4)
class Page:
    def __init__(s,t_in,t_out,title,els,grid=True):
        s.t_in,s.t_out,s.title,s.els=t_in,t_out,title,els
        im=Image.new("RGB",(W2,H2),BLACK); d=ImageDraw.Draw(im,"RGBA")
        for x in range(0,W2,80): d.line((x,0,x,H2),fill=I.GRID+(255,),width=2)
        for y in range(0,H2,80): d.line((0,y,W2,y),fill=I.GRID+(255,),width=2)
        d.rounded_rectangle((20,20,2140,1194),30,outline=LB+(255,),width=5)
        f=I.AN(76); tw=int(f.getlength(title)); d.rounded_rectangle((60,60,60+tw+60,160),18,fill=MAG+(255,)); d.rounded_rectangle((60,48,60+tw+60,148),18,fill=WHITE+(255,)); d.text((90,56),title,font=f,fill=BLACK+(255,))
        s.base=im
    def render(s,t,full=False):
        im=s.base.copy(); d=ImageDraw.Draw(im,"RGBA")
        for e in s.els:
            if t<e.t0: continue
            p=ease((t-e.t0)/e.dur) if e.dur>0.02 else 1.0
            e.fn(d,im,p,t)
        ambient(d,t)
        if full: return np.array(im)
        return np.array(im.resize((1080,607),Image.LANCZOS))
class Scene:
    def __init__(s,pages): s.pages=pages
    def at(s,t):
        for p in s.pages:
            if p.t_in<=t<p.t_out: return p
        return None
def mk(words):
    def T(w,occ=0,dl=0.0):
        ts=[x['s'] for x in words if norm(x['w'])==norm(w)]
        return (ts[occ] if len(ts)>occ else ts[-1])+dl
    return T

class CamPage:
    """Uma única ilustração que vai sendo montada; a câmera afasta conforme entram novos elementos."""
    def __init__(s,t_in,t_out,title,world,hud,cam):
        s.t_in,s.t_out,s.title,s.world,s.hud,s.cam=t_in,t_out,title,world,hud,cam
        im=Image.new("RGB",(W2,H2),BLACK); d=ImageDraw.Draw(im,"RGBA")
        for x in range(-1600,W2+1600,80): d.line((x,-1200,x,H2+1200),fill=I.GRID+(255,),width=2)
        for y in range(-1200,H2+1200,80): d.line((-1600,y,W2+1600,y),fill=I.GRID+(255,),width=2)
        s.base=im
    def _cam(s,t):
        k=s.cam
        if t<=k[0][0]: return k[0][1:]
        for a,b in zip(k,k[1:]):
            if a[0]<=t<=b[0]:
                p=ease((t-a[0])/(b[0]-a[0])); return tuple(a[i]+(b[i]-a[i])*p for i in (1,2,3))
        return k[-1][1:]
    def render(s,t,full=False):
        # mundo maior que a tela para a câmera poder afastar
        big=Image.new("RGB",(W2*3,H2*3),BLACK)
        im=s.base.copy()
        big=Image.new("RGB",(W2,H2),BLACK)
        d=ImageDraw.Draw(im,"RGBA")
        for e in s.world:
            if t<e.t0 or t>=getattr(e,'until',1e9): continue
            p=ease((t-e.t0)/e.dur) if e.dur>0.02 else 1.0
            e.fn(d,im,p,t)
        sc,cx,cy=s._cam(t); arr=np.array(im)
        M=np.float32([[sc,0,W2/2-sc*cx],[0,sc,H2/2-sc*cy]])
        arr=cv2.warpAffine(arr,M,(W2,H2),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=BLACK)
        im2=Image.fromarray(arr); d2=ImageDraw.Draw(im2,"RGBA")
        d2.rounded_rectangle((20,20,2140,1194),30,outline=LB+(255,),width=5)
        ambient(d2,t)
        f=I.AN(76); tw=int(f.getlength(s.title)); d2.rounded_rectangle((60,60,60+tw+60,160),18,fill=MAG+(255,)); d2.rounded_rectangle((60,48,60+tw+60,148),18,fill=WHITE+(255,)); d2.text((90,56),s.title,font=f,fill=BLACK+(255,))
        for e in s.hud:
            if t<e.t0: continue
            p=ease((t-e.t0)/e.dur) if e.dur>0.02 else 1.0
            e.fn(d2,im2,p,t)
        if full: return np.array(im2)
        return np.array(im2.resize((1080,607),Image.LANCZOS))
