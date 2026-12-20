import random,html,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src=open('../p4_muldiv_l15/genl15.py').read().replace("os.chdir(os.path.dirname(os.path.abspath(__file__)))","")
g={'__file__':os.path.abspath('../p4_muldiv_l15/genl15.py')}
exec(src[:src.index("av=set();S1=")],g)
gen,check,ns,css0=g['gen'],g['check'],g['ns'],g['g']['g']['css']
av=set()
for sd in (1501,1502,1503): gen(sd,av)
Q=gen(1504,av);check(Q)
sh=lambda sd:f'{sd[1]}/{sd[2]}' if isinstance(sd,tuple) else sd
for i,q in enumerate(Q): print('Q',i+1,sh(q['lhs']),'=',sh(q['rhs']),'|',q['st'],'=',q['ans'])
def side_html(sd):
    if isinstance(sd,tuple):
        tl=' tl' if any(ch in 'ฎฏฐญ' for ch in sd[1]) else ''
        return f'<span class="fr{tl}"><span>{sd[1]}</span><span>{sd[2]}</span></span>'
    return html.escape(sd)
css=css0+'''
.bar .main{font-size:18pt}.bar .lev.sub{font-size:12.5pt;color:#fff;margin-top:.6mm}
.cols .fr{font-size:.92em;line-height:.98}.cols .fr span:first-child{padding-bottom:.2em}.cols .fr.tl span:first-child{padding-bottom:.6em;line-height:.9}
.it .eq{font-size:14pt}
.k .c20 .fr{font-size:.92em;line-height:.95}.k .c20 .fr span:first-child{padding-bottom:.22em}.k .c20 .fr.tl span:first-child{padding-bottom:.62em;line-height:.9}
.c20{flex:1;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-flow:column;grid-template-rows:repeat(20,1fr);gap:1.3mm 3.4mm;min-height:0;margin-bottom:3mm}
.o1{display:flex;align-items:center;gap:2.2mm;border:1.2px solid #c6d4ee;border-left:1.6mm solid var(--c);border-radius:2.4mm;background:rgba(255,255,255,.78);padding:0 2.4mm;min-height:0}
.o1 .n{position:static;flex:0 0 6.2mm;width:6.2mm;height:6.2mm;line-height:6.2mm;font-size:8.6pt}
.o1 .eq{font-size:12.6pt}.o1 .ab{font-size:11pt}.o1 .ab .bl{width:17mm;height:6.4mm;font-size:11.5pt}
.o1 .st{font-size:7.6pt;color:#4a6aa8;font-weight:600;margin-left:1.4mm;white-space:nowrap}
.k{padding:5mm 8mm 10mm;gap:1.5mm}
'''
def header(right):
    return f'<div class="bar"><span></span><div class="ttl"><span class="main"><b>3</b>ทดสอบ 3</span><span class="lev sub">การแก้สมการโดยวิธีย้ายข้าง (คูณ, หาร)</span></div><span class="pill">{right}</span></div>'
info='<div class="info"><span>ชื่อ - นามสกุล</span><span class="fill" style="flex:1"></span><span>ชั้น</span><span class="fill" style="width:16mm"></span><span>เลขที่</span><span class="fill" style="width:14mm"></span><span>คะแนน</span><span class="fill" style="width:16mm"></span><span>/ 40</span></div><div class="cmd"><b>คำสั่ง</b>ให้นักเรียนหาค่าของตัวแปรในแต่ละสมการ พร้อมแสดงวิธีทำ <i>(คำตอบทุกข้อเป็นจำนวนบวก)</i></div>'
def item(i):
    q=Q[i]
    return f'<div class="it c{(i//10)%3}"><div class="row"><span class="n">{i+1}</span><span class="eq">{side_html(q["lhs"])}&nbsp;=&nbsp;{side_html(q["rhs"])}</span><span class="ab">{q["L"]} =<span class="bl"></span></span></div><div class="wk"><span>วิธีทำ</span></div></div>'
def page(p):
    a=p*20
    return f'<div class="pg"><img class="wm" src="logo.png">{header("40 คะแนน")}{info if p==0 else ""}<div class="sec"><span class="p">ข้อ {a+1}–{a+20}</span><span class="h">ข้อละ 1 คะแนน</span></div><div class="cols">{"".join(item(i) for i in range(a,a+20))}</div>{ns["footer"](p+1)}</div>'
def kitem(i):
    q=Q[i]
    return f'<div class="o1 c{(i//10)%3}"><span class="n">{i+1}</span><span class="eq">{side_html(q["lhs"])}&nbsp;=&nbsp;{side_html(q["rhs"])}</span><span class="st">{html.escape(q["st"])}</span><span class="ab">{q["L"]} =<span class="bl">{q["ans"]}</span></span></div>'
key=f'<div class="pg k"><img class="wm" src="logo.png">{header("เฉลย")}<div class="sec"><span class="p">ข้อ 1–40</span><span class="h">คูณ ย้ายไปเป็น หาร · หาร ย้ายไปเป็น คูณ</span></div><div class="c20">{"".join(kitem(i) for i in range(40))}</div>{ns["footer"](None)}</div>'
w=lambda b:f'<!doctype html><meta charset=utf-8><style>{css}</style>'+b
open('t3.html','w').write(w(page(0)+page(1)));open('t3key.html','w').write(w(key))
