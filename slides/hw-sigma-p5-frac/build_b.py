# การบ้าน Sigma ป.5 · รูปแบบ B (มินิมอลโมเดิร์น · IBM Plex Sans Thai · ขาวดำ) — สร้าง hw.html + hw_key.html
_s = open('propose.py', encoding='utf-8').read()
exec(_s[:_s.index("V = {}")])          # โหลดโจทย์ (P1, P2), ฟอนต์, BASE, INFO, SIGN, item
import datetime
DUE = datetime.date(2027, 1, 5); assert DUE.weekday() == 1   # วันอังคาร
DUE_TH = 'วันอังคารที่ 5 มกราคม 2570'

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
.q .no{flex:none;font-size:13pt;font-weight:600;line-height:1.2;width:7mm;border-right:.3mm solid #000;margin-top:.4mm;height:6.2mm}
.ans{align-self:flex-end;font-size:9.5pt;font-weight:600;display:flex;align-items:center;gap:1.5mm}.ans i{display:inline-block;width:27mm;height:6.5mm;border:.3mm solid #000;border-radius:1.5mm}
.p2 .q{font-size:11pt;line-height:1.7}.p2 .fr.big{font-size:.95em;line-height:1.15}.p2 .q .tx{padding-left:9.5mm}.p2 .ln>.no{display:inline-flex;align-items:center;vertical-align:middle;width:7mm;height:6.2mm;margin:0 2.5mm 0 -9.5mm;font-size:13pt;font-weight:600;line-height:1.2;border-right:.3mm solid #000}
.sign{font-size:9.5pt;margin-top:3mm;color:#222}
.ft{position:absolute;bottom:4.5mm;left:13mm;right:13mm;display:flex;justify-content:space-between;font-size:8pt;color:#555}
.key .row{display:grid;grid-template-columns:7mm 27mm 1fr;gap:3mm;align-items:center;border-bottom:.25mm solid #ccc;padding:1.1mm 0}
.key .k{font-size:11.5pt;font-weight:600;text-align:right}.key .a{border:.3mm solid #000;border-radius:1.5mm;text-align:center;font-weight:600;font-size:11pt;padding:.4mm 0}
.key .s{font-size:9pt;line-height:1.5;color:#111}.key .fr{font-size:.85em}.key .a .fr{font-size:.8em}
.key .sec{margin-top:4mm}
'''
TT = ('ติวเนื้อหาเตรียมสอบเข้า ม.1', 'เรื่อง เศษส่วนและทศนิยม (โจทย์คล้ายข้อสอบจริง)')
hd = lambda tag, sub: f'<div class="hd"><div><div class="br">SIGMA JUNIOR CLASS</div><h1>{TT[0]}</h1><h2>{TT[1]}</h2></div><div class="r"><b>{tag}</b><br>{sub}</div></div>'
due = f'<div class="due"><div class="t"><i></i>กำหนดส่งการบ้าน</div><div class="d"><b>วันอังคารที่ 5 มกราคม 2570</b><span>ส่งพร้อมแสดงวิธีทำทุกข้อ</span></div></div>'
info = lambda n: INFO.replace('/ 10', f'/ {n}')
sec = lambda t: f'<div class="sec"><b>{t}</b><span>แสดงวิธีทำในกรอบ แล้วเขียนคำตอบในช่อง “ตอบ”</span></div>'
ft = lambda n: f'<div class="ft"><span>Sigma Junior Class · ครูยาสมิน</span><span>{n}</span></div>'
item2 = lambda i, q: f'<div class="it"><div class="q"><div class="tx">' + q[0].replace('<span class="ln">', f'<span class="ln"><span class="no">{i+1}</span>', 1) + '</div></div><div class="sp"></div><div class="ans">ตอบ <i></i></div></div>'
lst = lambda P, it=item: '<div class="list">' + ''.join(it(i, q) for i, q in enumerate(P)) + '</div>'
p1 = f'<div class="pg">{hd("การบ้าน", "ชั้น ป.5 · 2 ตอน · 16 ข้อ")}{due}{info(10)}{sec("ตอนที่ 1 &nbsp;เศษส่วนและทศนิยม (10 ข้อ)")}{lst(P1)}{SIGN}{ft("หน้า 1/2")}</div>'
p2 = f'<div class="pg p2">{hd("การบ้าน", "ชั้น ป.5 · 2 ตอน · 16 ข้อ")}{due}{info(6)}{sec("ตอนที่ 2 &nbsp;เศษส่วนซ้อน (6 ข้อ)")}{lst(P2, item2)}{SIGN}{ft("หน้า 2/2")}</div>'
W = lambda b: f'<!doctype html><meta charset=utf-8><title>hw</title><style>{CSS}</style><body>{b}</body>'
open('hw.html', 'w', encoding='utf-8').write(W(p1 + p2))
row = lambda i, q: (f'<div class="row"><span class="k">{i+1}</span><span class="a">{q[1]}</span><span class="s">'
                    + ' &nbsp;·&nbsp; '.join(f'<span class="nw">{x}</span>' for x in q[2].split(' · ')) + '</span></div>')
kp = (f'<div class="pg key">{hd("เฉลย", "ชั้น ป.5 · 16 ข้อ")}'
      f'{sec("ตอนที่ 1 &nbsp;เศษส่วนและทศนิยม").replace("แสดงวิธีทำในกรอบ แล้วเขียนคำตอบในช่อง “ตอบ”", "คำตอบ · วิธีคิดโดยย่อ")}{"".join(row(i, q) for i, q in enumerate(P1))}'
      f'{sec("ตอนที่ 2 &nbsp;เศษส่วนซ้อน").replace("แสดงวิธีทำในกรอบ แล้วเขียนคำตอบในช่อง “ตอบ”", "")}{"".join(row(i, q) for i, q in enumerate(P2))}{ft("เฉลย")}</div>')
open('hw_key.html', 'w', encoding='utf-8').write(W(kp)); print('ok')

# ---------- เฉลยในข้อ: หน้าตาเหมือนการบ้าน คำตอบอยู่ในช่อง "ตอบ" + วิธีคิดในกรอบ ----------
CSS += """.sol .sp{display:flex;flex-direction:column;justify-content:flex-start;padding:.8mm 0 .6mm 9.5mm;font-size:9pt;line-height:1.42;color:#c8102e}
.sol .sp .st{display:block;white-space:nowrap}.sol .sp .st:before{content:"▸ ";font-size:.8em;color:#c8102e}.sol .fr>span:first-child{border-color:currentColor}.sol .sp .fr{font-size:.85em}
.sol .ans i{width:auto;min-width:27mm;height:auto;min-height:6.5mm;display:inline-flex;align-items:center;justify-content:center;padding:.3mm 2.5mm;font-style:normal;font-size:10.5pt;font-weight:600;border-width:.5mm;color:#c8102e;border-color:#c8102e}
.sol .ans i .fr{font-size:.8em}"""
def itemS(i, q, inline):
    tx = q[0].replace('<span class="ln">', f'<span class="ln"><span class="no">{i+1}</span>', 1) if inline else q[0]
    no = '' if inline else f'<span class="no">{i+1}</span>'
    st = ''.join(f'<span class="st">{x}</span>' for x in q[2].replace(' → ทั้งหมด', ' · ทั้งหมด').split(' · '))
    return f'<div class="it"><div class="q">{no}<div class="tx">{tx}</div></div><div class="sp">{st}</div><div class="ans">ตอบ <i>{q[1]}</i></div></div>'
s1 = f'<div class="pg sol">{hd("เฉลย", "ชั้น ป.5 · 2 ตอน · 16 ข้อ")}<div style="height:4mm"></div>{sec("ตอนที่ 1 &nbsp;เศษส่วนและทศนิยม (10 ข้อ)").replace("แสดงวิธีทำในกรอบ แล้วเขียนคำตอบในช่อง “ตอบ”", "เฉลยพร้อมวิธีคิดในแต่ละข้อ")}<div class="list">{"".join(itemS(i, q, False) for i, q in enumerate(P1))}</div>{ft("เฉลย หน้า 1/2")}</div>'
s2 = f'<div class="pg p2 sol">{hd("เฉลย", "ชั้น ป.5 · 2 ตอน · 16 ข้อ")}<div style="height:4mm"></div>{sec("ตอนที่ 2 &nbsp;เศษส่วนซ้อน (6 ข้อ)").replace("แสดงวิธีทำในกรอบ แล้วเขียนคำตอบในช่อง “ตอบ”", "เฉลยพร้อมวิธีคิดในแต่ละข้อ")}<div class="list">{"".join(itemS(i, q, True) for i, q in enumerate(P2))}</div>{ft("เฉลย หน้า 2/2")}</div>'
open('hw_sol.html', 'w', encoding='utf-8').write(f'<!doctype html><meta charset=utf-8><title>sol</title><style>{CSS}</style><body>{s1}{s2}</body>')
print('ok sol')
