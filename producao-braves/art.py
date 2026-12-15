import math, random
from scenes import *
import illust as I
SKIN=(240,190,150); BRICK=(196,88,66); BRICK2=(168,70,52); HAT=(255,255,255); VEST=GRN
def A(c,a): return tuple(c)+(int(max(0,min(1,a))*255),)
def person(d,x,y,s=1.0,t=0,pose="stand",hat=True,vest=VEST,alpha=1.0):
    """x,y = pés. altura ~ 330*s"""
    sw=math.sin(t*6) if pose=="walk" else 0
    if pose=="stand": y=y-abs(math.sin(t*4+x*0.013))*10*s
    def L(p,q,w,c): d.line((x+p[0]*s,y+p[1]*s,x+q[0]*s,y+q[1]*s),fill=A(c,alpha),width=int(w*s))
    # pernas
    L((-14,-130),(-14+34*sw,0),30,(30,50,100)); L((14,-130),(14-34*sw,0),30,(30,50,100))
    # tronco
    d.rounded_rectangle((x-48*s,y-270*s,x+48*s,y-120*s),22*s,fill=A(vest,alpha),outline=A(WHITE,alpha),width=int(4*s))
    d.rectangle((x-48*s,y-190*s,x+48*s,y-176*s),fill=A(WHITE,alpha))
    # braços
    if pose=="stack": L((40,-240),(120,-200+10*math.sin(t*5)),24,SKIN); L((-40,-240),(60,-170),24,SKIN)
    elif pose=="walk": L((40,-240),(70-30*sw,-160),24,SKIN); L((-40,-240),(-70+30*sw,-160),24,SKIN)
    else: L((40,-240),(70,-160),24,SKIN); L((-40,-240),(-70,-160),24,SKIN)
    # cabeça
    d.ellipse((x-34*s,y-345*s,x+34*s,y-275*s),fill=A(SKIN,alpha),outline=A((60,40,30),alpha),width=int(3*s))
    d.ellipse((x-12*s,y-322*s,x-4*s,y-314*s),fill=A((30,30,30),alpha)); d.ellipse((x+8*s,y-322*s,x+16*s,y-314*s),fill=A((30,30,30),alpha))
    d.arc((x-14*s,y-312*s,x+14*s,y-294*s),20,160,fill=A((120,40,40),alpha),width=int(3*s))
    if hat:
        d.pieslice((x-42*s,y-375*s,x+42*s,y-300*s),180,360,fill=A(HAT,alpha),outline=A((90,90,90),alpha),width=int(3*s))
        d.rectangle((x-52*s,y-340*s,x+52*s,y-330*s),fill=A(HAT,alpha),outline=A((90,90,90),alpha))
        d.line((x,y-375*s,x,y-340*s),fill=A(MAG,alpha),width=int(6*s))
def hardhat(d,x,y,s=1.0,alpha=1.0):
    d.pieslice((x-200*s,y-220*s,x+200*s,y+180*s),180,360,fill=A(HAT,alpha),outline=A((120,120,120),alpha),width=int(6*s))
    d.rounded_rectangle((x-250*s,y-10*s,x+250*s,y+40*s),20*s,fill=A(HAT,alpha),outline=A((120,120,120),alpha),width=int(6*s))
    d.rounded_rectangle((x-30*s,y-210*s,x+30*s,y-10*s),12*s,fill=A(MAG,alpha))
    d.rounded_rectangle((x-110*s,y-190*s,x-60*s,y-30*s),18*s,fill=A((225,225,230),alpha))
def bricks(d,x0,y0,cols,rows,bw=120,bh=52,n=999,alpha=1.0):
    k=0
    for r in range(rows):
        off=0 if r%2==0 else bw//2
        for c in range(cols+ (1 if r%2 else 0)):
            if k>=n: return
            bx=x0+c*bw-off; 
            if bx<x0-1 or bx+bw>x0+cols*bw+1: k+=1; continue
            by=y0-(r+1)*bh
            d.rectangle((bx,by,bx+bw-4,by+bh-4),fill=A(BRICK if (r+c)%2 else BRICK2,alpha),outline=A((110,40,30),alpha),width=3); k+=1
def blueprint(d,x,y,w,h,alpha=1.0,roll=True):
    d.rounded_rectangle((x,y,x+w,y+h),16,fill=A((38,98,180),alpha),outline=A(WHITE,alpha),width=6)
    for i in range(1,8): d.line((x+i*w/8,y+10,x+i*w/8,y+h-10),fill=A((120,170,230),alpha*.6),width=2)
    for i in range(1,6): d.line((x+10,y+i*h/6,x+w-10,y+i*h/6),fill=A((120,170,230),alpha*.6),width=2)
    d.rectangle((x+w*.15,y+h*.25,x+w*.55,y+h*.75),outline=A(WHITE,alpha),width=5); d.line((x+w*.15,y+h*.5,x+w*.55,y+h*.5),fill=A(WHITE,alpha),width=4); d.line((x+w*.35,y+h*.25,x+w*.35,y+h*.75),fill=A(WHITE,alpha),width=4)
    d.rectangle((x+w*.65,y+h*.3,x+w*.85,y+h*.7),outline=A(WHITE,alpha),width=4)
    if roll:
        for xx in (x-10,x+w-10): d.rounded_rectangle((xx,y-10,xx+20,y+h+10),10,fill=A((220,225,235),alpha),outline=A((120,120,130),alpha),width=3)
def skyline(d,x0,x1,base,t,t0,seed=3,maxh=520,alpha=1.0):
    rnd=random.Random(seed); n=11; w=(x1-x0)/n
    for i in range(n):
        h=rnd.randint(160,maxh); k=ease((t-t0-i*.22)/.7)
        if k<=0: continue
        bx=x0+i*w; hh=h*k
        d.rectangle((bx+6,base-hh,bx+w-6,base),fill=A((26,62,120) if i%2 else (34,78,150),alpha),outline=A((140,180,235),alpha),width=3)
        for r in range(int(hh//70)):
            for c in range(2):
                on=(int(t*2)+i+r+c)%5!=0
                d.rectangle((bx+22+c*(w/2-12),base-hh+22+r*70,bx+22+c*(w/2-12)+22,base-hh+22+r*70+34),fill=A(WHITE if on else (60,90,140),alpha))
def crane(d,x,base,top,alpha=1.0):
    d.line((x,base,x,top),fill=A(WHITE,alpha),width=10); d.line((x-30,top,x+360,top),fill=A(WHITE,alpha),width=10); d.line((x,top-60,x+300,top),fill=A(WHITE,alpha),width=4); d.line((x+330,top,x+330,top+120),fill=A(MAG,alpha),width=5)
    d.rectangle((x+300,top+120,x+360,top+160),fill=A(MAG,alpha))
def puzzle(d,x,y,w,h,color,knob="r",alpha=1.0,label=""):
    d.rounded_rectangle((x,y,x+w,y+h),24,fill=A(color,alpha),outline=A(WHITE,alpha),width=8)
    kx=(x+w) if knob=="r" else x; r=h*.2
    if knob=="r": d.ellipse((kx-r*.2,y+h/2-r,kx+r*1.8,y+h/2+r),fill=A(color,alpha),outline=A(WHITE,alpha),width=8); 
    else: d.ellipse((kx-r*1.8,y+h/2-r,kx+r*.2,y+h/2+r),fill=A(BLACK,alpha),outline=A(WHITE,alpha),width=8)
def star(d,cx,cy,r,fill,alpha=1.0):
    pts=[]
    for i in range(10):
        a=-math.pi/2+i*math.pi/5; rr=r if i%2==0 else r*.45; pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    d.polygon(pts,fill=A(fill,alpha),outline=A(WHITE,alpha))
def car(d,x,y,s=1.0,col_=MAG,alpha=1.0):
    d.rounded_rectangle((x,y-70*s,x+240*s,y),24*s,fill=A(col_,alpha),outline=A(WHITE,alpha),width=int(5*s))
    d.polygon([(x+50*s,y-70*s),(x+90*s,y-125*s),(x+170*s,y-125*s),(x+205*s,y-70*s)],fill=A(col_,alpha),outline=A(WHITE,alpha))
    d.polygon([(x+68*s,y-72*s),(x+98*s,y-115*s),(x+125*s,y-115*s),(x+125*s,y-72*s)],fill=A(ICE,alpha)); d.polygon([(x+135*s,y-72*s),(x+135*s,y-115*s),(x+165*s,y-115*s),(x+192*s,y-72*s)],fill=A(ICE,alpha))
    for cx in (x+55*s,x+185*s): d.ellipse((cx-28*s,y-28*s,cx+28*s,y+28*s),fill=A(BLACK,alpha),outline=A(WHITE,alpha),width=int(5*s))
def flag(d,x,y,h,alpha=1.0,c=GRN):
    d.line((x,y,x,y-h),fill=A(WHITE,alpha),width=8); d.polygon([(x,y-h),(x+110,y-h+30),(x,y-h+60)],fill=A(c,alpha))

def grass(d,box,alpha=1.0,dark=False,seed=1):
    x0,y0,x1,y1=box; base=(30,104,70) if not dark else (22,72,54)
    d.rectangle(box,fill=A(base,alpha)); rnd=random.Random(seed)
    for _ in range(int((x1-x0)*(y1-y0)/2600)):
        x=rnd.uniform(x0+6,x1-6); y=rnd.uniform(y0+6,y1-6); d.line((x,y,x-4,y-14),fill=A((60,150,95),alpha*.9),width=3); d.line((x,y,x+4,y-12),fill=A((60,150,95),alpha*.9),width=3)
def tree(d,x,y,r=46,alpha=1.0):
    d.ellipse((x-r*.75,y-r*.2,x+r*.9,y+r*.95),fill=A((10,40,28),alpha*.5)); d.ellipse((x-r,y-r,x+r,y+r),fill=A((24,140,80),alpha),outline=A((10,70,40),alpha),width=4)
    d.ellipse((x-r*.55,y-r*.7,x+r*.1,y-r*.1),fill=A((60,190,110),alpha))
def house_top(d,box,tint=(205,210,222),alpha=1.0,label=None,font=None):
    x0,y0,x1,y1=box; mid=(y0+y1)/2
    d.rectangle((x0+10,y0+12,x1+10,y1+12),fill=A((0,0,0),alpha*.35))
    d.rectangle((x0,y0,x1,mid),fill=A(tint,alpha),outline=A(WHITE,alpha),width=5)
    d.rectangle((x0,mid,x1,y1),fill=A(tuple(int(c*.72) for c in tint),alpha),outline=A(WHITE,alpha),width=5)
    for k in range(1,6):
        yy=y0+(mid-y0)*k/6; d.line((x0+4,yy,x1-4,yy),fill=A((120,130,150),alpha*.7),width=2)
        yy=mid+(y1-mid)*k/6; d.line((x0+4,yy,x1-4,yy),fill=A((90,100,120),alpha*.7),width=2)
    d.line((x0,mid,x1,mid),fill=A((255,255,255),alpha),width=7)
    if label: d.text(((x0+x1)/2,(y0+y1)/2),label,font=font or I.AN(62),fill=A(NAVY2,alpha),anchor="mm")
NAVY2=(5,20,48)
def window_v(d,x,y0,y1,alpha=1.0,glow=None):
    if glow: d.rectangle((x-20,y0-14,x+20,y1+14),fill=A(glow,alpha*.45))
    d.rectangle((x-12,y0,x+12,y1),fill=A((180,225,255),alpha),outline=A(WHITE,alpha),width=4); d.line((x-12,y0+10,x+12,y0+30),fill=A(WHITE,alpha),width=4)
def manhole(d,cx,cy,r=44,col_=(150,152,160),alpha=1.0,ring_=WHITE):
    d.ellipse((cx-r-8,cy-r-8,cx+r+8,cy+r+8),fill=A((0,0,0),alpha*.4)); d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=A(col_,alpha),outline=A(ring_,alpha),width=6)
    d.ellipse((cx-r*.6,cy-r*.6,cx+r*.6,cy+r*.6),outline=A((90,92,100),alpha),width=4); d.line((cx-r*.6,cy,cx+r*.6,cy),fill=A((90,92,100),alpha),width=4); d.line((cx,cy-r*.6,cx,cy+r*.6),fill=A((90,92,100),alpha),width=4)
def asphalt(d,box,t=0,alpha=1.0):
    x0,y0,x1,y1=box; d.rectangle(box,fill=A((46,48,60),alpha),outline=A((120,125,140),alpha),width=4)
    off=int(t*160)%120
    for x in range(int(x0-off),int(x1),120):
        xa=max(x0,x); xb=min(x1,x+60)
        if xb>xa: d.rectangle((xa,(y0+y1)/2-5,xb,(y0+y1)/2+5),fill=A(WHITE,alpha*.8))
def truck_top(d,x,y,alpha=1.0):
    d.rounded_rectangle((x,y-48,x+330,y+48),14,fill=A((235,238,245),alpha),outline=A(WHITE,alpha),width=4)
    d.ellipse((x+30,y-36,x+250,y+36),fill=A((120,170,230),alpha),outline=A((60,100,170),alpha),width=5)
    d.rounded_rectangle((x+330,y-44,x+430,y+44),16,fill=A(MAG,alpha),outline=A(WHITE,alpha),width=4); d.rectangle((x+390,y-34,x+420,y+34),fill=A(ICE,alpha))
    for cx in (x+60,x+270,x+380): d.rectangle((cx-26,y-58,cx+26,y-48),fill=A((20,20,26),alpha)); d.rectangle((cx-26,y+48,cx+26,y+58),fill=A((20,20,26),alpha))
