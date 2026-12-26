# การบ้าน Sigma Junior Class ป.5 · เศษส่วนและทศนิยม (10 ข้อ) + เศษส่วนซ้อน (6 ข้อ) · แบบทางการ ขาวดำ TH Sarabun
from fractions import Fraction as F
D = F

def fr(a, b, c=''): return f'<span class="fr {c}"><span>{a}</span><span>{b}</span></span>'
def mx(w, a, b): return f'<span class="nw">{w}{fr(a, b)}</span>'
M = lambda s: f'<span class="m">{s}</span>'
B_ = lambda s: f'<span class="m blk">{s}</span>'
nw = lambda x: f'<span class="nw">{x}</span>'

def show(x):
    """แสดงคำตอบ: จำนวนเต็ม / เศษส่วนแท้ / จำนวนคละ"""
    x = F(x)
    if x.denominator == 1: return f'{x.numerator:,}'
    w, r = divmod(x.numerator, x.denominator)
    return mx(w, r, x.denominator) if w else fr(r, x.denominator)

# ---------- ตอนที่ 1 : เศษส่วนและทศนิยม (คำนวณจริง) ----------
a1 = F(18, 75); assert a1 == D('0.24')
nums = ['50.002', '50.0008', '50.02', '50.2', '50.00007']
v = sorted(D(x) for x in nums); a2 = v[0] + v[-1]; assert a2 == D('100.20007')
a3 = D('2.45') * D('3.6'); assert a3 == D('8.82')
a4 = D('0.084') / D('0.24'); assert a4 == D('0.35')
A5 = max(n for n in range(1, 10000) if (n + 50) // 100 * 100 == 4500); assert A5 == 4549
B5 = int(D('37.508') + D('0.5')); assert B5 == 38; a5 = A5 + B5; assert a5 == 4587
A6 = sum(D(f'0.{k}') for k in range(1, 10)); B6 = sum(D(f'1.{k}') for k in range(1, 10))
assert A6 == D('4.5') and B6 == D('13.5'); a6 = A6 * B6; assert a6 == D('60.75')
a7 = F(3, 8) + F(5, 12); assert a7 == F(19, 24)
a8 = F(7, 3) - F(5, 6) + F(5, 4); assert a8 == F(11, 4)
a9 = F(9, 4) / F(9, 8) * F(3, 4); assert a9 == F(3, 2)
T = [t for t in range(1, 5000) if t - F(2, 5) * t - F(1, 3) * (t - F(2, 5) * t) == 240]; assert T == [600]
a10 = F(1, 3) * (T[0] - F(2, 5) * T[0]); assert a10 == 120

P1 = [
 (f'จงเขียน {M(fr(18, 75))} เป็นทศนิยม', '0.24',
  f'{fr(18,75)} = {fr(6,25)} = {fr(24,100)} = 0.24'),
 (f'จงหาผลบวกของจำนวนที่น้อยที่สุดกับมากที่สุด<br>50.002, &nbsp;50.0008, &nbsp;50.02, &nbsp;50.2, &nbsp;50.00007', '100.20007',
  'น้อยที่สุด 50.00007 · มากที่สุด 50.2 · 50.2 + 50.00007 = 100.20007'),
 (f'จงหาผลคูณ {M("2.45 × 3.6")}', '8.82',
  '245 × 36 = 8,820 · ทศนิยมรวม 3 ตำแหน่ง → 8.820 = 8.82'),
 (f'จงหาผลหารของ {M("0.084 ÷ 0.24")}', '0.35',
  '0.084 ÷ 0.24 = 8.4 ÷ 24 (เลื่อนจุด 2 ตำแหน่ง) = 0.35'),
 (f'A คือจำนวนนับที่มากที่สุดที่ประมาณเป็นหลักร้อยได้ {nw("4,500")} และ B คือ {nw("37.508")} ประมาณเป็นจำนวนเต็มหน่วย จงหา {nw("A + B")}', '4,587',
  'ปัดเป็น 4,500 ได้ตั้งแต่ 4,450 ถึง 4,549 → A = 4,549 · 37.508 ≈ 38 → B = 38 · A + B = 4,587'),
 (f'ให้ {M("A = 0.1 + 0.2 + 0.3 + … + 0.9")}<br>{M("B = 1.1 + 1.2 + 1.3 + … + 1.9")}<br>จงหาค่าของ {M("A × B")}', '60.75',
  'A = (0.1 + 0.9) × 9 ÷ 2 = 4.5 · B = (1.1 + 1.9) × 9 ÷ 2 = 13.5 · 4.5 × 13.5 = 60.75'),
 (f'จงหาค่าของ {M(fr(3, 8) + " + " + fr(5, 12))} (ตอบเป็นเศษส่วนอย่างต่ำ)', show(a7),
  f'{fr(9,24)} + {fr(10,24)} = {fr(19,24)}'),
 (f'จงหาค่าของ {M(mx(2, 1, 3) + " − " + fr(5, 6) + " + " + mx(1, 1, 4))} (ตอบเป็นจำนวนคละ)', show(a8),
  f'{fr(28,12)} − {fr(10,12)} + {fr(15,12)} = {fr(33,12)} = {fr(11,4)} = {mx(2,3,4)}'),
 (f'จงหาค่าของ {M("(" + mx(2, 1, 4) + " ÷ " + mx(1, 1, 8) + ") × " + fr(3, 4))} (ตอบเป็นจำนวนคละ)', show(a9),
  f'{fr(9,4)} × {fr(8,9)} = 2 · 2 × {fr(3,4)} = {fr(3,2)} = {mx(1,1,2)}'),
 (f'แม่ใช้เงิน {fr(2, 5)} ของเงินทั้งหมดซื้อกับข้าว และใช้ {fr(1, 3)} ของที่เหลือจ่ายค่าน้ำ ยังเหลือเงิน {nw("240 บาท")} แม่จ่ายค่าน้ำกี่บาท', '120 บาท',
  f'เหลือหลังซื้อกับข้าว {fr(3,5)} · เหลือสุดท้าย {fr(2,3)} × {fr(3,5)} = {fr(2,5)} ของทั้งหมด = 240 → ทั้งหมด 600 บาท · ค่าน้ำ = {fr(1,3)} × 360 = 120 บาท'),
]

# ---------- ตอนที่ 2 : เศษส่วนซ้อน ----------
c1 = (F(1, 2) + F(1, 3)) / (F(1, 2) - F(1, 3)); assert c1 == 5
c2 = (F(3, 4) * F(2, 3)) / F(5, 8); assert c2 == F(4, 5)
c3 = (F(9, 4) - F(5, 6)) / (F(4, 3) + F(1, 2)); assert c3 == F(17, 22)
c4 = (F(2, 3) * (F(1, 2) + F(1, 4))) / (F(7, 8) - F(1, 2)); assert c4 == F(4, 3)
c5 = 2 + 1 / (1 + 1 / (2 + F(1, 3))); assert c5 == F(27, 10)
S6 = [(a, b, c) for a in range(1, 10) for b in range(1, 20) for c in range(1, 20) if a + 1 / (b + F(1, c)) == F(30, 13)]
assert S6 == [(2, 3, 4)]; c6 = sum(S6[0]); assert c6 == 9

P2 = [
 (f'จงหาค่าของ {B_(fr(fr(1, 2) + " + " + fr(1, 3), fr(1, 2) + " − " + fr(1, 3), "big"))}', show(c1),
  f'บน: {fr(3,6)} + {fr(2,6)} = {fr(5,6)} · ล่าง: {fr(3,6)} − {fr(2,6)} = {fr(1,6)} · {fr(5,6)} ÷ {fr(1,6)} = 5'),
 (f'จงหาค่าของ {B_(fr(fr(3, 4) + " × " + fr(2, 3), fr(5, 8), "big"))}<br>(ตอบเป็นเศษส่วนอย่างต่ำ)', show(c2),
  f'บน: {fr(3,4)} × {fr(2,3)} = {fr(1,2)} · {fr(1,2)} ÷ {fr(5,8)} = {fr(1,2)} × {fr(8,5)} = {fr(4,5)}'),
 (f'จงหาค่าของ {B_(fr(mx(2, 1, 4) + " − " + fr(5, 6), mx(1, 1, 3) + " + " + fr(1, 2), "big"))}<br>(ตอบเป็นเศษส่วนอย่างต่ำ)', show(c3),
  f'บน: {fr(27,12)} − {fr(10,12)} = {fr(17,12)} · ล่าง: {fr(8,6)} + {fr(3,6)} = {fr(11,6)} · {fr(17,12)} × {fr(6,11)} = {fr(17,22)}'),
 (f'จงหาค่าของ {B_(fr(fr(2, 3) + " × (" + fr(1, 2) + " + " + fr(1, 4) + ")", fr(7, 8) + " − " + fr(1, 2), "big"))}<br>(ตอบเป็นจำนวนคละ)', show(c4),
  f'บน: {fr(2,3)} × {fr(3,4)} = {fr(1,2)} · ล่าง: {fr(7,8)} − {fr(4,8)} = {fr(3,8)} · {fr(1,2)} × {fr(8,3)} = {fr(4,3)} = {mx(1,1,3)}'),
 (f'จงหาค่าของ {B_("2 + " + fr(1, "1 + " + fr(1, "2 + " + fr(1, 3)), "big"))}<br>(ตอบเป็นจำนวนคละ)', show(c5),
  f'2 + {fr(1,3)} = {fr(7,3)} · 1 + {fr(3,7)} = {fr(10,7)} · 2 + {fr(7,10)} = {mx(2,7,10)}  (คิดจากชั้นล่างสุดขึ้นมา)'),
 (f'ถ้า {B_(fr(30, 13) + " = A + " + fr(1, "B + " + fr(1, "C"), "big"))} โดยที่ A, B และ C เป็นจำนวนนับ จงหาค่าของ {nw("A + B + C")}', str(c6),
  f'{fr(30,13)} = 2 + {fr(4,13)} → A = 2 · {fr(13,4)} = 3 + {fr(1,4)} → B = 3, C = 4 · A + B + C = 9'),
]

# ---------- จัดบรรทัดโจทย์เอง (ไม่ให้ตัดคำกลางวลี) ----------
L = lambda *ls: ''.join(f'<span class="ln">{x}</span>' for x in ls)
Q1 = [
 L(f'จงเขียน {M(fr(18, 75))} ให้อยู่ในรูปทศนิยม'),
 L('จงหาผลบวกของจำนวนที่น้อยที่สุด', 'กับจำนวนที่มากที่สุด', '<span class="nums"><b>50.002</b><b>50.0008</b><b>50.02</b><b>50.2</b><b>50.00007</b></span>'),
 L(f'จงหาผลคูณของ {M("2.45 × 3.6")}'),
 L(f'จงหาผลหารของ {M("0.084 ÷ 0.24")}'),
 L('ให้ A เป็นจำนวนนับที่มากที่สุด', 'ที่มีค่าประมาณเป็นจำนวนเต็มร้อย', 'เท่ากับ 4,500 และ B เป็นค่าประมาณ', 'เป็นจำนวนเต็มหน่วยของ 37.508', 'จงหาค่าของ A + B'),
 L('ให้ A = 0.1 + 0.2 + 0.3 + … + 0.9', 'B = 1.1 + 1.2 + 1.3 + … + 1.9', 'จงหาค่าของ A × B'),
 L(f'จงหาค่าของ {M(fr(3, 8) + " + " + fr(5, 12))}', '(ตอบเป็นเศษส่วนอย่างต่ำ)'),
 L(f'จงหาค่าของ {M(mx(2, 1, 3) + " − " + fr(5, 6) + " + " + mx(1, 1, 4))}', '(ตอบเป็นจำนวนคละ)'),
 L(f'จงหาค่าของ {M("(" + mx(2, 1, 4) + " ÷ " + mx(1, 1, 8) + ") × " + fr(3, 4))}', '(ตอบเป็นจำนวนคละ)'),
 L(f'แม่ใช้เงิน {fr(2, 5)} ของเงินทั้งหมดซื้อกับข้าว', f'และใช้ {fr(1, 3)} ของเงินที่เหลือจ่ายค่าน้ำ', 'ปรากฏว่าแม่เหลือเงิน 240 บาท', 'แม่จ่ายค่าน้ำไปกี่บาท'),
]
Q2 = [
 L(f'จงหาค่าของ {B_(fr(fr(1, 2) + " + " + fr(1, 3), fr(1, 2) + " − " + fr(1, 3), "big"))}'),
 L(f'จงหาค่าของ {B_(fr(fr(3, 4) + " × " + fr(2, 3), fr(5, 8), "big"))}', '(ตอบเป็นเศษส่วนอย่างต่ำ)'),
 L(f'จงหาค่าของ {B_(fr(mx(2, 1, 4) + " − " + fr(5, 6), mx(1, 1, 3) + " + " + fr(1, 2), "big"))}', '(ตอบเป็นเศษส่วนอย่างต่ำ)'),
 L(f'จงหาค่าของ {B_(fr(fr(2, 3) + " × (" + fr(1, 2) + " + " + fr(1, 4) + ")", fr(7, 8) + " − " + fr(1, 2), "big"))}', '(ตอบเป็นจำนวนคละ)'),
 L(f'จงหาค่าของ {B_("2 + " + fr(1, "1 + " + fr(1, "2 + " + fr(1, 3)), "big"))}', '(ตอบเป็นจำนวนคละ)'),
 L(f'ถ้า {B_(fr(30, 13) + " = A + " + fr(1, "B + " + fr(1, "C"), "big"))}', 'โดยที่ A, B และ C เป็นจำนวนนับ', 'จงหาค่าของ A + B + C'),
]
P1 = [(q,) + p[1:] for q, p in zip(Q1, P1)]; P2 = [(q,) + p[1:] for q, p in zip(Q2, P2)]

CSS = '''@font-face{font-family:TS;font-weight:400;src:url(ff/THSarabunNew-webfont.woff)}
@font-face{font-family:TS;font-weight:700;src:url(ff/THSarabunNew_bold-webfont.woff)}
@page{size:A4;margin:0}*{box-sizing:border-box;margin:0}body{font-family:TS;color:#000}
.pg{width:210mm;height:297mm;padding:11mm 15mm 13mm;display:flex;flex-direction:column;position:relative;overflow:hidden}
.top{text-align:center;border-bottom:.5mm double #000;padding-bottom:2mm}
.top .br{font-size:14pt;letter-spacing:.8mm;font-weight:700}
.top h1{font-size:23pt;font-weight:700;line-height:1.1}.top p{font-size:16pt;line-height:1.15}
.info{display:flex;gap:5mm;font-size:16pt;margin:2.5mm 0 1.5mm}.info span{white-space:nowrap}.info i{flex:1;border-bottom:.3mm dotted #000;font-style:normal}
.note{border:.35mm solid #000;padding:1mm 3.5mm;font-size:14.5pt;line-height:1.25;margin-bottom:1mm}.note b{font-weight:700}
.list{flex:1;min-height:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-rows:minmax(min-content,1fr);gap:2.2mm;margin-top:1mm}
.it{min-height:0;display:flex;flex-direction:column;border:.3mm solid #000;padding:1.5mm 2.5mm 1.5mm 1mm}

.qq{flex:1;min-width:0;display:flex;align-items:flex-start;gap:1.5mm;font-size:14.5pt;line-height:1.25}.qq .no{width:8mm;flex:none;font-weight:700;text-align:right}
.qq .tx{flex:1}
.ans{align-self:flex-end;margin-top:1mm;flex:none;font-size:15pt;white-space:nowrap}
.ans i{display:inline-block;width:26mm;border-bottom:.3mm dotted #000;font-style:normal}
.ft{position:absolute;bottom:5mm;left:16mm;right:16mm;display:flex;justify-content:space-between;font-size:12.5pt;color:#444;border-top:.25mm solid #999;padding-top:1mm}
.nw{white-space:nowrap}.m{white-space:nowrap}.blk{display:inline-block;vertical-align:middle;margin:0 1.5mm}
.fr{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;font-size:.88em;line-height:1.05;margin:0 .5mm}
.fr>span:first-child{border-bottom:.3mm solid #000;padding:0 .7mm}.fr .fr{font-size:.95em}.fr.big{font-size:1em;line-height:1.15}
.big .fr{font-size:.9em}
.p2 .qq{font-size:16pt;line-height:1.3}.p2 .list{gap:3mm}
.sign{display:flex;justify-content:space-between;font-size:14.5pt;border:.35mm solid #000;padding:1mm 3mm;margin-top:1.5mm}
.sign span{white-space:nowrap}.sign i{display:inline-block;width:26mm;border-bottom:.3mm dotted #000}
.key .row{display:grid;grid-template-columns:8mm 30mm 1fr;gap:3mm;border-bottom:.25mm solid #999;padding:.2mm 0;align-items:center}
.key .k{font-weight:700;font-size:15pt;text-align:right}.key .a{font-weight:700;font-size:16pt;text-align:center;border:.3mm solid #000;padding:.3mm 0}
.key .s{font-size:12.5pt;line-height:1.1}.key .fr{font-size:.85em;line-height:1}.key h2{font-size:15pt;font-weight:700;margin:1.2mm 0 .3mm}.key .a{font-size:15pt !important}
'''
BR = 'Sigma Junior Class'
top = lambda t, n: f'<div class="top"><div class="br">{BR.upper()}</div><h1>{t}</h1><p>ชั้นประถมศึกษาปีที่ 5 &nbsp;·&nbsp; จำนวน {n} ข้อ</p></div>'
info = lambda n: f'<div class="info"><span>ชื่อ-นามสกุล</span><i></i><span>เลขที่</span><i style="flex:.22"></i><span>คะแนน</span><i style="flex:.22"></i><span>/ {n}</span></div>'
note = '<div class="note"><b>คำชี้แจง</b> &nbsp;แสดงวิธีคิดในกรอบของแต่ละข้อ แล้วเขียนคำตอบในช่อง “ตอบ”</div>'
sign = '<div class="sign"><span>วันที่ส่ง <i></i></span><span>ลงชื่อผู้ปกครอง <i></i></span><span>ผู้ตรวจ <i></i></span></div>'
item = lambda i, q: f'<div class="it"><div class="qq"><span class="tx">' + q[0].replace('<span class="ln">', f'<span class="ln"><span class="no">{i+1}</span>', 1) + '</span></div><div class="sp"></div><div class="ans">ตอบ<i></i></div></div>'
ft = lambda t: f'<div class="ft"><span>{t}</span><span>ครูยาสมิน</span><span>{BR}</span></div>'
# ---------- รูปแบบหน้า: ติวเนื้อหาเตรียมสอบเข้า ม.1 · เรื่อง เศษส่วนและทศนิยม ----------
NV = '#000'
CSS = CSS.split('.key .row')[0] + """
.pg{padding:0 0 11mm;display:flex;flex-direction:column}
.band{background:#fff;color:#000;margin:0 14mm;padding:7mm 0 2.5mm;display:flex;align-items:flex-end;justify-content:space-between;border-bottom:.7mm double #000;border-bottom-width:1.4mm;border-bottom-style:double}
.band .br{font-size:12pt;letter-spacing:1.2mm;color:#000;font-weight:700;line-height:1.2;margin-bottom:2.2mm}
.band h1{font-size:23pt;font-weight:700;line-height:1.2}
.band h2{font-size:17pt;font-weight:400;line-height:1.15;color:#000}
.band .tg{text-align:right;font-size:14pt;line-height:1.35}
.band .tg b{display:inline-block;background:#fff;color:#000;border:.4mm solid #000;border-radius:1.5mm;padding:0 3.5mm;font-size:16pt}
.body{flex:1;min-height:0;padding:2.5mm 14mm 0;display:flex;flex-direction:column}
.info{display:flex;gap:4mm;font-size:15pt;margin:0 0 1.5mm}.info span{white-space:nowrap}.info i{flex:1;border-bottom:.3mm dotted #000;font-style:normal}
.sec{display:flex;align-items:baseline;justify-content:space-between;border-bottom:.4mm solid %(nv)s;margin-bottom:1mm}
.sec b{font-size:16.5pt;color:#000;font-weight:700}.sec span{font-size:13.5pt;color:#000}
.list{flex:1;min-height:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-rows:minmax(min-content,1fr);column-gap:0}
.it{min-height:0;display:flex;flex-direction:column;padding:1.8mm 4mm 1.6mm 0;border:0;border-radius:0;border-bottom:.25mm solid #888}
.it:nth-child(2n) .ans{right:0}.it:nth-child(odd) .ans{right:4mm}.it:nth-child(2n){padding:1.8mm 0 1.6mm 4mm;border-left:.25mm solid #888}
.it:nth-last-child(-n+2){border-bottom:0}
.qq{display:flex;gap:2.2mm;font-size:13.5pt;line-height:1.4}.ln{display:block;white-space:nowrap}.nums{display:flex;justify-content:space-between;width:100%%;font-size:.95em}.nums b{font-weight:400}
.qq .no{flex:none;width:6.6mm;height:6.6mm;border-radius:50%%;background:%(nv)s;color:#fff;font-size:12.5pt;font-weight:700;display:flex;align-items:center;justify-content:center;margin-top:.5mm}
.qq .tx{flex:1;min-width:0;padding-left:8.8mm}.qq .ln>.no{display:inline-flex !important;vertical-align:middle;margin:0 2.2mm 0 -8.8mm !important}
.sp{flex:1;min-height:12.5mm}.it{position:relative}
.ans{position:absolute;right:0;bottom:1.6mm;font-size:14.5pt;font-weight:700;color:%(nv)s;white-space:nowrap}
.ans i{display:inline-block;width:30mm;border-bottom:.35mm solid #000;margin-left:1.5mm}
.p2 .qq{font-size:14.5pt;line-height:1.4}
.sign{display:flex;justify-content:space-between;font-size:14pt;border:0;border-radius:0;border-top:.4mm solid %(nv)s;padding:1.3mm 0 0;margin-top:1mm}
.sign span{white-space:nowrap}.sign i{display:inline-block;width:27mm;border-bottom:.3mm dotted #000}
.ft{position:absolute;bottom:4mm;left:14mm;right:14mm;display:flex;justify-content:space-between;font-size:12pt;color:#000;white-space:nowrap}
.key .body{padding-top:2mm}
.key .row{display:grid;grid-template-columns:8mm 30mm 1fr;gap:3mm;border-bottom:.25mm solid #888;padding:.3mm 0;align-items:center}
.key .k{font-weight:700;font-size:15pt;text-align:right;color:%(nv)s}.key .a{font-weight:700;font-size:15pt;text-align:center;border:.3mm solid %(nv)s;border-radius:1mm;padding:.2mm 0}
.key .s{font-size:12.5pt;line-height:1.1}.key .fr{font-size:.85em;line-height:1}
.key .sec{margin-top:1.5mm}
""" % {'nv': NV}
TITLE, SUB = 'ติวเนื้อหาเตรียมสอบเข้า ม.1', 'เรื่อง เศษส่วนและทศนิยม (โจทย์คล้ายข้อสอบจริง)'
band = lambda tag: f'<div class="band"><div><div class="br">{BR.upper()}</div><h1>{TITLE}</h1><h2>{SUB}</h2></div><div class="tg"><b>{tag}</b><br>ชั้นประถมศึกษาปีที่ 5</div></div>'
info = lambda n: f'<div class="info"><span>ชื่อ-นามสกุล</span><i></i><span>รร.</span><i style="flex:.75"></i><span>คะแนน</span><i style="flex:.2"></i><span>/ {n}</span></div>'
sec = lambda t, r: f'<div class="sec"><b>{t}</b><span>{r}</span></div>'
sign = '<div class="sign"><span>วันที่ส่ง <i></i></span><span>ลงชื่อผู้ปกครอง <i></i></span><span>ผู้ตรวจ <i></i></span></div>'
ft = lambda n: f'<div class="ft"><span>{TITLE} · เรื่อง เศษส่วนและทศนิยม</span><span>ครูยาสมิน · {BR}</span><span>{n}</span></div>'
HINT = 'แสดงวิธีทำใต้โจทย์ · เขียนคำตอบบนเส้น'
p1 = f'<div class="pg">{band("การบ้าน")}<div class="body">{info(10)}{sec("ตอนที่ 1 &nbsp;เศษส่วนและทศนิยม", HINT)}<div class="list">{"".join(item(i, q) for i, q in enumerate(P1))}</div>{sign}</div>{ft("หน้า 1/2")}</div>'
item2 = item
p2 = f'<div class="pg p2">{band("การบ้าน")}<div class="body">{info(6)}{sec("ตอนที่ 2 &nbsp;เศษส่วนซ้อน", HINT)}<div class="list">{"".join(item2(i, q) for i, q in enumerate(P2))}</div>{sign}</div>{ft("หน้า 2/2")}</div>'
W = lambda b: f'<!doctype html><meta charset=utf-8><title>hw</title><style>{CSS}</style><body>{b}</body>'
open('hw.html', 'w', encoding='utf-8').write(W(p1 + p2))
row = lambda i, q: f'<div class="row"><span class="k">{i+1}.</span><span class="a">{q[1]}</span><span class="s">' + ' &nbsp;·&nbsp; '.join(f'<span class="nw">{x}</span>' for x in q[2].split(' · ')) + '</span></div>'
kp = (f'<div class="pg key">{band("เฉลย")}<div class="body">'
      f'{sec("ตอนที่ 1 &nbsp;เศษส่วนและทศนิยม", "คำตอบ · วิธีคิดโดยย่อ")}{"".join(row(i, q) for i, q in enumerate(P1))}'
      f'{sec("ตอนที่ 2 &nbsp;เศษส่วนซ้อน", "")}{"".join(row(i, q) for i, q in enumerate(P2))}</div>{ft("เฉลย")}</div>')
open('hw_key.html', 'w', encoding='utf-8').write(W(kp)); print('ok')
