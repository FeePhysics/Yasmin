# ตัวอย่างรูปแบบหน้า 3 แบบ (หน้า 1) ให้ครูเลือก — ใช้โจทย์ชุดเดียวกับ hw.py
_s = open('hw.py', encoding='utf-8').read()
exec(_s[:_s.index("CSS = '''")])
import sys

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
item = lambda i, q: f'<div class="it"><div class="q"><span class="no">{i+1}</span><div class="tx">{q[0]}</div></div><div class="sp"></div><div class="ans">ตอบ <i></i></div></div>'
LIST = '<div class="list">' + ''.join(item(i, q) for i, q in enumerate(P1)) + '</div>'
INFO = '<div class="info"><span>ชื่อ-นามสกุล</span><i></i><span>โรงเรียน</span><i style="flex:.8"></i><span>คะแนน</span><i style="flex:.18"></i><span>/ 10</span></div>'
SIGN = '<div class="sign"><span>วันที่ส่ง <i></i></span><span>ลงชื่อผู้ปกครอง <i></i></span><span>ผู้ตรวจ <i></i></span></div>'

V = {}
# ---------- แบบ A : ทางการแบบข้อสอบจริง (Sarabun) ----------
V['A'] = ('''body{font-family:SB}
.pg{padding:10mm 14mm 9mm}
.hd{border:.5mm solid #000;display:grid;grid-template-columns:1fr auto;align-items:stretch}
.hd .l{padding:2.6mm 4mm 2.4mm}.hd .br{font-size:8.5pt;font-weight:600;letter-spacing:.9mm;line-height:1.5;margin-bottom:1.6mm}
.hd h1{font-size:17pt;font-weight:700;line-height:1.35}.hd h2{font-size:11.5pt;font-weight:400;line-height:1.45}
.hd .r{border-left:.5mm solid #000;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:0 6mm;text-align:center}
.hd .r b{font-size:15pt;font-weight:700;line-height:1.3}.hd .r span{font-size:10pt;line-height:1.4}
.info{font-size:11pt;margin:4mm 0 3mm}
.sec{display:flex;justify-content:space-between;align-items:baseline;border-bottom:.35mm solid #000;padding-bottom:1mm;margin-bottom:.5mm}
.sec b{font-size:12pt;font-weight:700}.sec span{font-size:9.5pt}
.it{padding:2.6mm 4mm 2.4mm 0;border-bottom:.2mm solid #999}.it:nth-child(2n){padding-left:4mm;padding-right:0;border-left:.2mm solid #999}
.it:nth-last-child(-n+2){border-bottom:0}
.q{display:flex;gap:2mm;font-size:11pt;line-height:1.6}.q .no{font-weight:700;width:5.5mm;flex:none;text-align:right}.q .no:after{content:"."}
.ans{align-self:flex-end;font-size:10.5pt;font-weight:600}.ans i{display:inline-block;width:28mm;border-bottom:.3mm solid #000;margin-left:1mm}
.sign{font-size:10pt;border-top:.35mm solid #000;padding-top:2mm;margin-top:1mm}
.ft{position:absolute;bottom:4.5mm;left:14mm;right:14mm;display:flex;justify-content:space-between;font-size:8.5pt;color:#444}
''', lambda: f'<div class="hd"><div class="l"><div class="br">SIGMA JUNIOR CLASS</div><h1>ติวเนื้อหาเตรียมสอบเข้า ม.1</h1><h2>เรื่อง เศษส่วนและทศนิยม (โจทย์คล้ายข้อสอบจริง)</h2></div><div class="r"><b>การบ้าน</b><span>ชั้น ป.5<br>ตอนที่ 1</span></div></div>{INFO}<div class="sec"><b>ตอนที่ 1 &nbsp;เศษส่วนและทศนิยม</b><span>แสดงวิธีทำใต้โจทย์ แล้วเขียนคำตอบบนเส้น</span></div>{LIST}{SIGN}<div class="ft"><span>Sigma Junior Class · ครูยาสมิน</span><span>หน้า 1</span></div>')

# ---------- แบบ B : มินิมอลโมเดิร์น (IBM Plex Sans Thai) ----------
V['B'] = ('''body{font-family:PX}
.pg{padding:11mm 13mm 9mm}
.hd{display:flex;justify-content:space-between;align-items:flex-end;padding-left:4mm;border-left:2.2mm solid #000}
.hd .br{font-size:8pt;font-weight:600;letter-spacing:1.1mm;line-height:1.6;color:#333;margin-bottom:1.6mm}
.hd h1{font-size:17pt;font-weight:600;line-height:1.35}.hd h2{font-size:10.5pt;font-weight:400;line-height:1.5;color:#222}
.hd .r{text-align:right;font-size:9.5pt;line-height:1.6}.hd .r b{display:inline-block;font-size:11pt;font-weight:600;border:.35mm solid #000;border-radius:5mm;padding:.3mm 4mm;margin-bottom:1mm}
.info{font-size:10pt;margin:5mm 0 3.5mm;color:#222}
.sec{display:none}
.list{gap:3mm}
.it{border:.3mm solid #bbb;border-radius:3mm;padding:2.4mm 3.5mm 2.4mm 3mm}
.q{display:flex;gap:2.5mm;font-size:10.3pt;line-height:1.62}
.q .no{flex:none;font-size:13pt;font-weight:600;line-height:1.2;width:7mm;border-right:.3mm solid #000;margin-top:.4mm;height:6.2mm}
.ans{align-self:flex-end;font-size:9.5pt;font-weight:600;display:flex;align-items:center;gap:1.5mm}.ans i{display:inline-block;width:27mm;height:6.5mm;border:.3mm solid #000;border-radius:1.5mm}
.sign{font-size:9.5pt;margin-top:3mm;color:#222}
.ft{position:absolute;bottom:4.5mm;left:13mm;right:13mm;display:flex;justify-content:space-between;font-size:8pt;color:#555}
''', lambda: f'<div class="hd"><div><div class="br">SIGMA JUNIOR CLASS</div><h1>ติวเนื้อหาเตรียมสอบเข้า ม.1</h1><h2>เรื่อง เศษส่วนและทศนิยม (โจทย์คล้ายข้อสอบจริง)</h2></div><div class="r"><b>การบ้าน</b><br>ชั้น ป.5 · ตอนที่ 1 · 10 ข้อ</div></div>{INFO}{LIST}{SIGN}<div class="ft"><span>Sigma Junior Class · ครูยาสมิน</span><span>1</span></div>')

# ---------- แบบ C : หัวเรื่อง Prompt + เนื้อหา Sarabun ----------
V['C'] = ('''body{font-family:SB}
.pg{padding:0 0 9mm}
.hd{background:#000;color:#fff;padding:5mm 14mm 4.5mm;display:flex;justify-content:space-between;align-items:center}
.hd .br{font-family:PR;font-weight:500;font-size:8.5pt;letter-spacing:1.2mm;line-height:1.6;margin-bottom:1.6mm}
.hd h1{font-family:PR;font-weight:600;font-size:17pt;line-height:1.4}.hd h2{font-size:11pt;font-weight:400;line-height:1.45}
.hd .r{text-align:center;border:.4mm solid #fff;border-radius:2mm;padding:1.5mm 4mm}.hd .r b{font-family:PR;font-weight:600;font-size:13pt;display:block;line-height:1.4}.hd .r span{font-size:9.5pt}
.body{flex:1;min-height:0;display:flex;flex-direction:column;padding:0 14mm}
.info{font-size:10.5pt;margin:4.5mm 0 3mm}
.sec{display:flex;justify-content:space-between;align-items:center;margin-bottom:1.5mm}
.sec b{font-family:PR;font-weight:600;font-size:11.5pt;border-bottom:.8mm solid #000;padding-bottom:.3mm}.sec span{font-size:9.5pt}
.list{column-gap:6mm}
.it{padding:2.4mm 0 2.2mm;border-top:.25mm solid #000}
.q{display:flex;gap:2.4mm;font-size:11pt;line-height:1.6}
.q .no{flex:none;width:6.4mm;height:6.4mm;background:#000;color:#fff;font-family:PR;font-weight:600;font-size:10pt;display:flex;align-items:center;justify-content:center;border-radius:1mm;margin-top:.6mm}
.ans{align-self:flex-end;font-size:10.5pt;font-weight:600}.ans i{display:inline-block;width:28mm;border-bottom:.3mm solid #000;margin-left:1mm}
.sign{font-size:10pt;border-top:.25mm solid #000;padding-top:2mm}
.ft{position:absolute;bottom:4.5mm;left:14mm;right:14mm;display:flex;justify-content:space-between;font-size:8.5pt;color:#444}
''', lambda: f'<div class="hd"><div><div class="br">SIGMA JUNIOR CLASS</div><h1>ติวเนื้อหาเตรียมสอบเข้า ม.1</h1><h2>เรื่อง เศษส่วนและทศนิยม (โจทย์คล้ายข้อสอบจริง)</h2></div><div class="r"><b>การบ้าน</b><span>ชั้น ป.5</span></div></div><div class="body">{INFO}<div class="sec"><b>ตอนที่ 1 &nbsp;เศษส่วนและทศนิยม</b><span>แสดงวิธีทำใต้โจทย์ แล้วเขียนคำตอบบนเส้น</span></div>{LIST}{SIGN}</div><div class="ft"><span>Sigma Junior Class · ครูยาสมิน</span><span>หน้า 1</span></div>')

for k, (css, body) in V.items():
    open(f'prop_{k}.html', 'w', encoding='utf-8').write(f'<!doctype html><meta charset=utf-8><style>{FONTS}{BASE}{css}</style><body><div class="pg">{body()}</div></body>')
print('ok')
