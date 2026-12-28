# ชุดฝึกทำ ชุดที่ 2 · ป.5 (ข้อเสมือนของ TEDET 2564 ข้อ 16–30) · จัดหน้าแบบการบ้านรูปแบบ B
# โจทย์ คำตอบ และวิธีคิด มาจาก post_t5_2.py (คำนวณและ assert ไว้แล้ว) · ไฟล์นี้จัดหน้าอย่างเดียว
import re
_s = open('post_t5_2.py', encoding='utf-8').read()
exec(_s[:_s.index('# ---------------- จัดหน้า')])
EXAM_CSS = CSS
assert len(Q) == 15

DUE = 'วันจันทร์ที่ 4 มกราคม 2570'
import datetime; assert datetime.date(2027, 1, 4).weekday() == 0          # วันจันทร์จริง
SETN = 'ชุดที่ 2'; NQ = len(Q); NPG = 4
# ข้อในแต่ละหน้า (คอลัมน์ซ้าย, คอลัมน์ขวา) เรียงเลขข้อจากบนลงล่าง ซ้ายก่อนขวา
LAYOUT = [([1, 2], [3, 4]), ([5, 6, 7], [8, 9, 10]), ([11, 12], [13, 14, 15])]
assert sorted(n for p in LAYOUT for c in p for n in c) == list(range(1, 16))

def ff(fam, file, w):
    return ''.join(f"@font-face{{font-family:{fam};font-weight:{w};src:url(ff2/{file}-{sc}-{w}-normal.woff2){';unicode-range:U+0000-00FF' if sc == 'latin' else ''}}}" for sc in ('thai', 'latin'))
FONTS = ff('PX', 'ibm-plex-sans-thai', 400) + ff('PX', 'ibm-plex-sans-thai', 600)

LAY = '''
body{font-family:PX,sans-serif;color:#000;font-size:10.4pt;line-height:1.6;font-variant-numeric:normal}
.pg{width:210mm;height:297mm;position:relative;overflow:hidden;display:flex;flex-direction:column;padding:10mm 12mm 12mm;page-break-after:always}
.hd{display:flex;justify-content:space-between;align-items:flex-end;padding-left:4mm;border-left:1mm solid #000}
.hd .br{font-size:8pt;font-weight:600;letter-spacing:1.1mm;line-height:1.6;color:#333;margin-bottom:1.6mm}
.hd h1{font-size:17pt;font-weight:600;line-height:1.35}.hd h2{font-size:10.5pt;font-weight:400;line-height:1.5;color:#222}
.hd .r{text-align:right;font-size:9.5pt;line-height:1.6}.hd .r b{display:inline-block;font-size:11pt;font-weight:600;border:.35mm solid #000;border-radius:5mm;padding:.3mm 4mm;margin-bottom:1mm}
.hd.mini{align-items:center;padding:.4mm 0 .4mm 3mm;border-left-width:.8mm;margin-bottom:3mm}
.hd.mini .t{font-size:10pt;font-weight:600}.hd.mini .t small{font-size:8pt;font-weight:600;letter-spacing:.9mm;color:#333;margin-right:2.5mm}
.hd.mini .r{font-size:9pt;color:#333}
.due{display:flex;align-items:stretch;margin:4mm 0 0;border:.35mm solid #000;border-radius:2.5mm;overflow:hidden;font-size:10pt;line-height:1.5}
.due .t{font-weight:600;padding:1.2mm 4.5mm;display:flex;align-items:center;gap:2mm;border-right:.35mm solid #000;white-space:nowrap}
.due .t i{display:inline-block;width:3.4mm;height:3.4mm;border:.35mm solid #000;border-radius:.6mm;position:relative}
.due .t i:before{content:"";position:absolute;left:0;right:0;top:.9mm;border-top:.35mm solid #000}
.due .d{flex:1;display:flex;align-items:center;justify-content:space-between;gap:3mm;padding:1.2mm 4.5mm}
.due .d b{font-size:11.5pt;font-weight:600;white-space:nowrap}.due .d span{font-size:8.8pt;color:#333;text-align:right}
.info{display:flex;align-items:flex-end;gap:3mm;font-size:10pt;margin:3.5mm 0 3.5mm;color:#222}.info span{white-space:nowrap}.info i{flex:1;border-bottom:.25mm dotted #000}
.cols{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:3mm}
.col{display:flex;flex-direction:column;gap:3mm;min-height:0;padding:0;overflow:visible}.col+.col{border:0}
.it{flex:1 1 auto;display:flex;flex-direction:column;border:.3mm solid #bbb;border-radius:3mm;padding:2.4mm 3.5mm 2mm 3mm;min-height:0}
.qq{display:flex;gap:2.5mm}
.qq .no{flex:none;font-size:13pt;font-weight:600;line-height:1.2;width:7mm;height:6.2mm;border-right:.3mm solid #000;margin-top:.3mm}
.qq .tx{flex:1;min-width:0}
.sp{flex:1;min-height:12mm;position:relative}
.sp:after{content:"แสดงวิธีคิด";position:absolute;left:9.5mm;top:1mm;font-size:7.5pt;color:#999}
.num{font-weight:600;white-space:nowrap}
.fig{text-align:center;margin:2mm 0 1mm}
.fig svg text{font-family:THSarabun,sans-serif !important;font-weight:600}
.fig svg,.fig img{filter:grayscale(1) contrast(1.05);max-width:100%;height:auto}
.math{white-space:nowrap;font-size:11pt;background:none;border:.3mm solid #000;border-radius:2.5mm;margin:2mm auto}
.math.stones{white-space:nowrap;font-family:DejaVu Sans,sans-serif;font-size:11pt;font-weight:400;word-spacing:0}
table.tb{font-size:9.5pt;margin:2mm auto}table.tb th{background:none;font-weight:600}
table.mt{font-size:12pt;margin:1.5mm auto}
.cond{border:.3mm solid #000;border-radius:2mm;padding:1mm 3mm;margin:1.5mm 0;line-height:1.5}
.fr{font-size:.9em}.fr i{font-weight:600}
.sign{display:flex;justify-content:space-between;font-size:9.5pt;margin-top:3mm;color:#222}.sign span{white-space:nowrap}.sign i{display:inline-block;width:26mm;border-bottom:.25mm dotted #000}
.ft{position:absolute;bottom:5mm;left:12mm;right:12mm;display:flex;justify-content:space-between;font-size:8pt;color:#555}
.nt{font-size:9.5pt;color:#222;margin:-1mm 0 2.5mm}
/* กระดาษคำตอบ */
.ag{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-flow:column;grid-template-rows:repeat(8,1fr);gap:0 10mm;margin-top:1mm}
.ar{display:flex;align-items:center;gap:4mm;border-bottom:.25mm dotted #999}
.ar .k{font-size:13pt;font-weight:600;width:8mm;text-align:right;border-right:.3mm solid #000;padding-right:2.5mm;line-height:1.3}
.ar .bx{width:34mm;height:10mm;border:.3mm solid #000;border-radius:2mm}
.ar .c{margin-left:auto;font-size:8pt;color:#888;display:flex;align-items:center;gap:1.5mm}.ar .c i{display:inline-block;width:6mm;height:6mm;border:.3mm solid #999;border-radius:1mm}
.score{display:flex;align-items:center;justify-content:flex-end;gap:3mm;font-size:10.5pt;font-weight:600}.score i{display:inline-block;width:20mm;height:9mm;border:.3mm solid #000;border-radius:2mm}
/* เฉลย */
.kl{flex:1;display:flex;flex-direction:column;justify-content:space-between;margin-top:2mm}
.kr{display:grid;grid-template-columns:7mm 16mm minmax(0,1fr);gap:3mm;align-items:center;border-bottom:.25mm solid #ccc;padding:1mm 0}
.kr .k{font-size:11.5pt;font-weight:600;text-align:right}
.kr .a{border:.3mm solid #c8102e;color:#c8102e;border-radius:1.5mm;text-align:center;font-weight:600;font-size:11.5pt;padding:.3mm 0}
.kr .s{font-size:8.8pt;line-height:1.5}.kr .s .tp{color:#666}.kr .s .st{white-space:nowrap}
.kr .fr{font-size:.85em}
'''
CSS2 = FONTS + EXAM_CSS + LAY

def card(n):
    it = Q[n - 1]
    q = numfmt(one_line_math(it['q']))
    body = q + (f'<div class="fig">{it["fig"]}</div>' if it['fig'] else '')
    return f'<div class="it" data-n="{n}"><div class="qq"><span class="no">{n}</span><div class="tx">{body}</div></div><div class="sp"></div></div>'

HD = lambda tag, sub: (f'<div class="hd"><div><div class="br">SIGMA JUNIOR CLASS</div><h1>ชุดฝึกทำเพื่อเสริมความเข้าใจ</h1>'
                       f'<h2>คณิตศาสตร์ ชั้นประถมศึกษาปีที่ 5 · โจทย์คล้ายข้อสอบ TEDET ปี 2564</h2></div><div class="r"><b>{tag}</b><br>{sub}</div></div>')
MINI = lambda p: f'<div class="hd mini"><div class="t"><small>SIGMA JUNIOR CLASS</small>ชุดฝึกทำเพื่อเสริมความเข้าใจ · {SETN}</div><div class="r">กำหนดส่ง {DUE}</div></div>'
DUEBOX = lambda note: f'<div class="due"><div class="t"><i></i>กำหนดส่ง</div><div class="d"><b>{DUE}</b><span>{note}</span></div></div>'
INFO = f'<div class="info"><span>ชื่อ-นามสกุล</span><i></i><span>โรงเรียน</span><i style="flex:.8"></i><span>คะแนน</span><i style="flex:.18"></i><span>/ {NQ}</span></div>'
SIGN = '<div class="sign"><span>วันที่ส่ง <i></i></span><span>ลงชื่อผู้ปกครอง <i></i></span><span>ผู้ตรวจ <i></i></span></div>'
FT = lambda p: f'<div class="ft"><span>Sigma Junior Class · ครูยาสมิน</span><span>หน้า {p}/{NPG}</span></div>'

pages = []
for p, (L, R) in enumerate(LAYOUT, 1):
    top = (HD('ชุดฝึกทำ', f'{SETN} · {NQ} ข้อ') + DUEBOX('แสดงวิธีคิดในกรอบทุกข้อ แล้วเขียนคำตอบในกระดาษคำตอบหน้าสุดท้าย') + INFO
           + '<div class="nt">หมายเหตุ: ทุกข้อเป็นแบบคำนวณหาคำตอบ คำตอบเป็นจำนวนนับไม่เกิน 3 หลัก</div>') if p == 1 else MINI(p)
    pages.append(f'<div class="pg">{top}<div class="cols"><div class="col">{"".join(map(card, L))}</div><div class="col">{"".join(map(card, R))}</div></div>{FT(p)}</div>')
rows = ''.join(f'<div class="ar"><span class="k">{n}</span><span class="bx"></span><span class="c">ครูตรวจ<i></i></span></div>' for n in range(1, NQ + 1))
rows += '<div class="ar" style="border:0"><div class="score" style="width:100%">คะแนนรวม <i></i> / 15</div></div>'
pages.append(f'<div class="pg">{HD("กระดาษคำตอบ", f"{SETN} · {NQ} ข้อ")}{DUEBOX("ส่งพร้อมหน้าที่แสดงวิธีคิด")}{INFO}<div class="ag">{rows}</div>{SIGN}{FT(4)}</div>')
assert len(pages) == NPG

def kstep(s): return ' · '.join(f'<span class="st">{numfmt(x)}</span>' for x in s.split(' · '))
krows = ''.join(f'<div class="kr"><span class="k">{n}</span><span class="a">{it["ans"]}</span><span class="s"><span class="tp">{it["topic"]} · ข้อจริง {it["src"]} — </span>{kstep(it["sol"])}</span></div>' for n, it in enumerate(Q, 1))
keypg = f'<div class="pg">{HD("เฉลย", f"{SETN} · สำหรับครู")}<div class="kl">{krows}</div><div class="ft"><span>Sigma Junior Class · ครูยาสมิน</span><span>เฉลย</span></div></div>'

JS = """<script>document.fonts.ready.then(()=>{document.querySelectorAll('.tx .math,.tx table').forEach(el=>{const pw=el.closest('.tx').clientWidth,w=el.getBoundingClientRect().width;if(w>pw)el.style.zoom=(pw/w*0.97).toFixed(3);});document.body.dataset.done=1;});</script>"""
W = lambda b: f'<!doctype html><meta charset=utf-8><title>ชุดฝึกทำ {SETN}</title><style>{CSS2}</style><body>{b}{JS}</body>'
open('practice_2.html', 'w', encoding='utf-8').write(W(''.join(pages)))
open('practice_2_key.html', 'w', encoding='utf-8').write(W(keypg))
print('ok')
