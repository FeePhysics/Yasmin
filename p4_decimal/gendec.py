import html,random
from fractions import Fraction as F
src=open('/home/user/Yasmin/.claude/skills/CreatedbookbyYasmin/gen3.py').read().split('\n')
seg='\n'.join(src[86:src.index([l for l in src if l.startswith('def sol')][0])])
ns={'html':html};exec(seg,ns)
def dec(f):
    w=f.numerator//f.denominator; r=f-w; s=str(w)
    if r:
        d=''
        while r:
            r*=10; d+=str(r.numerator//r.denominator); r-=r.numerator//r.denominator
            assert len(d)<6
        s+='.'+d
    return s
# items: (whole, num, den)
L4=[(0,3,10),(0,5,100),(0,8,1000),(0,6,10),(0,19,100),(0,81,100),(0,875,100),(0,32,1000),(0,40,10),(0,68,100),
    (0,7,100),(0,93,100),(0,4,1000),(0,90,1000),(0,79,100),(0,111,10),(0,95,1000),(0,193,100),(0,999,1000),(0,808,1000),
    (0,6424,1000),(0,732,100),(0,905,10),(0,66,100),(0,7,1000),(0,8,10),(0,15,1000),(0,88,100),(0,490,10),(0,9339,100)]
# Level 5: visible items kept at 1-3, 11-13, 21-23; others written in same style
r=random.Random(55)
vis={0:(8,7,10),1:(32,4,10),2:(49,2,10),10:(1220,2,100),11:(40,40,100),12:(48,315,1000),20:(113,6,1000),21:(420,8,100),22:(808,88,1000)}
L5=[]
plan=[10]*10+[100,100,1000,100,100,1000,100,100,1000,100]+[1000,100,1000,1000,10,1000,100,1000,1000,100]
seen=set(vis.values())
for i in range(30):
    if i in vis: L5.append(vis[i]);continue
    d=plan[i]
    while True:
        w=r.choice([r.randint(2,99),r.randint(100,999)]) if i>=10 else r.randint(2,99)
        n=r.choice([r.randint(1,9),r.randint(10,99)] if d>=100 else [r.randint(1,9)])
        if d==1000 and r.random()<.4: n=r.randint(100,999)
        if n>=d or (w,n,d) in seen: continue
        break
    seen.add((w,n,d));L5.append((w,n,d))
L7=[(0,2,5),(0,1,4),(0,10,125),(0,97,250),(5,101,200),(152,4,5),(0,406,700),(0,321,500),(0,29,50),(8,1,2),
    (9,11,20),(12,3,25),(0,18,20),(0,122,50),(0,28,40),(0,39,30),(12,1,4),(32,47,50),(0,1030,2000),(4,74,250),
    (0,9,2),(8,3,4),(0,5,1),(0,38,5),(0,132,1100),(7,14,50),(6,7,25),(20,1,5),(0,815,500),(3,42,200)]
val=lambda t:t[0]+F(t[1],t[2])
def l7step(t):
    w,n,d=t
    for D in (10,100,1000):
        if D%d==0: k=D//d; return f'×{k}',n*k,D
        if d%D==0 and n%(d//D)==0: k=d//D; return f'÷{k}',n//k,D
    raise Exception(t)
for t in L7: l7step(t)
fr=lambda n,d:f'<span class="fr"><span>{n}</span><span>{d}</span></span>'
def expr(t): return (f'<span class="wh">{t[0]}</span>' if t[0] else '')+fr(t[1],t[2])
css=ns['css']+'''
.bar .main{font-size:16pt}
.cmd{font-weight:700;font-size:9.4pt;color:#10244a;padding:0 1mm}.cmd b{display:inline-block;background:#1c3a6b;color:#fff;border-radius:2mm;padding:1.2mm 2.4mm .5mm;line-height:1.25;margin-right:1.5mm}.cmd i{font-style:normal;color:#4a6aa8}
.tips{display:grid;grid-template-columns:repeat(4,1fr);gap:2mm}
.tp{background:#e8eefb;border-left:1.2mm solid #4a86e0;border-radius:2mm;padding:1.6mm 2.4mm;font-size:8.6pt;font-weight:600;color:#10244a;line-height:1.3}
.tp .ln{display:flex;align-items:center;gap:1mm;margin:0;min-height:8.4mm;white-space:nowrap;font-size:8.2pt}
.tp .ln .fr{line-height:1.05}
.tp b{display:block;color:#1c3a6b;font-size:8.6pt;margin-bottom:.6mm}
.tp .fr{font-size:.98em;font-family:Mali;font-weight:700}
.note{background:#e8eefb;border-left:1.2mm solid #4a86e0;border-radius:2mm;padding:1.6mm 3mm;font-size:8.8pt;font-weight:600;color:#10244a;line-height:1.45}
.g3{flex:1;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-auto-flow:column;grid-template-rows:repeat(10,1fr);gap:1.6mm 3mm;min-height:0;margin-bottom:3mm}
.c{display:flex;flex-direction:column;justify-content:center;border:1.2px solid #c6d4ee;border-left:1.6mm solid var(--c);border-radius:2.6mm;background:rgba(255,255,255,.78);padding:.6mm 2.2mm;min-height:0}
.rw{display:flex;align-items:center;gap:1.6mm}
.c .n{position:static;flex:0 0 6.2mm;width:6.2mm;height:6.2mm;line-height:6.2mm;font-size:8.6pt}
.ex{font-family:Mali;font-weight:700;font-size:13pt;color:#10244a;display:inline-flex;align-items:center;white-space:nowrap}
.fr{display:inline-flex;flex-direction:column;align-items:center;line-height:1.02;margin:0 .6mm;font-size:.9em}
.fr span:first-child{border-bottom:1.4px solid currentColor;padding:0 .9mm}.fr span{padding:0 .9mm}
.wh{margin-right:.3mm}.eqs{font-family:Mali;font-weight:700;color:#1c3a6b;font-size:12pt}
.bx{margin-left:auto;display:inline-flex;align-items:center;justify-content:center;min-width:21mm;height:7mm;border:1.3px solid #7c97c8;border-radius:2mm;background:#eef3fc;font-family:Mali;font-weight:700;color:#d0342c;font-size:12pt;padding:0 1.4mm}
.stp{font-size:9.6pt;color:#4a6aa8;font-weight:700;margin:.6mm 0 0 7.8mm;display:flex;align-items:center;gap:1mm;font-family:Mali}
.stp .fr{font-size:.95em}
.wl{margin:.6mm 0 0 7.8mm;border-bottom:1px dashed #b9c9e6;height:4.6mm}
'''
L=lambda x:f'<div class="ln">{x}</div>'
TIPS4=f'''<div class="tips">
<div class="tp"><b>① ทบทวนค่าประจำหลัก</b>{L("ส่วนสิบ = "+fr(1,10)+" = 0.1")}{L("ส่วนร้อย = "+fr(1,100)+" = 0.01")}{L("ส่วนพัน = "+fr(1,1000)+" = 0.001")}</div>
<div class="tp"><b>② นับตำแหน่งทศนิยม</b>{L(fr(3,10)+" → หลังจุด 1 ตัว = 0.3")}{L(fr(57,100)+" → หลังจุด 2 ตัว = 0.57")}{L(fr(486,1000)+" → หลังจุด 3 ตัว = 0.486")}</div>
<div class="tp"><b>③ หลักไม่ครบ ให้เติม 0</b>{L(fr(7,100)+" → ต้องมี 2 ตัว = 0.07")}{L(fr(8,1000)+" → ต้องมี 3 ตัว = 0.008")}{L(fr(79,1000)+" → ต้องมี 3 ตัว = 0.079")}</div>
<div class="tp"><b>④ ฝึกสังเกต</b>นับจำนวน 0 ในตัวส่วน<br>= จำนวนตัวเลขหลังจุด<br>10 → 1 ตัว<br>100 → 2 ตัว<br>1000 → 3 ตัว</div></div>'''
NOTE7=f'<div class="note">ในการแปลงเศษส่วนเป็นทศนิยม เราจะเปลี่ยนได้ก็ต่อเมื่อ<b>ตัวส่วนเป็น 10, 100, 1000</b> ดังนั้นถ้าตัวส่วนไม่ใช่ 10, 100, 1000 มีขั้นตอนดังนี้<br>① ทำตัวส่วนให้เป็น 10, 100, 1000 โดยนำตัวเลขที่เหมาะสมมา<b>คูณหรือหารทั้งตัวเศษและตัวส่วน</b> &nbsp; ② เปลี่ยนเศษส่วนเป็นทศนิยม</div>'
LV={4:('Level 4','แปลงเศษส่วนเป็นทศนิยม',L4,TIPS4,'ตัวส่วนเป็น 10, 100, 1000'),
    5:('Level 5','แปลงเศษส่วนเป็นทศนิยม',L5,'','จำนวนคละ: จำนวนเต็มอยู่หน้าจุด เศษส่วนอยู่หลังจุด'),
    6:('Level 6','การแปลงเศษส่วนเป็นทศนิยม',L7,NOTE7,'ตัวส่วนไม่ใช่ 10, 100, 1000 → ทำตัวส่วนให้เป็น 10, 100, 1000 ก่อน')}
info='<div class="info"><span>ชื่อ - นามสกุล</span><span class="fill" style="flex:1"></span><span>ชั้น</span><span class="fill" style="width:16mm"></span><span>เลขที่</span><span class="fill" style="width:14mm"></span><span>วันที่</span><span class="fill" style="width:22mm"></span><span>คะแนน</span><span class="fill" style="width:14mm"></span><span>/ 30</span></div>'
def header(lv,title,right):
    return f'<div class="bar"><span></span><div class="ttl"><span class="main"><b>{lv[-1]}</b>{title}</span><span class="lev">(คณิตศาสตร์ ป.4 · {lv} · 30 ข้อ)</span></div><span class="pill">{right}</span></div>'
def card(k,i,t,key):
    a=dec(val(t)) if key else ''
    extra=''
    if k==6:
        if key:
            op,n2,d2=l7step(t)
            extra=f'<div class="stp">{op} ทั้งบน-ล่าง → {expr((t[0],n2,d2))}</div>'
        else: extra='<div class="wl"></div>'
    return f'<div class="c c{i%3}"><div class="rw"><span class="n">{i+1}</span><span class="ex">{expr(t)}</span><span class="eqs">=</span><span class="bx">{a}</span></div>{extra}</div>'
def page(k,key):
    lv,title,L,top,hint=LV[k]
    return f'<div class="pg"><img class="wm" src="logo.png">{header(lv,title,"เฉลย "+lv if key else lv)}{"" if key else info}{top}<div class="sec"><span class="p">ข้อ 1–30</span><span class="h">{hint}</span></div><div class="g3">{"".join(card(k,i,t,key) for i,t in enumerate(L))}</div>{ns["footer"](None)}</div>'
for k in (4,6):
    for i,t in enumerate(LV[k][2]): print(k,i+1,t,'=',dec(val(t)))
open('dec.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css}</style>'+''.join(page(k,False) for k in (4,6))+''.join(page(k,True) for k in (4,6)))
