import json, sys, subprocess, numpy as np, unicodedata
from reels import REELS, REPL
D="/tmp/claude-0/-home-user-Braves-Bim-Field-/3f640666-8982-5ee9-9c23-19b2a7448cf6/scratchpad/plenaria/"
raw=subprocess.run(["ffmpeg","-loglevel","error","-i",D+"voz.wav","-f","f32le","-ac","1","-ar","16000","-"],capture_output=True).stdout
a=np.frombuffer(raw,np.float32); rms=np.array([np.sqrt(np.mean(a[i:i+320]**2)+1e-12) for i in range(0,len(a)-320,160)])
floor=np.percentile(rms,10); THR=0.0015
tr=json.load(open(D+"trans.json")); WORDS=[w for s in tr for w in s['w']]
ne=json.load(open(D+"trans_ne.json")); NEW=[w for s in ne for w in s['w']]
# gagueira: 'a norma NBR, a norma NBR' (289.4-290.6) -> manter só a segunda
WORDS=[w for w in WORDS if not (289.5<=w['s']<=292.0 and w['w'].strip() in ('a','norma'))]
WORDS+= [dict(w=' a',s=290.66,e=291.14),dict(w=' norma',s=291.14,e=291.82)]
WORDS.sort(key=lambda w:w['s'])
EXTRA={'r00_apresentacao':[(2.14,2.36),(17.36,18.14)],'r01_crescimento':[(52.74,53.04)],'r03_lote10x20':[(138.44,138.72)]}
EXCL4=[(172.93,173.3),(173.73,174.2),(180.78,181.02),(184.25,184.52),(191.33,191.57),(191.60,192.16)]
EXCL8=[(172.93,173.22),(173.73,174.2)]
EXCL=[(289.12,290.62),(141.84,142.96),(143.48,145.22),(74.10,76.86)]
WORDS=[w for w in WORDS if not any(x<=(w['s']+w['e'])/2<=y for x,y in EXCL)]
WORDS+=[dict(w=' o',s=141.78,e=141.84),dict(w=' se',s=145.22,e=145.30),dict(w=' eu',s=145.30,e=145.34)]
WORDS.sort(key=lambda w:w['s'])
def norm(s): return unicodedata.normalize('NFKD',s.lower()).encode('ascii','ignore').decode().strip(" ,.?!…-")
FILL=[]
for i,w in enumerate(NEW):
    t=norm(w['w'])
    if t in ('ne','hum','ahn','eh','hm') and (w['e']-w['s'])>=0.10 and not (i>0 and norm(NEW[i-1]['w'])=='ne' and w['s']-NEW[i-1]['s']<0.5): FILL.append((w['s'],w['e']))
    elif t=='e' and w['w'].strip().lower().startswith('é') and (w['e']-w['s']>0.30 or (i+1<len(NEW) and NEW[i+1]['s']-w['e']>0.30)): FILL.append((w['s'],w['e']))
print("fillers detectados:",len(FILL),[ (round(s,1),round(e,1)) for s,e in FILL])
def valley(t,lo,hi):
    i0=max(0,int((t+lo)*100)); i1=min(len(rms)-1,int((t+hi)*100)); return (i0+int(np.argmin(rms[i0:i1+1])))/100.0
MINP=0.26
res={}
for rid,title,sect,trig,pieces in REELS:
    subs=[]; words=[]; t_out=0.0; cur=0
    for (t0,t1,fix) in pieces:
        ws=[w for w in WORDS if t0-0.03<=(w['s']+w['e'])/2<=t1+0.03]
        if not ws: continue
        s2=valley(ws[0]['s'],-0.05,0.02); e2=valley(ws[-1]['e'],-0.02,0.10)
        keep=np.zeros(int(e2*100)+2,bool); keep[int(s2*100):int(e2*100)]=True
        for (xs,xe) in (EXCL+EXCL8 if rid=='r08_resumo' else (EXCL+EXCL4 if rid=='r04_zoneamento' else EXCL+EXTRA.get(rid,[]))):
            xs=valley(xs,-0.05,0.05); xe=valley(xe,-0.05,0.05)
            if xe>s2 and xs<e2: keep[max(0,int(xs*100)):int(xe*100)]=False
        for (fs,fe) in FILL:
            if fe>s2 and fs<e2: keep[max(0,int((fs-0.02)*100)):int((fe+0.03)*100)+1]=False
        j=int(s2*100); i1=int(e2*100)
        while j<i1:
            if rms[j]<THR:
                k=j
                while k<i1 and rms[k]<THR: k+=1
                PAD=8 if rid in ('r08_resumo','r04_zoneamento') else 7
                if (k-j)/100.0>(0.22 if rid in ('r08_resumo','r04_zoneamento') else MINP):
                    keep[j+PAD:max(j+PAD,k-PAD)]=False
                j=k
            else: j+=1
        runs=[]; j=int(s2*100)
        while j<i1:
            if keep[j]:
                k=j
                while k<i1 and keep[k]: k+=1
                if (k-j)/100.0>=0.15: runs.append((j/100.0,k/100.0))
                j=k
            else: j+=1
        for (rs,re_) in runs:
            subs.append(dict(s=round(rs,3),e=round(re_,3),o0=round(t_out,3),o1=round(t_out+re_-rs,3))); t_out+=re_-rs
        first=len(subs)-len(runs)
        runs_sub=subs[first:]
        if rid=='r08_resumo': ws=[w for w in ws if not any(x<=(w['s']+w['e'])/2<=y for x,y in EXCL8)]
        if rid=='r04_zoneamento': ws=[w for w in ws if not any(x<=(w['s']+w['e'])/2<=y for x,y in EXCL4)]
        if rid in EXTRA: ws=[w for w in ws if not any(x<=(w['s']+w['e'])/2<=y for x,y in EXTRA[rid])]
        for w in ws:
            mid=(w['s']+w['e'])/2
            best=min(runs_sub,key=lambda sb:0 if sb['s']<=mid<=sb['e'] else min(abs(mid-sb['s']),abs(mid-sb['e'])))
            dist=0 if best['s']<=mid<=best['e'] else min(abs(mid-best['s']),abs(mid-best['e']))
            if dist>0.5: continue
            tx=w['w'].strip()
            if tx.startswith('-') and words: words[-1]['w']+=tx; continue
            core=tx.lower().strip(',.?!')
            if core in REPL: tx=REPL[core]+(tx[-1] if tx[-1] in ',.?!' else '')
            ws_=min(max(w['s'],best['s']),best['e']); we_=min(max(w['e'],ws_+0.05),best['e']+0.2)
            ts=best['o0']+(ws_-best['s']); te=best['o0']+(we_-best['s'])
            if fix is not None: cur=fix
            else:
                k_=norm(tx)
                if k_ in trig: cur=trig[k_]
            if words and ts<words[-1]['s']+0.09: ts=words[-1]['s']+0.09; te=max(te,ts+0.1)
            words.append(dict(w=tx,s=round(ts,3),e=round(te,3),sec=cur))
    res[rid]=dict(title=title,sectors=sect,subs=subs,words=words,total=round(t_out,2))
    print(rid,round(t_out,1),"s",len(subs),"cortes",len(words),"palavras")
json.dump(res,open(D+"cortes_all.json","w"),ensure_ascii=False,indent=1)
