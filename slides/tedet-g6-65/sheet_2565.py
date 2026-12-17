# กระดาษคำตอบ TEDET 2565 ป.6 · 2 หน้า หน้าละ 15 ข้อ (ลายเดียวกับกระดาษคำตอบ 2564 ของครู)
DK, OL, LO, YE, PY, CR = '#4f6224', '#6f8530', '#a9b65c', '#f2c12e', '#f7e9ad', '#f8f3e1'
FF = '../tedet-g6-64/ff/'
CSS = f"""
@font-face{{font-family:L;font-weight:700;src:url({FF}noto-sans-thai-looped-thai-700-normal.woff2)}}
@font-face{{font-family:L;font-weight:700;src:url({FF}noto-sans-thai-looped-latin-700-normal.woff2);unicode-range:U+0000-00FF}}
@font-face{{font-family:L;font-weight:600;src:url({FF}noto-sans-thai-looped-thai-600-normal.woff2)}}
@page{{size:A4;margin:0}}*{{box-sizing:border-box;margin:0}}
body{{font-family:L,sans-serif;font-weight:700;color:#3d4a1c;background:#fff}}
.pg{{width:210mm;height:297mm;position:relative;overflow:hidden;background:{CR};page-break-after:always}}
.in{{position:absolute;inset:3mm;background:#fff;border:.5mm solid {LO}}}
svg.bg{{position:absolute;inset:0;width:100%;height:100%}}
.ttl{{position:absolute;right:12mm;top:21mm;font-size:21pt;letter-spacing:.5pt;color:{DK}}}
.rule{{position:absolute;right:9mm;top:15.5mm;width:110mm;border-top:.6mm solid {DK}}}
.who{{position:absolute;left:10mm;right:10mm;top:36mm;display:flex;gap:4mm}}
.pill{{border:.5mm solid {LO};border-radius:7mm;height:12mm;display:flex;align-items:center;padding:0 5mm;font-size:13pt;gap:2mm}}
.pill i{{flex:1;border-bottom:.45mm dotted #555;height:5.5mm}}
.rows{{position:absolute;left:24mm;top:56mm;width:122mm}}
.r{{display:flex;align-items:center;height:12.4mm;gap:6mm}}
.n{{width:15mm;height:10mm;border-radius:5mm;background:{PY};display:flex;align-items:center;justify-content:center;font-size:14pt;color:{DK}}}
.l{{flex:1;height:7mm;border-bottom:.45mm dotted #333;box-shadow:0 1.2mm 0 -0.6mm {LO}}}
"""
def deco():
    s = f'<svg class="bg" viewBox="0 0 210 297" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">'
    # มุมซ้ายบน
    s += f'<path d="M3,3 H100 C70,6 40,12 3,30 Z" fill="{PY}"/>'
    s += f'<path d="M3,3 H88 C60,6 35,11 3,25 Z" fill="{YE}"/>'
    s += f'<path d="M3,3 H72 C50,5 28,10 3,20 Z" fill="{LO}"/>'
    s += f'<path d="M3,3 H58 C40,4 22,8 3,15 Z" fill="{DK}"/>'
    s += f'<path d="M3,21.5 C30,10 60,6 95,4" stroke="#fff" stroke-width="1.2" fill="none"/>'
    # จุดมุมขวาบน
    for i, c in enumerate((PY, LO, OL, DK)): s += f'<circle cx="{171 + i * 8}" cy="11" r="2.8" fill="{c}"/>'
    # มุมขวาล่าง
    s += f'<path d="M55,294 C110,285 160,268 207,226 V294 Z" fill="{PY}"/>'
    s += f'<path d="M70,294 C120,284 165,268 207,236 V294 Z" fill="{YE}" opacity=".85"/>'
    s += f'<path d="M80,294 C125,286 170,272 207,246 V294 Z" fill="{LO}"/>'
    s += f'<path d="M110,294 C150,287 180,276 207,262 V294 Z" fill="{OL}"/>'
    s += f'<path d="M150,294 C175,289 192,282 207,275 V294 Z" fill="{DK}"/>'
    s += f'<path d="M62,292 C115,282 162,266 207,234" stroke="#fff" stroke-width="1" fill="none"/>'
    # จุดมุมซ้ายล่าง
    for r in range(5):
        for c in range(11 - r):
            s += f'<circle cx="{11 + c * 4.2}" cy="{249 + r * 4.6}" r=".95" fill="{LO}" opacity="{.55 - c * .04:.2f}"/>'
    for x, r_, c in ((16, 3.6, OL), (26, 3, DK), (35, 3, LO), (44, 3, YE)): s += f'<circle cx="{x}" cy="279" r="{r_}" fill="{c}"/>'
    return s + '</svg>'
def page(k):
    rows = ''.join(f'<div class="r"><div class="n">{n}.</div><div class="l"></div></div>' for n in range(15 * k - 14, 15 * k + 1))
    return (f'<div class="pg"><div class="in"></div>{deco()}<div class="rule"></div><div class="ttl">TEDET 2565 P. 6 {k}/2</div>'
            f'<div class="who"><div class="pill" style="flex:1">ชื่อ - นามสกุล <i></i></div><div class="pill" style="width:30mm">ชั้น <i></i></div></div>'
            f'<div class="rows">{rows}</div></div>')
open('sheet_2565.html', 'w', encoding='utf-8').write(f'<!doctype html><meta charset=utf-8><title>กระดาษคำตอบ TEDET 2565 ป.6</title><style>{CSS}</style><body>{page(1)}{page(2)}</body>')
print('ok')
