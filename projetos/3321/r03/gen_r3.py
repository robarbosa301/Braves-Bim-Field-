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
# laje existente (azul) – área gourmet
ter_dep+=f'<rect x="1077" y="140" width="250" height="370" fill="none" stroke="#1f5fc0" stroke-width="5" stroke-dasharray="14 8"/>'
ter_dep+=T(1202,330,"ÁREA GOURMET",13,True,"#1f5fc0")+T(1202,346,"(laje existente · ver nota)",11,False,"#1f5fc0")
# ================= 1º PAVIMENTO =================
VBS=(470,470,1010,1345)
sb=base("sup.png",1500,2270)
sup_ant=sb
sup_ant+=D(955,625,12,262)+D(561,625,185,262)
sup_ant+=D(746,986,225,12)+T(860,992,"",1)
sup_ant+=T(860,760,"sala íntima vira SUÍTE",13,True,RED)+T(860,1055,"banheiro social + escritório viram CLOSET",12,True,RED)
sup_dep=sb+'<defs><pattern id="pu" width="35.4" height="35.4" patternUnits="userSpaceOnUse" x="575" y="1402"><rect width="35.4" height="35.4" fill="#f4f3ee"/><path d="M35.4 0H0V35.4" fill="none" stroke="#d3d0c6" stroke-width="1"/></pattern></defs>'
sup_dep+=E(752,640,198,230)+E(752,892,198,215)+E(752,1118,198,106)+E(752,1240,198,152)+E(752,1410,198,260)  # rótulos antigos
sup_dep+=E(752,975,198,30)                                                  # tira a parede entre banheiro social e escritório
sup_dep+=W(953,888,12,504)+E(953,1305,12,57)   # parede direita da coluna esquerda; porta do escritório para o corredor
sup_dep+=E(800,876,57,12)+E(790,1112,57,14)   # portas: suíte→closet, closet→banheiro da suíte
# ampliação da suíte à esquerda
sup_dep+=W(565,626,13,262)+W(565,626,181,12)+W(565,876,183,12)               # novas paredes da suíte
sup_dep+=E(733,640,15,230)                                                  # abre a parede esquerda antiga
sup_dep+=W(955,626,12,262)+E(955,795,12,57)
# porta da suíte para o corredor: mais para baixo (livra o acesso do corredor à sacada), abrindo para dentro da suíte
sup_dep+=f'<line x1="958" y1="852" x2="901" y2="852" stroke="{BLK}" stroke-width="2.5"/><path d="M901 852 A57 57 0 0 1 958 795" fill="none" stroke="{BLK}" stroke-width="1.2"/>'
sup_dep+=f'<rect x="915" y="817" width="30" height="14" rx="7" fill="#fff" stroke="#1d5fa8" stroke-width="1.4"/>'+T(930,827,"P12",9,True,"#1d5fa8")+T(990,830,"0,80 × 2,10",9,False,"#1d5fa8")                                  # parede suíte|corredor (+ porta)
# sacada nos fundos
sup_dep+=T(905,598,"SACADA (como está)",13,True,"#7c3fd6")
# ambientes novos
sup_dep+=N(578,638,377,238)+N(746,888,205,214)+N(746,1127,205,97)+N(746,1237,205,155)
# piso uniforme da sala + sacada (mesma textura em toda a área)
for (fx,fy,fw,fh) in ((575,1402,171,360),(746,1502,312,260),(896,1402,162,100)):
    sup_dep+=R(fx,fy,fw,fh,"url(#pu)")
sup_dep+=R(746,1402,150,100,"#FF9F43",.30)
sup_dep+=room(745,745,"SUÍTE","≈ 18 m²",16)+room(850,985,"CLOSET","≈ 9 m²",14)+room(850,1165,"BANHEIRO DA SUÍTE","≈ 4,8 m²",11)+room(850,1322,"ESCRITÓRIO","≈ 6,3 m²",13)
sup_dep+=room(820,1450,"LAVABO","≈ 2,4 m²",12)+room(850,1600,"SALA DE ESTAR + SACADA","ambiente único · ≈ 7,0 × 5,2 m",14)
sup_dep+=W(746,1402,150,12)+W(884,1402,12,93)+W(746,1489,150,12)+E(884,1425,12,57)
# marcação do cliente (verde): saem as paredes da esquerda e da frente da sala; sala + sacada viram um ambiente só, com todo o contorno em vidro
sup_dep+=R(731,1492,17,206,"url(#pu)")+R(746,1670,312,34,"url(#pu)")+R(565,1402,510,368,'#aaa',.16)
sup_dep+=f'<line x1="570" y1="1402" x2="570" y2="1768" stroke="#2f8fd0" stroke-width="6" stroke-dasharray="5 3"/><line x1="570" y1="1768" x2="1075" y2="1768" stroke="#2f8fd0" stroke-width="6" stroke-dasharray="5 3"/><line x1="1075" y1="1694" x2="1075" y2="1768" stroke="#2f8fd0" stroke-width="6" stroke-dasharray="5 3"/>'
GL="#2f8fd0"
sup_dep+=f'<line x1="565" y1="640" x2="565" y2="1768" stroke="#7c3fd6" stroke-width="2.5" stroke-dasharray="10 6"/>'
sup_dep+=f'<rect x="590" y="1012" width="150" height="34" rx="8" fill="#fff" stroke="#7c3fd6" stroke-width="1.6"/>'+T(665,1027,"alinhado: a ampliação da suíte",10,True,"#7c3fd6")+T(665,1040,"= avanço da sacada da frente",10,True,"#7c3fd6")
def pill(x,y,t,w): return f'<rect x="{x-w/2}" y="{y-9}" width="{w}" height="18" rx="9" fill="#fff" stroke="{GL}" stroke-width="1.6"/>'+T(x,y+4,t,11,True,GL)
sup_dep+=pill(640,1450,"VIDRO piso a teto",120)+pill(640,1580,"VIDRO piso a teto",120)+pill(820,1768,"VIDRO piso a teto · fachada da frente",230)
sup_dep+=f'<line x1="602" y1="1450" x2="572" y2="1450" stroke="{GL}" stroke-width="2"/><polygon points="572,1450 581,1445 581,1455" fill="{GL}"/><line x1="602" y1="1580" x2="572" y2="1580" stroke="{GL}" stroke-width="2"/><polygon points="572,1580 581,1575 581,1585" fill="{GL}"/>'
# vidro também no lado de cima da sacada (marcação do cliente em ciano)
sup_dep+=f'<line x1="570" y1="1402" x2="746" y2="1402" stroke="{GL}" stroke-width="6" stroke-dasharray="5 3"/>'+pill(660,1388,"VIDRO piso a teto",120)
# legenda
sup_dep+=f'<rect x="478" y="478" width="250" height="52" rx="6" fill="#fff" stroke="#999"/><line x1="490" y1="496" x2="530" y2="496" stroke="{GL}" stroke-width="6" stroke-dasharray="5 3"/>'+T(540,500,"vidro de piso a teto",11,True,BLK,anc="start")+f'<rect x="490" y="510" width="40" height="10" fill="#35E07A" fill-opacity=".4"/>'+T(540,519,"ambiente novo ou ampliado",11,True,BLK,anc="start")
# banheiros novos dos quartos (1,20 m para fora, lado direito)
for (y0,h,n) in ((565,267,"QUARTO 02"),(832,284,"QUARTO 01")):
    sup_dep+=R(1320,y0,85,h,"#35E07A",.35)+W(1320,y0,85,10)+W(1320,y0+h-10,85,10)+W(1395,y0,10,h)
    sup_dep+=T(1362,y0+h/2-8,"BANHEIRO",11)+T(1362,y0+h/2+6,"1,20 m",10,False,"#333")+T(1362,y0+h/2+19,"(todo o comprimento do quarto)",8,False,"#333")
# portas dos quartos para os banheiros (0,80 m, perto da parede do centro, abrindo para dentro do banheiro) e janelas dos banheiros
def pbanh(y1,y2,hy,sweep,tag_):
    o=E(1303,y1,17,57)+f'<line x1="1318" y1="{hy}" x2="1375" y2="{hy}" stroke="{BLK}" stroke-width="2.5"/><path d="M1375 {hy} A57 57 0 0 {sweep} 1318 {y2 if hy==y1 else y1}" fill="none" stroke="{BLK}" stroke-width="1.2"/>'
    return o
sup_dep+=pbanh(760,817,817,0,"P10")+pbanh(847,904,847,1,"P11")
sup_dep+=f'<rect x="1337" y="{775}" width="30" height="14" rx="7" fill="#fff" stroke="#1d5fa8" stroke-width="1.4"/>'+T(1352,785,"P10",9,True,"#1d5fa8")+f'<rect x="1337" y="{865}" width="30" height="14" rx="7" fill="#fff" stroke="#1d5fa8" stroke-width="1.4"/>'+T(1352,875,"P11",9,True,"#1d5fa8")
sup_dep+=T(1290,790,"0,80 × 2,10",9,False,"#1d5fa8",anc="end")
for (yc,tg) in ((640,"J12"),(1010,"J13")):
    sup_dep+=E(1393,yc-35,14,70)+f'<rect x="1393" y="{yc-35}" width="12" height="70" fill="none" stroke="{BLK}" stroke-width="1.6"/><line x1="1399" y1="{yc-35}" x2="1399" y2="{yc+35}" stroke="#4aa0d8" stroke-width="3"/>'
    sup_dep+=f'<rect x="1355" y="{yc-7}" width="30" height="14" rx="7" fill="#fff" stroke="#1d5fa8" stroke-width="1.4"/>'+T(1370,yc+3,tg,9,True,"#1d5fa8")+T(1370,yc+20,"1,00 × 0,60 / 1,50",8,False,"#1d5fa8")
sup_dep+=dimh(1135,1320,1405,"1,20")
sup_dep+=T(1362,1155,"recuo lateral cai para ≈ 0,55 m",10,True,RED)
sup_dep+=rd(578,638,955,876,"5,32","3,36",hy=652,vx=591)+dimh(905,565,746,"2,56 (ampliação)")
sup_dep+=rd(746,888,953,1105,"2,92","3,07",hy=902)+rd(746,1127,953,1224,"2,92","1,51",hy=1140)+rd(746,1237,953,1392,"2,92","2,19",hy=1250)
sup_dep+=rd(746,1402,884,1489,"1,95","1,23",hy=1412,vx=757)+rd(570,1500,1063,1768,"7,03","5,17",hy=1512,vx=585)
sup_dep+=rd(1075,572,1305,832,"3,25","3,59",hy=584,vx=1088)+rd(1075,838,1305,1100,"3,25","3,70",hy=850,vx=1088)
sup_dep+=rd(967,638,1063,876,"1,36","",hy=652)
OUT=f'''<!doctype html><meta charset=utf-8><body style="margin:0;background:#fff;font-family:Arial">
<div style="display:grid;grid-template-columns:640px 640px;gap:14px;padding:14px;width:1300px">
<div><h3 style="margin:4px">TÉRREO · ANTES (projeto 123, R03) · em vermelho o que sai</h3>{svg(VBT,ter_ant)}</div>
<div><h3 style="margin:4px">TÉRREO · DEPOIS · em verde o que muda</h3>{svg(VBT,ter_dep)}</div>
<div><h3 style="margin:4px">1º PAVIMENTO · ANTES (projeto 123, R03)</h3>{svg(VBS,sup_ant)}</div>
<div><h3 style="margin:4px">1º PAVIMENTO · DEPOIS · em verde o que muda</h3>{svg(VBS,sup_dep)}</div></div></body>'''
open(S+"r3.html","w",encoding="utf-8").write(OUT)
