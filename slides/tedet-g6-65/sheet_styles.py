# ตัวอย่างกระดาษคำตอบหลายแบบ ให้ครูเลือก (ใช้โครงจาก sheet_formal.py แล้วเปลี่ยนสี/สไตล์)
import re
src = open('sheet_formal.py', encoding='utf-8').read()
src = src[:src.index("open('sheet_formal.html'")]
THEMES = {
 'A': dict(name='แบบ A · น้ำเงินกรมท่า-ทอง', DK='#1f3864', OL='#2e5090', LO='#b4c3e0', GD='#c9a227', PL='#eef2fa', extra=''),
 'B': dict(name='แบบ B · ขาวดำเรียบ (แบบสนามสอบ)', DK='#222222', OL='#444444', LO='#bbbbbb', GD='#222222', PL='#f1f1f1',
           extra=""".hd{{background:#fff;color:#111;border:.6mm solid #222;border-radius:0}}.hd p,.hd .sh small{{color:#333}}.hd .sh b{{color:#111}}
.hd .badge{{border-color:#222}}.hd .badge small{{color:#333}}.hd .sh{{border-left-color:#222}}.gold{{height:.4mm}}
.ans th{{background:#e6e6e6;color:#111}}.sc span{{background:#e6e6e6;color:#111}}.frame{{outline:none}}.note{{border-left-color:#222}}.ans tr:nth-child(odd) td.a{{background:#f6f6f6}}.brand{{color:#777}}"""),
 'C': dict(name='แบบ C · สีพาสเทล ฟอนต์ Mali (น่ารัก สดใส)', DK='#3a5a8c', OL='#6c8ebf', LO='#cfe0f5', GD='#f4a6b8', PL='#fff6e5',
           extra="""@font-face{{font-family:Mali;font-weight:600;src:url(ff/mali-thai-600-normal.woff2)}}
@font-face{{font-family:Mali;font-weight:600;src:url(ff/mali-latin-600-normal.woff2);unicode-range:U+0000-00FF}}
@font-face{{font-family:Mali;font-weight:700;src:url(ff/mali-thai-700-normal.woff2)}}
@font-face{{font-family:Mali;font-weight:700;src:url(ff/mali-latin-700-normal.woff2);unicode-range:U+0000-00FF}}
body{{font-family:Mali,sans-serif;font-weight:600}}.hd{{border-radius:6mm;background:linear-gradient(90deg,#6c8ebf,#9b8ad6)}}
.hd h1{{font-size:21pt}}.hd p{{font-size:11.5pt}}.hd .sh b{{font-size:20pt;color:#fff3b0}}.hd .badge b{{font-size:10.5pt}}.hd .badge small{{font-size:9pt}}
.info td{{font-size:12.5pt}}.note{{font-size:11.5pt;line-height:1.35;border-radius:3mm;border-left-width:2mm}}.ans th{{font-size:12.5pt;background:#6c8ebf}}
.ans td.n{{font-size:15pt;background:#fff1c9;color:#3a5a8c}}.ans td{{border-color:#9fb6d9}}.info td{{border-color:#9fb6d9}}
.ans tr:nth-child(odd) td.a{{background:#f6f9fe}}.frame{{border:1.2mm dashed #f4a6b8;outline:none;border-radius:6mm}}
.sc{{font-size:12.5pt;border-radius:2mm;overflow:hidden}}.sc span{{background:#f4a6b8;color:#5a2a3a}}.sg{{font-size:12.5pt}}.brand{{color:#9b8ad6}}"""),
}
pages = ''
for k, t in THEMES.items():
    g = {}
    code = re.sub(r"^DK, OL, LO, GD, PL = .*$", f"DK, OL, LO, GD, PL = {t['DK']!r}, {t['OL']!r}, {t['LO']!r}, {t['GD']!r}, {t['PL']!r}", src, flags=re.M)
    code = code.replace('CSS = f"""', 'CSS = f"""\n').replace('\n"""\ndef page', '\n' + t['extra'] + '\n"""\ndef page')
    exec(code, g)
    pages += f'<style>{g["CSS"]}</style>' if not pages else ''
    css = g['CSS']
    pages += f'<div style="all:initial"><iframe></iframe></div>' if False else ''
    open(f'style_{k}.html', 'w', encoding='utf-8').write(f'<!doctype html><meta charset=utf-8><style>{css}</style><body>{g["page"](1)}</body>')
print('ok', list(THEMES))

# แบบที่ 4 (B) ที่ครูเลือก · ทำครบ 2 หน้า
import sys
if 'full' in sys.argv:
    t = THEMES['B']; g = {}
    code = re.sub(r"^DK, OL, LO, GD, PL = .*$", f"DK, OL, LO, GD, PL = {t['DK']!r}, {t['OL']!r}, {t['LO']!r}, {t['GD']!r}, {t['PL']!r}", src, flags=re.M)
    code = code.replace('\n"""\ndef page', '\n' + t['extra'] + '\n"""\ndef page')
    exec(code, g)
    open('style_B_full.html', 'w', encoding='utf-8').write(f'<!doctype html><meta charset=utf-8><title>กระดาษคำตอบ TEDET 2565 ป.6</title><style>{g["CSS"]}</style><body>{g["page"](1)}{g["page"](2)}</body>')
    print('full ok')
