import random,html,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
s=open('../p4_muldiv_l14/genl14.py').read()
g={}
exec(s[:s.index("LET=list(")],g)          # loads genbig (css, ns)
ns=g['ns']
TH=list('กขคงจฉชซฌญฎฏฐฑฒณดตถทธนบปผฝพฟภมยรลวศษสหฬอฮ')
R=lambda a,b:list(range(a,b+1))
T=lambda *xs:list(xs)
PLAN=[('nV',R(2,9),R(3,12)),('nV',R(2,9),R(3,12)),('b_nV',R(2,9),R(3,12)),('b_nV',R(2,9),R(11,20)),('nV',R(2,9),R(11,20)),
('aV',R(11,15),R(6,15)),('aV',T(10,20),R(21,60)),('b_aV',R(12,19),R(20,40)),('b_aV',R(2,9),R(30,90)),('aV',T(20,30,40),R(21,49)),
('Va',R(2,9),R(20,99)),('Va',R(2,9),R(20,99)),('b_Va',R(2,9),R(101,900)),('b_Va',R(2,9),R(101,999)),('b_Va',T(10,20,50),R(20,200)),
('nV',T(10,20),R(40,200)),('nV',R(2,9),R(30,99)),('aV',R(2,9),R(50,200)),('Va',R(11,70),R(20,99)),('b_nV',T(20,30,40,50,60,70,80,90),R(101,400)),
('b_aV',R(2,9),R(50,200)),('b_Va',R(11,60),R(101,300)),('nV',R(11,49),R(21,99)),('b_aV',R(2,9),R(1000,1999)),('Va',R(11,60),R(101,600)),
('aV',R(11,39),R(21,99)),('b_nV',R(11,39),R(21,99)),('Va',R(11,49),R(21,99)),('b_aV',R(11,39),R(101,300)),('nV',R(2,9),R(1000,1500)),
('b_Va',R(2,9),R(1000,3000)),('aV',R(2,9),R(1001,2000)),('nV',R(11,29),R(101,300)),('Va',R(2,9),R(1000,4000)),('b_aV',R(11,49),R(21,99)),
('b_nV',R(11,49),R(101,200)),('aV',R(41,99),R(21,99)),('Va',R(11,99),R(101,400)),('b_nV',T(50,60,70,80,90),R(101,500)),('b_Va',T(50,60,70,80,90),R(101,999))]
assert len(PLAN)==40
def make(form,L,c,v):
    # c=coefficient (quotient for nV, multiplier for aV, divisor for Va); v=answer for nV/aV, quotient for Va
    if form=='nV':   return dict(lhs=('fr',str(c*v),L),rhs=str(c),ans=v,st=f'{L} = {c*v} ÷ {c}')
    if form=='b_nV': return dict(lhs=str(c),rhs=('fr',str(c*v),L),ans=v,st=f'{L} = {c*v} ÷ {c}')
    if form=='aV':   return dict(lhs=f'{c}{L}',rhs=str(c*v),ans=v,st=f'{L} = {c*v} ÷ {c}')
    if form=='b_aV': return dict(lhs=str(c*v),rhs=f'{c}{L}',ans=v,st=f'{L} = {c*v} ÷ {c}')
    if form=='Va':   return dict(lhs=('fr',L,str(c)),rhs=str(v),ans=c*v,st=f'{L} = {v} × {c}')
    if form=='b_Va': return dict(lhs=str(v),rhs=('fr',L,str(c)),ans=c*v,st=f'{L} = {v} × {c}')
def gen(seed,avoid):
    rnd=random.Random(seed);Q=[]
    for k,(form,cr,vr) in enumerate(PLAN):
        L=TH[k]
        while True:
            c=rnd.choice(cr);v=rnd.choice(vr)
            if c==v or (c,v) in avoid: continue
            break
        avoid.add((c,v));q=make(form,L,c,v);q['L']=L;Q.append(q)
    return Q
from fractions import Fraction as F
def check(Q):
    for q in Q:
        x=q['ans']
        def ev(sd):
            if isinstance(sd,tuple):
                t=x if sd[1]==q['L'] else int(sd[1]); d=x if sd[2]==q['L'] else int(sd[2]); return F(t,d)
            if sd.endswith(q['L']): return int(sd[:-1])*x
            return int(sd)
        assert ev(q['lhs'])==ev(q['rhs']) and x>0
av=set();S1=gen(1501,av);S2=gen(1502,av);S3=gen(1503,av);check(S1);check(S2);check(S3)
sh=lambda sd:f'{sd[1]}/{sd[2]}' if isinstance(sd,tuple) else sd
for n,S in ((1,S1),(2,S2),(3,S3)):
    for i,q in enumerate(S): print(n,i+1,sh(q['lhs']),'=',sh(q['rhs']),'|',q['st'],'=',q['ans'])
def side_html(sd):
    if isinstance(sd,tuple):
        tl=' tl' if any(ch in 'ฎฏฐญ' for ch in sd[1]) else ''
        return f'<span class="fr{tl}"><span>{sd[1]}</span><span>{sd[2]}</span></span>'
    return html.escape(sd)
css=g['g']['css']+'''
.pg{padding:5mm 8mm 10mm;gap:1.5mm}
.c20{flex:1;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-flow:column;grid-template-rows:repeat(20,1fr);gap:1.3mm 3.4mm;min-height:0;margin-bottom:3mm}
.o1{display:flex;align-items:center;gap:2.2mm;border:1.2px solid #c6d4ee;border-left:1.6mm solid var(--c);border-radius:2.4mm;background:rgba(255,255,255,.78);padding:0 2.4mm;min-height:0}
.o1 .n{position:static;flex:0 0 6.2mm;width:6.2mm;height:6.2mm;line-height:6.2mm;font-size:8.6pt}
.o1 .eq{font-size:12.6pt}
.o1 .fr{font-size:.92em;line-height:.95}
.o1 .fr span:first-child{padding-bottom:.22em}
.o1 .fr span:last-child{padding-top:.04em}
.o1 .fr.tl span:first-child{padding-bottom:.62em;line-height:.9}
.o1 .ab{font-size:11pt}.o1 .ab .bl{width:22mm;height:6.4mm;font-size:11.5pt}
.o1 .st{font-size:7.6pt;color:#4a6aa8;font-weight:600;margin-left:1.4mm;white-space:nowrap}
.k .o1 .ab .bl{width:17mm}
'''
def header(right,setno):
    return f'<div class="bar"><span></span><div class="ttl"><span class="main"><b>{setno}</b>การแก้สมการโดยวิธีย้ายข้าง (คูณ, หาร)</span><span class="lev">(คณิตศาสตร์ ป.4 · แนว Level 15 · ชุดที่ {setno} · 40 ข้อ)</span></div><span class="pill">{right}</span></div>'
info='<div class="info"><span>ชื่อ - นามสกุล</span><span class="fill" style="flex:1"></span><span>ชั้น</span><span class="fill" style="width:16mm"></span><span>เลขที่</span><span class="fill" style="width:14mm"></span><span>วันที่</span><span class="fill" style="width:22mm"></span><span>คะแนน</span><span class="fill" style="width:14mm"></span><span>/ 40</span></div><div class="cmd"><b>คำสั่ง</b>หาค่าของตัวแปรในแต่ละสมการ <i>(ย้ายข้าง: คูณ ↔ หาร)</i></div>'
def it1(Q,i,key):
    q=Q[i]
    st=f'<span class="st">{html.escape(q["st"])}</span>' if key else ''
    return f'<div class="o1 c{(i//10)%3}"><span class="n">{i+1}</span><span class="eq">{side_html(q["lhs"])}&nbsp;=&nbsp;{side_html(q["rhs"])}</span>{st}<span class="ab">{q["L"]} =<span class="bl">{q["ans"] if key else ""}</span></span></div>'
def pg1(Q,setno,key):
    return f'<div class="pg{" k" if key else ""}"><img class="wm" src="logo.png">{header("เฉลย ชุดที่ "+str(setno) if key else "ชุดที่ "+str(setno),setno)}{"" if key else info}<div class="sec"><span class="p">ข้อ 1–40</span><span class="h">{"คูณ ย้ายไปเป็น หาร · หาร ย้ายไปเป็น คูณ" if key else "เรียงลงมาตามคอลัมน์ · ทดเลขในกระดาษทด"}</span></div><div class="c20">{"".join(it1(Q,i,key) for i in range(40))}</div>{ns["footer"](None)}</div>'
open('l15.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css}</style>'+pg1(S1,1,False)+pg1(S2,2,False)+pg1(S3,3,False)+pg1(S1,1,True)+pg1(S2,2,True)+pg1(S3,3,True))
