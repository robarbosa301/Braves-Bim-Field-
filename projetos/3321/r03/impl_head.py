import base64
S="/tmp/claude-0/s/195186018990/scratchpad/r3/"
def b64(f): return "data:image/png;base64,"+base64.b64encode(open(S+f,"rb").read()).decode()
RED="#e0242c"; GR="#1f9d55"; BLK="#111"; PM=70.8  # px por metro
def R(x,y,w,h,f,op=1,st="none",sw=0,extra=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" fill-opacity="{op}" stroke="{st}" stroke-width="{sw}" {extra}/>'
def W(x,y,w,h): return R(x,y,w,h,BLK)                      # parede nova
def E(x,y,w,h): return R(x,y,w,h,"#fff")                   # apaga
def D(x,y,w,h): return R(x,y,w,h,RED,.45,RED,1.5)          # demolir
def N(x,y,w,h): return R(x,y,w,h,"#35E07A",.28)            # ambiente novo/ampliado
def T(x,y,t,sz=13,b=True,c=BLK,rot=None,anc="middle"):
    r=f' transform="rotate({rot} {x} {y})"' if rot else ''
    return f'<text x="{x}" y="{y}" text-anchor="{anc}" font-size="{sz}" font-weight="{700 if b else 400}" fill="{c}" font-family="Arial,Helvetica,sans-serif"{r}>{t}</text>'
def room(x,y,n,a=None,sz=13): return T(x,y,n,sz)+(T(x,y+sz+1,a,sz-2,False,"#444") if a else "")
def dimv(x,y1,y2,l):  # cota vertical
    return f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="{RED}" stroke-width="1.5"/><line x1="{x-5}" y1="{y1}" x2="{x+5}" y2="{y1}" stroke="{RED}" stroke-width="1.5"/><line x1="{x-5}" y1="{y2}" x2="{x+5}" y2="{y2}" stroke="{RED}" stroke-width="1.5"/>'+T(x-5,(y1+y2)/2,l,12,True,RED,-90)
def dimh(y,x1,x2,l):
    return f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{RED}" stroke-width="1.5"/><line x1="{x1}" y1="{y-5}" x2="{x1}" y2="{y+5}" stroke="{RED}" stroke-width="1.5"/><line x1="{x2}" y1="{y-5}" x2="{x2}" y2="{y+5}" stroke="{RED}" stroke-width="1.5"/>'+T((x1+x2)/2,y-5,l,12,True,RED)
def rd(x1,y1,x2,y2,w,l,hy=None,vx=None):
    """cotas internas: largura em cima (w) e comprimento à esquerda (l)"""
    hy=y1+14 if hy is None else hy; vx=x1+14 if vx is None else vx
    s=f'<line x1="{x1+3}" y1="{hy}" x2="{x2-3}" y2="{hy}" stroke="{RED}" stroke-width="1.3"/><line x1="{x1+3}" y1="{hy-4}" x2="{x1+3}" y2="{hy+4}" stroke="{RED}" stroke-width="1.3"/><line x1="{x2-3}" y1="{hy-4}" x2="{x2-3}" y2="{hy+4}" stroke="{RED}" stroke-width="1.3"/>'
    s+=f'<rect x="{(x1+x2)/2-17}" y="{hy-8}" width="34" height="13" fill="#fff" fill-opacity=".9"/>'+T((x1+x2)/2,hy+3,w,11,True,RED)
    s+=f'<line x1="{vx}" y1="{y1+3}" x2="{vx}" y2="{y2-3}" stroke="{RED}" stroke-width="1.3"/><line x1="{vx-4}" y1="{y1+3}" x2="{vx+4}" y2="{y1+3}" stroke="{RED}" stroke-width="1.3"/><line x1="{vx-4}" y1="{y2-3}" x2="{vx+4}" y2="{y2-3}" stroke="{RED}" stroke-width="1.3"/>'
    s+=f'<rect x="{vx-8}" y="{(y1+y2)/2-17}" width="13" height="34" fill="#fff" fill-opacity=".9"/>'+T(vx+3,(y1+y2)/2,l,11,True,RED,-90)
    return s
def door(x,y,w,h,vert=True): # abertura (apaga parede) + folha
    s=E(x,y,w,h)
    if vert: s+=f'<line x1="{x}" y1="{y}" x2="{x+h*1.0}" y2="{y}" stroke="{BLK}" stroke-width="0"/>'
    return s
def svg(vb,body,w=640):
    x,y,ww,hh=vb; return f'<svg viewBox="{x} {y} {ww} {hh}" width="{w}" xmlns="http://www.w3.org/2000/svg">{body}</svg>'
def base(img,w,h): return f'<image href="{b64(img)}" x="0" y="0" width="{w}" height="{h}"/>'

# ================= TÉRREO (coordenadas da imagem base, 90 dpi, 70,8 px/m) =================
VBT=(440,540,1040,1230)
tb=base("ter.png",1500,2270)
lotcut=R(45,520,427,1700,"#999",.25)+f'<line x1="472" y1="520" x2="472" y2="2000" stroke="{RED}" stroke-width="4" stroke-dasharray="14 8"/>'+T(458,640,"divisa nova do lote (14 m de frente)",13,True,RED,-90)
# ANTES: o que sai (vermelho)
ter_ant=tb+lotcut
ter_ant+=D(748,820,404,22)+T(950,812,"parede da varanda: sai e vai 1,00 m para os fundos",12,True,RED)
ter_ant+=D(748,1163,224,16)+D(740,1388,236,18)+T(860,1530,"fundos do dormitório avançam 0,50 m",12,True,RED)
# DEPOIS
ter_dep=tb+lotcut
# apagar o que sai (inclui rótulos antigos)
ter_dep+=E(760,770,120,24)+E(748,822,404,22)+E(748,1163,224,18)+E(740,1386,240,22)
ter_dep+=E(800,915,110,40)+E(880,675,160,40)+E(800,1110,160,40)+E(790,1330,170,50)+E(760,1262,160,40)+E(800,1190,130,50)
# novas paredes
ter_dep+=W(735,755,13,90)+W(748,755,404,12)                              # nova parede da cozinha (1,00 m para os fundos), com porta P05
ter_dep+=E(985,755,170,12)+f'<line x1="985" y1="761" x2="1150" y2="761" stroke="#2f8fd0" stroke-width="4"/>'+T(1068,748,"P05 · 2,45 × 2,10 (correr)",11,False,"#2f8fd0")
ter_dep+=W(748,1153,224,11)                                              # fundo do banheiro (1,30 m)
ter_dep+=W(960,1163,12,74)+E(960,1170,12,57)                              # parede dir. da despensa + porta
ter_dep+=W(748,1237,224,11)                                              # fundo da despensa / frente do dormitório
ter_dep+=W(735,1403,13,35)+W(960,1403,12,35)+W(735,1425,237,13)           # dormitório +0,50 m para a frente
ter_dep+=E(960,1290,12,57)                                                # porta nova do dormitório
# ambientes novos
ter_dep+=N(750,767,210,282)+N(750,1163,210,74)+N(750,1248,210,177)+N(750,1061,210,92)
ter_dep+=room(850,900,"COZINHA","4,00 m de compr.",15)+room(855,1108,"BANHEIRO","1,30 m",12)+room(855,1204,"DESPENSA","1,05 m",12)+room(855,1340,"DORMITÓRIO","2,50 m",13)
ter_dep+=room(945,690,"VARANDA","≈ 1,80 m de prof.",13)
ter_dep+=rd(750,767,960,1049,"2,97","4,00")+rd(750,1061,960,1153,"2,97","1,30",hy=1075)+rd(750,1163,960,1237,"2,97","1,05",hy=1176)+rd(750,1248,960,1425,"2,97","2,50")
ter_dep+=rd(748,630,1150,755,"5,68","1,82",hy=640)+rd(1160,630,1290,826,"1,86","2,56",hy=640)
ter_dep+=rd(975,1235,1295,1688,"4,52","6,40",hy=1520,vx=990)
ter_dep+=dimh(812,750,1295,"7,70 (cozinha + sala de jantar)")
