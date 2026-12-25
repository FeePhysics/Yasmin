# การบ้าน เศษส่วนและทศนิยม · แบบทางการ (ขาวดำ TH Sarabun)
_s = open('hw.py', encoding='utf-8').read()
exec(_s[:_s.index('card = lambda')])
Q[8] = (Q[8][0], f'<span class="m" style="font-size:.94em">ให้ A = 1.1 + 1.2 + 1.3 + 1.4 + 1.5 + 1.6 + 1.7 + 1.8 + 1.9</span><br><span class="m" style="font-size:.94em">และ B = 2.1 + 2.2 + 2.3 + 2.4 + 2.5 + 2.6 + 2.7 + 2.8 + 2.9</span><br>จงหาค่าของ {M("A × B")}', Q[8][2], Q[8][3])
CSS2 = '''@font-face{font-family:TS;font-weight:400;src:url(ff/THSarabunNew-webfont.woff)}
@font-face{font-family:TS;font-weight:700;src:url(ff/THSarabunNew_bold-webfont.woff)}
@page{size:A4;margin:0}*{box-sizing:border-box;margin:0}body{font-family:TS;color:#000}
.pg{width:210mm;height:297mm;padding:11mm 15mm 13mm;display:flex;flex-direction:column;position:relative;overflow:hidden}
.top{text-align:center;border-bottom:.5mm double #000;padding-bottom:2mm}
.top h1{font-size:23pt;font-weight:700;line-height:1.1}.top p{font-size:16pt;line-height:1.15}
.info{display:flex;gap:5mm;font-size:16pt;margin:2.5mm 0 1.5mm}.info span{white-space:nowrap}.info i{flex:1;border-bottom:.3mm dotted #000;font-style:normal}
.note{border:.35mm solid #000;padding:1mm 3.5mm;font-size:14.5pt;line-height:1.25;margin-bottom:1mm}
.note b{font-weight:700}
.list{flex:1;min-height:0;display:flex;flex-direction:column}
.it{flex:1 1 auto;display:flex;flex-direction:row;align-items:stretch;gap:3mm;border-bottom:.25mm solid #999;padding:1.4mm 0 1.2mm}
.it:last-child{border-bottom:0}
.qq{flex:1;min-width:0;display:flex;gap:2mm;font-size:15.5pt;line-height:1.28}.qq .no{width:8mm;flex:none;font-weight:700;text-align:right}
.qq .tx{flex:1}.src{font-size:13.5pt;color:#333;white-space:nowrap}
.ans{align-self:flex-end;flex:none;font-size:15pt;white-space:nowrap}
.ans i{display:inline-block;width:24mm;border-bottom:.3mm dotted #000;font-style:normal}
.sec{font-size:16pt;font-weight:700;margin:1mm 0 .5mm}
.ft{position:absolute;bottom:5mm;left:16mm;right:16mm;display:flex;justify-content:space-between;font-size:12.5pt;color:#444;border-top:.25mm solid #999;padding-top:1mm}
.nw{white-space:nowrap}.m{white-space:nowrap}.blk{display:inline-block;vertical-align:middle;margin:0 1mm}
.fr{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;font-size:.88em;line-height:1.05;margin:0 .5mm}
.fr>span:first-child{border-bottom:.3mm solid #000;padding:0 .7mm}.fr .fr{font-size:.95em}
.sign{display:flex;justify-content:space-between;font-size:14.5pt;border:.35mm solid #000;padding:1mm 3mm;margin-top:1.5mm}
.sign span{white-space:nowrap}.sign i{display:inline-block;width:26mm;border-bottom:.3mm dotted #000}
.key .row{display:grid;grid-template-columns:9mm 31mm 1fr;gap:3mm;border-bottom:.25mm solid #999;padding:.8mm 0;align-items:center}
.key .k{font-weight:700;font-size:16pt;text-align:right}.key .a{font-weight:700;font-size:17pt;text-align:center;border:.3mm solid #000;padding:.3mm 0}
.key .s{font-size:13.5pt;line-height:1.18}.key .s small{font-size:12.5pt;color:#444}
'''
SRCN = {'CP67': 'Change Plus ปี 2567', 'ชุดรูป': 'Change ปี 2559'}
src = lambda x: SRCN[x.split(' ', 1)[0]]
item = lambda i, q: f'<div class="it"><div class="qq"><span class="no">{i+1}.</span><span class="tx">{q[1]} <span class="src">({src(q[3])})</span></span></div><div class="ans">ตอบ <i></i></div></div>'
ft = lambda n: f'<div class="ft"><span>การบ้าน เรื่อง เศษส่วนและทศนิยม · เตรียมสอบเข้า ม.1</span><span>หน้า {n}/2</span><span>Math by T\'Yasmin</span></div>'
top = lambda t: f'<div class="top"><h1>{t}</h1><p>เตรียมสอบเข้าชั้นมัธยมศึกษาปีที่ 1 &nbsp;·&nbsp; จำนวน {N} ข้อ</p></div>'
p1 = (f'<div class="pg">{top("การบ้าน เรื่อง เศษส่วนและทศนิยม")}'
      f'<div class="info"><span>ชื่อ-นามสกุล</span><i></i><span>ชั้น</span><i style="flex:.3"></i><span>เลขที่</span><i style="flex:.22"></i><span>คะแนน</span><i style="flex:.22"></i><span>/ {N}</span></div>'
      f'<div class="note"><b>คำชี้แจง</b> &nbsp;ให้นักเรียนแสดงวิธีคิดในช่องว่างใต้โจทย์ แล้วเขียนคำตอบลงในช่อง “ตอบ” · ข้อความในวงเล็บท้ายข้อบอกที่มาของข้อสอบ</div>'
      f'<div class="list">{"".join(item(i, Q[i]) for i in range(10))}</div>{ft(1)}</div>')
p2 = (f'<div class="pg"><div class="list">{"".join(item(i, Q[i]) for i in range(10, 20))}</div>'
      f'<div class="sign"><span>วันที่ส่ง <i></i></span><span>ลงชื่อผู้ปกครอง <i></i></span><span>ผู้ตรวจ <i></i></span></div>{ft(2)}</div>')
W = lambda b: f'<!doctype html><meta charset=utf-8><title>hw</title><style>{CSS2}</style><body>{b}</body>'
open('hwf.html', 'w', encoding='utf-8').write(W(p1 + p2))
row = lambda i: f'<div class="row"><span class="k">{i+1}.</span><span class="a">{Q[i][2]}</span><span class="s">{SOL[i]}<br><small>{Q[i][0]} ({src(Q[i][3])})</small></span></div>'
kft = lambda n: f'<div class="ft"><span>เฉลย การบ้าน เรื่อง เศษส่วนและทศนิยม</span><span>หน้า {n}/2</span><span>Math by T\'Yasmin</span></div>'
k1 = f'<div class="pg key">{top("เฉลยการบ้าน เรื่อง เศษส่วนและทศนิยม")}<div style="height:1.5mm"></div>{"".join(row(i) for i in range(10))}{kft(1)}</div>'
k2 = f'<div class="pg key">{"".join(row(i) for i in range(10, 20))}{kft(2)}</div>'
open('hwf_key.html', 'w', encoding='utf-8').write(W(k1 + k2)); print('ok')
