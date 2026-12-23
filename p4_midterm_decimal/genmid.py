import html,math
from fractions import Fraction as F
src=open('/home/user/Yasmin/.claude/skills/CreatedbookbyYasmin/gen3.py').read().split('\n')
seg='\n'.join(src[86:src.index([l for l in src if l.startswith('def sol')][0])])
ns={'html':html};exec(seg,ns)
D=['ศูนย์','หนึ่ง','สอง','สาม','สี่','ห้า','หก','เจ็ด','แปด','เก้า']
P=['','สิบ','ร้อย','พัน','หมื่น','แสน']
def tint(n):
    if n==0: return 'ศูนย์'
    s=str(n);out='';L=len(s)
    for i,ch in enumerate(s):
        d=int(ch);p=L-1-i
        if d==0: continue
        if p==1 and d==1: out+='สิบ'
        elif p==1 and d==2: out+='ยี่สิบ'
        elif p==0 and d==1 and L>1 and int(s[-2:])>1 and s[-2]!='0': out+='เอ็ด'
        elif p==0 and d==1 and L>1: out+='เอ็ด'
        else: out+=D[d]+P[p]
    return out
def tdec(x):  # x is string like '20.943'
    a,b=x.replace(',','').split('.')
    return tint(int(a))+'จุด'+''.join(D[int(c)] for c in b)
assert tdec('20.943')=='ยี่สิบจุดเก้าสี่สาม' and tdec('11.30')=='สิบเอ็ดจุดสามศูนย์' and tdec('101.08')=='หนึ่งร้อยเอ็ดจุดศูนย์แปด'
assert tdec('60602.307')=='หกหมื่นหกร้อยสองจุดสามศูนย์เจ็ด' and tdec('8880.7')=='แปดพันแปดร้อยแปดสิบจุดเจ็ด'
def com(s):
    a,*b=s.split('.'); a=f'{int(a):,}'; return a+('.'+b[0] if b else '')
def expand(x):
    a,b=x.split('.');parts=[]
    for i,c in enumerate(a):
        if c!='0': parts.append(str(int(c)*10**(len(a)-1-i)))
    for i,c in enumerate(b):
        if c!='0': parts.append('0.'+'0'*i+c)
    return ' + '.join(parts)
def collapse(e): return str(sum(F(p.strip()) for p in e.split('+')))
fr=lambda n,d:f'<span class="fr"><span>{n}</span><span>{d}</span></span>'
def dec(f):
    w=f.numerator//f.denominator; r=f-w; s=str(w);d=''
    while r: r*=10; d+=str(r.numerator//r.denominator); r-=r.numerator//r.denominator
    return s+('.'+d if d else '')
# ---------- content ----------
P1A=['0.6','12.45','301.07','48.209','1560.8']
P1B=['7.3','11.05','42.108','306.99','2010.004','9050.21']
P1C=[('bar',7,10,'0.7'),('circle',4,10,'0.4'),('bars',13,10,'1.3')]
P2A=['6.48','72.05','309.16','25.307','840.902','1203.45']
P2B=['53.62','207.08','9.405','641.379','3020.501','70.062']
P3=[('34.27',4),('8.516',2),('61.093',5),('205.48',4),('77.632',5),('19.05',4),('473.918',5),('3260.7',5),('92.364',0),('508.071',0)]
PLACE={-1:('หลักส่วนสิบ','0.1',(1,10)),-2:('หลักส่วนร้อย','0.01',(1,100)),-3:('หลักส่วนพัน','0.001',(1,1000)),0:('หลักหน่วย','1',None),1:('หลักสิบ','10',None),2:('หลักร้อย','100',None),3:('หลักพัน','1000',None)}
def p3info(num,idx):
    a,b=num.split('.');pos=len(a)-1-idx if idx<len(a) else -(idx-len(a))
    d=int(num[idx]);name,pv,fp=PLACE[pos]
    if pos<0: return d,name,pv,fr(d,fp[1]),dec(F(d,fp[1]))
    return d,name,pv,'–',str(d*10**pos)
for n,i in P3: assert n[i]!='.' 
P4A=[(0,7,10),(0,45,100),(0,9,1000),(0,306,100),(25,3,10),(8,41,1000),(112,6,100)]
P4B=[(0,3,5),(0,7,4),(0,9,20),(0,13,25),(0,48,300),(6,3,50),(0,147,700)]
def step(t):
    w,n,d=t
    for DD in (10,100,1000):
        if DD%d==0: k=DD//d; return '×',k,n*k,DD
    for DD in (10,100,1000):
        if d%DD==0 and n%(d//DD)==0: k=d//DD; return '÷',k,n//k,DD
val=lambda t:t[0]+F(t[1],t[2])
def ex(t): return (f'<span class="wh">{t[0]}</span>' if t[0] else '')+fr(t[1],t[2])
# ---------- svg figures ----------
def svg_bar(sh,col='#f5b800',full=0):
    W=150;H=34;out=''
    for b in range(full+1):
        y=b*(H+6);fill_n=10 if b<full else sh
        for i in range(10):
            out+=f'<rect x="{i*W/10}" y="{y}" width="{W/10}" height="{H}" fill="{col if i<fill_n else "#fff"}" stroke="#1c3a6b" stroke-width="1.2"/>'
    return f'<svg viewBox="-2 -2 {W+4} {(full+1)*(H+6)}" width="{W*0.9}">{out}</svg>'
def svg_circle(sh):
    R=44;out=''
    for i in range(10):
        a0=-math.pi/2+i*2*math.pi/10;a1=a0+2*math.pi/10
        x0,y0,x1,y1=R*math.cos(a0),R*math.sin(a0),R*math.cos(a1),R*math.sin(a1)
        out+=f'<path d="M0 0 L{x0:.2f} {y0:.2f} A{R} {R} 0 0 1 {x1:.2f} {y1:.2f} Z" fill="{"#4a86e0" if i<sh else "#fff"}" stroke="#1c3a6b" stroke-width="1.2"/>'
    return f'<svg viewBox="-47 -47 94 94" width="84">{out}</svg>'
# ---------- css ----------
css=ns['css']+'''
.bar .main{font-size:16pt}
.pg{gap:2mm}
.box{background:#e8eefb;border-left:1.4mm solid #4a86e0;border-radius:2.4mm;padding:2mm 3.4mm;font-size:9.4pt;font-weight:600;color:#10244a;line-height:1.55}
.box b.h{display:block;color:#1c3a6b;font-size:10.4pt;margin-bottom:.6mm}
.box .eg{font-family:Mali;font-weight:700;color:#10244a}.box .eg i{font-style:normal;color:#d0342c}
.part{display:flex;align-items:center;gap:2mm;margin-top:1mm}
.part .p{background:#f5b800;border-radius:6mm;padding:.6mm 3.4mm;font-weight:700;font-size:10.4pt;color:#1c3a6b}
.part .d{font-weight:700;font-size:10.2pt;color:#10244a}.part .s{margin-left:auto;font-size:8.6pt;color:#4a6aa8;font-weight:700}
.rows{display:flex;flex-direction:column;gap:1.4mm}
.r1{display:flex;align-items:center;gap:2.4mm;border:1.2px solid #c6d4ee;border-left:1.6mm solid var(--c);border-radius:2.4mm;background:rgba(255,255,255,.8);padding:1.2mm 2.6mm;min-height:12.6mm}
.n{position:static;flex:0 0 6.6mm;width:6.6mm;height:6.6mm;line-height:6.6mm;font-size:9pt;border-radius:50%;background:var(--c);color:var(--fg);text-align:center;font-weight:700}
.qq{font-family:Mali;font-weight:700;font-size:13pt;color:#10244a;white-space:nowrap}
.lbl{font-size:9.4pt;font-weight:700;color:#4a6aa8;white-space:nowrap}
.line{flex:1;border-bottom:1.3px solid #7c97c8;min-height:7mm;display:flex;align-items:flex-end;padding:0 1.6mm .4mm;font-family:Mali;font-weight:700;color:#d0342c;font-size:12pt}
.bx{display:inline-flex;align-items:center;justify-content:center;min-width:28mm;height:8mm;border:1.3px solid #7c97c8;border-radius:2mm;background:#eef3fc;font-family:Mali;font-weight:700;color:#d0342c;font-size:12.5pt;padding:0 2mm;margin-left:auto}
.g2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:1.4mm 3mm}
.figs{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm}
.fig{border:1.2px solid #c6d4ee;border-radius:2.6mm;background:rgba(255,255,255,.8);padding:3mm 2mm 2mm;justify-content:space-between;min-height:42mm;display:flex;flex-direction:column;align-items:center;gap:1.4mm;position:relative}
.fig .n{position:absolute;left:1.6mm;top:1.6mm}
.fig .ans{display:flex;align-items:center;gap:1.4mm;font-family:Mali;font-weight:700;font-size:12pt;color:#1c3a6b}.fig .bx{margin-left:0;min-width:22mm}
.fr{display:inline-flex;flex-direction:column;align-items:center;line-height:1.02;margin:0 .6mm;font-size:.9em;vertical-align:middle}
.fr span:first-child{border-bottom:1.4px solid currentColor;padding:0 .9mm}.fr span{padding:0 .9mm}
.wh{margin-right:.3mm}
table.pv{width:100%;border-collapse:separate;border-spacing:0;border:1.4px solid #1c3a6b;border-radius:2.6mm;overflow:hidden;background:rgba(255,255,255,.85)}
table.pv th{background:#1c3a6b;color:#fff;font-size:9.6pt;padding:1.4mm;border:none;text-align:center}
table.pv td{border-top:1px solid #c6d4ee;border-left:1px solid #c6d4ee;padding:0 1.6mm;height:17.6mm;text-align:center;font-family:Mali;font-weight:700;font-size:12pt;color:#d0342c;background:transparent}
table.pv td:first-child{border-left:none;color:#1c3a6b;width:9mm}
table.pv td.qq{color:#10244a;font-size:13.5pt;text-align:left;padding-left:3mm}
table.pv u{text-decoration:none;border-bottom:2.4px solid #f5b800;padding:0 .2mm}
.dg{display:flex;align-items:flex-end;justify-content:center;gap:6mm;margin:1mm 0}
.dg .col{display:flex;flex-direction:column;align-items:center;font-size:8.6pt;color:#4a6aa8;font-weight:700}
.dg .col b{font-family:Mali;font-size:20pt;color:#d0342c;line-height:1.1}
.st{font-size:9pt;color:#4a6aa8;font-weight:700;font-family:Mali;display:flex;align-items:center;gap:1mm;margin-left:9mm}
.wl{flex:1;border-bottom:1px dashed #b9c9e6;margin-left:9mm;min-height:6mm}
.c0{--c:#1c3a6b;--fg:#fff}.c1{--c:#f5b800;--fg:#1c3a6b}.c2{--c:#4a86e0;--fg:#fff}
.cell{display:flex;flex-direction:column;gap:.8mm;border:1.2px solid #c6d4ee;border-left:1.6mm solid var(--c);border-radius:2.4mm;background:rgba(255,255,255,.8);padding:1.4mm 2.6mm}
.cell .top{display:flex;align-items:center;gap:2.2mm}
.pp1 .r1{min-height:15.4mm}.pp1 .fig{min-height:50mm}
.pp2 .r1{min-height:16mm}
.pp1 .g2 .bx{min-width:24mm}.pp4 .cell .st{min-height:14mm}
.pp4 .r1{min-height:17mm}.pp4 .cell .wl{min-height:14mm}.pp4 .cell{padding:2mm 2.6mm}
.pp2 .r1 .qq{font-size:12pt}
'''
TITLE='ทบทวนก่อนสอบกลางภาค'
def header(no,topic,right):
    return f'<div class="bar"><span></span><div class="ttl"><span class="main"><b>{no}</b>{TITLE}</span><span class="lev">(คณิตศาสตร์ ป.4 · ทศนิยม · {topic})</span></div><span class="pill">{right}</span></div>'
info='<div class="info"><span>ชื่อ - นามสกุล</span><span class="fill" style="flex:1"></span><span>ชั้น</span><span class="fill" style="width:16mm"></span><span>เลขที่</span><span class="fill" style="width:14mm"></span><span>คะแนน</span><span class="fill" style="width:16mm"></span><span>/ 50</span></div>'
def part(p,d,s=''): return f'<div class="part"><span class="p">{p}</span><span class="d">{d}</span><span class="s">{s}</span></div>'
def page1(K):
    box=f'''<div class="box"><b class="h">รู้จักทศนิยม</b>ทศนิยมใช้แทนจำนวนที่ไม่เต็มหน่วย เขียนในรูป <span class="eg">จำนวนเต็ม <i>.</i> ทศนิยม</span> (จุด . คั่นเสมอ)<br>
    <b>การอ่าน</b> อ่านจำนวนเต็มตามปกติ → อ่านว่า “จุด” → อ่านตัวเลขหลังจุด<b>ทีละตัว</b> &nbsp; เช่น <span class="eg">20.943</span> อ่านว่า <span class="eg">ยี่สิบจุดเก้าสี่สาม</span> · <span class="eg">101.08</span> อ่านว่า <span class="eg">หนึ่งร้อยเอ็ดจุดศูนย์แปด</span></div>'''
    A=''.join(f'<div class="r1 c{i%3}"><span class="n">{i+1}</span><span class="qq">{com(x)}</span><span class="lbl">อ่านว่า</span><span class="line">{tdec(x) if K else ""}</span></div>' for i,x in enumerate(P1A))
    B=''.join(f'<div class="r1 c{i%3}"><span class="n">{i+6}</span><span class="qq" style="font-size:10.8pt">{tdec(x)}</span><span class="bx">{com(x) if K else ""}</span></div>' for i,x in enumerate(P1B))
    figs=[(svg_bar(7),'0.7'),(svg_circle(4),'0.4'),(svg_bar(3,'#7ac36a',full=1),'1.3')]
    C=''.join(f'<div class="fig"><span class="n c{i%3}">{12+i}</span>{s}<div class="ans">ส่วนที่ระบายสี =<span class="bx">{a if K else ""}</span></div></div>' for i,(s,a) in enumerate(figs))
    return f'''<div class="pg pp1"><img class="wm" src="logo.png">{header(1,"การอ่านและการเขียน","ตอนที่ 1")}{info}{box}
    {part("ก","เขียนทศนิยมเป็นตัวหนังสือ","ข้อ 1–5")}<div class="rows">{A}</div>
    {part("ข","เขียนตัวหนังสือเป็นทศนิยม","ข้อ 6–11")}<div class="g2">{B}</div>
    {part("ค","เขียนทศนิยมแทนส่วนที่ระบายสี (1 รูป แบ่งเป็น 10 ส่วนเท่า ๆ กัน)","ข้อ 12–14")}<div class="figs">{C}</div>{ns["footer"](1)}</div>'''
def page2(K):
    box=f'''<div class="box"><b class="h">การกระจายทศนิยม</b>เขียนแยก<b>ค่าของตัวเลขแต่ละหลัก</b>แล้วนำมาบวกกัน · หลักที่เป็น 0 ไม่ต้องเขียน<br>
    <span class="eg">45.396 = 40 + 5 + 0.3 + 0.09 + 0.006</span> &nbsp;·&nbsp; <span class="eg">490.09 = 400 + 90 + 0.09</span><br>
    กลับกัน: นำค่าทุกหลักมาบวกกัน เช่น <span class="eg">80 + 8 + 0.4 + 0.02 = <i>88.42</i></span> · <span class="eg">9 + 0.006 = <i>9.006</i></span> (หลักที่ไม่มีให้ใส่ 0)</div>'''
    A=''.join(f'<div class="r1 c{i%3}"><span class="n">{15+i}</span><span class="qq">{com(x)}</span><span class="lbl">=</span><span class="line">{expand(x) if K else ""}</span></div>' for i,x in enumerate(P2A))
    B=''.join(f'<div class="r1 c{i%3}"><span class="n">{21+i}</span><span class="qq" style="font-size:12pt">{expand(x)}</span><span class="lbl">=</span><span class="bx" style="margin-left:0">{com(x) if K else ""}</span></div>' for i,x in enumerate(P2B))
    for x in P2B: assert F(collapse(expand(x)))==F(x)
    return f'''<div class="pg pp2"><img class="wm" src="logo.png">{header(2,"การกระจาย","ตอนที่ 2")}{box}
    {part("ก","เขียนทศนิยมในรูปการกระจาย","ข้อ 15–20")}<div class="rows">{A}</div>
    {part("ข","เขียนการกระจายในรูปทศนิยม","ข้อ 21–26")}<div class="rows">{B}</div>{ns["footer"](2)}</div>'''
def page3(K):
    dg='<div class="dg">'+''.join(f'<div class="col"><b>{c}</b>{t}</div>' for c,t in [('0','หลักหน่วย'),('.','จุด'),('2','หลักส่วนสิบ'),('4','หลักส่วนร้อย'),('6','หลักส่วนพัน')])+'</div>'
    box=f'''<div class="box"><b class="h">ค่าประจำหลักของทศนิยม</b>{dg}
    หลักส่วนสิบ = {fr(1,10)} = 0.1 &nbsp;·&nbsp; หลักส่วนร้อย = {fr(1,100)} = 0.01 &nbsp;·&nbsp; หลักส่วนพัน = {fr(1,1000)} = 0.001<br>
    <b>ค่าของตัวเลข</b> = ตัวเลข × ค่าประจำหลัก เช่น <span class="eg">0.856</span> → 8 อยู่หลักส่วนสิบ มีค่า {fr(8,10)} = <span class="eg"><i>0.8</i></span> · 5 อยู่หลักส่วนร้อย มีค่า {fr(5,100)} = <span class="eg"><i>0.05</i></span></div>'''
    rows=''
    for i,(num,idx) in enumerate(P3):
        d,name,pv,f,v=p3info(num,idx)
        q=num[:idx]+f'<u>{num[idx]}</u>'+num[idx+1:]
        rows+=f'<tr><td>{27+i}</td><td class="qq">{q}</td><td style="font-size:10.4pt">{name if K else ""}</td><td>{pv if K else ""}</td><td>{f if K else ""}</td><td>{v if K else ""}</td></tr>'
    tbl=f'<table class="pv"><tr><th rowspan="2">ข้อ</th><th rowspan="2">โจทย์</th><th rowspan="2">หลัก</th><th rowspan="2">ค่าประจำหลัก</th><th colspan="2">ค่าของตัวเลขที่ขีดเส้นใต้</th></tr><tr><th>เศษส่วน</th><th>ทศนิยม</th></tr>{rows}</table>'
    return f'''<div class="pg pp3"><img class="wm" src="logo.png">{header(3,"ค่าประจำหลัก","ตอนที่ 3")}{box}
    {part("ก","บอกหลัก ค่าประจำหลัก และค่าของตัวเลขที่ขีดเส้นใต้","ข้อ 27–36 · ถ้าเป็นจำนวนเต็ม ช่องเศษส่วนเว้นไว้")}{tbl}{ns["footer"](3)}</div>'''
def page4(K):
    box=f'''<div class="box"><b class="h">แปลงเศษส่วนเป็นทศนิยม</b>
    ① <b>ตัวส่วนเป็น 10, 100, 1000</b> → นับจำนวน 0 ในตัวส่วน = จำนวนตัวเลขหลังจุด (ไม่ครบให้เติม 0) เช่น {fr(7,100)} = <span class="eg"><i>0.07</i></span> · จำนวนคละ 8{fr(7,10)} = <span class="eg"><i>8.7</i></span><br>
    ② <b>ตัวส่วนไม่ใช่ 10, 100, 1000</b> → คูณหรือหารทั้งบน-ล่าง ให้ตัวส่วนเป็น 10, 100, 1000 ก่อน เช่น {fr("2×2","5×2")} = {fr(4,10)} = <span class="eg"><i>0.4</i></span> · {fr("406÷7","700÷7")} = {fr(58,100)} = <span class="eg"><i>0.58</i></span></div>'''
    A=''.join(f'<div class="r1 c{i%3}"><span class="n">{37+i}</span><span class="qq">{ex(t)}</span><span class="lbl">=</span><span class="bx">{dec(val(t)) if K else ""}</span></div>' for i,t in enumerate(P4A))
    Bc=''
    for i,t in enumerate(P4B):
        op,k,n2,d2=step(t); W=f'<span class="wh">{t[0]}</span>' if t[0] else ''
        sub=f'<div class="st">= {W}{fr(f"{t[1]}{op}{k}",f"{t[2]}{op}{k}")} = {W}{fr(n2,d2)}</div>' if K else '<div class="wl"></div>'
        Bc+=f'<div class="cell c{i%3}"><div class="top"><span class="n">{44+i}</span><span class="qq">{ex(t)}</span><span class="lbl">=</span><span class="bx">{dec(val(t)) if K else ""}</span></div>{sub}</div>'
    return f'''<div class="pg pp4"><img class="wm" src="logo.png">{header(4,"แปลงเศษส่วนเป็นทศนิยม","ตอนที่ 4")}{box}
    {part("ก","ตัวส่วนเป็น 10, 100, 1000 และจำนวนคละ","ข้อ 37–43")}<div class="g2">{A}</div>
    {part("ข","ตัวส่วนไม่ใช่ 10, 100, 1000 (แสดงวิธีคูณหรือหาร)","ข้อ 44–50")}<div class="g2">{Bc}</div>{ns["footer"](4)}</div>'''
for K,name in ((False,'ws'),(True,'key')):
    body=page1(K)+page2(K)+page3(K)+page4(K)
    if K: body=body.replace('"pill">ตอนที่','"pill">เฉลย ตอนที่')
    open(f'{name}.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css}</style>'+body)
# print key summary
print([tdec(x) for x in P1A]);print([com(x) for x in P1B]);print([expand(x) for x in P2A]);print(P2B)
print([p3info(n,i)[1:] for n,i in P3]);print([dec(val(t)) for t in P4A]);print([(step(t),dec(val(t))) for t in P4B])
