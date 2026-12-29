# ชุดฝึกทำ ชุดที่ 2 · ป.5 (ข้อเสมือนของ TEDET 2564 ข้อ 16–30) · จัดหน้าแบบการบ้านรูปแบบ B
# โจทย์ คำตอบ และวิธีคิด มาจาก post_t5_2.py (คำนวณและ assert ไว้แล้ว) · ไฟล์นี้จัดหน้าอย่างเดียว
import re
_s = open('post_t5_2.py', encoding='utf-8').read()
exec(_s[:_s.index('# ---------------- จัดหน้า')])
EXAM_CSS = CSS
assert len(Q) == 15

# ---------- จัดรูปแบบโจทย์ให้เหมือนต้นฉบับ (ตัวเลข/คำตอบเดิม) · @@FIG@@ = ตำแหน่งรูปในโจทย์ ----------
import figs_ted as fg, mock_t5
FIGTOK = '@@FIG@@'
def mul_table(rows, x_row=1, lines=(1, 3)):
    tr = ''
    for r, row in enumerate(rows):
        tds = ''.join(f'<td>{"<b></b>" if v == "#" else v}</td>' for v in row)
        tr += f'<tr class="{"ln" if r in lines else ""}">{tds}<td class="x">{"×" if r == x_row else ""}</td></tr>'
    return f'<table class="mul">{tr}</table>'
MUL = [['', '', '5', '7', '#'], ['', '', '', '#', '6'], ['', '#', '#', '#', '6'], ['', '2', '#', '#', '4'], ['2', '#', '#', '9', '6']]
# ตรวจว่าตารางเดิมเป็นชุดเดียวกัน (เลขเดิม ช่องเติมเดิม)
_cells = re.findall(r"<td class='(fill|)'>(#|\d?)</td>", Q[2]['q'])
assert [('#' if c == 'fill' else v) for c, v in _cells] == [v for r in MUL for v in r]
Q[2]['q'] = ('จากการคูณกันของจำนวนสามหลักกับจำนวนสองหลักต่อไปนี้ โดยเลขโดดที่เติมลงใน □ ไม่จำเป็นต้องเป็นเลขโดดเดียวกัน'
             + mul_table(MUL) + 'จงหาว่าผลบวกของเลขโดดทั้งเก้าตัวที่เติมลงใน □ แล้วทำให้การคูณข้างต้นเป็นจริง เท่ากับเท่าใด')
Q[3]['q'] = ('รูปหลายเหลี่ยมที่มีด้านทุกด้านยาวเท่ากันสองรูป ซึ่ง'
             "<div class='cond'>• ด้านแต่ละด้านของทั้งสองรูปยาวเท่ากัน<br>• จำนวนจุดยอดต่างกัน 5 จุด<br>• ความยาวรอบรูปเป็น 30 เซนติเมตร และ 55 เซนติเมตร</div>"
             'จงหาผลบวกของจำนวนด้านของรูปหลายเหลี่ยมทั้งสองรูปนี้')
assert '●●●●● − ①②③④⑤ = ○●○●○' in Q[5]['q']
ST = [('○○○○○', 0), ('○○○○●', 1), ('○○○●○', 2), ('○○○●●', 3), ('○○●○○', 4)]
Q[5]['q'] = ('การวางเม็ดหมากล้อมสีดำ (●) และเม็ดหมากล้อมสีขาว (○) แทนจำนวนแบบหนึ่ง เป็นดังนี้'
             '<div class="stl">' + ''.join(f'<div><span>{a}</span>แทน {v}</div>' for a, v in ST[:3]) + ''.join(f'<div><span>{a}</span>แทน {v}</div>' for a, v in ST[3:])
             + '<div><span>&nbsp;&nbsp;&nbsp;⋮</span>&nbsp;</div><div><span>●●●●●</span>แทน 31</div></div>'
             'เมื่อวางเม็ดหมากล้อมสีดำและสีขาวทับบนหมายเลขแสดงตำแหน่ง ①②③④⑤ แล้วทำให้ประโยคสัญลักษณ์ต่อไปนี้เป็นจริง'
             "<div class='math stones'>●●●●● − ①②③④⑤ = ○●○●○</div>"
             'จงหาผลคูณของหมายเลขแสดงตำแหน่งทั้งหมดที่วางด้วยเม็ดหมากล้อมสีดำ')
Q[6]['q'] = ('สร้างรูปเรขาคณิตโดยการเรียงรูปสี่เหลี่ยมจัตุรัสต่อกันโดยไม่มีส่วนที่ซ้อนทับกัน ตามแบบรูปแบบหนึ่งดังนี้' + FIGTOK
             + 'ถ้ารูปที่ 8 ในแบบรูปนี้มีความยาวรอบรูปเป็น 384 เซนติเมตร จงหาว่ารูปสี่เหลี่ยมจัตุรัสที่นำมาเรียงต่อกันตามแบบรูปนี้มีด้านยาวด้านละกี่เซนติเมตร')
Q[7]['q'] = ('เขียนจำนวนนับตั้งแต่ 1 ถึง 400 ลงในตาราง ตามแบบรูปแบบหนึ่งดังนี้' + FIGTOK
             + 'ตัวอย่างการอ่านจำนวนจากตาราง เช่น<div class="ex">จำนวนในแถวที่ 1 หลักที่ 2 คือ 4<br>จำนวนในแถวที่ 2 หลักที่ 3 คือ 8<br>จำนวนในแถวที่ 3 หลักที่ 3 คือ 7</div>'
             'จงหาว่าจำนวนในแถวที่ 14 หลักที่ 11 คือจำนวนใด')
Q[9]['q'] = Q[9]['q'].replace('<th>ตัวที่</th>', '<th>ตัวที่</th>').replace('<th>เศษส่วน</th>', '<th>เศษส่วน<br>ในแบบรูป</th>').replace("class='tb'", "class='tb fx'")
Q[9]['q'] = Q[9]['q'].replace('จงหาว่าเศษส่วนในแบบรูปตัวแรกที่มีค่ามากกว่า 1 เป็นตัวที่เท่าใด', 'จงหาว่าเศษส่วนในแบบรูปตัวแรกที่มีค่ามากกว่า 1 เป็นตัวที่เท่าใดในแบบรูปนี้')
assert 'ในแบบรูป</th>' in Q[9]['q']
Q[10]['q'] = ('แผนภูมิแท่งแสดงผลการสำรวจผลไม้ที่ชอบของนักเรียน 30 คน โดยให้นักเรียนแต่ละคนเลือกผลไม้เพียง 1 ชนิดเท่านั้น แต่ยังใส่ข้อมูลไม่สมบูรณ์' + FIGTOK
              + "และมีข้อมูลเพิ่มเติม ดังนี้<div class='cond'>• นักเรียนที่ชอบองุ่นมากกว่านักเรียนที่ชอบกล้วยอยู่ 1 คน<br>• นักเรียนที่ชอบมะม่วงมากกว่านักเรียนที่ชอบแอปเปิล<br>• นักเรียนที่ชอบส้มมากกว่านักเรียนที่ชอบมะม่วง</div>"
              'จงหาว่าเมื่อเติมข้อมูลในแผนภูมิแท่งให้สมบูรณ์ จะมีแผนภูมิแท่งที่แตกต่างกันทั้งหมดกี่แบบ')
def dot_box(R_, C_, g=30, r=3.6, P=22):
    w, h = 2 * P + (C_ - 1) * g, 2 * P + (R_ - 1) * g
    b = f'<rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="12" fill="#fff" stroke="#222" stroke-width="1.8"/>'
    b += ''.join(f'<circle cx="{P + x * g}" cy="{P + y * g}" r="{r}" fill="#111"/>' for y in range(R_) for x in range(C_))
    return f'<svg style="width:{w * .22:.0f}mm" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">{b}</svg>'
Q[11]['q'] = ('กระดานจุดที่มีจุดทั้งหมด 18 จุด ซึ่งจุดแต่ละจุดที่อยู่ติดกันในแนวตั้งและแนวนอนมีระยะห่างเท่ากัน ดังรูป' + FIGTOK
              + 'ถ้าสร้างรูปสี่เหลี่ยมจัตุรัสโดยใช้จุดบนกระดานจุด 4 จุด เป็นจุดยอด จงหาว่าสามารถสร้างรูปสี่เหลี่ยมจัตุรัสขนาดต่าง ๆ ได้ทั้งหมดกี่รูป')
Q[11]['fig'] = dot_box(3, 6)
Q[12]['q'] = ('ในการแข่งขันบาสเกตบอลฤดูกาลหนึ่ง นักบาสเกตบอลคนหนึ่งทำคะแนนในการแข่งขันนัดที่ 6 นัดที่ 7 นัดที่ 8 และนัดที่ 9 ได้ 22 คะแนน 16 คะแนน 13 คะแนน และ 21 คะแนน ตามลำดับ '
              'และนักบาสเกตบอลคนนี้ทำคะแนนเฉลี่ยจากการแข่งขันนัดที่ 6 ถึงนัดที่ 9 ได้มากกว่าคะแนนเฉลี่ยจากการแข่งขันห้านัดแรก'
              '<div class="pp">ถ้าหลังจบการแข่งขันนัดที่ 10 นักบาสเกตบอลคนนี้ทำคะแนนเฉลี่ยจากการแข่งขันทั้งหมดได้มากกว่า 19 คะแนน</div>'
              '<div class="pp">จงหาว่าในการแข่งขันนัดที่ 10 นักบาสเกตบอลคนนี้ทำคะแนนได้อย่างน้อยกี่คะแนน</div>'
              '<div class="pp it2">(คะแนนที่นักบาสเกตบอลทำได้ในแต่ละนัดเป็นจำนวนเต็ม)</div>')
Q[13]['q'] = Q[13]['q'].replace("<div class='math'>", "<div class='math seq'>").replace('จงหาว่า <span class="fr">', 'จงหาว่า <span class="fr big">')
assert 'math seq' in Q[13]['q'] and 'fr big' in Q[13]['q']
_pb, _pw, _ph = mock_t5.tpieces()
Q[14]['q'] = ('เขียนจำนวนนับตั้งแต่ 1 ถึง 100 เป็นแถว แถวละ 9 จำนวน เรียงกันตามลำดับ แล้วใช้ชิ้นส่วนรูปตัว T ปิดทับจำนวนสี่จำนวนในตาราง ดังรูป' + FIGTOK
              + '<div class="pp">จะได้ว่า ผลบวกของจำนวนสี่จำนวนที่ถูกปิดทับ เท่ากับ 2 + 10 + 11 + 12 = 35 และจำนวนที่ถูกปิดทับด้วยส่วนที่มีลวดลายคือ 2</div>'
              '<div class="pp">ถ้าการใช้ชิ้นส่วนนี้ปิดทับจำนวนในตารางสามารถวางชิ้นส่วนได้สี่แบบ ดังนี้</div>' + '@@FIG2@@'
              + 'จงหาจำนวนที่ถูกปิดทับด้วยส่วนที่มีลวดลาย เมื่อผลบวกของจำนวนสี่จำนวนที่ถูกปิดทับด้วยชิ้นส่วนนี้ เท่ากับ 139')
assert 2 + 10 + 11 + 12 == 35 and 11 - 9 == 2      # 2 อยู่เหนือ 11 พอดี (แถวละ 9)
Q[14]['fig'] = size_fig(fg.number_grid(9, 3, piece=[2, 10, 11, 12], hatch=2))
_g = Q[14]['fig']; assert _g.count(f'fill="{fg.YL}"') == 1
Q[14]['fig'] = _g.replace(f'fill="{fg.YL}"', 'fill="url(#hz3)"').replace('xmlns="http://www.w3.org/2000/svg">', 'xmlns="http://www.w3.org/2000/svg"><defs><pattern id="hz3" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="7" height="7" fill="#ddd"/><line x1="0" y1="0" x2="0" y2="7" stroke="#333" stroke-width="2.6"/></pattern></defs>', 1)
def pieces_row(u=26):
    shapes = [([(0, 1), (1, 0), (1, 1), (1, 2)], (0, 1)), ([(0, 1), (1, 1), (2, 1), (1, 0)], (1, 0)),
              ([(0, 0), (0, 1), (0, 2), (1, 1)], (1, 1)), ([(0, 0), (1, 0), (2, 0), (1, 1)], (1, 1))]
    d = '<defs><pattern id="hz2" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#ddd"/><line x1="0" y1="0" x2="0" y2="8" stroke="#333" stroke-width="3"/></pattern></defs>'
    for k, (cells, head) in enumerate(shapes):
        ox, oy = 8 + k * 106, 6 + (0 if len({c for _, c in cells}) == 3 else 0)
        for (r, c) in cells:
            d += f'<rect x="{ox + c * u}" y="{oy + r * u}" width="{u}" height="{u}" fill="{"url(#hz2)" if (r, c) == head else "#fff"}" stroke="#111" stroke-width="2.5"/>'
    return f'<svg style="width:66mm" viewBox="0 0 {8 + 4 * 106 - 20} {6 + 3 * u + 6}" xmlns="http://www.w3.org/2000/svg">{d}</svg>'
Q[14]['fig2'] = pieces_row()
import re as _re
def _w(f, mm): return _re.sub(r'style="width:[\d.]+mm"', f'style="width:{mm}mm"', f, count=1)
Q[6]['fig'] = _w(Q[6]['fig'], 60); Q[7]['fig'] = _w(Q[7]['fig'], 58); Q[10]['fig'] = _w(Q[10]['fig'], 56); Q[14]['fig'] = _w(Q[14]['fig'], 60)

DUE = 'วันจันทร์ที่ 4 มกราคม 2570'
import datetime; assert datetime.date(2027, 1, 4).weekday() == 0          # วันจันทร์จริง
SETN = 'ชุดที่ 2'; NQ = len(Q); NPG = 4
# ข้อในแต่ละหน้า (คอลัมน์ซ้าย, คอลัมน์ขวา) เรียงเลขข้อจากบนลงล่าง ซ้ายก่อนขวา
LAYOUT = [([1, 2, 3], [4, 5, 6]), ([7, 8], [9, 10, 11]), ([12, 13], [14, 15])]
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
table.mul{border-collapse:collapse;margin:2mm auto;font-size:13pt;font-weight:600;line-height:1}
.mul td{width:8mm;height:8.6mm;text-align:center;vertical-align:middle;padding:0}
.mul td b{display:inline-block;width:6.4mm;height:6.4mm;border:.4mm solid #222;border-radius:1mm;vertical-align:middle}
.mul tr.ln td:not(.x){border-bottom:.45mm solid #000}.mul td.x{width:7mm;font-size:14pt;font-weight:400}
.cond{line-height:1.6}
.stl{margin:1mm auto 1.5mm;width:max-content;display:grid;grid-template-rows:repeat(4,auto);grid-auto-flow:column;column-gap:6mm}.stl div{display:flex;align-items:center;gap:2mm;line-height:1.55}
.stl span{font-family:DejaVu Sans,sans-serif;font-size:10.5pt;letter-spacing:.2mm}.stl .dots{justify-content:center;width:22mm;font-weight:600}
.ex{margin:.5mm 0 1.5mm 6mm;line-height:1.6}
.pp{margin-top:1mm}.it2{font-style:italic;color:#333}
table.tb.fx th{background:#e3e3e3 !important;font-weight:600;line-height:1.35}table.tb.fx .fr{font-size:1.05em}
.math.seq{white-space:normal !important;font-size:12pt;line-height:2.3;text-align:center;padding:.5mm 3mm;display:block;width:auto}
.math.seq .fr{font-size:1em}.fr.big{font-size:1.1em}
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
    fd = f'<div class="fig">{it["fig"]}</div>' if it['fig'] else ''
    body = q.replace(FIGTOK, fd) if FIGTOK in q else q + fd
    if '@@FIG2@@' in body: body = body.replace('@@FIG2@@', f'<div class="fig">{it["fig2"]}</div>')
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
