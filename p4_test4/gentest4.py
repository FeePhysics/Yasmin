import os,html,re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src=open('../p4_mixed_ops/genmix4.py').read()
g={'__file__':os.path.abspath('../p4_mixed_ops/genmix4.py')}
cwd=os.getcwd();os.chdir('../p4_mixed_ops')
exec(src[:src.index("Q0=build")],g)
os.chdir(cwd)
build,verify,TH,ns,css0=g['build'],g['verify'],g['TH'],g['ns'],g['css0']
used=set()
for sd in (2027,3101,3102,3103,3104): build(sd,used)
B=build(4404,used)
pick=list(range(0,8))+list(range(10,18))+list(range(20,27))+list(range(30,37))
Q=[]
for k,i in enumerate(pick):
    q=dict(B[i]);old=q['L'];new=TH[k]
    sw=lambda x:x.replace(old,new) if isinstance(x,str) else tuple(p.replace(old,new) if isinstance(p,str) else p for p in x)
    q['lhs']=sw(q['lhs']);q['rhs']=sw(q['rhs']);q['st']=sw(q['st']);q['L']=new;Q.append(q)
verify(Q)
sh=lambda sd:f'{sd[1]}/{sd[2]}' if isinstance(sd,tuple) else sd
for i,q in enumerate(Q): print('Q',i+1,sh(q['lhs']),'=',sh(q['rhs']),'|',q['st'],'=',q['ans'])
def side_html(sd):
    if isinstance(sd,tuple):
        tl=' tl' if any(ch in 'ฎฏฐญ' for ch in sd[1]) else ''
        return f'<span class="fr{tl}"><span>{sd[1]}</span><span>{sd[2]}</span></span>'
    return html.escape(sd)
css=css0+'''
.bar .main{font-size:18pt}.bar .lev.sub{font-size:12.5pt;color:#fff;margin-top:.6mm}
.cmd{font-weight:700;font-size:9.6pt;color:#10244a;padding:0 1mm}.cmd b{display:inline-block;background:#1c3a6b;color:#fff;border-radius:2mm;padding:1.2mm 2.4mm .5mm;line-height:1.25;margin-right:1.5mm}.cmd i{font-style:normal;color:#4a6aa8}
.g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:repeat(5,var(--rh));gap:3mm 3mm;margin-top:1mm}
.c3{position:relative;border:1.3px solid #c6d4ee;border-top:1.6mm solid var(--c);border-radius:3.4mm;background:transparent;display:flex;flex-direction:column;padding:1.6mm 3mm 2mm;min-height:0}
.c3 .n{left:-1.2mm;top:-1.6mm}
.c3 .eq{font-family:Mali;font-weight:700;font-size:12.6pt;color:#10244a;padding-left:5.4mm;white-space:nowrap;display:flex;align-items:center;justify-content:center;height:11mm;border-bottom:1.2px solid #e3eaf7;margin:0 -1mm}
.fr{display:inline-flex;flex-direction:column;align-items:center;line-height:1;margin:0 .6mm;font-size:.92em;vertical-align:middle}
.fr span:first-child{border-bottom:1.4px solid #10244a;padding:0 1mm .2em}.fr span{padding:0 1mm}.fr.tl span:first-child{padding-bottom:.6em;line-height:.9}
.wb{position:relative;flex:1;margin-top:.4mm;display:flex;flex-direction:column;padding:0 .6mm}
.wb>span{position:absolute;left:.6mm;top:1.2mm;font-size:7.6pt;color:#4a6aa8;font-weight:700}
.wb i{flex:1;border-bottom:1.2px dotted #7c97c8}.wb i:first-of-type{margin-left:11mm}
.ar{display:flex;justify-content:flex-end;align-items:center;gap:1.4mm;margin-top:1.4mm;font-weight:700;font-size:11pt;color:#1c3a6b;font-family:Mali}
.ar .ta{margin-right:auto;font-family:Mali;font-size:9pt;color:#4a6aa8}.pg{--rh:42.5mm}
.wm{opacity:.34!important}.o1{background:transparent!important}
.ar .bl{display:inline-block;width:22mm;height:6mm;border:1.2px solid #7c97c8;border-radius:1.8mm;background:rgba(238,243,252,.55)}
'''
def header(right):
    return f'<div class="bar"><span></span><div class="ttl"><span class="main"><b>4</b>ทดสอบ 4</span><span class="lev sub">การแก้สมการ บวก ลบ คูณ หาร</span></div><span class="pill">{right}</span></div>'
info='<div class="info"><span>ชื่อ - นามสกุล</span><span class="fill" style="flex:1"></span><span>ชั้น</span><span class="fill" style="width:16mm"></span><span>เลขที่</span><span class="fill" style="width:14mm"></span><span>คะแนน</span><span class="fill" style="width:16mm"></span><span>/ 30</span></div><div class="cmd"><b>คำสั่ง</b>ให้นักเรียนหาค่าของตัวแปรในแต่ละสมการ พร้อมแสดงวิธีทำ <i>(คำตอบทุกข้อเป็นจำนวนบวก)</i></div>'
def card(i):
    q=Q[i]
    return f'<div class="c3 c{i%3}"><span class="n">{i+1}</span><span class="eq">{side_html(q["lhs"])}&nbsp;=&nbsp;{side_html(q["rhs"])}</span><div class="wb"><span>วิธีทำ</span><i></i><i></i><i></i></div><div class="ar"><span class="ta">ตอบ</span>{q["L"]} =<span class="bl"></span></div></div>'
ws=''
for p in range(2):
    a=p*15
    ws+=f'<div class="pg"><img class="wm" src="logo.png">{header("30 คะแนน")}{info}<div class="sec"><span class="p">ข้อ {a+1}–{a+15}</span><span class="h">ข้อละ 1 คะแนน</span></div><div class="g3">{"".join(card(a+j) for j in range(15))}</div>{ns["footer"](p+1)}</div>'
# key: one page, 2 cols x 15
kcss='''.c15{flex:1;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-flow:column;grid-template-rows:repeat(15,minmax(0,1fr));gap:1.5mm 2.4mm;min-height:0;margin-bottom:3mm}
.o1{display:flex;align-items:center;gap:1.2mm;border:1.2px solid #c6d4ee;border-left:1.6mm solid var(--c);border-radius:2.4mm;background:rgba(255,255,255,.8);padding:0 2.2mm;min-height:0}
.o1 .n{position:static;flex:0 0 6.4mm;width:6.4mm;height:6.4mm;line-height:6.4mm;font-size:8.8pt}
.o1 .eq{font-family:Mali;font-weight:700;font-size:10.4pt;letter-spacing:-.1mm;color:#10244a;white-space:nowrap;display:flex;align-items:center}
.o1 .st{font-size:7pt;color:#4a6aa8;font-weight:600;margin-left:.8mm;white-space:nowrap;font-family:Mali}
.o1 .ab{margin-left:auto;display:flex;align-items:center;gap:1.2mm;font-family:Mali;font-weight:700;font-size:11pt;color:#1c3a6b;white-space:nowrap}
.o1 .ab .bl{display:inline-flex;align-items:center;justify-content:center;width:16mm;height:6.6mm;border:1.2px solid #7c97c8;border-radius:1.8mm;background:#eef3fc;color:#d0342c;font-size:11pt}'''
kit=''.join(f'<div class="o1 c{(i//5)%3}"><span class="n">{i+1}</span><span class="eq">{side_html(q["lhs"])}&nbsp;=&nbsp;{side_html(q["rhs"])}</span><span class="st">{html.escape(q["st"])}</span><span class="ab">{q["L"]} =<span class="bl">{q["ans"]}</span></span></div>' for i,q in enumerate(Q))
key=f'<div class="pg"><img class="wm" src="logo.png">{header("เฉลย")}<div class="sec"><span class="p">ข้อ 1–30</span><span class="h">บวก ↔ ลบ · คูณ ↔ หาร</span></div><div class="c15">{kit}</div>{ns["footer"](None)}</div>'
BW='''
*{color:#000!important;text-shadow:none!important}
body,.pg{background:#fff!important}
.wm{filter:grayscale(1);opacity:.12!important;mix-blend-mode:multiply}
.bar{background:#fff!important;border:1.6px solid #000!important;border-bottom:1.6mm solid #000!important}
.bar .main b{background:#fff!important;border:1.4px solid #000!important;box-shadow:none!important}
.pill,.sec .p{background:#fff!important;border:1.4px solid #000!important}
.info{background:transparent!important;border:1.2px solid #000!important;border-left:1.6mm solid #000!important}.info .fill{border-bottom-color:#000!important}
.cmd b{background:#000!important;color:#fff!important}
.sec{border-bottom-color:#000!important}
.c3,.o1{border-color:#888!important;border-top-color:#000!important;background:transparent!important}
.o1{border-left-color:#000!important;border-top-color:#888!important}
.n{background:#fff!important;border:1.3px solid #000!important}
.c3 .eq{border-bottom-color:#bbb!important}
.wb i{border-bottom-color:#666!important}
.ar .bl,.o1 .ab .bl{background:transparent!important;border-color:#000!important}
.o1 .ab .bl{font-weight:700}
.fr span:first-child{border-bottom-color:#000!important}
.ft .brand{display:none!important}
'''
w=lambda b,extra='':f'<!doctype html><meta charset=utf-8><style>{css}{extra}{BW}</style>'+b
open('t4.html','w').write(w(ws));open('t4key.html','w').write(w(key,kcss))
