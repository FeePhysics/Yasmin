import pickle,html
from fractions import Fraction as F
src=open('/home/user/Yasmin/.claude/skills/CreatedbookbyYasmin/gen3.py').read().split('\n')
seg='\n'.join(src[86:src.index([l for l in src if l.startswith('def sol')][0])])
ns={'html':html};exec(seg,ns)
import genmix
Q=genmix.Q
def fr(n,d): return f'<span class="fr"><span>{n}</span><span>{d}</span></span>'
def num(t):
    if isinstance(t,F):
        if t.denominator==1: return f'<span class="wh">{t.numerator}</span>'
        return fr(t.numerator,t.denominator)
    w,n,d=t[1:]
    return (f'<span class="wh">{w}</span>' if w else '')+(fr(n,d) if n else '')
def mixed(f):
    if f.denominator==1: return f'<span class="wh">{f.numerator}</span>'
    w,r=divmod(f.numerator,f.denominator)
    return (f'<span class="wh">{w}</span>' if w else '')+fr(r,f.denominator)
def expr(tk):
    o=''
    for t in tk:
        if t in ('(',')'): o+=f'<span class="pr">{t}</span>'
        elif t in ('+','−','×','÷'): o+=f'<span class="op">{t}</span>'
        else: o+=num(t)
    return o
base=ns['css']+'''
.bar .main{font-size:15pt}
.cmd{font-weight:700;font-size:9.6pt;color:#10244a;padding:0 1mm}.cmd b{display:inline-block;background:#1c3a6b;color:#fff;border-radius:2mm;padding:1.2mm 2.4mm .5mm;line-height:1.25;margin-right:1.5mm}.cmd i{font-style:normal;color:#4a6aa8}
.fr{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;margin:0 .5mm;line-height:1.05;font-size:.9em}
.fr span:first-child{border-bottom:1.3px solid currentColor}.fr span{padding:0 .7mm}
.wh{margin-right:.2mm;font-size:1.05em}.op{color:#4a6aa8;margin:0 1.1mm}.pr{font-size:1.6em;font-weight:500;color:#1c3a6b;margin:0 .3mm;line-height:1}
.ex{font-family:Mali;font-weight:700;color:#10244a;white-space:nowrap;display:inline-flex;align-items:center}
'''
css_ws=base+'''
.cols{flex:1;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);grid-auto-flow:column;grid-template-rows:repeat(10,1fr);gap:2mm 4mm;min-height:0;margin-bottom:3.5mm}
.it{position:relative;border:1.2px solid #c6d4ee;border-left:1.6mm solid var(--c);border-radius:3mm;background:rgba(255,255,255,.6);display:flex;flex-direction:column;padding:1.4mm 3mm 1.2mm 12.5mm;min-height:0}
.it .n{left:2mm;top:2mm}
.row{display:flex;align-items:center;gap:1.5mm}.row .ex{font-size:12.5pt}
.eqs{font-family:Mali;font-weight:700;color:#1c3a6b;font-size:13pt;margin-left:1mm}
.bx{margin-left:auto;flex:0 0 22mm;height:10mm;border:1.3px solid #7c97c8;border-radius:2mm;background:#eef3fc;position:relative}
.bx::before{content:"ตอบ";position:absolute;left:1.4mm;top:-2.4mm;background:#fff;padding:0 1mm;font-size:7pt;color:#4a6aa8;font-weight:700}
.wk{flex:1;margin-top:1mm;border-top:1px dashed #cfdbef}.wk span{font-size:7pt;color:#9db6e0;font-weight:700}
'''
def header(right,sub):
    return f'<div class="bar"><span></span><div class="ttl"><span class="main"><b>1</b>โจทย์ระคนเศษส่วน</span><span class="lev">({sub})</span></div><span class="pill">{right}</span></div>'
SUB='บวก ลบ คูณ หาร · ฉบับคิดง่าย · 40 ข้อ'
TIP='ทำในวงเล็บก่อน → คูณ หาร (ซ้ายไปขวา) → บวก ลบ (ซ้ายไปขวา)'
info='<div class="info"><span>ชื่อ - นามสกุล</span><span class="fill" style="flex:1"></span><span>ชั้น</span><span class="fill" style="width:16mm"></span><span>เลขที่</span><span class="fill" style="width:14mm"></span><span>คะแนน</span><span class="fill" style="width:16mm"></span><span>/ 40</span></div><div class="cmd"><b>คำสั่ง</b>จงหาผลลัพธ์ แสดงวิธีทำ <i>(ตอบเป็นเศษส่วนอย่างต่ำหรือจำนวนคละ)</i></div>'
def item(i):
    tk,st,r=Q[i]
    return f'<div class="it c{(i//10)%3}"><span class="n">{i+1}</span><div class="row"><span class="ex">{expr(tk)}</span><span class="eqs">=</span><span class="bx"></span></div><div class="wk"><span>วิธีทำ</span></div></div>'
out=''
for p in range(2):
    a=p*20
    out+=f'<div class="pg"><img class="wm" src="logo.png">{header("ใบงาน 40 ข้อ",SUB)}{info if p==0 else ""}<div class="sec"><span class="p">ข้อ {a+1}–{a+20}</span><span class="h">{TIP}</span></div><div class="cols">{"".join(item(i) for i in range(a,a+20))}</div>{ns["footer"](p+1)}</div>'
open('ws.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css_ws}</style>'+out)
# key
css_k=base+'''
.list{flex:1;display:grid;grid-template-columns:minmax(0,1fr);grid-template-rows:repeat(10,1fr);gap:1.8mm;min-height:0;margin-bottom:3.5mm}
.fq{position:relative;border:1.3px solid #c6d4ee;border-left:1.8mm solid var(--c);border-radius:3.2mm;background:rgba(255,255,255,.62);display:flex;align-items:center;padding:.8mm 3mm .8mm 11mm;min-height:0}
.fq .n{left:2.2mm;top:50%;transform:translateY(-50%)}
.chain{flex:1;min-width:0;display:flex;flex-wrap:wrap;align-items:stretch;row-gap:1mm;align-content:center}
.sg{display:flex;flex-direction:column;align-items:flex-start;padding:0 1.4mm;border-right:1px dashed #cfdbef}
.sg:last-child{border-right:0}
.sg .lb{font-size:6.3pt;font-weight:700;color:#4a6aa8;white-space:nowrap;background:#e8eefb;border-radius:1.6mm;padding:.5mm 1.4mm .1mm;margin-bottom:.6mm}
.sg:first-child .lb{background:#1c3a6b;color:#fff}
.sg .ex{font-size:10.6pt;flex:1}
.ans{margin-left:2mm;display:flex;flex-direction:column;align-items:center;justify-content:center;background:#f5b800;border-radius:2.6mm;padding:1mm 3mm;font-family:Mali;font-weight:700;color:#1c3a6b;font-size:11.5pt;min-width:16mm;flex:0 0 auto}
.ans small{font-size:6.6pt}.av{display:flex;align-items:center;white-space:nowrap}
'''
def kcard(i):
    tk,st,r=Q[i]
    segs=[('โจทย์',expr(tk))]+[(lab,'<span class="op">=</span>'+expr(t)) for t,lab in st]
    if r.denominator!=1 and r.numerator>r.denominator: segs.append(('จำนวนคละ','<span class="op">=</span>'+mixed(r)))
    ch=''.join(f'<div class="sg"><span class="lb">{l}</span><span class="ex">{x}</span></div>' for l,x in segs)
    return f'<div class="fq c{(i//10)%3}"><span class="n">{i+1}</span><div class="chain">{ch}</div><div class="ans"><small>ตอบ</small><span class="av">{mixed(r)}</span></div></div>'
tip=f'<div class="tip"><b>ลำดับการคิด</b> · {TIP} · ผลลัพธ์แต่ละขั้นทำเป็นเศษส่วนอย่างต่ำ · ตอบเป็นจำนวนคละเมื่อเป็นเศษเกิน</div>'
out=''
for p in range(4):
    a=p*10
    out+=f'<div class="pg"><img class="wm" src="logo.png">{header("เฉลยละเอียด",SUB)}{tip if p==0 else ""}<div class="sec"><span class="p">ข้อ {a+1}–{a+10}</span><span class="h">แสดงวิธีทำทีละขั้น</span></div><div class="list">{"".join(kcard(i) for i in range(a,a+10))}</div>{ns["footer"](p+1)}</div>'
open('key.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css_k}</style>'+out)
