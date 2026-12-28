# กระดาษคำตอบ ทดสอบหลังติว ป.5 ชุดที่ 1 · A4 1 แผ่น ตัดได้ 2 ชุด (บน/ล่าง) · แบบขาวดำ
N, MC = 14, {1, 9}
CIRC = '①②③④⑤'
CSS = """
@font-face{font-family:TS;src:url(ff/THSarabunNew-webfont.woff)}
@font-face{font-family:TS;font-weight:700;src:url(ff/THSarabunNew_bold-webfont.woff)}
@page{size:A4;margin:0}*{box-sizing:border-box;margin:0}
body{font-family:TS,sans-serif;color:#111;line-height:1.1}
.pg{width:210mm;height:297mm;position:relative}
.half{position:absolute;left:10mm;right:10mm;height:136mm;border:.6mm solid #222;padding:4.5mm 6mm}
.h1{top:6mm}.h2{top:155mm}
.cut{position:absolute;top:148.5mm;left:0;right:0;border-top:.4mm dashed #777}
.cut span{position:absolute;left:6mm;top:-3.4mm;background:#fff;padding:0 1.5mm;font-size:13pt;color:#555}
.hd{display:flex;align-items:center;border:.5mm solid #222;padding:1.6mm 4mm;gap:4mm}
.hd .t{flex:1}.hd h1{font-size:21pt;line-height:1.15}.hd p{font-size:13pt;color:#333}
.hd .sh{border-left:.35mm solid #222;padding-left:4mm;text-align:center;font-size:12pt;line-height:1}
.hd .sh b{display:block;font-size:17pt}
table{border-collapse:collapse;width:100%}
.info{margin-top:2.5mm}.info td{border:.35mm solid #222;height:8mm;padding:0 3mm;font-size:14pt}
.info td.k{background:#eee;font-weight:700;width:28mm;white-space:nowrap}
.ans{margin-top:3mm;display:grid;grid-template-columns:1fr 1fr;grid-auto-flow:column;grid-template-rows:repeat(8,8.4mm);gap:1.5mm 6mm}
.r{display:flex;align-items:stretch;border:.35mm solid #222}
.r .n{width:13mm;background:#eee;font-weight:700;font-size:15pt;display:flex;align-items:center;justify-content:center;border-right:.35mm solid #222}
.r .a{flex:1;display:flex;align-items:center;padding-left:3mm;font-size:17pt;letter-spacing:2mm;color:#333}
.r .c{width:14mm;border-left:.35mm solid #222}
.lab{font-size:10.5pt;color:#555;display:flex;justify-content:space-between;margin-top:2mm;white-space:nowrap}
.sc{grid-column:2;grid-row:8;display:flex;border:.5mm solid #222;align-self:stretch}
.sc span{border-right:.5mm solid #222;font-weight:700;font-size:15pt;padding:0 4mm;display:flex;align-items:center}
.sc i{flex:1;font-style:normal;font-size:16pt;display:flex;align-items:center;justify-content:flex-end;padding-right:4mm}
.ft{position:absolute;bottom:3mm;right:6mm;font-size:10.5pt;color:#777}
"""
def half(cls):
    rows = ''.join(f'<div class="r" style="grid-column:{1 if k <= 7 else 2};grid-row:{(k - 1) % 7 + 1}"><span class="n">{k}</span><span class="a">{CIRC if k in MC else ""}</span><span class="c"></span></div>' for k in range(1, N + 1))
    return f'''<div class="half {cls}">
<div class="hd"><div class="t"><h1>กระดาษคำตอบ · ทดสอบหลังติว ชุดที่ 1</h1><p>วิชาคณิตศาสตร์ ชั้นประถมศึกษาปีที่ 5 · ข้อสอบคล้าย TEDET ปี 2564</p></div><div class="sh">จำนวน<b>{N} ข้อ</b></div></div>
<table class="info"><tr><td class="k">ชื่อ - นามสกุล</td><td colspan="3"></td></tr><tr><td class="k">ชั้น</td><td></td><td class="k" style="width:20mm">เลขที่</td><td style="width:34mm"></td></tr></table>
<div class="ans">{rows}<div class="sc"><span>คะแนน</span><i>/ {N}</i></div></div>
<div class="lab"><span>ข้อ 1 และ 9 วงกลมหมายเลขที่ถูกต้อง · ข้ออื่นเขียนคำตอบเป็นตัวเลข</span><span>ช่องขวาสุดสำหรับครูตรวจ · Sigma Junior Class</span></div>
</div>'''
html = f'<!doctype html><meta charset=utf-8><title>กระดาษคำตอบ ป.5 ชุดที่ 1</title><style>{CSS}</style><body><div class="pg">{half("h1")}<div class="cut"><span>✂ ตัดตามเส้นประ</span></div>{half("h2")}</div></body>'
open('sheet_half_p5_1.html', 'w', encoding='utf-8').write(html); print('ok')
