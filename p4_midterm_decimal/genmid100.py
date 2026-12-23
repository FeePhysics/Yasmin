import random
g={'__name__':'x'}
exec(open('genmid.py').read(),g)          # helpers, css, header, part, svg...
globals().update({k:v for k,v in g.items() if not k.startswith('__')})
F=g['F']
R=random.Random(4949)
used=set()
def rnum(intd,decd,zero_ok=True):
    while True:
        a=0 if intd==0 else R.randint(10**(intd-1),10**intd-1)
        b=''.join(str(R.randint(0,9)) for _ in range(decd))
        if b[-1]=='0': continue
        if not zero_ok and '0' in b: continue
        s=f'{a}.{b}'
        if s in used: continue
        used.add(s);return s
spec_read=[(0,1),(1,2),(2,2),(3,2),(2,3),(3,3),(1,3),(4,1),(4,3),(3,1)]
T1A=[rnum(i,d) for i,d in spec_read]
spec_w=[(1,1),(2,2),(2,3),(3,2),(1,3),(3,3),(4,2),(4,3),(0,3),(3,1),(5,2),(4,1)]
T1B=[rnum(i,d) for i,d in spec_w]
T1A[3]='861.08';T1A[5]='328.905';T1A[8]='6006.704';T1B[1]='58.06';T1B[5]='805.007';T1B[9]='219.09'
T1C=[('bar',3,0,'0.3'),('circle',7,0,'0.7'),('bar',6,1,'1.6'),('circle',5,0,'0.5'),('bar',9,0,'0.9'),('bar',4,2,'2.4')]
spec_e=[(1,2),(2,2),(3,2),(2,3),(3,3),(4,2),(1,3),(3,3),(2,3),(4,3),(3,2),(4,1)]
def rexp(i,d):
    while True:
        s=rnum(i,d)
        if len(expand(s).split('+'))>=3: return s
T2A=[rexp(i,d) for i,d in spec_e]
T2B=[rexp(i,d) for i,d in [(2,2),(3,2),(1,3),(3,3),(4,3),(2,3),(3,1),(4,2),(2,3),(3,3),(4,3),(1,2)]]
# place value rows: underline mostly decimal places
T3=[]
plan3=[-2,-1,-3,-1,-3,-2,-2,-1,1,-3,-1,-2,-3,2,-2,-1,-3,-1,-2,0,-3,-2,-1,3]
for pos in plan3:
    while True:
        intd=R.choice([1,2,2,3,3,4]) if pos<=0 else max(pos+1,R.choice([2,3,4]))
        decd=R.choice([2,3,3]) if pos>=-2 else 3
        s=rnum(intd,decd)
        a,b=s.split('.')
        if pos<0 and -pos>len(b): continue
        idx=len(a)-1-pos if pos>=0 else len(a)+(-pos)
        if pos>=0 and pos>=len(a): continue
        if s[idx]=='0': continue
        T3.append((s,idx));break
for n,i in T3: assert n[i] not in '.0'
def ufrac(den,mixed=False):
    while True:
        n=R.randint(1,den*3 if not mixed else den-1)
        if n%10==0: continue
        w=R.randint(2,250) if mixed else 0
        t=(w,n,den)
        if t not in used: used.add(t);return t
T4A=[ufrac(10),ufrac(100),ufrac(1000),ufrac(100),ufrac(1000),ufrac(10),ufrac(100),ufrac(10,True),ufrac(100,True),ufrac(1000,True),ufrac(1000),ufrac(100,True)]
T4B=[]
for d in [2,4,5,20,25,50,125,250,500,40,300,700]:
    while True:
        if d in (40,300,700):
            k=d//(10 if d<100 else 100); n=k*R.randint(1,(10 if d<100 else 100)*2-1)
        else: n=R.randint(1,2*d-1)
        w=R.choice([0,0,0,R.randint(2,40)]) if d not in (40,300,700) else 0
        if w and n>=d: continue
        if F(n,d).denominator==1 or (w,n,d) in used: continue
        if step((w,n,d)) is None: continue
        used.add((w,n,d));T4B.append((w,n,d));break
def step(t):
    w,n,d=t
    mul=[(DD//d,DD) for DD in (10,100,1000) if DD%d==0]
    div=[(d//DD,DD) for DD in (10,100,1000) if d%DD==0 and n%(d//DD)==0 and d//DD>1]
    if mul and mul[0][0]<=8: k,DD=mul[0]; return '×',k,n*k,DD
    if div: k,DD=div[-1]; return '÷',k,n//k,DD
    if mul: k,DD=mul[0]; return '×',k,n*k,DD
for t in T4B:
    op,k,n2,d2=step(t); assert F(n2,d2)==F(t[1],t[2]) and d2 in (10,100,1000)
# ------------- pages -------------
css2=css+'''
.pg{gap:1.6mm}
.r1{min-height:12.4mm}
.p2fig .fig{min-height:56mm}.p2fig .fig svg{transform:scale(1.25)}
.kpr{min-height:0}
.pp4 .cell .st{font-size:11.5pt;align-items:center;margin-top:1mm}.t4b .cell .st{min-height:40mm!important}.pp4:not(.t4b) .cell .st{min-height:18mm!important}.pp4 .cell .st .fr{font-size:.95em}
table.pv td{height:auto!important}
.t1a .r1{min-height:13.6mm}.t1a .t1brows .r1{min-height:12.4mm}
.t1b .r1{min-height:12.8mm}
.figs6{display:grid;grid-template-columns:repeat(3,1fr);gap:2.4mm}.figs6 .fig{min-height:48mm}
.t2b .r1{min-height:19mm}
.pp4 .cell .wl,.pp4 .cell .st{min-height:22mm}.t4b .cell .wl,.t4b .cell .st{min-height:46mm}
'''
info100=info.replace('/ 50','/ 100')
def hdr(no,topic,K,pg): return header(no,topic,("เฉลย " if K else "")+f"ตอนที่ {no}")
def rowsA(items,start,K,fn,lab='อ่านว่า'):
    return ''.join(f'<div class="r1 c{(start+i)%3}"><span class="n">{start+i}</span><span class="qq">{com(x)}</span><span class="lbl">{lab}</span><span class="line">{fn(x) if K else ""}</span></div>' for i,x in enumerate(items))
def boxes(items,start,K,qf,af,fs='11pt'):
    return ''.join(f'<div class="r1 c{(start+i)%3}"><span class="n">{start+i}</span><span class="qq" style="font-size:{fs}">{qf(x)}</span><span class="bx">{af(x) if K else ""}</span></div>' for i,x in enumerate(items))
def figs(items,start,K):
    out=''
    for i,(kind,sh,full,a) in enumerate(items):
        s=svg_circle(sh) if kind=='circle' else svg_bar(sh,['#f5b800','#7ac36a','#4a86e0'][i%3],full=full)
        out+=f'<div class="fig"><span class="n c{(start+i)%3}">{start+i}</span>{s}<div class="ans">ส่วนที่ระบายสี =<span class="bx">{a if K else ""}</span></div></div>'
    return out
B1=g['page1'].__code__  # unused
box1=f'''<div class="box"><b class="h">รู้จักทศนิยม</b>ทศนิยมใช้แทนจำนวนที่ไม่เต็มหน่วย เขียนในรูป <span class="eg">จำนวนเต็ม <i>.</i> ทศนิยม</span> (จุด . คั่นเสมอ)<br><b>การอ่าน</b> อ่านจำนวนเต็มตามปกติ → อ่านว่า “จุด” → อ่านตัวเลขหลังจุด<b>ทีละตัว</b> &nbsp; เช่น <span class="eg">20.943</span> อ่านว่า <span class="eg">ยี่สิบจุดเก้าสี่สาม</span> · <span class="eg">101.08</span> อ่านว่า <span class="eg">หนึ่งร้อยเอ็ดจุดศูนย์แปด</span></div>'''
def T1(K):
    p1=f'''<div class="pg pp1 t1a"><img class="wm" src="logo.png">{hdr(1,"การอ่านและการเขียน",K,1)}{info100}{box1}
    {part("ก","เขียนทศนิยมเป็นตัวหนังสือ","ข้อ 1–10")}<div class="rows">{rowsA(T1A,1,K,tdec)}</div>
    {part("ข","เขียนตัวหนังสือเป็นทศนิยม","ข้อ 11–22")}<div class="rows t1brows">{boxes(T1B[:3],11,K,tdec,com,"12pt")}</div>{ns["footer"](1)}</div>'''
    p2=f'''<div class="pg pp1 t1b"><img class="wm" src="logo.png">{hdr(1,"การอ่านและการเขียน",K,2)}
    {part("ข","เขียนตัวหนังสือเป็นทศนิยม (ต่อ)","ข้อ 14–22")}<div class="rows">{boxes(T1B[3:],14,K,tdec,com,"12pt")}</div>
    {part("ค","เขียนทศนิยมแทนส่วนที่ระบายสี (1 รูป แบ่งเป็น 10 ส่วนเท่า ๆ กัน)","ข้อ 23–28")}<div class="figs6">{figs(T1C,23,K)}</div>{ns["footer"](2)}</div>'''
    return p1+p2
box2=f'''<div class="box"><b class="h">การกระจายทศนิยม</b>เขียนแยก<b>ค่าของตัวเลขแต่ละหลัก</b>แล้วนำมาบวกกัน · หลักที่เป็น 0 ไม่ต้องเขียน<br><span class="eg">45.396 = 40 + 5 + 0.3 + 0.09 + 0.006</span> &nbsp;·&nbsp; <span class="eg">490.09 = 400 + 90 + 0.09</span><br>กลับกัน: นำค่าทุกหลักมาบวกกัน เช่น <span class="eg">80 + 8 + 0.4 + 0.02 = <i>88.42</i></span> · <span class="eg">9 + 0.006 = <i>9.006</i></span> (หลักที่ไม่มีให้ใส่ 0)</div>'''
def T2(K):
    A=rowsA(T2A,29,K,expand,'=')
    B=''.join(f'<div class="r1 c{(41+i)%3}"><span class="n">{41+i}</span><span class="qq" style="font-size:12pt">{expand(x)}</span><span class="lbl">=</span><span class="bx" style="margin-left:0">{com(x) if K else ""}</span></div>' for i,x in enumerate(T2B))
    p1=f'''<div class="pg pp2"><img class="wm" src="logo.png">{hdr(2,"การกระจาย",K,1)}{box2}{part("ก","เขียนทศนิยมในรูปการกระจาย","ข้อ 29–40")}<div class="rows">{A}</div>{ns["footer"](3)}</div>'''
    p2=f'''<div class="pg pp2 t2b"><img class="wm" src="logo.png">{hdr(2,"การกระจาย",K,2)}{part("ข","เขียนการกระจายในรูปทศนิยม","ข้อ 41–52")}<div class="rows">{B}</div>{ns["footer"](4)}</div>'''
    return p1+p2
dg='<div class="dg">'+''.join(f'<div class="col"><b>{c}</b>{t}</div>' for c,t in [('0','หลักหน่วย'),('.','จุด'),('2','หลักส่วนสิบ'),('4','หลักส่วนร้อย'),('6','หลักส่วนพัน')])+'</div>'
box3=f'''<div class="box"><b class="h">ค่าประจำหลักของทศนิยม</b>{dg}หลักส่วนสิบ = {fr(1,10)} = 0.1 &nbsp;·&nbsp; หลักส่วนร้อย = {fr(1,100)} = 0.01 &nbsp;·&nbsp; หลักส่วนพัน = {fr(1,1000)} = 0.001<br><b>ค่าของตัวเลข</b> = ตัวเลข × ค่าประจำหลัก เช่น <span class="eg">0.856</span> → 8 อยู่หลักส่วนสิบ มีค่า {fr(8,10)} = <span class="eg"><i>0.8</i></span> · 5 อยู่หลักส่วนร้อย มีค่า {fr(5,100)} = <span class="eg"><i>0.05</i></span></div>'''
def tbl(rows,start,K,h):
    out=''
    for i,(num,idx) in enumerate(rows):
        d,name,pv,f,v=p3info(num,idx); q=num[:idx]+f'<u>{num[idx]}</u>'+num[idx+1:]
        out+=f'<tr style="height:{h}mm"><td>{start+i}</td><td class="qq">{q}</td><td style="font-size:10.4pt">{name if K else ""}</td><td>{pv if K else ""}</td><td>{f if K else ""}</td><td>{v if K else ""}</td></tr>'
    return f'<table class="pv"><tr><th rowspan="2">ข้อ</th><th rowspan="2">โจทย์</th><th rowspan="2">หลัก</th><th rowspan="2">ค่าประจำหลัก</th><th colspan="2">ค่าของตัวเลขที่ขีดเส้นใต้</th></tr><tr><th>เศษส่วน</th><th>ทศนิยม</th></tr>{out}</table>'
def T3p(K):
    p1=f'''<div class="pg pp3"><img class="wm" src="logo.png">{hdr(3,"ค่าประจำหลัก",K,1)}{box3}{part("ก","บอกหลัก ค่าประจำหลัก และค่าของตัวเลขที่ขีดเส้นใต้","ข้อ 53–63 · ถ้าเป็นจำนวนเต็ม ช่องเศษส่วนเว้นไว้")}{tbl(T3[:11],53,K,17)}{ns["footer"](5)}</div>'''
    p2=f'''<div class="pg pp3"><img class="wm" src="logo.png">{hdr(3,"ค่าประจำหลัก",K,2)}{part("ก","บอกหลัก ค่าประจำหลัก และค่าของตัวเลขที่ขีดเส้นใต้ (ต่อ)","ข้อ 64–76")}{tbl(T3[11:],64,K,17.6)}{ns["footer"](6)}</div>'''
    return p1+p2
box4=f'''<div class="box"><b class="h">แปลงเศษส่วนเป็นทศนิยม</b>① <b>ตัวส่วนเป็น 10, 100, 1000</b> → นับจำนวน 0 ในตัวส่วน = จำนวนตัวเลขหลังจุด (ไม่ครบให้เติม 0) เช่น {fr(7,100)} = <span class="eg"><i>0.07</i></span> · จำนวนคละ 8{fr(7,10)} = <span class="eg"><i>8.7</i></span><br>② <b>ตัวส่วนไม่ใช่ 10, 100, 1000</b> → คูณหรือหารทั้งบน-ล่าง ให้ตัวส่วนเป็น 10, 100, 1000 ก่อน เช่น {fr("2×2","5×2")} = {fr(4,10)} = <span class="eg"><i>0.4</i></span> · {fr("406÷7","700÷7")} = {fr(58,100)} = <span class="eg"><i>0.58</i></span></div>'''
def T4(K):
    A=''.join(f'<div class="r1 c{(77+i)%3}"><span class="n">{77+i}</span><span class="qq">{ex(t)}</span><span class="lbl">=</span><span class="bx">{dec(val(t)) if K else ""}</span></div>' for i,t in enumerate(T4A))
    Bc=''
    for i,t in enumerate(T4B):
        op,k,n2,d2=step(t); W=f'<span class="wh">{t[0]}</span>' if t[0] else ''
        sub=f'<div class="st">= {W}{fr(f"{t[1]}{op}{k}",f"{t[2]}{op}{k}")} = {W}{fr(n2,d2)}</div>' if K else '<div class="wl"></div>'
        Bc+=f'<div class="cell c{(89+i)%3}"><div class="top"><span class="n">{89+i}</span><span class="qq">{ex(t)}</span><span class="lbl">=</span><span class="bx">{dec(val(t)) if K else ""}</span></div>{sub}</div>'
    cells=Bc.split('<div class="cell ')[1:]; cells=['<div class="cell '+c for c in cells]
    p1=f'''<div class="pg pp4"><img class="wm" src="logo.png">{hdr(4,"แปลงเศษส่วนเป็นทศนิยม",K,1)}{box4}{part("ก","ตัวส่วนเป็น 10, 100, 1000 และจำนวนคละ","ข้อ 77–88")}<div class="g2">{A}</div>{part("ข","ตัวส่วนไม่ใช่ 10, 100, 1000 (แสดงวิธีคูณหรือหาร)","ข้อ 89–100")}<div class="g2">{"".join(cells[:4])}</div>{ns["footer"](7)}</div>'''
    p2=f'''<div class="pg pp4 t4b"><img class="wm" src="logo.png">{hdr(4,"แปลงเศษส่วนเป็นทศนิยม",K,2)}{part("ข","ตัวส่วนไม่ใช่ 10, 100, 1000 (ต่อ)","ข้อ 93–100")}<div class="g2">{"".join(cells[4:])}</div>{ns["footer"](8)}</div>'''
    return p1+p2
for K,name in ((False,'ws100'),(True,'key100')):
    open(f'{name}.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css2}</style>'+T1(K)+T2(K)+T3p(K)+T4(K))
print('T1A',T1A);print('T1B',T1B);print('T2A',T2A);print('T2B',T2B);print('T3',T3);print('T4A',T4A);print('T4B',T4B)
print(len(T1A)+len(T1B)+len(T1C)+len(T2A)+len(T2B)+len(T3)+len(T4A)+len(T4B))
