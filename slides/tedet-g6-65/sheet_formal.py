# กระดาษคำตอบ (แบบทางการ) TEDET 2565 ป.6 · 2 หน้า หน้าละ 15 ข้อ
DK, OL, LO, GD, PL = '#3f4f1c', '#5f7428', '#c9d29a', '#c9a227', '#f6f7ee'
FF = 'ff/'
CSS = f"""
@font-face{{font-family:THSarabun;src:url({FF}THSarabunNew-webfont.woff)}}
@font-face{{font-family:THSarabun;font-weight:700;src:url({FF}THSarabunNew_bold-webfont.woff)}}
@page{{size:A4;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:THSarabun,sans-serif;line-height:1.1;color:#1d2410}}
.pg{{width:210mm;height:297mm;position:relative;padding:10.5mm 14mm 0;page-break-after:always;background:#fff}}
.frame{{position:absolute;inset:6mm;border:.7mm solid {DK};outline:.3mm solid {DK};outline-offset:-1.6mm;pointer-events:none}}
.hd{{background:{DK};color:#fff;border-radius:1.5mm;padding:3mm 6mm 2.6mm;display:flex;align-items:center;gap:5mm;position:relative}}
.hd .badge{{width:17mm;height:17mm;border-radius:50%;border:.6mm solid {GD};display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:.9;flex:none}}
.hd .badge b{{font-size:13pt;letter-spacing:.3pt}}.hd .badge small{{font-size:10.5pt;color:#f1e3a8}}
.hd .t{{flex:1}}.hd h1{{font-size:23pt;white-space:nowrap;line-height:1.05;letter-spacing:.5pt}}
.hd p{{font-size:13pt;white-space:nowrap;line-height:1.15;color:#e9eed6}}
.hd .sh{{flex:none;text-align:center;border-left:.3mm solid #8a9a5c;padding-left:5mm;line-height:1}}
.hd .sh small{{font-size:12pt;color:#e9eed6;display:block}}.hd .sh b{{font-size:24pt;color:#f1d77a}}
.gold{{height:1mm;background:{GD};margin:1.2mm 0 4mm;border-radius:.5mm}}
table{{border-collapse:collapse;width:100%}}
.info td{{border:.35mm solid {DK};height:9.5mm;padding:0 3mm;font-size:14.5pt;vertical-align:middle}}
.info td.k{{background:{PL};font-weight:700;width:30mm;white-space:nowrap}}
.note{{margin:3mm 0;font-size:13.5pt;line-height:1.2;border-left:1.2mm solid {GD};background:{PL};padding:1.6mm 4mm}}
.note b{{color:{DK}}}
.ans th{{background:{DK};color:#fff;font-size:15pt;height:8.5mm;border:.35mm solid {DK}}}
.ans td{{border:.35mm solid {DK};height:10.4mm;line-height:1;font-size:16pt}}
.ans td.n{{width:20mm;text-align:center;font-weight:700;background:{PL};font-size:17pt}}
.ans td.c{{width:22mm}}
.ans tr:nth-child(odd) td.a{{background:#fcfcf8}}
.ft{{display:flex;gap:5mm;margin-top:4mm;height:10mm;align-items:stretch}}
.sc{{border:.35mm solid {DK};display:flex;align-items:center;font-size:15pt;font-weight:700}}
.sc span{{background:{DK};color:#fff;padding:0 4mm;height:100%;display:flex;align-items:center}}
.sc i{{width:24mm;text-align:right;padding-right:3mm;font-style:normal;font-weight:400}}
.sg{{flex:1;font-size:14.5pt;display:flex;align-items:flex-end;justify-content:flex-end;gap:2mm}}
.sg u{{display:inline-block;width:52mm;border-bottom:.3mm dotted #333;text-decoration:none}}
.brand{{position:absolute;bottom:8.3mm;left:0;right:0;text-align:center;font-size:11pt;color:#7a8460;letter-spacing:.6pt}}
"""
def page(k):
    a, b = 15 * k - 14, 15 * k
    rows = ''.join(f'<tr><td class="n">{n}</td><td class="a"></td><td class="c"></td></tr>' for n in range(a, b + 1))
    return f'''<div class="pg"><div class="frame"></div>
<div class="hd"><div class="badge"><b>TEDET</b><small>2565</small></div>
<div class="t"><h1>กระดาษคำตอบ วิชาคณิตศาสตร์</h1><p>แบบทดสอบแนว TEDET ปีการศึกษา 2565 · ชั้นประถมศึกษาปีที่ 6</p></div>
<div class="sh"><small>แผ่นที่</small><b>{k}/2</b></div></div><div class="gold"></div>
<table class="info"><tr><td class="k">ชื่อ - นามสกุล</td><td colspan="3"></td></tr>
<tr><td class="k">ชั้น</td><td></td><td class="k" style="width:22mm">เลขที่</td><td style="width:40mm"></td></tr>
<tr><td class="k">โรงเรียน</td><td colspan="3"></td></tr></table>
<div class="note"><b>คำชี้แจง</b> เขียนคำตอบให้ชัดเจนในช่อง “คำตอบ”<br>• ข้อที่มีตัวเลือก ให้ตอบหมายเลข 1 – 5<br>• ข้อที่ต้องคำนวณ คำตอบเป็นจำนวนนับไม่เกิน 3 หลัก</div>
<table class="ans"><tr><th>ข้อ</th><th>คำตอบ</th><th>ตรวจ</th></tr>{rows}</table>
<div class="ft"><div class="sc"><span>คะแนนแผ่นที่ {k}</span><i>/ 15</i></div>
<div class="sg">ผู้ตรวจ <u></u></div></div>
<div class="brand">Math by T'Yasmin</div></div>'''
open('sheet_formal.html', 'w', encoding='utf-8').write(f'<!doctype html><meta charset=utf-8><title>กระดาษคำตอบ TEDET 2565 ป.6</title><style>{CSS}</style><body>{page(1)}{page(2)}</body>')
print('ok')
