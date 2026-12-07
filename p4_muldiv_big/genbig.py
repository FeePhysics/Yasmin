import random,html,re
s=open('../p4_muldiv/genmd.py').read()
g={};exec(s[:s.index("S1,S2=gen(1301)")],g)
ns,lhs_html,LET=g['ns'],g['lhs_html'],g['LET']
old=set()
for seed in (1301,1302,1312):
    old|={(q['a'],q['ans']) for q in g['gen'](seed)}
def gen(seed):
    rnd=random.Random(seed);Q=[];seen=set();lastL=None
    F3=['Lxa','axL','Ldiv'];F2=['aL','Lfr']
    plan=[(F3[i%3],(6,19),(12,99)) for i in range(10)]+[(F2[i%2],(11,29),(20,150)) for i in range(10)]+\
         [((F3+F2)[i%5],(12,29),(30,250)) for i in range(10)]+[((F2+F3)[i%5],(13,39),(60,400)) for i in range(8)]+[('Lfr',(3,9),(1000,2999)),('aL',(21,49),(100,300))]
    for form,ar,vr in plan:
        while True:
            a=rnd.randint(*ar);v=rnd.randint(*vr);L=rnd.choice(LET)
            if L==lastL or (form in('Lxa','axL') and L in 'xX') or a%10==0 or v%10==0: continue
            if (a,v) in seen or (a,v) in old: continue
            break
        seen.add((a,v));lastL=L
        if form in('Ldiv','Lfr'): rhs,ans=v,a*v;st=f'{L} = {v} × {a}'
        else: rhs,ans=a*v,v;st=f'{L} = {a*v} ÷ {a}'
        lhs={'Lxa':f'{L} × {a}','axL':f'{a} × {L}','aL':f'{a}{L}','Ldiv':f'{L} ÷ {a}','Lfr':('fr',L,a)}[form]
        Q.append(dict(form=form,L=L,a=a,lhs=lhs,rhs=rhs,ans=ans,st=st))
    return Q
Q=gen(4001)
# items 1-10: small numbers (1-digit multiplier/divisor)
def small10(seed):
    rnd=random.Random(seed);out=[];seen=set(old)|{(q['a'],q['ans']) for q in Q[10:]};F3=['Lxa','axL','Ldiv']
    prev=Q[10]['L']
    for i in range(10):
        form=F3[i%3]
        while True:
            a=rnd.randint(3,9);v=rnd.randint(3,15);L=rnd.choice(LET)
            if v==10 or L==prev or (form in('Lxa','axL') and L in 'xX') or (a,v) in seen: continue
            break
        seen.add((a,v));prev=L
        if form=='Ldiv': rhs,ans=v,a*v;st=f'{L} = {v} × {a}'
        else: rhs,ans=a*v,v;st=f'{L} = {a*v} ÷ {a}'
        lhs={'Lxa':f'{L} × {a}','axL':f'{a} × {L}','Ldiv':f'{L} ÷ {a}'}[form]
        out.append(dict(form=form,L=L,a=a,lhs=lhs,rhs=rhs,ans=ans,st=st))
    return out
Q=small10(4100)+Q[10:]
for i,q in enumerate(Q):
    l=q['lhs'];print(i+1,(f"{l[1]}/{l[2]}" if isinstance(l,tuple) else l),'=',q['rhs'],'|',q['st'],'=',q['ans'])
css=ns['css']+'''
.bar .main{font-size:15pt}
.cmd{font-weight:700;font-size:9.6pt;color:#10244a;padding:0 1mm}.cmd b{display:inline-block;background:#1c3a6b;color:#fff;border-radius:2mm;padding:1.2mm 2.4mm .5mm;line-height:1.25;margin-right:1.5mm}.cmd i{font-style:normal;color:#4a6aa8}
.cols{flex:1;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-flow:column;grid-template-rows:repeat(10,1fr);gap:2mm 3.4mm;min-height:0;margin-bottom:3mm}
.it{display:flex;flex-direction:column;border:1.3px solid #c6d4ee;border-left:1.8mm solid var(--c);border-radius:3mm;background:rgba(255,255,255,.75);padding:1.2mm 2.6mm;min-height:0}
.row{display:flex;align-items:center;gap:2.4mm}
.it .n{position:static;flex:0 0 7mm;width:7mm;height:7mm;line-height:7mm;font-size:9.4pt}
.eq{font-family:Mali;font-weight:700;font-size:14pt;color:#10244a;white-space:nowrap;display:flex;align-items:center;letter-spacing:.2mm}
.fr{display:inline-flex;flex-direction:column;align-items:center;line-height:1.02;margin:0 .6mm;font-size:.95em}
.fr span:first-child{border-bottom:1.4px solid #10244a;padding:0 1mm}
.ab{margin-left:auto;display:flex;align-items:center;gap:1.4mm;font-family:Mali;font-weight:700;font-size:12pt;color:#1c3a6b;white-space:nowrap}
.ab .bl{display:inline-flex;align-items:center;justify-content:center;width:24mm;height:7.4mm;border:1.3px solid #7c97c8;border-radius:2mm;background:#eef3fc;color:#d0342c;font-size:12.5pt}
.wk{flex:1;margin:1.2mm 0 0 9.4mm;border-top:1px dashed #cfdbef;position:relative}
.wk span{font-size:7.4pt;color:#9db6e0;font-weight:700}
.sol{margin:1.4mm 0 0 9.4mm;font-family:Mali;font-weight:700;font-size:10.5pt;color:#4a6aa8}
'''
def header(right):
    return f'<div class="bar"><span></span><div class="ttl"><span class="main"><b>4</b>การแก้สมการโดยวิธีย้ายข้าง (คูณ, หาร)</span><span class="lev">(คณิตศาสตร์ ป.4 · ชุดเลขใหญ่ · 40 ข้อ)</span></div><span class="pill">{right}</span></div>'
info='<div class="info"><span>ชื่อ - นามสกุล</span><span class="fill" style="flex:1"></span><span>ชั้น</span><span class="fill" style="width:16mm"></span><span>เลขที่</span><span class="fill" style="width:14mm"></span><span>วันที่</span><span class="fill" style="width:22mm"></span><span>คะแนน</span><span class="fill" style="width:14mm"></span><span>/ 40</span></div><div class="cmd"><b>คำสั่ง</b>หาค่าของตัวแปรในแต่ละสมการ <i>(ย้ายข้าง: คูณ ↔ หาร)</i></div>'
def item(i,key):
    q=Q[i]
    body=f'<div class="sol">{html.escape(q["st"])} = {q["ans"]}</div>' if key else '<div class="wk"><span>วิธีทำ</span></div>'
    return f'<div class="it c{(i//10)%3}"><div class="row"><span class="n">{i+1}</span><span class="eq">{lhs_html(q)}&nbsp;=&nbsp;{q["rhs"]}</span><span class="ab">{q["L"]} =<span class="bl">{q["ans"] if key else ""}</span></span></div>{body}</div>'
def page(p,key):
    a=p*20
    return f'<div class="pg{" k" if key else ""}"><img class="wm" src="logo.png">{header("เฉลย" if key else "ชุดเลขใหญ่")}{info.replace("แต่ละสมการ <i>","แต่ละสมการ พร้อมแสดงวิธีทำ <i>") if (p==0 and not key) else ""}<div class="sec"><span class="p">ข้อ {a+1}–{a+20}</span><span class="h">{"คูณ ย้ายไปเป็น หาร · หาร ย้ายไปเป็น คูณ" if key else "เรียงลงมาตามคอลัมน์"}</span></div><div class="cols">{"".join(item(i,key) for i in range(a,a+20))}</div>{ns["footer"](None)}</div>'
open('big.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css}</style>'+page(0,False)+page(1,False)+page(0,True)+page(1,True))
# ---- 1-page layout: 40 items, 2 cols x 20 rows ----
css1=css+'''
.pg{padding:5mm 8mm 10mm;gap:1.5mm}
.c20{flex:1;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-flow:column;grid-template-rows:repeat(20,1fr);gap:1.3mm 3.4mm;min-height:0;margin-bottom:3mm}
.o1{display:flex;align-items:center;gap:2.2mm;border:1.2px solid #c6d4ee;border-left:1.6mm solid var(--c);border-radius:2.4mm;background:rgba(255,255,255,.78);padding:0 2.4mm;min-height:0}
.o1 .n{position:static;flex:0 0 6.2mm;width:6.2mm;height:6.2mm;line-height:6.2mm;font-size:8.6pt}
.o1 .eq{font-size:12.6pt}
.o1 .fr{font-size:.82em;line-height:.98}
.o1 .ab{font-size:11pt}.o1 .ab .bl{width:22mm;height:6.4mm;font-size:11.5pt}
.o1 .st{font-size:7.4pt;color:#4a6aa8;font-weight:600;margin-left:1.4mm;white-space:nowrap}
.k .o1 .ab .bl{width:15mm}.k .o1 .eq{font-size:11.6pt}
'''
def it1(i,key):
    q=Q[i]
    st=f'<span class="st">{html.escape(q["st"])}</span>' if key else ''
    return f'<div class="o1 c{(i//10)%3}"><span class="n">{i+1}</span><span class="eq">{lhs_html(q)}&nbsp;=&nbsp;{q["rhs"]}</span>{st}<span class="ab">{q["L"]} =<span class="bl">{q["ans"] if key else ""}</span></span></div>'
def pg1(key):
    return f'<div class="pg{" k" if key else ""}"><img class="wm" src="logo.png">{header("เฉลย" if key else "ชุดเลขใหญ่")}{"" if key else info}<div class="sec"><span class="p">ข้อ 1–40</span><span class="h">{"คูณ ย้ายไปเป็น หาร · หาร ย้ายไปเป็น คูณ" if key else "เรียงลงมาตามคอลัมน์ · ทดเลขในกระดาษทด"}</span></div><div class="c20">{"".join(it1(i,key) for i in range(40))}</div>{ns["footer"](None)}</div>'
open('big1.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css1}</style>'+pg1(False)+pg1(True))
