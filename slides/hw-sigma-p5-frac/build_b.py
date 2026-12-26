# การบ้าน Sigma ป.5 · รูปแบบ B (มินิมอลโมเดิร์น · IBM Plex Sans Thai · ขาวดำ) — สร้าง hw.html + hw_key.html
_s = open('propose.py', encoding='utf-8').read()
exec(_s[:_s.index("V = {}")])          # โหลดโจทย์ (P1, P2), ฟอนต์, BASE, INFO, SIGN, item
import datetime
DUE = datetime.date(2027, 1, 5); assert DUE.weekday() == 1   # วันอังคาร
DUE_TH = 'วันอังคารที่ 5 มกราคม 2570'

CSS = FONTS + BASE + '''body{font-family:PX}
.pg{padding:11mm 13mm 9mm}
.hd{display:flex;justify-content:space-between;align-items:flex-end;padding-left:4mm;border-left:2.2mm solid #000}
.hd .br{font-size:8pt;font-weight:600;letter-spacing:1.1mm;line-height:1.6;color:#333;margin-bottom:1.6mm}
.hd h1{font-size:17pt;font-weight:600;line-height:1.35}.hd h2{font-size:10.5pt;font-weight:400;line-height:1.5;color:#222}
.hd .r{text-align:right;font-size:9.5pt;line-height:1.6}.hd .r b{display:inline-block;font-size:11pt;font-weight:600;border:.35mm solid #000;border-radius:5mm;padding:.3mm 4mm;margin-bottom:1mm}
.due{display:flex;align-items:center;justify-content:space-between;margin:4.5mm 0 0;border:.35mm solid #000;border-radius:2mm;padding:1.4mm 4mm;font-size:10pt}
.due b{font-weight:600;font-size:11pt}
.info{font-size:10pt;margin:3.5mm 0 3.5mm;color:#222}
.sec{display:flex;justify-content:space-between;align-items:baseline;font-size:9.5pt;margin:0 0 2mm;color:#222}.sec b{font-size:11.5pt;font-weight:600;color:#000}
.list{gap:3mm}
.it{border:.3mm solid #bbb;border-radius:3mm;padding:2.4mm 3.5mm 2.4mm 3mm}
.q{display:flex;gap:2.5mm;font-size:10.3pt;line-height:1.62}
.q .no{flex:none;font-size:13pt;font-weight:600;line-height:1.2;width:7mm;border-right:.3mm solid #000;margin-top:.4mm;height:6.2mm}
.ans{align-self:flex-end;font-size:9.5pt;font-weight:600;display:flex;align-items:center;gap:1.5mm}.ans i{display:inline-block;width:27mm;height:6.5mm;border:.3mm solid #000;border-radius:1.5mm}
.p2 .q{font-size:11pt;line-height:1.7}.p2 .fr.big{font-size:.95em;line-height:1.15}.p2 .q .no{margin-top:1.2mm}
.sign{font-size:9.5pt;margin-top:3mm;color:#222}
.ft{position:absolute;bottom:4.5mm;left:13mm;right:13mm;display:flex;justify-content:space-between;font-size:8pt;color:#555}
.key .row{display:grid;grid-template-columns:7mm 27mm 1fr;gap:3mm;align-items:center;border-bottom:.25mm solid #ccc;padding:1.1mm 0}
.key .k{font-size:11.5pt;font-weight:600;text-align:right}.key .a{border:.3mm solid #000;border-radius:1.5mm;text-align:center;font-weight:600;font-size:11pt;padding:.4mm 0}
.key .s{font-size:9pt;line-height:1.5;color:#111}.key .fr{font-size:.85em}.key .a .fr{font-size:.8em}
.key .sec{margin-top:4mm}
'''
TT = ('ติวเนื้อหาเตรียมสอบเข้า ม.1', 'เรื่อง เศษส่วนและทศนิยม (โจทย์คล้ายข้อสอบจริง)')
hd = lambda tag, sub: f'<div class="hd"><div><div class="br">SIGMA JUNIOR CLASS</div><h1>{TT[0]}</h1><h2>{TT[1]}</h2></div><div class="r"><b>{tag}</b><br>{sub}</div></div>'
due = f'<div class="due"><span><b>กำหนดส่งการบ้าน</b></span><b>{DUE_TH}</b></div>'
info = lambda n: INFO.replace('/ 10', f'/ {n}')
sec = lambda t: f'<div class="sec"><b>{t}</b><span>แสดงวิธีทำในกรอบ แล้วเขียนคำตอบในช่อง “ตอบ”</span></div>'
ft = lambda n: f'<div class="ft"><span>Sigma Junior Class · ครูยาสมิน</span><span>{n}</span></div>'
lst = lambda P: '<div class="list">' + ''.join(item(i, q) for i, q in enumerate(P)) + '</div>'
p1 = f'<div class="pg">{hd("การบ้าน", "ชั้น ป.5 · 2 ตอน · 16 ข้อ")}{due}{info(10)}{sec("ตอนที่ 1 &nbsp;เศษส่วนและทศนิยม (10 ข้อ)")}{lst(P1)}{SIGN}{ft("หน้า 1/2")}</div>'
p2 = f'<div class="pg p2">{hd("การบ้าน", "ชั้น ป.5 · 2 ตอน · 16 ข้อ")}{due}{info(6)}{sec("ตอนที่ 2 &nbsp;เศษส่วนซ้อน (6 ข้อ)")}{lst(P2)}{SIGN}{ft("หน้า 2/2")}</div>'
W = lambda b: f'<!doctype html><meta charset=utf-8><title>hw</title><style>{CSS}</style><body>{b}</body>'
open('hw.html', 'w', encoding='utf-8').write(W(p1 + p2))
row = lambda i, q: (f'<div class="row"><span class="k">{i+1}</span><span class="a">{q[1]}</span><span class="s">'
                    + ' &nbsp;·&nbsp; '.join(f'<span class="nw">{x}</span>' for x in q[2].split(' · ')) + '</span></div>')
kp = (f'<div class="pg key">{hd("เฉลย", "ชั้น ป.5 · 16 ข้อ")}'
      f'{sec("ตอนที่ 1 &nbsp;เศษส่วนและทศนิยม").replace("แสดงวิธีทำในกรอบ แล้วเขียนคำตอบในช่อง “ตอบ”", "คำตอบ · วิธีคิดโดยย่อ")}{"".join(row(i, q) for i, q in enumerate(P1))}'
      f'{sec("ตอนที่ 2 &nbsp;เศษส่วนซ้อน").replace("แสดงวิธีทำในกรอบ แล้วเขียนคำตอบในช่อง “ตอบ”", "")}{"".join(row(i, q) for i, q in enumerate(P2))}{ft("เฉลย")}</div>')
open('hw_key.html', 'w', encoding='utf-8').write(W(kp)); print('ok')
