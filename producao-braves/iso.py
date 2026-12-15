import math
from scenes import *
import illust as I
class Iso:
    def __init__(s,S,OX,OY): s.S,s.OX,s.OY=S,OX,OY
    def P(s,x,y,z=0): return (s.OX+(x-y)*s.S*0.866, s.OY+(x+y)*s.S*0.5-z*s.S)
    def poly(s,d,pts,fill,out=(255,255,255,255),w=3): d.polygon([s.P(*p) for p in pts],fill=fill,outline=out,width=w) if False else (d.polygon([s.P(*p) for p in pts],fill=fill),d.line([s.P(*p) for p in pts]+[s.P(*pts[0])],fill=out,width=w))
    def tile(s,d,x0,y0,x1,y1,color,z=0,out=(255,255,255,200),w=3): s.poly(d,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],color,out,w)
    def box(s,d,x0,y0,z0,x1,y1,z1,top,left,right,k=1.0):
        z1=z0+(z1-z0)*k
        if z1-z0<0.02: return
        s.poly(d,[(x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1)],left); s.poly(d,[(x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1)],right); s.poly(d,[(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],top)
    def house(s,d,x0,y0,x1,y1,wall=(228,232,242,255),roof=(196,88,66,255),k=1.0,wh=2.6,rh=1.6):
        wr=tuple(int(c*.72) for c in wall[:3])+(255,); rr=tuple(int(c*.84) for c in roof[:3])+(255,)
        s.box(d,x0,y0,0,x1,y1,wh,wall,wall,wr,k)
        if k<.6: return
        z=wh*k; ym=(y0+y1)/2
        s.poly(d,[(x0,y0,z),(x1,y0,z),(x1,ym,z+rh),(x0,ym,z+rh)],roof); s.poly(d,[(x0,ym,z+rh),(x1,ym,z+rh),(x1,y1,z),(x0,y1,z)],rr)
    def cyl(s,d,cx,cy,r,z0,z1,top,side,k=1.0):
        z1=z0+(z1-z0)*k
        pts=lambda a0,a1,z,st: [s.P(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a)),z) for a in range(a0,a1,st)]
        body=pts(0,181,10,)+[s.P(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a)),z1) for a in range(180,-1,-10)] if False else None
        xs=[s.P(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a)),z0) for a in range(0,181,10)]; xt=[s.P(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a)),z1) for a in range(180,-1,-10)]
        d.polygon(xs+xt,fill=side); d.line(xs,fill=(255,255,255,255),width=3); d.line(xt,fill=(255,255,255,255),width=3)
        tp=[s.P(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a)),z1) for a in range(0,360,12)]
        d.polygon(tp,fill=top); d.line(tp+[tp[0]],fill=(255,255,255,255),width=3)
    def ring(s,d,cx,cy,r,col,k=1.0,w=8,z=0.03):
        n=int(120*k)
        for i in range(n):
            if i%2: continue
            a=2*math.pi*i/120; b=2*math.pi*(i+1)/120
            d.line([s.P(cx+r*k*0+r*math.cos(a),cy+r*math.sin(a),z),s.P(cx+r*math.cos(b),cy+r*math.sin(b),z)],fill=col,width=w)
    def tree(s,d,x,y,k=1.0,h=2.2):
        s.cyl(d,x,y,.18,0,h*.4*k,(110,78,50,255),(90,62,40,255),1.0)
        if k>.3:
            sx,sy=s.P(x,y,h*.4*k); r=s.S*0.9*k
            d.ellipse((sx-r,sy-r*1.3,sx+r,sy+r*.5),fill=(24,140,80,255),outline=(10,70,40,255),width=3); d.ellipse((sx-r*.5,sy-r*1.1,sx+r*.2,sy-r*.3),fill=(60,190,110,255))
    def tower(s,d,x0,y0,x1,y1,h,k=1.0,tint=(205,210,222),win=True,t=0):
        top=tint+(255,); l=tuple(int(c*.9) for c in tint)+(255,); r=tuple(int(c*.68) for c in tint)+(255,)
        s.box(d,x0,y0,0,x1,y1,h,top,l,r,k)
        if k>.9 and win:
            hh=h*k
            for zz in range(1,int(hh*1.4)): 
                z=zz/1.4*1.0
                on=(int(t*2)+zz)%4!=0
                if z+0.5>hh: break
                s.poly(d,[(x1,y0+.4,z),(x1,y1-.4,z),(x1,y1-.4,z+.45),(x1,y0+.4,z+.45)],(255,230,140,255) if on else (60,80,120,255),(0,0,0,0),0)
    def factory(s,d,x0,y0,x1,y1,k=1.0,t=0,smoke=True):
        s.box(d,x0,y0,0,x1,y1,3.0,(150,156,170,255),(176,182,196,255),(120,126,140,255),k)
        if k<.8: return
        for cx in (x0+1.2,x0+3.0):
            s.cyl(d,cx,y0+1.2,.55,0,6.0,(90,94,108,255),(120,124,138,255),k)
            if smoke:
                for i in range(5):
                    ph=((t*.5)+i/5)%1.0; sx,sy=s.P(cx,y0+1.2,6.0+ph*3.5); r=14+ph*34; d.ellipse((sx-r+ph*30,sy-r,sx+r+ph*30,sy+r),fill=(190,194,206,int(190*(1-ph))))
