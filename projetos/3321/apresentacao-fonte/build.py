import json
import subprocess,base64,sys
D="/tmp/claude-0/s/195186018990/scratchpad/ap/"
r=subprocess.run(["npx","esbuild","src/main.js","--bundle","--minify","--format=iife","--outfile=out.js"],cwd=D,capture_output=True,text=True);print(r.stderr[-600:])
js=open(D+"out.js",encoding="utf-8").read().replace("</script","<\\/script")
PL={k:base64.b64encode(open('/tmp/claude-0/s/195186018990/scratchpad/ap/plantas/%s.jpg'%k,'rb').read()).decode() for k in ('ter_antes','ter_depois','sup_antes','sup_depois','imp_depois')}
logo=base64.b64encode(open("/home/user/Braves-Bim-Field-/marca/logo.png","rb").read()).decode()
html='''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Projeto 3321 | Da planta à casa | Braves Engenharia</title>
<meta name="claude:search" content="Apresentação animada em 3D de uma reforma residencial: a planta vira maquete isométrica e mostra o que será demolido (vermelho) e construído (verde). Há três modos: animação por capítulos, exploração livre da maquete e plantas de antes e depois. Estilo escuro com detalhes dourados, da Braves Engenharia.">
<link rel="icon" href="data:image/png;base64,'''+logo+'''">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Barlow:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap">
<style>
:root{--bg:#080808;--card:#171717;--gold:#DEC28D;--fd:"Barlow Condensed","Arial Narrow",sans-serif;--fb:"Barlow","Segoe UI",sans-serif;--fm:"JetBrains Mono",ui-monospace,monospace}
*{box-sizing:border-box}html,body{margin:0;height:100%;background:var(--bg);color:#fff;font-family:var(--fb);overflow:hidden}
#cv{position:fixed;inset:0;width:100%;height:100%;display:block;cursor:grab;touch-action:none}#cv:active{cursor:grabbing}
#labels{position:fixed;inset:0;pointer-events:none;overflow:hidden}
.lb{position:absolute;left:0;top:0;display:flex;align-items:center;gap:8px;white-space:nowrap;opacity:0;font-size:13px;font-weight:600;background:rgba(8,8,8,.82);border:1px solid rgba(222,194,141,.45);border-radius:99px;padding:4px 12px 4px 4px;backdrop-filter:blur(4px)}
.lb b{width:22px;height:22px;border-radius:50%;color:#080808;font:700 12px var(--fm);display:flex;align-items:center;justify-content:center}
.lb span{padding-left:6px}.lb b+span{padding-left:0}
.lb.sm{background:none;border:0;backdrop-filter:none;font-size:11px;color:#e8e8e8;text-shadow:0 1px 3px #000;padding:0;font-family:var(--fm);letter-spacing:.04em}
.lb.dim{background:none;border:0;color:var(--gold);font:500 12px var(--fm);letter-spacing:.14em;text-transform:uppercase;padding:0;text-shadow:0 1px 4px #000}
.lb.tag{border-color:#85DFA3;color:#85DFA3}
#logo{position:fixed;left:28px;top:22px;display:flex;align-items:center;gap:12px;z-index:3}
#logo img{width:46px;height:46px;border-radius:11px}
#logo div{font:600 11px var(--fm);letter-spacing:.2em;text-transform:uppercase;color:var(--gold);line-height:1.5}#logo div b{display:block;color:#fff;font:700 19px var(--fd);letter-spacing:.08em}
#proj{position:fixed;right:28px;top:26px;text-align:right;font:500 11px var(--fm);letter-spacing:.16em;text-transform:uppercase;color:#a9a9a9;z-index:3;line-height:1.6}#proj b{color:#fff;font-weight:500}
#cap{position:fixed;left:28px;bottom:88px;max-width:min(340px,46vw);background:linear-gradient(180deg,rgba(23,23,23,.9),rgba(14,14,14,.92));border:1px solid rgba(222,194,141,.32);border-radius:18px;padding:14px 18px;z-index:3;display:none;backdrop-filter:blur(8px)}
#cap.in{animation:cap .7s cubic-bezier(.2,.8,.2,1)}@keyframes cap{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
#chn{font:500 11px var(--fm);letter-spacing:.2em;color:var(--gold)}#chp{font:500 11px var(--fm);letter-spacing:.14em;text-transform:uppercase;color:#a9a9a9;margin-left:10px}
#cht{font:700 27px/1.05 var(--fd);text-transform:uppercase;margin:5px 0 5px}#chs{font-size:13.5px;color:#cfcfcf;line-height:1.4}
#ctl{position:fixed;left:28px;right:28px;bottom:26px;display:flex;align-items:center;gap:12px;z-index:3}
#ctl button{background:var(--card);color:#fff;border:1px solid rgba(222,194,141,.35);border-radius:99px;height:38px;min-width:38px;padding:0 14px;font:500 12px var(--fm);letter-spacing:.08em;cursor:pointer}
#ctl button:hover{border-color:var(--gold);color:var(--gold)}
#bar{position:relative;flex:1;height:6px;background:#2a2a2a;border-radius:9px;cursor:pointer}#fill{height:100%;background:var(--gold);border-radius:9px;pointer-events:none}
#bar .tick{position:absolute;top:-6px;width:4px;min-width:0;height:18px;padding:0;background:#6b6b6b;border:0;border-radius:2px;transform:translateX(-2px)}
#bar .tick:hover{background:var(--gold)}
#ba{display:flex;gap:0}#ba button:first-child{border-radius:99px 0 0 99px}#ba button:last-child{border-radius:0 99px 99px 0;border-left:0}
#intro{position:fixed;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;z-index:2;text-align:center;pointer-events:none}
#intro img{width:132px;height:132px;border-radius:28px;box-shadow:0 0 90px rgba(222,194,141,.35);animation:pop 1.6s cubic-bezier(.2,.8,.2,1) both}
@keyframes pop{from{opacity:0;transform:scale(.6)}to{opacity:1;transform:none}}
#intro .k{font:500 12px var(--fm);letter-spacing:.34em;color:var(--gold);margin-top:26px;text-transform:uppercase;animation:up 1.2s .6s both}
#intro h1{font:700 clamp(40px,7vw,92px)/.95 var(--fd);text-transform:uppercase;margin:12px 0 8px;letter-spacing:.02em;animation:up 1.2s .9s both}
#intro p{font-size:clamp(14px,1.6vw,20px);color:#cfcfcf;margin:0;animation:up 1.2s 1.2s both}
@keyframes up{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}
#outro{position:fixed;right:28px;bottom:96px;z-index:3;text-align:right;opacity:0;pointer-events:none}
#outro b{font:700 30px var(--fd);text-transform:uppercase;display:block}#outro span{font:500 11px var(--fm);letter-spacing:.18em;color:var(--gold);text-transform:uppercase}
#lgd{position:fixed;right:28px;top:96px;display:flex;align-items:center;gap:8px;font:500 11px var(--fm);letter-spacing:.14em;text-transform:uppercase;color:#d6d6d6;background:rgba(23,23,23,.82);border:1px solid #2a2a2a;border-radius:99px;padding:8px 14px;z-index:5}#lgd i{width:11px;height:11px;border-radius:3px;display:inline-block}#lgd i:not(:first-child){margin-left:10px}#plv{position:fixed;inset:0;background:rgba(8,8,8,.96);z-index:30;display:none;flex-direction:column;padding:84px 28px 20px}#plv.on{display:flex}#plv .ph{display:flex;align-items:center;gap:18px;flex-wrap:wrap}#plv .ph b{font:700 26px var(--fd);text-transform:uppercase;letter-spacing:.02em;color:#fff;margin-right:auto}#plv .tabs{display:flex;gap:4px;background:#171717;border:1px solid #2a2a2a;border-radius:99px;padding:3px}#plv .tabs button{background:none;border:0;color:#bbb;font:500 11px var(--fm);letter-spacing:.12em;text-transform:uppercase;padding:8px 14px;border-radius:99px;cursor:pointer}#plv .tabs button.on{background:var(--gold);color:#080808}#pclose{background:#171717;border:1px solid #2a2a2a;color:#fff;width:38px;height:38px;border-radius:50%;cursor:pointer;font-size:15px}#pclose:hover{border-color:var(--gold);color:var(--gold)}#plv .pb{flex:1;min-height:0;display:flex;justify-content:center;gap:22px;padding:16px 0 8px;overflow:auto}#plv .pb figure{margin:0;display:flex;flex-direction:column;align-items:center;gap:8px;min-height:0}#plv .pb figcaption{font:500 11px var(--fm);letter-spacing:.2em;text-transform:uppercase;color:var(--gold)}#plv .pb img{max-height:calc(100vh - 262px);max-width:100%;width:auto;border-radius:8px;background:#fff;object-fit:contain}#plv .pn{font:500 10px var(--fm);letter-spacing:.14em;color:#777;text-transform:uppercase;text-align:center}#pl{border-right:1px solid #333}#modes{position:fixed;top:22px;left:50%;transform:translateX(-50%);display:flex;gap:4px;background:rgba(23,23,23,.95);border:1px solid rgba(222,194,141,.35);border-radius:99px;padding:4px;z-index:40;backdrop-filter:blur(8px)}#modes button{background:none;border:0;color:#cfcfcf;font:600 13px var(--fb);letter-spacing:.02em;padding:10px 18px;border-radius:99px;cursor:pointer;display:flex;align-items:center;gap:8px}#modes button i{font-style:normal;font-size:14px;opacity:.8}#modes button:hover{color:#fff}#modes button.on{background:var(--gold);color:#080808}
#ctl button{height:44px}#play{min-width:132px;font:600 13px var(--fb)!important;letter-spacing:.02em!important;background:var(--gold)!important;color:#080808!important;border-color:var(--gold)!important}
#chips{flex:1;display:flex;gap:6px;min-width:0}#chips button{position:relative;flex:1;min-width:0;overflow:hidden;display:flex;align-items:center;gap:8px;padding:0 12px;height:44px;border-radius:12px!important;text-align:left;font:500 12.5px var(--fb)!important;letter-spacing:0!important;color:#bdbdbd}#chips button b{flex:none;width:22px;height:22px;border-radius:50%;background:#2a2a2a;color:#fff;font:600 11px var(--fm);display:grid;place-items:center;position:relative;z-index:1}#chips button span{position:relative;z-index:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#chips button u{position:absolute;left:0;top:0;bottom:0;width:0;background:rgba(222,194,141,.22);z-index:0}#chips button.on{border-color:var(--gold);color:#fff}#chips button.on b{background:var(--gold);color:#080808}#chips button.done b{background:#5b5b5b}
#v3{display:none;align-items:center;gap:8px;flex:1}#v3 button{padding:0 18px;font:600 13px var(--fb)!important;letter-spacing:.02em!important}#v3 button.on{background:var(--gold)!important;color:#080808!important;border-color:var(--gold)!important}#v3 span{font:500 11px var(--fm);letter-spacing:.12em;text-transform:uppercase;color:#9a9a9a;margin-left:10px}
body.m3d #chips,body.m3d #play{display:none}body.m3d #v3{display:flex}body.m3d #cap,body.m3d #outro{display:none!important}body.noui #modes{display:none}
@media(max-width:900px){#chips button span{display:none}#modes button{padding:9px 12px;font-size:12px}#v3 span{display:none}}#note{position:fixed;left:28px;bottom:68px;font:400 10px var(--fm);color:#7d7d7d;z-index:3;letter-spacing:.04em}
body.noui #ctl,body.noui #cap,body.noui #proj,body.noui #note{display:none}
@media(max-width:700px){#proj{display:none}#cap{bottom:92px;padding:14px 16px}#cht{font-size:26px}}
</style></head><body>
<canvas id="cv"></canvas><div id="labels"></div>
<div id="logo"><img src="data:image/png;base64,'''+logo+'''" alt="Braves"><div>Braves Engenharia<b>BIM FIELD</b></div></div>
<div id="proj"><b>Projeto 3321</b><br>Residência Valentim Marivaldo<br>Irituia</div>
<div id="intro"><img src="data:image/png;base64,'''+logo+'''" alt="Braves Engenharia"><div class="k">Braves Engenharia · apresenta</div><h1>Da planta<br>à casa</h1><p>Projeto 3321 · Residência Valentim Marivaldo</p></div>
<div id="outro"><span>Braves Engenharia</span><b>BIM · Compatibilização · Quantitativos</b></div>
<div id="cap"><div><span id="chn"></span><span id="chp"></span></div><div id="cht"></div><div id="chs"></div></div>
<div id="lgd"><i style="background:#FF5A5A"></i>Demolir<i style="background:#35E07A"></i>Construir<i style="background:#c9d1d9"></i>Existente</div>
<div id="plv"><div class="ph"><b>Plantas do projeto</b><div class="tabs" id="ptab"><button data-p="ter" class="on">Térreo</button><button data-p="sup">1º Pavimento</button><button data-p="imp">Terreno todo</button></div><div class="tabs" id="pmod"><button data-m="ab">Antes · Depois</button><button data-m="a">Antes</button><button data-m="d">Depois</button></div><button id="pclose" title="Fechar (Esc)">✕</button></div><div class="pb" id="pbody"></div><div class="pn">Esquema ilustrativo · medidas aproximadas · sujeito a projeto executivo</div></div>
<div id="note">Ilustração esquemática · medidas aproximadas · sujeito a projeto executivo</div>
<div id="modes"><button data-mode="anim" class="on"><i>▶</i>Animação</button><button data-mode="3d"><i>⟲</i>Explorar em 3D</button><button data-mode="plan"><i>▦</i>Plantas</button></div>
<div id="ctl"><button id="play">❚❚  Pausar</button><div id="chips"></div><div id="v3"><button data-v="orig">Projeto original</button><button data-v="novo" class="on">Com modificações</button><span>Arraste para girar · role para aproximar</span></div></div>
<script>window.__PL='''+json.dumps(PL)+''';'''+js+'''</script></body></html>'''
open("/home/user/Braves-Bim-Field-/projetos/3321/apresentacao-cliente.html","w",encoding="utf-8").write(html);print(len(html))
