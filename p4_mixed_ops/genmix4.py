import random,html,os,re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src=open('../p4_muldiv_l15/genl15.py').read().replace("os.chdir(os.path.dirname(os.path.abspath(__file__)))","")
g={};exec(src[:src.index("av=set();S1=")],g)
make,PLAN,TH,check,ns,css0=g['make'],g['PLAN'],g['TH'],g['check'],g['ns'],g['g']['g']['css']
AS_=None
def build(seed,used):
    rnd=random.Random(seed)
    # add/sub forms: template with a,b,V ; solve(a,b)->answer
    AS=[('a + V = b',lambda a,b:b-a,'b − a'),('V + a = b',lambda a,b:b-a,'b − a'),('b = a + V',lambda a,b:b-a,'b − a'),
        ('V − a = b',lambda a,b:a+b,'a + b'),('b = V − a',lambda a,b:a+b,'a + b'),('−a + V = b',lambda a,b:a+b,'a + b'),
        ('V − a = −b',lambda a,b:a-b,'a − b'),('−b = −a + V',lambda a,b:a-b,'a − b'),('a − V = b',lambda a,b:a-b,'a − b'),
        ('b = a − V',lambda a,b:a-b,'a − b'),('a − V = −b',lambda a,b:a+b,'a + b'),('−V + a = −b',lambda a,b:a+b,'a + b'),
        ('−b = −V − a',lambda a,b:b-a,'b − a'),('−b = a − V',lambda a,b:a+b,'a + b'),('−V + a = b',lambda a,b:a-b,'a − b')]
    RNG=[(10,99),(100,999),(100,2999),(1000,5000)]
    Q=[]
    asorder=list(range(len(AS)));rnd.shuffle(asorder);asi=0
    for sec in range(4):
        md=[PLAN[sec*10+j] for j in range(0,10,2)]   # 5 mul/div plans from matching difficulty band
        for j in range(10):
            k=sec*10+j;L=TH[k]
            if j%2==0:  # add/sub
                t,f,expr=AS[asorder[asi%len(AS)]];asi+=1
                lo,hi=RNG[sec]
                while True:
                    a=rnd.randint(lo,hi);b=rnd.randint(lo,hi);x=f(a,b)
                    if x>=5 and a!=b and (a,b) not in used and (sec>0 or x<=150): break
                used.add((a,b))
                e=t.replace('a',str(a)).replace('b',str(b)).replace('V',L)
                st=f'{L} = '+expr.replace('a',str(a)).replace('b',str(b))
                l,r=e.split(' = ')
                Q.append(dict(kind='as',L=L,lhs=l,rhs=r,ans=x,st=st))
            else:
                form,cr,vr=md[j//2]
                while True:
                    c=rnd.choice(cr);v=rnd.choice(vr)
                    if c!=v and (c,v) not in used: break
                used.add((c,v));q=make(form,L,c,v);q['L']=L;q['kind']='md';Q.append(q)
    return Q
def verify(Q):
    for q in Q:
        if q['kind']=='md': check([q])
        else:
            L=q['L'];ev=lambda s:eval(s.replace('−','-').replace(L,f"({q['ans']})"))
            assert ev(q['lhs'])==ev(q['rhs']) and q['ans']>0
            assert eval(q['st'].split(' = ')[1].replace('−','-'))==q['ans']
            sols=[v for v in range(1,20000) if eval(q['lhs'].replace('−','-').replace(L,f'({v})'))==eval(q['rhs'].replace('−','-').replace(L,f'({v})'))]
            assert sols==[q['ans']]
used=set()
Q0=build(2027,used)           # the set already sent
SETS=[build(sd,used) for sd in (3101,3102,3103,3104)]
for Q in [Q0]+SETS: verify(Q)
allk=[(sh(q['lhs']),sh(q['rhs'])) for Q in [Q0]+SETS for q in Q] if False else None
sh=lambda sd:f'{sd[1]}/{sd[2]}' if isinstance(sd,tuple) else sd
for n,Q in enumerate(SETS,1):
    for i,q in enumerate(Q): print(n,i+1,sh(q['lhs']),'=',sh(q['rhs']),'|',q['st'],'=',q['ans'])
eqs=[sh(q['lhs'])+'='+sh(q['rhs']) for Q in [Q0]+SETS for q in Q]
print('DUP',len(eqs)-len(set(eqs)))
def side_html(sd):
    if isinstance(sd,tuple):
        tl=' tl' if any(ch in 'ฎฏฐญ' for ch in sd[1]) else ''
        return f'<span class="fr{tl}"><span>{sd[1]}</span><span>{sd[2]}</span></span>'
    return html.escape(sd)
css=css0+'''
.pg{padding:5mm 8mm 10mm;gap:1.5mm}
.c20{flex:1;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-flow:column;grid-template-rows:repeat(20,1fr);gap:1.3mm 3.4mm;min-height:0;margin-bottom:3mm}
.o1{display:flex;align-items:center;gap:2.2mm;border:1.2px solid #c6d4ee;border-left:1.6mm solid var(--c);border-radius:2.4mm;background:rgba(255,255,255,.78);padding:0 2.4mm;min-height:0}
.o1 .n{position:static;flex:0 0 6.2mm;width:6.2mm;height:6.2mm;line-height:6.2mm;font-size:8.6pt}
.o1 .eq{font-size:12.6pt}
.o1 .fr{font-size:.92em;line-height:.95}.o1 .fr span:first-child{padding-bottom:.22em}.o1 .fr.tl span:first-child{padding-bottom:.62em;line-height:.9}
.o1 .ab{font-size:11pt}.o1 .ab .bl{width:22mm;height:6.4mm;font-size:11.5pt}
.o1 .st{font-size:7.6pt;color:#4a6aa8;font-weight:600;margin-left:1.4mm;white-space:nowrap}
.k .o1 .ab .bl{width:15mm;font-size:10.5pt}.k .o1 .eq{font-size:11pt;letter-spacing:0}.k .o1 .st{font-size:6.8pt;margin-left:1mm}.k .o1{gap:1.6mm;padding:0 1.8mm}.k .o1 .ab{font-size:10pt}
.tag{font-size:6.6pt;font-weight:700;color:#4a6aa8;background:#e8eefb;border-radius:1.4mm;padding:.2mm 1.2mm;margin-left:-.6mm}
'''
def header(right,n):
    return f'<div class="bar"><span></span><div class="ttl"><span class="main"><b>{n}</b>การแก้สมการ บวก ลบ คูณ หาร</span><span class="lev">(คณิตศาสตร์ ป.4 · แบบผสม · ชุดที่ {n} · 40 ข้อ)</span></div><span class="pill">{right}</span></div>'
info='<div class="info"><span>ชื่อ - นามสกุล</span><span class="fill" style="flex:1"></span><span>ชั้น</span><span class="fill" style="width:16mm"></span><span>เลขที่</span><span class="fill" style="width:14mm"></span><span>วันที่</span><span class="fill" style="width:22mm"></span><span>คะแนน</span><span class="fill" style="width:14mm"></span><span>/ 40</span></div><div class="cmd"><b>คำสั่ง</b>หาค่าของตัวแปรในแต่ละสมการ <i>(ย้ายข้าง: บวก ↔ ลบ · คูณ ↔ หาร · คำตอบทุกข้อเป็นจำนวนบวก)</i></div>'
def it1(Q,i,key):
    q=Q[i]
    st=f'<span class="st">{html.escape(q["st"])}</span>' if key else ''
    return f'<div class="o1 c{(i//10)%3}"><span class="n">{i+1}</span><span class="eq">{side_html(q["lhs"])}&nbsp;=&nbsp;{side_html(q["rhs"])}</span>{st}<span class="ab">{q["L"]} =<span class="bl">{q["ans"] if key else ""}</span></span></div>'
def pg1(Q,n,key):
    return f'<div class="pg{" k" if key else ""}"><img class="wm" src="logo.png">{header("เฉลย ชุดที่ "+str(n) if key else "ชุดที่ "+str(n),n)}{"" if key else info}<div class="sec"><span class="p">ข้อ 1–40</span><span class="h">{"บวก ↔ ลบ · คูณ ↔ หาร" if key else "เรียงลงมาตามคอลัมน์ · ทดเลขในกระดาษทด"}</span></div><div class="c20">{"".join(it1(Q,i,key) for i in range(40))}</div>{ns["footer"](None)}</div>'
open('mix4.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css}</style>'+''.join(pg1(Q,n,False) for n,Q in enumerate(SETS,1))+''.join(pg1(Q,n,True) for n,Q in enumerate(SETS,1)))
