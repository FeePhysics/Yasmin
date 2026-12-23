g={'__name__':'x'}
exec(open('genmid100.py').read(),g)
globals().update({k:v for k,v in g.items() if not k.startswith('__')})
T1B[10]='2618.07'
css4=css2+'''
.pg{gap:1.4mm}
.box{padding:1.6mm 3mm;font-size:8.8pt;line-height:1.45}.box b.h{font-size:9.8pt;margin-bottom:.3mm}
.part{margin-top:.6mm}
.gc{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:1.3mm 3mm;grid-auto-flow:column}
.cc{display:flex;flex-direction:column;justify-content:center;gap:.6mm;border:1.2px solid #c6d4ee;border-left:1.6mm solid var(--c);border-radius:2.4mm;background:rgba(255,255,255,.82);padding:1mm 2.2mm;min-width:0}
.cc .tp{display:flex;align-items:center;gap:1.8mm;min-width:0}
.cc .n{flex:0 0 6mm;width:6mm;height:6mm;line-height:6mm;font-size:8.4pt}
.cc .qq{font-size:12pt}.cc .bx{min-width:22mm;height:7mm;font-size:11.5pt}
.cc .ln{border-bottom:1.2px solid #7c97c8;min-height:6.4mm;margin-left:7.8mm;font-family:Mali;font-weight:700;color:#d0342c;font-size:10.6pt;display:flex;align-items:flex-end;padding:0 1mm .3mm}
.cc .ln .lb{font-family:Mali;color:#4a6aa8;font-size:8.4pt;margin-right:1.4mm}
.cc .wl2{border-bottom:1px dashed #b9c9e6;min-height:9mm;margin-left:7.8mm;display:flex;align-items:center;font-family:Mali;font-weight:700;color:#4a6aa8;font-size:10.4pt;gap:1mm}
.figs6{grid-template-columns:repeat(6,1fr);gap:1.6mm}.figs6 .fig{min-height:0;padding:6mm 1mm 1.6mm;gap:1mm}.figs6 .fig svg{max-width:100%;height:auto}
.figs6 .fig .ans{font-size:9.6pt}.figs6 .fig .bx{min-width:15mm;height:6.4mm;font-size:10.5pt}
.tw{display:grid;grid-template-columns:1fr 1fr;gap:3mm}
table.pv th{font-size:8pt;padding:1mm .6mm}table.pv td{font-size:10.4pt;padding:0 .6mm}table.pv td.qq{font-size:11.4pt;padding-left:1.4mm}
table.pv td.nm{font-size:8.2pt!important}
.q3 table.pv tr.rr td{height:16.6mm!important}
'''
def C(i,top,below=''):
    return f'<div class="cc c{i%3}"><div class="tp"><span class="n">{i}</span>{top}</div>{below}</div>'
def page1(K):
    A=''.join(C(1+i,f'<span class="qq">{com(x)}</span>',f'<div class="ln"><span class="lb">อ่านว่า</span>{tdec(x) if K else ""}</div>') for i,x in enumerate(T1A))
    B=''.join(C(11+i,f'<span class="qq" style="font-size:9.8pt;letter-spacing:-.1mm">{tdec(x)}</span><span class="bx" style="min-width:19mm">{com(x) if K else ""}</span>') for i,x in enumerate(T1B))
    return f'''<div class="pg q1"><img class="wm" src="logo.png">{hdr(1,"การอ่านและการเขียน",K,1)}{info100}{box1}
    {part("ก","เขียนทศนิยมเป็นตัวหนังสือ","ข้อ 1–10")}<div class="gc" style="grid-template-rows:repeat(5,auto)">{A}</div>
    {part("ข","เขียนตัวหนังสือเป็นทศนิยม","ข้อ 11–22")}<div class="gc" style="grid-template-rows:repeat(6,auto)">{B}</div>
    {part("ค","เขียนทศนิยมแทนส่วนที่ระบายสี (1 รูป แบ่ง 10 ส่วนเท่า ๆ กัน)","ข้อ 23–28")}<div class="figs6">{figs(T1C,23,K).replace("ส่วนที่ระบายสี =","=")}</div>{ns["footer"](1)}</div>'''
def page2(K):
    A=''.join(C(29+i,f'<span class="qq">{com(x)}</span><span class="lbl">=</span>',f'<div class="ln">{expand(x) if K else ""}</div>') for i,x in enumerate(T2A))
    B=''.join(C(41+i,f'<span class="qq" style="font-size:10.4pt">{expand(x)}</span>',f'<div class="ln" style="margin-left:auto;width:40mm;justify-content:center"><span class="lb">=</span>{com(x) if K else ""}</div>') for i,x in enumerate(T2B))
    return f'''<div class="pg q2"><img class="wm" src="logo.png">{hdr(2,"การกระจาย",K,1)}{box2}
    {part("ก","เขียนทศนิยมในรูปการกระจาย","ข้อ 29–40")}<div class="gc" style="grid-template-rows:repeat(6,auto)">{A}</div>
    {part("ข","เขียนการกระจายในรูปทศนิยม","ข้อ 41–52")}<div class="gc" style="grid-template-rows:repeat(6,auto)">{B}</div>{ns["footer"](2)}</div>'''
def t3(rows,start,K):
    out=''
    for i,(num,idx) in enumerate(rows):
        d,name,pv,f,v=p3info(num,idx); q=num[:idx]+f'<u>{num[idx]}</u>'+num[idx+1:]
        out+=f'<tr class="rr"><td>{start+i}</td><td class="qq">{q}</td><td class="nm">{name if K else ""}</td><td>{pv if K else ""}</td><td>{f if K else ""}</td><td>{v if K else ""}</td></tr>'
    return f'<table class="pv"><tr><th rowspan="2">ข้อ</th><th rowspan="2">โจทย์</th><th rowspan="2">หลัก</th><th rowspan="2">ค่าประจำ<br>หลัก</th><th colspan="2">ค่าของตัวเลข</th></tr><tr><th>เศษส่วน</th><th>ทศนิยม</th></tr>{out}</table>'
def page3(K):
    return f'''<div class="pg q3"><img class="wm" src="logo.png">{hdr(3,"ค่าประจำหลัก",K,1)}{box3}
    {part("ก","บอกหลัก ค่าประจำหลัก และค่าของตัวเลขที่ขีดเส้นใต้","ข้อ 53–76 · ถ้าเป็นจำนวนเต็ม ช่องเศษส่วนเว้นไว้")}<div class="tw">{t3(T3[:12],53,K)}{t3(T3[12:],65,K)}</div>{ns["footer"](3)}</div>'''
def page4(K):
    A=''.join(C(77+i,f'<span class="qq">{ex(t)}</span><span class="lbl">=</span><span class="bx">{dec(val(t)) if K else ""}</span>') for i,t in enumerate(T4A))
    B=''
    for i,t in enumerate(T4B):
        op,k,n2,d2=step(t); W=f'<span class="wh">{t[0]}</span>' if t[0] else ''
        sub=f'<div class="wl2">= {W}{fr(f"{t[1]}{op}{k}",f"{t[2]}{op}{k}")} = {W}{fr(n2,d2)}</div>' if K else '<div class="wl2"></div>'
        B+=C(89+i,f'<span class="qq">{ex(t)}</span><span class="lbl">=</span><span class="bx">{dec(val(t)) if K else ""}</span>',sub)
    return f'''<div class="pg q4"><img class="wm" src="logo.png">{hdr(4,"แปลงเศษส่วนเป็นทศนิยม",K,1)}{box4}
    {part("ก","ตัวส่วนเป็น 10, 100, 1000 และจำนวนคละ","ข้อ 77–88")}<div class="gc" style="grid-template-rows:repeat(6,auto)">{A}</div>
    {part("ข","ตัวส่วนไม่ใช่ 10, 100, 1000 (แสดงวิธีคูณหรือหาร)","ข้อ 89–100")}<div class="gc" style="grid-template-rows:repeat(6,auto)">{B}</div>{ns["footer"](4)}</div>'''
for K,name in ((False,'ws4c'),(True,'key4c')):
    open(f'{name}.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css4}</style>'+page1(K)+page2(K)+page3(K)+page4(K))
