exec(open("/tmp/claude-0/s/195186018990/scratchpad/r3/impl_head.py").read())
import base64
PX=lambda x:472+70.8*x
PY=lambda y:2180-70.8*y
def rc(x0,y0,x1,y1,f="none",s="#111",sw=2,extra=""): return f'<rect x="{PX(x0):.1f}" y="{PY(y1):.1f}" width="{(x1-x0)*70.8:.1f}" height="{(y1-y0)*70.8:.1f}" fill="{f}" stroke="{s}" stroke-width="{sw}" {extra}/>'
def ln(x0,y0,x1,y1,c="#111",sw=2): return f'<line x1="{PX(x0):.1f}" y1="{PY(y0):.1f}" x2="{PX(x1):.1f}" y2="{PY(y1):.1f}" stroke="{c}" stroke-width="{sw}"/>'
def tx(x,y,t,sz=15,w=700,c="#111",a="middle",rot=0):
    tr=f' transform="rotate({rot} {PX(x):.1f} {PY(y):.1f})"' if rot else ''
    return f'<text x="{PX(x):.1f}" y="{PY(y):.1f}" font-size="{sz}" font-weight="{w}" fill="{c}" text-anchor="{a}" font-family="Barlow,Arial"{tr}>{t}</text>'
GF="#c9f2d9";GG="#35E07A";DG="#0a7a3a";BL="#1f5fc0"
o=tb+lotcut
# reaproveita o desenho do térreo 'depois' (tudo que vem depois da imagem base e do corte do lote)
o=ter_dep
# cobre o topo do lote de 30 m e prolonga até 40 m
o+=f'<rect x="380" y="-720" width="1120" height="1255" fill="#fff"/><rect x="380" y="-720" width="86" height="3000" fill="#fff"/><rect x="1464" y="-720" width="60" height="3000" fill="#fff"/>'
o+=f'<rect x="466" y="{PY(40)-6:.0f}" width="12" height="{PY(0)-PY(40)+10:.0f}" fill="#bbb" stroke="#999"/>'
o+=f'<rect x="1451" y="{PY(40)-6:.0f}" width="12" height="{PY(0)-PY(40)+10:.0f}" fill="#bbb" stroke="#999"/>'
o+=f'<rect x="466" y="{PY(40)-12:.0f}" width="997" height="12" fill="#bbb" stroke="#999"/>'
o+=f'<line x1="472" y1="{PY(40):.0f}" x2="472" y2="520" stroke="{RED}" stroke-width="4" stroke-dasharray="14 8"/>'
# recuos
o+=f'<line x1="{PX(1.5):.0f}" y1="{PY(40)}" x2="{PX(1.5):.0f}" y2="{PY(5)}" stroke="#85b9a0" stroke-width="1.5" stroke-dasharray="10 8"/><line x1="{PX(12.5):.0f}" y1="{PY(40)}" x2="{PX(12.5):.0f}" y2="{PY(5)}" stroke="#85b9a0" stroke-width="1.5" stroke-dasharray="10 8"/>'
o+=tx(7,41.0,"FUNDOS · muro h = 2,50 m",14,600,"#666")
# ---------- área gourmet ----------
o+=rc(0,36,14,40,"#f3f1ec","#999",1.5,'stroke-dasharray="10 6"')
o+=rc(.25,36.3,1.55,39.8,GF,GG,2)
for i in range(10): o+=ln(.25,36.3+i*.35,1.55,36.3+i*.35,GG,1.2)
o+=ln(.9,39.5,.9,36.6,DG,2.5)+tx(.9,40.45,"escada · subsolo",13,600,DG)
o+=rc(2.3,36,4.3,38,GF,"#111",4)+rc(2.3,38,4.3,40,GF,"#111",4)
o+=tx(3.3,36.95,"BANHEIRO",14)+tx(3.3,38.95,"DEPÓSITO",14)
for yc in (37.0,39.0): o+=rc(2.22,yc-.4,2.38,yc+.4,"#fff","#fff",0)+ln(2.3,yc-.4,3.1,yc-.4,"#1d5fa8",3)
o+=rc(4.3,37.2,4.44,38.8,"#111","#111",1)+tx(4.55,38.0,"TV",14,700,"#111","start")
o+=rc(5.5,37.5,9.7,38.6,"#e8c9a0","#8a5a2b",2)+tx(7.6,38.05,"MESA · 12 LUGARES",14,700,"#6a3f12")
for i in range(6):
    x=5.55+i*.7; o+=rc(x,36.95,x+.45,37.4,"#555","#222",1)+rc(x,38.7,x+.45,39.15,"#555","#222",1)
o+=rc(13.1,36.4,14,40,GF,GG,2.5)+rc(10.9,39.3,14,40,GF,GG,2.5)
o+=tx(11.9,37.5,"CHURRASQUEIRA",14,700,DG)+tx(11.9,37.15,"+ armários",12,500,DG)
o+=tx(7,35.55,"ÁREA GOURMET · 14,00 × ≈ 4,00 m (laje existente)",16,700,BL)
# ---------- piscina ----------
o+=rc(10.0,24.4,14,30.1,"#f4efe3","#bbb",1.2,'stroke-dasharray="6 5"')
o+=rc(10.5,25.0,13.5,29.5,"#bfe6f5","#1f78b4",4)
for i in range(1,6): o+=ln(10.5,25.0+i*.75,13.5,25.0+i*.75,"#9fd3ea",1)
o+=tx(12.0,27.4,"PISCINA",18,700,"#0b5a86")+tx(12.0,26.95,"4,50 × 3,00 m",15,700,"#0b5a86")
# cotas da piscina
o+=ln(13.5,23.2,13.5,23.2)
o+=ln(10.5,24.0,13.5,24.0,"#d33",2)+tx(12,23.65,"3,00",14,700,"#d33")
o+=ln(13.8,25.0,13.8,29.5,"#d33",2)+tx(13.55,27.2,"4,50",14,700,"#d33","middle",-90)
o+=ln(13.5,30.4,14.0,30.4,"#d33",1.5)+tx(13.75,30.6,"0,50",11,700,"#d33")
# nota: espaço ao lado da casa
o+=ln(11.8,8,11.8,8)
# cotas gerais do lote
o+=ln(0,-1.3,14,-1.3,"#d33",2)+tx(7,-1.9,"14,00 m",16,700,"#d33")
o+=ln(-.4,0,-.4,40,"#d33",2)+tx(-.8,20,"40,00 m",16,700,"#d33","middle",-90)
o+=tx(7,-2.8,"RUA",16,700,"#666")
W,H=1060,PY(-2.8)+720
vb=(380,-720,1120,3112)
sv=f'<svg viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}" xmlns="http://www.w3.org/2000/svg"><defs><clipPath id="cp"><rect x="{vb[0]}" y="{vb[1]}" width="{vb[2]}" height="{vb[3]}"/></clipPath></defs><g clip-path="url(#cp)">{o}</g></svg>'
open("impl.svg","w").write(sv)
b=lambda p:base64.b64encode(open(p,"rb").read()).decode()
logo=b("/home/user/Braves-Bim-Field-/marca/logo.png")
css='''*{box-sizing:border-box}body{margin:0;font-family:Barlow,Arial;color:#080808;background:#fff}@page{size:A3 portrait;margin:0}
.im{width:297mm;height:420mm;padding:10mm 12mm;display:flex;flex-direction:column;overflow:hidden}
.hd{display:flex;align-items:center;gap:5mm;border-bottom:.8mm solid #DEC28D;padding-bottom:3mm}.hd img{width:15mm;height:15mm;border-radius:3mm}
h1{font-family:"Barlow Condensed";text-transform:uppercase;font-size:26pt;line-height:1;margin:0}.k{font-family:"JetBrains Mono";font-size:7.5pt;letter-spacing:.14em;text-transform:uppercase;color:#555}
.cl{margin-left:auto;font-family:"JetBrains Mono";font-size:7.5pt;letter-spacing:.1em;text-transform:uppercase;color:#555;text-align:right}
.body{flex:1;min-height:0;display:grid;grid-template-columns:1fr 62mm;gap:6mm;padding-top:3mm}.body svg{height:100%;width:auto;aspect-ratio:1120/3112;max-width:100%;overflow:hidden;justify-self:center}
.side h3{font-family:"Barlow Condensed";text-transform:uppercase;font-size:14pt;margin:0 0 1.5mm;color:#B8975A}.side ul{margin:0 0 4mm;padding-left:4.5mm;font-size:9pt;line-height:1.35}.side li{margin-bottom:1.2mm}
.sw{display:inline-block;width:3.5mm;height:3mm;vertical-align:-.3mm;margin-right:1.5mm;border:.3mm solid #555}'''
doc=f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Barlow:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap"><title>Projeto 3321 | Implantação completa | Braves Engenharia</title><style>{css}</style></head><body><section class="im"><div class="hd"><img src="data:image/png;base64,{logo}"><div><div class="k">Implantação · planta completa com as modificações</div><h1>Casa, área gourmet e piscina</h1></div><div class="cl">Projeto 3321<br>Valentim Marivaldo · Irituia</div></div>
<div class="body">{sv}<div class="side"><h3>No terreno de 14 × 40 m</h3><ul><li><b>Térreo</b> com as modificações: cozinha de 4,00 m, banheiro, despensa e dormitório.</li><li><b>Área gourmet</b> nos fundos, na largura toda, sobre a laje existente.</li><li><b>Piscina de 4,50 × 3,00 m</b>, encostada no lado direito, a 0,50 m do muro.</li></ul>
<h3>Legenda</h3><ul><li><span class="sw" style="background:#c9f2d9"></span>ambiente novo ou ampliado</li><li><span class="sw" style="background:#bfe6f5"></span>piscina</li><li><span class="sw" style="background:#fff;border-color:#e0242c"></span>divisa nova do lote (14 m)</li><li>Pontilhado verde: recuos laterais de 1,5 m</li></ul>
<h3>A confirmar</h3><ul><li>Ao lado da casa sobram só ≈ 2,2 m até o muro. A piscina de 3,00 m de largura não cabe ali, então foi posicionada no quintal, atrás da casa, junto ao muro direito.</li><li>A piscina e o deque entram no cálculo de ocupação e de permeabilidade.</li><li>A planta da 123 tem 30 m de fundo. Os 10 m a mais, onde ficam a área gourmet e parte do quintal, foram desenhados aqui como estudo.</li><li>Distâncias e áreas aproximadas. Estudo para validação.</li></ul></div></div></section></body></html>'''
open("/home/user/Braves-Bim-Field-/projetos/3321/implantacao-completa.html","w",encoding="utf-8").write(doc)
