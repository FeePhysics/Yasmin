import random,html
s=open('../p4_muldiv_big/genbig.py').read()
g={};exec(s,g)
ns=g['ns']
LET=list('ABCDEFGHJKLMNPQRTUVWYZ')
rnd=random.Random(1415)
Q=[];seen=set()
def add(form,L,a,b):
    # a,b ints; returns sides
    if form=='nV':   lhs,rhs,ans,st=('fr',str(a),L),str(b),a//b,f'{L} = {a} ÷ {b}'       # a/L = b
    elif form=='b_nV': lhs,rhs,ans,st=str(b),('fr',str(a),L),a//b,f'{L} = {a} ÷ {b}'   # b = a/L
    elif form=='aV':  lhs,rhs,ans,st=f'{a}{L}',str(b),b//a,f'{L} = {b} ÷ {a}'          # aL = b
    elif form=='b_aV':lhs,rhs,ans,st=str(b),f'{a}{L}',b//a,f'{L} = {b} ÷ {a}'          # b = aL
    elif form=='Va':  lhs,rhs,ans,st=('fr',L,str(a)),str(b),a*b,f'{L} = {b} × {a}'      # L/a = b
    elif form=='b_Va':lhs,rhs,ans,st=str(b),('fr',L,str(a)),a*b,f'{L} = {b} × {a}'      # b = L/a
    Q.append(dict(L=L,lhs=lhs,rhs=rhs,ans=ans,st=st,form=form,a=a,b=b))
def pick(form,cr,vr,mult=1,ansmult=1):
    while True:
        c=rnd.randint(*cr)*mult; v=rnd.randint(*vr)*ansmult
        if c in (1,10) and mult==1: continue
        key=(c,v)
        if key in seen or c==v: continue
        seen.add(key);return c,v
alt=lambda i:'nV' if i%3!=2 else 'b_nV'
used=set()
def mk(k,form,qr,nr,zero=False):
    L=LET[k%len(LET)]
    while True:
        q=rnd.randint(*qr)
        if zero and rnd.random()<.5: q*=10
        lo=-(-nr[0]//q); hi=nr[1]//q
        if hi<lo or hi<2: continue
        v=rnd.randint(max(lo,2),hi); n=q*v
        if q==v or (n,q) in used or v in(1,) or q in(1,10): continue
        used.add((n,q)); add(form,L,n,q); return
for i in range(10): mk(i,alt(i),(2,9),(10,99))
for i in range(10): mk(10+i,alt(i+1),(2,9),(100,999))
for i in range(10): mk(20+i,alt(i+2),(2,9),(1000,9999),zero=True)
for i in range(10): mk(30+i,alt(i),(11,29),(100,999) if i%2==0 else (1000,9999))
# replace single-digit divisors in 21-30 with 2-digit divisors (keep others unchanged)
r2=random.Random(2121)
for k in range(20,30):
    q=Q[k]
    if q['b']>=10: continue
    while True:
        d=r2.randint(11,39)
        if d%10==0: continue
        v=r2.randint(-(-1000//d),9999//d); n=d*v
        if (n,d) in used or v<20: continue
        used.add((n,d));break
    del Q[k]; Q.insert(k,None)
    tmp=len(Q); add(q['form'],q['L'],n,d); Q[k]=Q.pop()
# verify
from fractions import Fraction as F
for i,q in enumerate(Q):
    x=q['ans']
    def ev(side):
        if isinstance(side,tuple):
            t=x if side[1]==q['L'] else int(side[1]); d=x if side[2]==q['L'] else int(side[2]); return F(t,d)
        if side.endswith(q['L']): return int(side[:-1])*x
        return int(side)
    assert ev(q['lhs'])==ev(q['rhs']) and x>0 and isinstance(x,int),(i,q)
def sh(side): return f'{side[1]}/{side[2]}' if isinstance(side,tuple) else side
for i,q in enumerate(Q): print('Q',i+1,sh(q['lhs']),'=',sh(q['rhs']),'|',q['st'],'=',q['ans'])
def side_html(sd):
    if isinstance(sd,tuple): return f'<span class="fr"><span>{sd[1]}</span><span>{sd[2]}</span></span>'
    return html.escape(sd)
css=g['css']+'''
.pg{padding:5mm 8mm 10mm;gap:1.5mm}
.c20{flex:1;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-flow:column;grid-template-rows:repeat(20,1fr);gap:1.3mm 3.4mm;min-height:0;margin-bottom:3mm}
.o1{display:flex;align-items:center;gap:2.2mm;border:1.2px solid #c6d4ee;border-left:1.6mm solid var(--c);border-radius:2.4mm;background:rgba(255,255,255,.78);padding:0 2.4mm;min-height:0}
.o1 .n{position:static;flex:0 0 6.2mm;width:6.2mm;height:6.2mm;line-height:6.2mm;font-size:8.6pt}
.o1 .eq{font-size:12.6pt}
.o1 .fr{font-size:.92em;line-height:.95}
.o1 .ab{font-size:11pt}.o1 .ab .bl{width:22mm;height:6.4mm;font-size:11.5pt}
.o1 .st{font-size:7.6pt;color:#4a6aa8;font-weight:600;margin-left:1.4mm;white-space:nowrap}
.k .o1 .ab .bl{width:17mm}
'''
def header(right):
    return f'<div class="bar"><span></span><div class="ttl"><span class="main"><b>6</b>การแก้สมการโดยวิธีย้ายข้าง (คูณ, หาร)</span><span class="lev">(คณิตศาสตร์ ป.4 · ตัวแปรเป็นตัวส่วน · หลักสิบ–พัน · 40 ข้อ)</span></div><span class="pill">{right}</span></div>'
info='<div class="info"><span>ชื่อ - นามสกุล</span><span class="fill" style="flex:1"></span><span>ชั้น</span><span class="fill" style="width:16mm"></span><span>เลขที่</span><span class="fill" style="width:14mm"></span><span>วันที่</span><span class="fill" style="width:22mm"></span><span>คะแนน</span><span class="fill" style="width:14mm"></span><span>/ 40</span></div><div class="cmd"><b>คำสั่ง</b>หาค่าของตัวแปรในแต่ละสมการ <i>(ย้ายข้าง: คูณ ↔ หาร)</i></div>'
def it1(i,key):
    q=Q[i]
    st=f'<span class="st">{html.escape(q["st"])}</span>' if key else ''
    return f'<div class="o1 c{(i//10)%3}"><span class="n">{i+1}</span><span class="eq">{side_html(q["lhs"])}&nbsp;=&nbsp;{side_html(q["rhs"])}</span>{st}<span class="ab">{q["L"]} =<span class="bl">{q["ans"] if key else ""}</span></span></div>'
def pg1(key):
    return f'<div class="pg{" k" if key else ""}"><img class="wm" src="logo.png">{header("เฉลย" if key else "40 ข้อ")}{"" if key else info}<div class="sec"><span class="p">ข้อ 1–40</span><span class="h">{"ตัวแปรเป็นตัวหาร: ตัวแปร = ตัวตั้ง ÷ ผลหาร" if key else "เรียงลงมาตามคอลัมน์ · ทดเลขในกระดาษทด"}</span></div><div class="c20">{"".join(it1(i,key) for i in range(40))}</div>{ns["footer"](None)}</div>'
open('den.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css}</style>'+pg1(False)+pg1(True))
