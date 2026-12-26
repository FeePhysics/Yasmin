# ====================================================================================
# แม่แบบการบ้าน "Sigma Junior Class" · รูปแบบ B (มินิมอลโมเดิร์น · IBM Plex Sans Thai · ขาวดำ ประหยัดหมึก)
# วิธีใช้: คัดลอกไฟล์นี้ + pdf.js + ff2/ ไปโฟลเดอร์งานใหม่ แก้เฉพาะส่วน "ตั้งค่า" และ "โจทย์" แล้วรัน
#   python3 -B template.py && node pdf.js "การบ้าน_....pdf" "เฉลย_การบ้าน_....pdf"
# 1 ตอน = 1 หน้า A4 (2 คอลัมน์) · เฉลยรวม 1 หน้า
# ====================================================================================
from fractions import Fraction as F
from decimal import Decimal as D
import datetime

# ---------- ตั้งค่า ----------
BRAND   = 'SIGMA JUNIOR CLASS'
TEACHER = 'Sigma Junior Class · ครูยาสมิน'
TITLE   = 'ติวเนื้อหาเตรียมสอบเข้า ม.1'
SUB     = 'เรื่อง เศษส่วนและทศนิยม (โจทย์คล้ายข้อสอบจริง)'
GRADE   = 'ชั้น ป.5'
DUE     = datetime.date(2027, 1, 5)            # กำหนดส่ง (ค.ศ.) — ใส่ None ถ้าไม่มี
DUE_NOTE = 'ส่งพร้อมแสดงวิธีทำทุกข้อ'
TH_DAY = ['จันทร์', 'อังคาร', 'พุธ', 'พฤหัสบดี', 'ศุกร์', 'เสาร์', 'อาทิตย์']
TH_MON = ['มกราคม', 'กุมภาพันธ์', 'มีนาคม', 'เมษายน', 'พฤษภาคม', 'มิถุนายน', 'กรกฎาคม', 'สิงหาคม', 'กันยายน', 'ตุลาคม', 'พฤศจิกายน', 'ธันวาคม']
DUE_TH = DUE and f'วัน{TH_DAY[DUE.weekday()]}ที่ {DUE.day} {TH_MON[DUE.month-1]} {DUE.year + 543}'

# ---------- ตัวช่วยเขียนคณิต ----------
def fr(a, b, c=''): return f'<span class="fr {c}"><span>{a}</span><span>{b}</span></span>'   # เศษส่วน (c="big" = เศษส่วนซ้อนตัวใหญ่)
def mx(w, a, b): return f'<span class="nw">{w}{fr(a, b)}</span>'                             # จำนวนคละ
M  = lambda s: f'<span class="m">{s}</span>'            # นิพจน์ห้ามตัดบรรทัด
B_ = lambda s: f'<span class="m blk">{s}</span>'        # นิพจน์สูง (เศษส่วนซ้อน) วางกลางบรรทัด
nw = lambda x: f'<span class="nw">{x}</span>'
L  = lambda *ls: ''.join(f'<span class="ln">{x}</span>' for x in ls)   # กำหนดบรรทัดเอง 1 อาร์กิวเมนต์ = 1 บรรทัด
NUMS = lambda *xs: '<span class="nums">' + ''.join(f'<b>{x}</b>' for x in xs) + '</span>'   # แถวตัวเลขเว้นระยะ
def show(x):
    x = F(x)
    if x.denominator == 1: return f'{x.numerator:,}'
    w, r = divmod(x.numerator, x.denominator)
    return mx(w, r, x.denominator) if w else fr(r, x.denominator)

# ---------- โจทย์ : ทุกคำตอบต้องคำนวณจริง + assert ----------
# แต่ละข้อ = (L(บรรทัด...), คำตอบ, วิธีคิดโดยย่อ คั่นขั้นด้วย " · ")
a1 = F(18, 75); assert a1 == D('0.24')
nums = ['50.002', '50.0008', '50.02', '50.2', '50.00007']
v = sorted(D(x) for x in nums); a2 = v[0] + v[-1]; assert a2 == D('100.20007')
a7 = F(3, 8) + F(5, 12); assert a7 == F(19, 24)
c1 = (F(1, 2) + F(1, 3)) / (F(1, 2) - F(1, 3)); assert c1 == 5
S6 = [(a, b, c) for a in range(1, 10) for b in range(1, 20) for c in range(1, 20) if a + 1 / (b + F(1, c)) == F(30, 13)]
assert S6 == [(2, 3, 4)]; c6 = sum(S6[0])

P1 = [
 (L(f'จงเขียน {M(fr(18, 75))} ให้อยู่ในรูปทศนิยม'), '0.24', f'{fr(18,75)} = {fr(6,25)} = {fr(24,100)} = 0.24'),
 (L('จงหาผลบวกของจำนวนที่น้อยที่สุด', 'กับจำนวนที่มากที่สุด', NUMS(*nums)), '100.20007',
  'น้อยที่สุด 50.00007 · มากที่สุด 50.2 · 50.2 + 50.00007 = 100.20007'),
 (L(f'จงหาค่าของ {M(fr(3, 8) + " + " + fr(5, 12))}', '(ตอบเป็นเศษส่วนอย่างต่ำ)'), show(a7), f'{fr(9,24)} + {fr(10,24)} = {fr(19,24)}'),
]
P2 = [
 (L(f'จงหาค่าของ {B_(fr(fr(1, 2) + " + " + fr(1, 3), fr(1, 2) + " − " + fr(1, 3), "big"))}'), show(c1),
  f'บน: {fr(3,6)} + {fr(2,6)} = {fr(5,6)} · ล่าง: {fr(3,6)} − {fr(2,6)} = {fr(1,6)} · {fr(5,6)} ÷ {fr(1,6)} = 5'),
 (L(f'ถ้า {B_(fr(30, 13) + " = A + " + fr(1, "B + " + fr(1, "C"), "big"))}', 'โดยที่ A, B และ C เป็นจำนวนนับ', 'จงหาค่าของ A + B + C'), str(c6),
  f'{fr(30,13)} = 2 + {fr(4,13)} → A = 2 · {fr(13,4)} = 3 + {fr(1,4)} → B = 3, C = 4 · A + B + C = 9'),
]
# ตอน: (ชื่อตอน, รายการข้อ, tall=True ถ้าเป็นเศษส่วนซ้อน/โจทย์สูง → ตัวใหญ่ขึ้น ที่ว่างมากขึ้น)
PARTS = [('เศษส่วนและทศนิยม', P1, False), ('เศษส่วนซ้อน', P2, True)]

# ---------- รูปแบบหน้า (ปกติไม่ต้องแก้) ----------
def ff(fam, file, w):
    return ''.join(f"@font-face{{font-family:{fam};font-weight:{w};src:url(ff2/{file}-{sc}-{w}-normal.woff2){';unicode-range:U+0000-00FF' if sc == 'latin' else ''}}}" for sc in ('thai', 'latin'))
FONTS = (ff('SB', 'sarabun', 400) + ff('SB', 'sarabun', 600) + ff('SB', 'sarabun', 700)
         + ff('PX', 'ibm-plex-sans-thai', 400) + ff('PX', 'ibm-plex-sans-thai', 600)
         + ff('PR', 'prompt', 500) + ff('PR', 'prompt', 600))
BASE = '''@page{size:A4;margin:0}*{box-sizing:border-box;margin:0}body{color:#000}
.pg{width:210mm;height:297mm;position:relative;overflow:hidden;display:flex;flex-direction:column}
.ln{display:block;white-space:nowrap}.nw,.m{white-space:nowrap}.blk{display:inline-block;vertical-align:middle;margin:0 1mm}
.fr{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;font-size:.82em;line-height:1.08;margin:0 .6mm}
.fr>span:first-child{border-bottom:.25mm solid #000;padding:0 .6mm}.fr .fr{font-size:.95em}
.nums{display:flex;gap:3.2mm}.nums b{font-weight:inherit}
.list{flex:1;min-height:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-rows:minmax(min-content,1fr)}
.it{position:relative;display:flex;flex-direction:column;min-height:0}
.sp{flex:1;min-height:10mm}
.info{display:flex;align-items:flex-end;gap:3mm}.info span{white-space:nowrap}.info i{flex:1;border-bottom:.25mm dotted #000}
.sign{display:flex;justify-content:space-between}.sign span{white-space:nowrap}.sign i{display:inline-block;width:26mm;border-bottom:.25mm dotted #000}
'''
CSS = FONTS + BASE + '''body{font-family:PX}
.pg{padding:11mm 13mm 9mm}
.hd{display:flex;justify-content:space-between;align-items:flex-end;padding-left:4mm;border-left:1mm solid #000}
.hd .br{font-size:8pt;font-weight:600;letter-spacing:1.1mm;line-height:1.6;color:#333;margin-bottom:1.6mm}
.hd h1{font-size:17pt;font-weight:600;line-height:1.35}.hd h2{font-size:10.5pt;font-weight:400;line-height:1.5;color:#222}
.hd .r{text-align:right;font-size:9.5pt;line-height:1.6}.hd .r b{display:inline-block;font-size:11pt;font-weight:600;border:.35mm solid #000;border-radius:5mm;padding:.3mm 4mm;margin-bottom:1mm}
.due{display:flex;align-items:stretch;margin:4.5mm 0 0;border:.35mm solid #000;border-radius:2.5mm;overflow:hidden;font-size:10pt;line-height:1.5}
.due .t{font-weight:600;padding:1.3mm 4.5mm;display:flex;align-items:center;gap:2mm;border-right:.35mm solid #000}
.due .t i{display:inline-block;width:3.4mm;height:3.4mm;border:.35mm solid #000;border-radius:.6mm;position:relative}
.due .t i:before{content:"";position:absolute;left:0;right:0;top:.9mm;border-top:.35mm solid #000}
.due .d{flex:1;display:flex;align-items:center;justify-content:space-between;padding:1.3mm 4.5mm}
.due .d b{font-size:11.5pt;font-weight:600;letter-spacing:.1mm}.due .d span{font-size:9pt;color:#333}
.info{font-size:10pt;margin:3.5mm 0 3.5mm;color:#222}
.sec{display:flex;justify-content:space-between;align-items:baseline;font-size:9.5pt;margin:0 0 2mm;color:#222}.sec b{font-size:11.5pt;font-weight:600;color:#000}
.list{gap:3mm}
.it{border:.3mm solid #bbb;border-radius:3mm;padding:2.4mm 3.5mm 2.4mm 3mm}
.q{display:flex;gap:2.5mm;font-size:10.3pt;line-height:1.62}
.ans{align-self:flex-end;font-size:9.5pt;font-weight:600;display:flex;align-items:center;gap:1.5mm}.ans i{display:inline-block;width:27mm;height:6.5mm;border:.3mm solid #000;border-radius:1.5mm}
.tall .q{font-size:11pt;line-height:1.7}.tall .fr.big{font-size:.95em;line-height:1.15}.q .tx{padding-left:9.5mm}.ln>.no{display:inline-flex;align-items:center;vertical-align:middle;width:7mm;height:6.2mm;margin:0 2.5mm 0 -9.5mm;font-size:13pt;font-weight:600;line-height:1.2;border-right:.3mm solid #000}
.sign{font-size:9.5pt;margin-top:3mm;color:#222}
.ft{position:absolute;bottom:4.5mm;left:13mm;right:13mm;display:flex;justify-content:space-between;font-size:8pt;color:#555}
.key .row{display:grid;grid-template-columns:7mm 27mm 1fr;gap:3mm;align-items:center;border-bottom:.25mm solid #ccc;padding:1.1mm 0}
.key .k{font-size:11.5pt;font-weight:600;text-align:right}.key .a{border:.3mm solid #000;border-radius:1.5mm;text-align:center;font-weight:600;font-size:11pt;padding:.4mm 0}
.key .s{font-size:9pt;line-height:1.5;color:#111}.key .fr{font-size:.85em}.key .a .fr{font-size:.8em}
.key .sec{margin-top:4mm}
'''
N = sum(len(p[1]) for p in PARTS); NP = len(PARTS)
hd = lambda tag, sub: f'<div class="hd"><div><div class="br">{BRAND}</div><h1>{TITLE}</h1><h2>{SUB}</h2></div><div class="r"><b>{tag}</b><br>{sub}</div></div>'
due = (f'<div class="due"><div class="t"><i></i>กำหนดส่งการบ้าน</div><div class="d"><b>{DUE_TH}</b><span>{DUE_NOTE}</span></div></div>' if DUE else '')
INFO = lambda n: f'<div class="info"><span>ชื่อ-นามสกุล</span><i></i><span>โรงเรียน</span><i style="flex:.8"></i><span>คะแนน</span><i style="flex:.18"></i><span>/ {n}</span></div>'
SIGN = '<div class="sign"><span>วันที่ส่ง <i></i></span><span>ลงชื่อผู้ปกครอง <i></i></span><span>ผู้ตรวจ <i></i></span></div>'
HINT = 'แสดงวิธีทำในกรอบ แล้วเขียนคำตอบในช่อง “ตอบ”'
sec = lambda t, h=HINT: f'<div class="sec"><b>{t}</b><span>{h}</span></div>'
ft = lambda n: f'<div class="ft"><span>{TEACHER}</span><span>{n}</span></div>'
item = lambda i, q: (f'<div class="it"><div class="q"><div class="tx">' + q[0].replace('<span class="ln">', f'<span class="ln"><span class="no">{i+1}</span>', 1)
                     + '</div></div><div class="sp"></div><div class="ans">ตอบ <i></i></div></div>')
pages = ''.join(f'<div class="pg{" tall" if tall else ""}">{hd("การบ้าน", f"{GRADE} · {NP} ตอน · {N} ข้อ" if NP > 1 else f"{GRADE} · {N} ข้อ")}{due}{INFO(len(P))}'
                f'{sec(f"ตอนที่ {k+1} &nbsp;{t} ({len(P)} ข้อ)" if NP > 1 else f"{t} ({len(P)} ข้อ)")}'
                f'<div class="list">{"".join(item(i, q) for i, q in enumerate(P))}</div>{SIGN}{ft(f"หน้า {k+1}/{NP}")}</div>'
                for k, (t, P, tall) in enumerate(PARTS))
W = lambda b: f'<!doctype html><meta charset=utf-8><title>hw</title><style>{CSS}</style><body>{b}</body>'
open('hw.html', 'w', encoding='utf-8').write(W(pages))
row = lambda i, q: (f'<div class="row"><span class="k">{i+1}</span><span class="a">{q[1]}</span><span class="s">'
                    + ' &nbsp;·&nbsp; '.join(f'<span class="nw">{x}</span>' for x in q[2].split(' · ')) + '</span></div>')
kp = (f'<div class="pg key">{hd("เฉลย", f"{GRADE} · {N} ข้อ")}'
      + ''.join(sec(f"ตอนที่ {k+1} &nbsp;{t}" if NP > 1 else t, "คำตอบ · วิธีคิดโดยย่อ" if k == 0 else "") + ''.join(row(i, q) for i, q in enumerate(P))
                for k, (t, P, _) in enumerate(PARTS)) + f'{ft("เฉลย")}</div>')
open('hw_key.html', 'w', encoding='utf-8').write(W(kp)); print('ok', N, 'ข้อ')
