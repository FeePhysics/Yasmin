"""Answer sheet (กระดาษคำตอบ) - wave style, 2 A4 pages x 15 rows.
Usage: python3 answer_sheet.py "TEDET 2564 P.5" purple out.html
       python3 answer_sheet.py "TEDET 2564 P. 6" olive  out.html"""
import sys
TITLE = sys.argv[1] if len(sys.argv) > 1 else 'TEDET 2564 P.5'
THEME = sys.argv[2] if len(sys.argv) > 2 else 'purple'
OUT = sys.argv[3] if len(sys.argv) > 3 else 'answer_sheet.html'
# purple (original design colors) -> olive / mustard-yellow
OLIVE = {'#3B1A6E':'#2E3A12','#F5E8FA':'#F7F3DF','#B98AD6':'#A9B26A','#9B5FC0':'#5E6E2B',
         '#FBF1FD':'#FBF7E4','#EAD4F4':'#F6E7A6','#E3CDEF':'#E2E4C4','#F7E3F7':'#FBF1C7',
         '#E9B8E8':'#F2C230','#C99BE0':'#A9B45A','#8F5BBE':'#5E6E2B','#F6C6EC':'#F7DC78',
         '#9F68CC':'#7F8F3A','#7B45AC':'#3F4F1E','#E5CBF0':'#E2E2B8','#B57FD8':'#8A9A48',
         '#9A5BC4':'#5E6E2B'}
PER_PAGE = 15
TOTAL = 30

css = """
@font-face{font-family:Mali;font-weight:700;src:url(ff/mali-thai-700-normal.woff2);unicode-range:U+0E01-0E5B,U+200B-200D,U+25CC}
@font-face{font-family:Mali;font-weight:700;src:url(ff/mali-latin-700-normal.woff2);unicode-range:U+0000-00FF,U+2013-2014,U+2018-201F}
@font-face{font-family:Looped;font-weight:700;src:url(ff/noto-sans-thai-looped-thai-700-normal.woff2);unicode-range:U+0E01-0E5B,U+200B-200D,U+25CC}
@font-face{font-family:Looped;font-weight:700;src:url(ff/noto-sans-thai-looped-latin-700-normal.woff2);unicode-range:U+0000-00FF,U+2013-2014,U+2018-201F}
@page{size:210mm 297mm;margin:0}
*{box-sizing:border-box}
body{margin:0;font-family:Looped,Mali,sans-serif;color:#3B1A6E}
.pg{position:relative;width:210mm;height:297mm;overflow:hidden;background:#F5E8FA;page-break-after:always}
.pg:last-child{page-break-after:auto}
.sheet{position:absolute;inset:3.5mm;background:#FFFFFF;border:.7mm solid #B98AD6;overflow:hidden}
svg.deco{position:absolute;pointer-events:none}
.dots{position:absolute;right:6mm;top:5mm;display:flex;gap:2.2mm}
.dots i{width:5.6mm;height:5.6mm;border-radius:50%;display:block}
.hline{position:absolute;left:111mm;right:0;top:13.5mm;height:.7mm;background:#9B5FC0}
.title{position:absolute;right:6mm;top:16mm;font-weight:700;font-size:22pt;letter-spacing:.3mm;color:#3B1A6E}
.info{position:absolute;left:9mm;right:3.5mm;top:33mm;display:flex;gap:3mm}
.pill{height:14mm;border:.6mm solid #B98AD6;border-radius:7mm;background:#FBF1FD;display:flex;align-items:center;padding:0 5mm;font-weight:700;font-size:17pt;white-space:nowrap}
.pill .ln{flex:1;margin-left:3mm;height:7mm;border-bottom:.7mm dotted #3B1A6E}
.name{flex:1}
.cls{flex:0 0 37mm}
.rows{position:absolute;left:24mm;top:52mm;width:132mm}
.row{display:flex;align-items:flex-end;height:12.8mm}
.num{flex:0 0 15mm;height:11.5mm;border-radius:5.75mm;background:#EAD4F4;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:19pt;color:#3B1A6E;align-self:center}
.wl{flex:1;margin-left:7mm;height:8mm;position:relative;border-bottom:.6mm solid #E3CDEF}
.wl:after{content:"";position:absolute;left:2mm;right:2mm;bottom:1.3mm;border-bottom:.6mm dotted #3B1A6E}
"""

def top_wave():
    return '''<svg class="deco" style="left:0;top:0;width:115mm;height:45mm" viewBox="0 0 115 45" preserveAspectRatio="none">
<path d="M0 0H115C95 2 80 8 62 16C45 24 25 30 0 45Z" fill="#F7E3F7"/>
<path d="M0 0H100C82 3 66 9 50 15C33 21 18 25 0 34Z" fill="#E9B8E8"/>
<path d="M0 0H88C70 3 55 8 40 12C26 16 12 20 0 26Z" fill="#C99BE0"/>
<path d="M0 0H66C52 3 38 6 26 9C16 12 8 14 0 17Z" fill="#8F5BBE"/>
<path d="M0 25C14 17 30 11 46 6C60 2 74 0 90 0" fill="none" stroke="#fff" stroke-width="1.4"/>
</svg>'''

def bottom_wave():
    return '''<svg class="deco" style="right:0;bottom:0;width:150mm;height:62mm" viewBox="0 0 150 62" preserveAspectRatio="none">
<path d="M150 0V62H0C30 58 60 50 85 38C108 27 128 10 150 0Z" fill="#F6C6EC"/>
<path d="M150 8V62H18C48 56 78 46 100 34C120 23 136 14 150 8Z" fill="#C99BE0"/>
<path d="M150 22V62H50C78 55 102 46 120 37C132 31 141 26 150 22Z" fill="#9F68CC"/>
<path d="M150 38V62H88C108 57 125 51 138 45C143 42 147 40 150 38Z" fill="#7B45AC"/>
<path d="M14 61C46 54 76 44 98 32C118 21 134 11 150 5" fill="none" stroke="#fff" stroke-width="1.2"/>
</svg>
<svg class="deco" style="left:4mm;bottom:14mm;width:62mm;height:30mm" viewBox="0 0 62 30">'''+''.join(
        f'<circle cx="{3+c*5.2+(r%2)*2.6}" cy="{3+r*5.2}" r="1.15" fill="#E5CBF0" opacity="{max(.15,1-c*.09-r*.03):.2f}"/>'
        for r in range(6) for c in range(12) if c < 12-r*0.6) + '''</svg>
<svg class="deco" style="left:6mm;bottom:5mm;width:50mm;height:12mm" viewBox="0 0 50 12">
<circle cx="6" cy="6" r="5.6" fill="#B57FD8"/><circle cx="19" cy="6" r="4.4" fill="#9A5BC4"/>
<circle cx="30" cy="6" r="4.2" fill="#C99BE0"/><circle cx="41" cy="6" r="4" fill="#F6C6EC"/></svg>'''

pages = []
npages = TOTAL // PER_PAGE
for pi in range(npages):
    rows = ''.join(f'<div class="row"><span class="num">{n}.</span><span class="wl"></span></div>'
                   for n in range(pi*PER_PAGE+1, (pi+1)*PER_PAGE+1))
    pages.append(f'''<section class="pg"><div class="sheet">{top_wave()}{bottom_wave()}
<div class="dots"><i style="background:#F7E3F7"></i><i style="background:#C99BE0"></i><i style="background:#9A5BC4"></i><i style="background:#8F5BBE;transform:scale(1.15)"></i></div>
<div class="hline"></div><div class="title">{TITLE} {pi+1}/{npages}</div>
<div class="info"><div class="pill name">ชื่อ - นามสกุล<span class="ln"></span></div><div class="pill cls">ชั้น<span class="ln"></span></div></div>
<div class="rows">{rows}</div></div></section>''')

doc = f'<!doctype html><html lang="th"><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(pages)}</body></html>'
if THEME == 'olive':
    for a, b in OLIVE.items(): doc = doc.replace(a, b)
open(OUT, 'w').write(doc)
