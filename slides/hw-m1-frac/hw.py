# การบ้าน เศษส่วนและทศนิยม · เตรียมสอบเข้า ม.1 · สไตล์ Math by T'Yasmin
from fractions import Fraction as F
SK = '../../.claude/skills/CreatedbookbyYasmin'
def fr(a, b, c=''): return f'<span class="fr {c}"><span>{a}</span><span>{b}</span></span>'
def mx(w, a, b): return f'<span class="nw">{w}{fr(a, b)}</span>'
M = lambda s: f'<span class="m">{s}</span>'
B_ = lambda s: f'<span class="m blk">{s}</span>'
# ---- คำตอบ (คำนวณจริง) ----
a1 = (F(1, 10) + F(1, 100) + F(1, 1000)) * 1000; assert a1 == 111
a2 = F(36, 10) / F(12, 100); assert a2 == 30
a3 = F(7, 4) / F(7, 8) * F(2, 3); assert a3 == F(4, 3)
a4 = sum(F(1, k * (k + 1)) for k in range(1, 6)); assert a4 == F(5, 6)
a5 = F(1500, 50) * F(25, 2); assert a5 == 375
a6 = (F(1, 4) * (F(2, 3) + F(2, 5))) / (F(5, 9) - F(1, 5)); assert a6 == F(3, 4)
A, B, C = 1, 5, 1; assert A + 1 / (B + 1 / (C + F(3, 4))) == F(46, 39); a7 = A + B - C; assert a7 == 5
# ตรวจว่า A, B, C ไม่มีชุดอื่น (จำนวนนับ)
assert [(x, y, z) for x in range(1, 10) for y in range(1, 30) for z in range(1, 30) if x + 1 / (y + 1 / (z + F(3, 4))) == F(46, 39)] == [(1, 5, 1)]
Q = [
 ('ทศนิยม', f'จงหาค่าของ {B_("(0.1 + 0.01 + 0.001) × 1,000")}', '111'),
 ('ทศนิยม', f'จงหาค่าของ {M("3.6 ÷ 0.12")}', '30'),
 ('เศษส่วน', f'จงหาค่าของ {M(mx(1, 3, 4) + " ÷ " + fr(7, 8) + " × " + fr(2, 3))} และตอบเป็นจำนวนคละ', mx(1, 1, 3)),
 ('เศษส่วน', f'จงหาค่าของ {M(" + ".join(fr(1, d) for d in (2, 6, 12, 20, 30)))} และตอบเป็นเศษส่วนอย่างต่ำ', fr(5, 6)),
 ('โจทย์ปัญหา', f'ผ้ายาว <span class="nw">50 เมตร</span> ราคา <span class="nw">1,500 บาท</span> <span class="nw">ถ้าผ้ายาว {mx(12, 1, 2)} เมตร</span> จะราคากี่บาท', '375 บาท'),
 ('เศษส่วนซ้อน', f'จงหาค่าของ {B_(fr(fr(1, 4) + " × (" + fr(2, 3) + " + " + fr(2, 5) + ")", fr(5, 9) + " − " + fr(1, 5), "big"))} และตอบเป็นเศษส่วนอย่างต่ำ', fr(3, 4)),
 ('เศษส่วนต่อเนื่อง', f'ถ้า {B_(fr(46, 39) + " = A + " + fr(1, "B + " + fr(1, "C + " + fr(3, 4)), "big"))} โดยที่ A, B และ C เป็นจำนวนนับ จงหาค่า <span class="nw">A + B − C</span>', '5'),
]
SRC = [7, 8, 6, 5, 12, 29, 31]
SOL = [
 '0.1 + 0.01 + 0.001 = 0.111 → 0.111 × 1,000 = 111',
 '3.6 ÷ 0.12 = 360 ÷ 12 (เลื่อนจุดทั้งตัวตั้งและตัวหาร 2 ตำแหน่ง) = 30',
 f'{mx(1,3,4)} = {fr(7,4)} → {fr(7,4)} × {fr(8,7)} × {fr(2,3)} = 2 × {fr(2,3)} = {fr(4,3)} = {mx(1,1,3)}',
 f'{fr(1,"1×2")} + {fr(1,"2×3")} + … + {fr(1,"5×6")} = (1 − {fr(1,2)}) + ({fr(1,2)} − {fr(1,3)}) + … + ({fr(1,5)} − {fr(1,6)}) = 1 − {fr(1,6)} = {fr(5,6)}',
 f'ราคาเมตรละ 1,500 ÷ 50 = 30 บาท → 30 × {mx(12,1,2)} = 360 + 15 = 375 บาท',
 f'บน: {fr(2,3)} + {fr(2,5)} = {fr(16,15)} → {fr(1,4)} × {fr(16,15)} = {fr(4,15)} · ล่าง: {fr(5,9)} − {fr(1,5)} = {fr(16,45)} · {fr(4,15)} ÷ {fr(16,45)} = {fr(4,15)} × {fr(45,16)} = {fr(3,4)}',
 f'{fr(46,39)} = 1 + {fr(7,39)} → A = 1 · {fr(39,7)} = 5 + {fr(4,7)} → B = 5 · {fr(7,4)} = 1 + {fr(3,4)} → C = 1 · A + B − C = 1 + 5 − 1 = 5',
]
assert len(Q) == len(SOL) == 7
FF = f'''@font-face{{font-family:Mali;font-weight:500;src:url({SK}/ff/mali-thai-500-normal.woff2)}}@font-face{{font-family:Mali;font-weight:500;src:url({SK}/ff/mali-latin-500-normal.woff2)}}
@font-face{{font-family:Mali;font-weight:600;src:url({SK}/ff/mali-thai-600-normal.woff2)}}@font-face{{font-family:Mali;font-weight:600;src:url({SK}/ff/mali-latin-600-normal.woff2)}}
@font-face{{font-family:Mali;font-weight:700;src:url({SK}/ff/mali-thai-700-normal.woff2)}}@font-face{{font-family:Mali;font-weight:700;src:url({SK}/ff/mali-latin-700-normal.woff2)}}
@font-face{{font-family:Fredoka;font-weight:600;src:url({SK}/ff/fredoka-latin-600-normal.woff2)}}'''
CSS = FF + '''
@page{size:A4;margin:0}*{box-sizing:border-box;margin:0}body{font-family:Mali;font-weight:500;color:#1d2433}
.pg{width:210mm;height:297mm;position:relative;padding:9mm 10mm 12mm;display:flex;flex-direction:column;overflow:hidden}
.wm{position:absolute;left:50%;top:52%;width:112mm;transform:translate(-50%,-50%);opacity:.24;mix-blend-mode:multiply;z-index:0}
.hd{position:relative;background:#1c3a6b;border-bottom:2mm solid #f5b800;border-radius:4mm;color:#fff;text-align:center;padding:3mm 4mm 2.6mm}
.hd .one{position:absolute;left:5mm;top:50%;transform:translateY(-50%);width:13mm;height:13mm;border-radius:50%;background:#f5b800;color:#1c3a6b;font-weight:700;font-size:20pt;display:flex;align-items:center;justify-content:center}
.hd h1{font-size:19pt;font-weight:700;line-height:1.25}.hd p{font-size:11.5pt;color:#ffe9a8}
.hd .tag{position:absolute;right:5mm;top:50%;transform:translateY(-50%);background:#f5b800;color:#1c3a6b;font-weight:700;border-radius:3mm;padding:1mm 3mm;font-size:12pt}
.nm{display:flex;gap:4mm;margin:3mm 0 2mm;font-size:11.5pt;position:relative;z-index:1}.nm span{border-bottom:.3mm dotted #1c3a6b;flex:1;white-space:nowrap}
.part{align-self:flex-start;background:#e6eefb;color:#1c3a6b;font-weight:700;font-size:11pt;border-radius:2mm;padding:.5mm 3mm;margin:1mm 0 2mm;position:relative;z-index:1}
.grid{flex:1;min-height:0;display:grid;grid-template-columns:1fr;grid-auto-rows:minmax(0,1fr);gap:4mm;position:relative;z-index:1}
.q{min-height:0;position:relative;border:.4mm solid #c8d3e6;border-top:2mm solid var(--c);border-radius:3mm;padding:2.5mm 3.5mm 2.5mm 11mm;display:flex;flex-direction:column;background:rgba(255,255,255,.55)}
.q:nth-child(3n+1){--c:#1c3a6b}.q:nth-child(3n+2){--c:#f5b800}.q:nth-child(3n){--c:#4aa3df}
.q .n{position:absolute;left:-1.5mm;top:-3mm;width:10mm;height:10mm;border-radius:50%;background:var(--c);color:#fff;font-weight:700;font-size:13pt;display:flex;align-items:center;justify-content:center;border:.6mm solid #fff}
.q:nth-child(3n+2) .n{color:#1c3a6b}
.q .tp{font-size:9pt;color:#6b7a95;font-weight:600}
.q .t{font-size:13pt;line-height:1.6}.q .t .blk{display:inline-block;vertical-align:middle;margin:0 2mm}
.w{flex:1;border:.3mm dashed #b9c4d8;border-radius:2mm;margin-top:1mm;position:relative;min-height:10mm}
.w .l,.an .l{font-size:9.5pt;color:#1c3a6b;font-weight:700}.w .l{position:absolute;left:2mm;top:.6mm}
.an{display:flex;align-items:flex-end;gap:2mm;margin-top:1.5mm}.an .ln{flex:0 0 32mm;border-bottom:.35mm solid #1c3a6b;height:6mm}
.sign{margin-top:4mm;border:.4mm dashed #f5b800;border-radius:3mm;padding:3mm 4mm;font-size:11pt;display:grid;grid-template-columns:auto 1fr 1.3fr;gap:3mm 6mm;align-items:end;background:rgba(255,248,224,.7)}
.sign b{color:#1c3a6b;font-size:12.5pt}.sign div{border-bottom:.3mm dotted #888;padding-bottom:1mm}
.nw{white-space:nowrap}.m{white-space:nowrap;font-weight:600}
.fr{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;font-size:.9em;line-height:1.15;margin:0 .4mm}
.fr>span:first-child{border-bottom:.3mm solid currentColor;padding:0 .6mm}.fr .fr{font-size:.95em}
.fr.big{font-size:1em}
.ft{position:absolute;bottom:4.5mm;left:0;right:0;text-align:center;font-size:10pt;color:#6b7a95}
.brand{position:absolute;bottom:4mm;right:10mm;font-family:Fredoka;font-weight:600;font-size:11pt;color:#1c3a6b}
.key .row{display:grid;grid-template-columns:10mm 20mm 1fr;gap:3mm;align-items:center;border-bottom:.3mm dashed #c8d3e6;padding:3.2mm 0;position:relative;z-index:1}
.key .k{width:9mm;height:9mm;border-radius:50%;background:#1c3a6b;color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center}
.key .a{font-size:15pt;font-weight:700;color:#c0392b;text-align:center}.key .s{font-size:11.5pt;line-height:1.9}.key .s small{color:#6b7a95;font-size:9pt}
'''
hd = lambda t, tag='การบ้าน': f'<div class="hd"><span class="one">1</span><h1>{t}</h1><p>เตรียมสอบเข้า ม.1 · ชุดที่ 1</p><span class="tag">{tag}</span></div>'
wrap = lambda b: f'<!doctype html><meta charset=utf-8><title>hw</title><style>{CSS}</style><body>{b}</body>'
card = lambda i, tp, t: f'<div class="q"><span class="n">{i+1}</span><div class="tp">{tp}</div><div class="t">{t}</div><div class="w"><span class="l">วิธีคิด</span></div><div class="an"><span class="l">ตอบ</span><span class="ln"></span></div></div>'
C_ = [card(i, tp, t) for i, (tp, t, _) in enumerate(Q)]
sign = '<div class="sign"><b style="grid-row:span 2;align-self:center">✍ ส่งการบ้าน</b><div>วันที่ส่ง</div><div>ลายมือชื่อผู้ปกครอง</div><div>ครูตรวจ / ความเห็น</div><div>ทำได้ &nbsp;&nbsp;&nbsp;&nbsp;/ 7 ข้อ</div></div>'
foot = lambda n: f'<div class="ft">{n}</div><div class="brand">Math by T\'Yasmin</div>'
pg = f'''<div class="pg"><img class="wm" src="{SK}/logo.png">{hd('การบ้าน เรื่อง เศษส่วนและทศนิยม')}
<div class="nm"><span>ชื่อ-นามสกุล</span><span style="flex:.45">ชั้น</span><span style="flex:.35">เลขที่</span><span style="flex:.45">คะแนน &nbsp;&nbsp;&nbsp;&nbsp;/ 7</span></div>
<div class="part">ตอนที่ 1 ข้อ 1–4 · แสดงวิธีคิดในกรอบ</div><div class="grid">{''.join(C_[:4])}</div>{foot(1)}</div>
<div class="pg"><img class="wm" src="{SK}/logo.png"><div class="part">ตอนที่ 1 ข้อ 5–7 · แสดงวิธีคิดในกรอบ</div><div class="grid">{''.join(C_[4:])}</div>{sign}{foot(2)}</div>'''
open('hw.html', 'w', encoding='utf-8').write(wrap(pg))
rows = ''.join(f'<div class="row"><span class="k">{i+1}</span><span class="a">{q[2]}</span><span class="s">{s.replace(" · ", "<br>")}<br><small>{q[0]} · ข้อ {SRC[i]} ในข้อสอบต้นแบบ</small></span></div>' for i, (q, s) in enumerate(zip(Q, SOL)))
kp = f'<div class="pg key"><img class="wm" src="{SK}/logo.png">{hd("เฉลยการบ้าน เศษส่วนและทศนิยม", "เฉลย")}<div style="height:3mm"></div>{rows}<div class="ft">เฉลย</div><div class="brand">Math by T\'Yasmin</div></div>'
open('hw_key.html', 'w', encoding='utf-8').write(wrap(kp)); print('ok')
