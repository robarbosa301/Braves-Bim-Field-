import re,base64
D="/home/user/Braves-Bim-Field-/projetos/3321/"
sv=open("/tmp/claude-0/s/195186018990/scratchpad/r3/impl.svg",encoding="utf-8").read()
sv=sv.replace('id="cp"','id="cpX"').replace('url(#cp)','url(#cpX)')
def strip(h,tag): return re.sub(r'<!--%s-->.*?<!--/%s-->'%(tag,tag),'',h,flags=re.S)
dims='''<h3>Dimensões reais</h3><ul><li>Lote <b>14,00 × 40,00 m</b> (560 m²).</li><li>Muro da fachada até a garagem: <b>6,07 m</b>; até a frente da casa: <b>7,00 m</b>.</li><li>Comprimento da casa (térreo): <b>15,00 m</b>, com 7,97 m de largura.</li><li>Recuos laterais da casa: <b>3,81 m</b> (esq.) e <b>2,22 m</b> (dir.).</li><li>Casa até a piscina: <b>6,50 m</b>. Piscina até a área gourmet: <b>3,00 m</b>. Casa até a área gourmet: <b>14,00 m</b>.</li><li>Piscina <b>4,50 × 3,00 m</b>, a 0,50 m do muro direito. Laje da área gourmet: <b>4,00 m</b> de profundidade.</li></ul>'''
quadro='''<h3>Quadro de áreas (estimativa)</h3><table class="qa"><tr><td>Lote</td><td>560,00 m²</td></tr><tr><td>Projeção da casa (base R03 148,96 + suíte ≈ 8,6 + banheiros dos quartos ≈ 10,8)</td><td>≈ 168 m²</td></tr><tr><td>Laje da área gourmet (4,00 × 14,00 m)</td><td>≈ 56 m²</td></tr><tr><td><b>Taxa de ocupação</b> (≈ 224 m², máx. 50% = 280 m²)</td><td><b>≈ 40%</b></td></tr><tr><td>Impermeável: projeção 224 + piscina 13,5 + deque ≈ 8,5 + pavimentação ≈ 63</td><td>≈ 309 m²</td></tr><tr><td><b>Permeabilidade</b> (≈ 251 m², mín. 20% = 112 m²)</td><td><b>≈ 45%</b></td></tr><tr><td>Área construída (R03 259,49 + suíte + banheiros + gourmet, sem subsolo)</td><td>≈ 333 m²</td></tr></table><p class="nt">Estimativa feita sobre a R03. Piscina e deque tratados como impermeáveis. Confirmar com o regime do lote.</p>'''
css='''.qa{width:100%;border-collapse:collapse;font-size:9pt;margin:1mm 0}.qa td{border-bottom:.2mm solid #ddd;padding:.8mm 1mm;vertical-align:top}.qa td:last-child{white-space:nowrap;text-align:right}.nt{font-size:7.5pt;color:#555;margin:1mm 0}.ip h3{font-family:"Barlow Condensed";text-transform:uppercase;font-size:14pt;margin:0 0 1.5mm;color:#B8975A}.ip ul{margin:0 0 3mm;padding-left:4.5mm;font-size:9pt;line-height:1.35}.ip svg{height:100%;width:auto;max-width:100%}'''
# ---- comparativo: página 4 (paisagem)
c=open(D+"comparativo-clientes.html",encoding="utf-8").read(); c=strip(c,"IMPL")
logo=re.search(r'<img src="(data:image/png;base64,[^"]+)"',c).group(1)
pg=f'''<!--IMPL--><section class="gp ip"><div class="hd"><img src="{logo}"><div><div class="k">Comparativo · implantação completa</div><h1>Casa, área gourmet e piscina no terreno</h1></div><div class="cl">Projeto 3321 · Valentim Marivaldo · Irituia</div></div>
<div style="flex:1;min-height:0;display:grid;grid-template-columns:118mm 1fr;gap:8mm;padding-top:3mm"><div style="height:100%;display:flex;justify-content:center">{sv}</div><div style="column-count:1">{dims}{quadro}</div></div></section><!--/IMPL-->'''
c=c.replace("</style>",css+"</style>",1) if ".qa{" not in c else c
c=c.replace("</body>",pg+"</body>"); open(D+"comparativo-clientes.html","w",encoding="utf-8").write(c)
# ---- memorial: seção 03 + renumera pontos a definir
m=open(D+"memorial-alteracoes.html",encoding="utf-8").read(); m=strip(m,"IMPL")
sec=f'''<!--IMPL--><h2><span>03</span>Implantação e dimensões reais</h2><div style="display:grid;grid-template-columns:70mm 1fr;gap:6mm"><div class="ip" style="height:170mm">{sv}</div><div class="ip">{dims}{quadro}</div></div><!--/IMPL-->'''
m=m.replace("<h2><span>03</span>Pontos a definir</h2>",sec+"<h2><span>04</span>Pontos a definir</h2>")
m=m.replace("</style>",css+".ip svg{height:170mm}</style>",1)
m=m.replace("<li><b>Taxa de ocupação e permeabilidade.</b> Recalcular o quadro de áreas com o lote de 560 m², a laje existente (≈ 56 m²) e as ampliações.</li>","<li><b>Taxa de ocupação e permeabilidade.</b> O quadro acima é uma estimativa. Recalcular com o regime do lote, o deque e a pavimentação reais.</li><li><b>Piscina.</b> A piscina de 4,50 × 3,00 m foi posicionada no quintal, a 3,00 m da área gourmet. Ao lado da casa sobram só ≈ 2,22 m.</li>")
open(D+"memorial-alteracoes.html","w",encoding="utf-8").write(m)
# ---- prancha: 2ª folha
p=open(D+"prancha-alteracoes.html",encoding="utf-8").read(); p=strip(p,"IMPL")
logo2=re.search(r'<img src="(data:image/png;base64,[^"]+)"',p).group(1)
imp=f'''<!--IMPL--><div class="sheet p2 ip" style="page-break-before:always"><div class="frame"></div><div class="top"><img src="{logo2}"><div><div class="k">Braves Engenharia · BIM</div><h1>Projeto 3321 · Implantação completa</h1></div></div>
<div style="flex:1;min-height:0;display:grid;grid-template-columns:1fr 110mm;gap:8mm;padding:4mm 6mm 6mm"><div style="height:100%;display:flex;justify-content:center">{sv}</div><div style="font-size:11pt">{dims}{quadro}<div class="pr" style="margin-top:6mm">ALT · 02/02</div></div></div></div><!--/IMPL-->'''
p=p.replace("</style>",css.replace("9pt","11pt").replace("14pt","18pt")+"</style>",1).replace("ALT · 01/01","ALT · 01/02").replace("</body>",imp+"</body>")
open(D+"prancha-alteracoes.html","w",encoding="utf-8").write(p)
