# การบ้าน เศษส่วนและทศนิยม · เตรียมสอบเข้า ม.1 · สไตล์ Math by T'Yasmin
from fractions import Fraction as F
SK = '../../.claude/skills/CreatedbookbyYasmin'
def fr(a, b, c=''): return f'<span class="fr {c}"><span>{a}</span><span>{b}</span></span>'
def mx(w, a, b): return f'<span class="nw">{w}{fr(a, b)}</span>'
M = lambda s: f'<span class="m">{s}</span>'
B_ = lambda s: f'<span class="m blk">{s}</span>'
# ---- คำตอบ (คำนวณจริง) ----  A = ข้อสอบชุดรูปที่ครูส่ง (ข้อ 5–31), CP = Change Plus ปี 67 รอบแรก
D = lambda x: F(x)
nums = ['100.001', '100.0005', '100.01', '100.1', '100.00009']
v = sorted(D(x) for x in nums); r2 = v[0] + v[-1]; assert r2 == D('200.10009')
assert F(12, 60) == D('0.2')
assert (D('23.58') + D('19.82')) - (D('11.46') + D('5.28')) == D('26.66')
assert D('1.25') * D('3.9') == D('4.875')
assert D('0.06') / D('0.125') == D('0.48')
assert D('3.6') / D('0.12') == 30
assert (D('0.1') + D('0.01') + D('0.001')) * 1000 == 111
Amax = max(n for n in range(1, 10000) if round(n / 100) * 100 == 3200 and n % 100 != 50 or n == 3249); assert Amax == 3249
assert int(D('26.492') + D('0.5')) == 26; assert Amax + 26 == 3275
a = sum(D(f'1.{k}') for k in range(1, 10)); b = sum(D(f'2.{k}') for k in range(1, 10)); assert a == D('13.5') and b == D('22.5') and a * b == D('303.75')
assert F(2, 5) + F(10, 15) == F(16, 15)
assert F(5, 4) - F(3, 7) == F(23, 28)
assert (F(7, 6) - F(4, 15)) + F(6, 5) == F(21, 10)
assert F(7, 3) * (F(2, 3) + 1) == F(35, 9)
assert F(15, 4) / F(5, 3) - F(1, 4) == 2
assert F(7, 4) / F(7, 8) * F(2, 3) == F(4, 3)
assert sum(F(1, k * (k + 1)) for k in range(1, 6)) == F(5, 6)
assert (F(1, 4) * (F(2, 3) + F(2, 5))) / (F(5, 9) - F(1, 5)) == F(3, 4)
assert [(x, y, z) for x in range(1, 10) for y in range(1, 30) for z in range(1, 30) if x + 1 / (y + 1 / (z + F(3, 4))) == F(46, 39)] == [(1, 5, 1)]
assert F(1500, 50) * F(25, 2) == 375
T = [t for t in range(1, 2000) if t % 35 == 0 and (t - F(3, 7) * t) * F(2, 5) == 72]; assert T == [315]; assert F(3, 5) * (T[0] - F(3, 7) * T[0]) == 108
SRC_A = 'Change ปี 2559'
nw = lambda x: f'<span class="nw">{x}</span>'
Q = [
 ('ทศนิยม', f'จงเขียน {M(fr(12, 60))} เป็นทศนิยม', '0.2', 'CP67 ตอนที่ 1 ข้อ 5'),
 ('ทศนิยม', f'จากทศนิยมที่กำหนด ให้หาว่าตัวน้อยที่สุดและตัวมากที่สุดมีผลบวกเป็นเท่าใด<br><span class="m">100.001 &nbsp;&nbsp; 100.0005 &nbsp;&nbsp; 100.01 &nbsp;&nbsp; 100.1 &nbsp;&nbsp; 100.00009</span>', '200.10009', 'CP67 ตอนที่ 1 ข้อ 3'),
 ('ทศนิยม', f'จงหาค่าของ {M("(23.58 + 19.82) − (11.46 + 5.28)")}', '26.66', 'CP67 ตอนที่ 1 ข้อ 4'),
 ('ทศนิยม', f'จงหาผลคูณ {M("1.25 × 3.9")}', '4.875', 'CP67 ตอนที่ 1 ข้อ 11'),
 ('ทศนิยม', f'จงหาผลหารของ {M("0.06 ÷ 0.125")}', '0.48', 'CP67 ตอนที่ 1 ข้อ 10'),
 ('ทศนิยม', f'จงหาค่าของ {M("3.6 ÷ 0.12")}', '30', 'ชุดรูป ข้อ 8'),
 ('ทศนิยม', f'จงหาค่าของ {M("(0.1 + 0.01 + 0.001) × 1,000")}', '111', 'ชุดรูป ข้อ 7'),
 ('ทศนิยม (ค่าประมาณ)', f'กำหนดให้ A เป็นจำนวนนับที่มากที่สุดที่มีค่าประมาณใกล้เคียงจำนวนเต็มร้อยเป็น {nw("3,200")} และ B เป็นค่าประมาณใกล้เคียงจำนวนเต็มหน่วยของ {nw("26.492")} แล้วจงหาค่าของ {nw("A + B")}', '3,275', 'CP67 ตอนที่ 2 ข้อ 1'),
 ('ทศนิยม', f'ให้ {M("A = 1.1 + 1.2 + 1.3 + 1.4 + 1.5 + 1.6 + 1.7 + 1.8 + 1.9")}<br>และ {M("B = 2.1 + 2.2 + 2.3 + 2.4 + 2.5 + 2.6 + 2.7 + 2.8 + 2.9")} &nbsp;จงหาค่าของ {M("A × B")}', '303.75', 'CP67 ตอนที่ 3 ข้อ 1'),
 ('เศษส่วน', f'จงหาค่าของ {M(fr(2, 5) + " + " + fr(10, 15))} และให้ตอบเป็นเศษส่วนอย่างต่ำ', fr(16, 15), 'CP67 ตอนที่ 1 ข้อ 7'),
 ('เศษส่วน', f'จงหาค่าของ {M(mx(1, 1, 4) + " − " + fr(3, 7))} และให้ตอบเป็นเศษส่วนอย่างต่ำ', fr(23, 28), 'CP67 ตอนที่ 1 ข้อ 8'),
 ('เศษส่วน', f'จงหาผลลัพธ์ของ {M("(" + mx(1, 1, 6) + " − " + fr(4, 15) + ") + " + fr(6, 5))} ให้ตอบเป็นจำนวนคละ', mx(2, 1, 10), 'CP67 ตอนที่ 1 ข้อ 9'),
 ('เศษส่วน', f'จงหาผลลัพธ์ของ {M(mx(2, 1, 3) + " × (" + fr(2, 3) + " + 1)")} ให้ตอบเป็นจำนวนคละ', mx(3, 8, 9), 'CP67 ตอนที่ 1 ข้อ 12'),
 ('เศษส่วน', f'จงหาผลลัพธ์ของ {M("(" + mx(3, 3, 4) + " ÷ " + mx(1, 2, 3) + ") − " + fr(1, 4))}', '2', 'CP67 ตอนที่ 1 ข้อ 13'),
 ('เศษส่วน', f'จงหาค่าของ {M(mx(1, 3, 4) + " ÷ " + fr(7, 8) + " × " + fr(2, 3))} และตอบเป็นจำนวนคละ', mx(1, 1, 3), 'ชุดรูป ข้อ 6'),
 ('เศษส่วน', f'จงหาค่าของ {M(" + ".join(fr(1, d) for d in (2, 6, 12, 20, 30)))} และตอบเป็นเศษส่วนอย่างต่ำ', fr(5, 6), 'ชุดรูป ข้อ 5'),
 ('เศษส่วนซ้อน', f'จงหาค่าของ {B_(fr(fr(1, 4) + " × (" + fr(2, 3) + " + " + fr(2, 5) + ")", fr(5, 9) + " − " + fr(1, 5), "big"))} และตอบเป็นเศษส่วนอย่างต่ำ', fr(3, 4), 'ชุดรูป ข้อ 29'),
 ('เศษส่วนต่อเนื่อง', f'ถ้า {B_(fr(46, 39) + " = A + " + fr(1, "B + " + fr(1, "C + " + fr(3, 4)), "big"))} โดยที่ A, B และ C เป็นจำนวนนับ จงหาค่า {nw("A + B − C")}', '5', 'ชุดรูป ข้อ 31'),
 ('โจทย์ปัญหาเศษส่วน', f'ผ้ายาว {nw("50 เมตร")} ราคา {nw("1,500 บาท")} {nw("ถ้าผ้ายาว " + mx(12, 1, 2) + " เมตร")} จะราคากี่บาท', '375 บาท', 'ชุดรูป ข้อ 12'),
 ('โจทย์ปัญหาเศษส่วน', f'ร้านก๋วยเตี๋ยวแห่งหนึ่งขายก๋วยเตี๋ยว 3 ประเภท ได้แก่ น้ำใส ต้มยำ และเย็นตาโฟ ถ้าขายก๋วยเตี๋ยวน้ำใสได้ {fr(3, 7)} ของก๋วยเตี๋ยวทั้งหมด และขายก๋วยเตี๋ยวต้มยำได้ {fr(3, 5)} ของก๋วยเตี๋ยวที่เหลือ นอกนั้นขายเย็นตาโฟ {nw("72 ชาม")} จงหาว่าขายก๋วยเตี๋ยวต้มยำได้กี่ชาม', '108 ชาม', 'CP67 ตอนที่ 2 ข้อ 12'),
]
SOL = [
 f'{fr(12,60)} = {fr(1,5)} = {fr(2,10)} = 0.2',
 'น้อยสุด 100.00009 · มากสุด 100.1 · 100.1 + 100.00009 = 200.10009',
 '23.58 + 19.82 = 43.40 · 11.46 + 5.28 = 16.74 · 43.40 − 16.74 = 26.66',
 '125 × 39 = 4,875 · ทศนิยมรวม 3 ตำแหน่ง → 4.875',
 '0.06 ÷ 0.125 = 60 ÷ 125 (เลื่อนจุด 3 ตำแหน่ง) = 0.48',
 '3.6 ÷ 0.12 = 360 ÷ 12 (เลื่อนจุด 2 ตำแหน่ง) = 30',
 '0.1 + 0.01 + 0.001 = 0.111 · 0.111 × 1,000 = 111',
 'ปัดเป็น 3,200 ได้ตั้งแต่ 3,150 ถึง 3,249 → A = 3,249 · 26.492 ≈ 26 → B = 26 · A + B = 3,275',
 'A = (1.1 + 1.9) × 9 ÷ 2 = 13.5 · B = (2.1 + 2.9) × 9 ÷ 2 = 22.5 · 13.5 × 22.5 = 303.75',
 f'{fr(2,5)} + {fr(2,3)} = {fr(6,15)} + {fr(10,15)} = {fr(16,15)}',
 f'{fr(5,4)} − {fr(3,7)} = {fr(35,28)} − {fr(12,28)} = {fr(23,28)}',
 f'{fr(7,6)} − {fr(4,15)} = {fr(35,30)} − {fr(8,30)} = {fr(27,30)} = {fr(9,10)} · {fr(9,10)} + {fr(12,10)} = {fr(21,10)} = {mx(2,1,10)}',
 f'{fr(7,3)} × {fr(5,3)} = {fr(35,9)} = {mx(3,8,9)}',
 f'{fr(15,4)} × {fr(3,5)} = {fr(9,4)} · {fr(9,4)} − {fr(1,4)} = {fr(8,4)} = 2',
 f'{mx(1,3,4)} = {fr(7,4)} → {fr(7,4)} × {fr(8,7)} × {fr(2,3)} = 2 × {fr(2,3)} = {fr(4,3)} = {mx(1,1,3)}',
 f'{fr(1,"1×2")} + {fr(1,"2×3")} + … + {fr(1,"5×6")} = (1 − {fr(1,2)}) + ({fr(1,2)} − {fr(1,3)}) + … + ({fr(1,5)} − {fr(1,6)}) = 1 − {fr(1,6)} = {fr(5,6)}',
 f'บน: {fr(1,4)} × {fr(16,15)} = {fr(4,15)} · ล่าง: {fr(5,9)} − {fr(1,5)} = {fr(16,45)} · {fr(4,15)} × {fr(45,16)} = {fr(3,4)}',
 f'{fr(46,39)} = 1 + {fr(7,39)} → A = 1 · {fr(39,7)} = 5 + {fr(4,7)} → B = 5 · {fr(7,4)} = 1 + {fr(3,4)} → C = 1 · A + B − C = 5',
 f'ราคาเมตรละ 1,500 ÷ 50 = 30 บาท · 30 × {mx(12,1,2)} = 360 + 15 = 375 บาท',
 f'เหลือจากน้ำใส {fr(4,7)} · เย็นตาโฟ = {fr(2,5)} × {fr(4,7)} = {fr(8,35)} ของทั้งหมด = 72 → ทั้งหมด 315 ชาม · ต้มยำ = {fr(3,5)} × {fr(4,7)} × 315 = 108 ชาม',
]
assert len(Q) == len(SOL) == 20; N = len(Q)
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
.src{white-space:nowrap;font-size:10pt;font-weight:600;color:#7a6a2b}.nw{white-space:nowrap}.m{white-space:nowrap;font-weight:600}
.fr{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;font-size:.9em;line-height:1.15;margin:0 .4mm}
.fr>span:first-child{border-bottom:.3mm solid currentColor;padding:0 .6mm}.fr .fr{font-size:.95em}
.fr.big{font-size:1em}
.ft{position:absolute;bottom:4.5mm;left:0;right:0;text-align:center;font-size:10pt;color:#6b7a95}
.brand{position:absolute;bottom:4mm;right:10mm;font-family:Fredoka;font-weight:600;font-size:11pt;color:#1c3a6b}
.key .row{display:grid;grid-template-columns:10mm 30mm 1fr;gap:3mm;align-items:center;border-bottom:.3mm dashed #c8d3e6;padding:2mm 0;position:relative;z-index:1}
.key .k{width:9mm;height:9mm;border-radius:50%;background:#1c3a6b;color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center}
.key .a{font-size:14pt;font-weight:700;color:#c0392b;text-align:center}.key .s{font-size:11pt;line-height:1.75}.key .s small{color:#6b7a95;font-size:9pt}
.q{padding:1.2mm 3mm 1.2mm 11mm !important;border-top-width:1.2mm !important}.q .tp{display:none}
.q .t{font-size:12pt !important;line-height:1.5 !important}.q .n{width:8mm !important;height:8mm !important;font-size:11pt !important;top:1.6mm !important;left:1.5mm !important}
.grid{display:flex !important;flex-direction:column;gap:2mm !important}.grid .q{flex:1 1 auto;flex-direction:row !important;align-items:stretch;gap:3mm}
.q .t{flex:1}.an{margin:0 !important;align-self:flex-end;flex:none}.an .ln{flex:0 0 26mm !important}
.fr.big{font-size:.92em}.q .t .blk{margin:0 1mm}
.sign{margin-top:2.5mm !important;padding:2mm 4mm !important;gap:1.5mm 6mm !important}'''
hd = lambda t, tag='การบ้าน': f'<div class="hd"><span class="one">1</span><h1>{t}</h1><p>เตรียมสอบเข้า ม.1 · 20 ข้อ</p><span class="tag">{tag}</span></div>'
wrap = lambda b: f'<!doctype html><meta charset=utf-8><title>hw</title><style>{CSS}</style><body>{b}</body>'
SRCN = {'CP67': 'Change Plus ปี 2567 (รอบแรก)', 'ชุดรูป': SRC_A}
src = lambda x: SRCN[x.split(' ', 1)[0]]
card = lambda i, tp, t, sr: f'<div class="q"><span class="n">{i+1}</span><div class="tp">{tp}</div><div class="t">{t} <span class="src">({src(sr)})</span></div><div class="an"><span class="l">ตอบ</span><span class="ln"></span></div></div>'
C_ = [card(i, q[0], q[1], q[3]) for i, q in enumerate(Q)]
sign = f'<div class="sign"><b style="grid-row:span 2;align-self:center">✍ ส่งการบ้าน</b><div>วันที่ส่ง</div><div>ลายมือชื่อผู้ปกครอง</div><div>ครูตรวจ / ความเห็น</div><div>ทำได้ &nbsp;&nbsp;&nbsp;&nbsp;/ {N} ข้อ</div></div>'
foot = lambda n: f'<div class="ft">{n}</div><div class="brand">Math by T\'Yasmin</div>'
G = [10, 10]; assert sum(G) == N
pg = ''; k = 0
for p, g in enumerate(G):
    top = (hd('การบ้าน เรื่อง เศษส่วนและทศนิยม') + f'<div class="nm"><span>ชื่อ-นามสกุล</span><span style="flex:.45">ชั้น</span><span style="flex:.35">เลขที่</span><span style="flex:.45">คะแนน &nbsp;&nbsp;&nbsp;&nbsp;/ {N}</span></div>') if p == 0 else ''
    pg += f'<div class="pg"><img class="wm" src="{SK}/logo.png">{top}<div class="part">ข้อ {k+1}–{k+g} · แสดงวิธีคิดในช่องว่าง</div><div class="grid">{"".join(C_[k:k+g])}</div>{sign if p == len(G)-1 else ""}{foot(p+1)}</div>'
    k += g
open('hw.html', 'w', encoding='utf-8').write(wrap(pg))
row = lambda i: f'<div class="row"><span class="k">{i+1}</span><span class="a">{Q[i][2]}</span><span class="s">{SOL[i].replace(" · ", "<br>")}<br><small>{Q[i][0]} · {src(Q[i][3])}</small></span></div>'
kp = ''.join(f'<div class="pg key"><img class="wm" src="{SK}/logo.png">{hd("เฉลยการบ้าน เศษส่วนและทศนิยม", "เฉลย") if p == 0 else ""}<div style="height:2mm"></div>{"".join(row(i) for i in r)}{foot("เฉลย " + str(p+1))}</div>' for p, r in enumerate((range(0, 10), range(10, 20))))
open('hw_key.html', 'w', encoding='utf-8').write(wrap(kp)); print('ok')

