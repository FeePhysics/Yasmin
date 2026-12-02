import random,html
src=open('/home/user/Yasmin/.claude/skills/CreatedbookbyYasmin/gen3.py').read().split('\n')
seg='\n'.join(src[86:src.index([l for l in src if l.startswith('def sol')][0])])
ns={'html':html};exec(seg,ns)
LET=list('abcdkmnptwyABDEKMNPRTWXY')
def gen(seed):
    rnd=random.Random(seed);Q=[];seen=set();lastL=None
    # (form, ranges for coef a and answer v)
    plan=[('Lxa',(2,9),(2,12)),('axL',(2,9),(2,12)),('Ldiv',(2,12),(2,15)),('Lxa',(3,12),(3,12)),('Ldiv',(3,9),(5,40)),
          ('axL',(4,12),(3,12)),('Lxa',(6,15),(2,9)),('Ldiv',(4,12),(10,60)),('axL',(2,9),(10,30)),('Ldiv',(2,9),(12,99)),
          ('aL',(2,9),(2,12)),('Lfr',(2,9),(5,20)),('aL',(3,12),(5,20)),('aL',(2,9),(10,40)),('Lfr',(3,9),(10,50)),
          ('aL',(4,12),(10,30)),('Lfr',(5,12),(10,99)),('aL',(6,15),(5,25)),('Lfr',(2,9),(50,150)),('aL',(3,9),(15,50)),
          ('aL',(4,9),(50,150)),('Lfr',(7,15),(20,60)),('aL',(5,12),(100,250)),('Lfr',(3,9),(100,999)),('aL',(6,15),(30,99)),
          ('Lfr',(4,12),(50,150)),('Ldiv',(11,25),(10,40)),('aL',(11,25),(10,50)),('Lxa',(12,25),(20,60)),('Lfr',(6,9),(1000,1200))]
    for form,ar,vr in plan:
        while True:
            a=rnd.randint(*ar);v=rnd.randint(*vr)
            L=rnd.choice(LET)
            if L==lastL or (form in('Lxa','axL') and L in 'xX'): continue
            if a in (1,10) or v in (1,) : continue
            if (form,a,v) in seen: continue
            break
        seen.add((form,a,v));lastL=L
        if form=='Lxa': e=(f'{L} × {a}',a*v);st=f'{L} = {a*v} ÷ {a}'
        elif form=='axL': e=(f'{a} × {L}',a*v);st=f'{L} = {a*v} ÷ {a}'
        elif form=='aL': e=(f'{a}{L}',a*v);st=f'{L} = {a*v} ÷ {a}'
        elif form=='Ldiv': e=(f'{L} ÷ {a}',v);st=f'{L} = {v} × {a}'
        else: e=(('fr',L,a),v);st=f'{L} = {v} × {a}'
        ans=a*v if form in('Ldiv','Lfr') else v
        lhs,rhs=e
        if form in('Ldiv','Lfr'): ans=v*a;rhs=v
        else: ans=v
        # verify
        if form=='Ldiv' or form=='Lfr': assert ans//a==rhs and ans%a==0
        else: assert a*ans==rhs
        Q.append(dict(form=form,L=L,a=a,lhs=lhs,rhs=rhs,ans=ans,st=st))
    return Q
def lhs_html(q):
    l=q['lhs']
    if isinstance(l,tuple): return f'<span class="fr"><span>{l[1]}</span><span>{l[2]}</span></span>'
    return html.escape(l)
css=ns['css']+'''
.bar .main{font-size:15pt}
.cmd{font-weight:700;font-size:9.6pt;color:#10244a;padding:0 1mm}.cmd b{display:inline-block;background:#1c3a6b;color:#fff;border-radius:2mm;padding:1.2mm 2.4mm .5mm;line-height:1.25;margin-right:1.5mm}.cmd i{font-style:normal;color:#4a6aa8}
.cols{flex:1;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-auto-flow:column;grid-template-rows:repeat(10,1fr);gap:2mm 3mm;min-height:0;margin-bottom:3mm}
.it{position:relative;display:flex;flex-direction:column;justify-content:space-between;border:1.3px solid #c6d4ee;border-left:1.8mm solid var(--c);border-radius:3mm;background:rgba(255,255,255,.75);padding:1.2mm 2.4mm 1.2mm 2.4mm;min-height:0}
.row{display:flex;align-items:center;gap:2mm;flex:1}
.it .n{position:static;flex:0 0 6.4mm;width:6.4mm;height:6.4mm;line-height:6.4mm;font-size:8.8pt}
.eq{font-family:Mali;font-weight:700;font-size:13pt;color:#10244a;white-space:nowrap;display:flex;align-items:center;letter-spacing:.2mm}
.fr{display:inline-flex;flex-direction:column;align-items:center;line-height:1.02;margin:0 .6mm;font-size:.95em}
.fr span:first-child{border-bottom:1.4px solid #10244a;padding:0 1mm}
.ar{display:flex;align-items:center;justify-content:flex-end;gap:1.4mm}
.sol{margin-right:auto;font-size:8.4pt;color:#4a6aa8;font-weight:600;white-space:nowrap}
.ab{display:flex;align-items:center;gap:1.2mm;font-family:Mali;font-weight:700;font-size:11pt;color:#1c3a6b;white-space:nowrap}
.ab .bl{display:inline-flex;align-items:center;justify-content:center;width:17mm;height:6.4mm;border:1.3px solid #7c97c8;border-radius:1.8mm;background:#eef3fc;color:#d0342c;font-size:11.5pt}
'''
def header(right,setno):
    return f'<div class="bar"><span></span><div class="ttl"><span class="main"><b>{setno}</b>การแก้สมการโดยวิธีย้ายข้าง (คูณ, หาร)</span><span class="lev">(คณิตศาสตร์ ป.4 · ชุดที่ {setno} · 30 ข้อ)</span></div><span class="pill">{right}</span></div>'
info='<div class="info"><span>ชื่อ - นามสกุล</span><span class="fill" style="flex:1"></span><span>ชั้น</span><span class="fill" style="width:16mm"></span><span>เลขที่</span><span class="fill" style="width:14mm"></span><span>วันที่</span><span class="fill" style="width:22mm"></span><span>คะแนน</span><span class="fill" style="width:14mm"></span><span>/ 30</span></div><div class="cmd"><b>คำสั่ง</b>หาค่าของตัวแปรในแต่ละสมการ <i>(ย้ายข้าง: คูณ ↔ หาร)</i></div>'
def item(i,q,key):
    sol=f'<span class="sol">{html.escape(q["st"])}</span>' if key else ''
    return f'<div class="it c{i%3}"><div class="row"><span class="n">{i+1}</span><span class="eq">{lhs_html(q)}&nbsp;=&nbsp;{q["rhs"]}</span></div><div class="ar">{sol}<span class="ab">{q["L"]} =<span class="bl">{q["ans"] if key else ""}</span></span></div></div>'
def page(Q,setno,key):
    return f'<div class="pg"><img class="wm" src="logo.png">{header("เฉลย ชุดที่ "+str(setno) if key else "ครั้งที่ "+str(setno),setno)}{"" if key else info}<div class="sec"><span class="p">ข้อ 1–30</span><span class="h">{"คูณ ย้ายไปเป็น หาร · หาร ย้ายไปเป็น คูณ" if key else "เรียงลงมาตามคอลัมน์"}</span></div><div class="cols">{"".join(item(i,q,key) for i,q in enumerate(Q))}</div>{ns["footer"](None)}</div>'
S1,S2=gen(1301),gen(1302)
for s,Q in ((1,S1),(2,S2)):
    for i,q in enumerate(Q):
        l=q['lhs'];print(s,i+1,(f"{l[1]}/{l[2]}" if isinstance(l,tuple) else l),'=',q['rhs'],'|',q['st'],'=',q['ans'])
k1=set((q['form'],q['a'],q['ans']) for q in S1);k2=set((q['form'],q['a'],q['ans']) for q in S2);print('overlap',k1&k2)
body=page(S1,1,False)+page(S2,2,False)+page(S1,1,True)+page(S2,2,True)
open('md.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css}</style>'+body)
