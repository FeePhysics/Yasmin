# โปสเตอร์ประกาศอันดับคะแนน ควิซ 1 (A4 แนวนอน)
D = [('ฤชนันท์', 11), ('นิอัยชาห์', 11), ('นูรีณ', 9), ('วัลฮาน', 6), ('อัฟรีน', 8), ('ฟาคิร', 9), ('อินซาน', 12), ('คอลดูน', 4),
     ('อิมติซาล', 3), ('มุรชิด', 6), ('มุนอิม', 4), ('ฟิรดาวส์', 9), ('อินอาม กอเส็ม', 8), ('อินอาม สนอยายา', 7), ('พชร', 4),
     ('ซุลฟีกอร', 4), ('ริซาน', 7), ('ฮาวา', 4), ('อุมัร', 6), ('อิลดา', 2), ('เราะห์มัต', 5)]
FULL = 14
assert len(D) == 21
S = sorted(D, key=lambda x: -x[1])  # sorted คงลำดับเดิมเมื่อคะแนนเท่ากัน
R = []
for i, (n, s) in enumerate(S):
    R.append((i + 1 if i == 0 or s != S[i - 1][1] else R[-1][0], n, s))
assert [r[0] for r in R] == [1, 2, 2, 4, 4, 4, 7, 7, 9, 9, 11, 11, 11, 14, 15, 15, 15, 15, 15, 20, 21]
MED = {1: '🥇', 2: '🥈', 3: '🥉'}
def row(r, n, s):
    cls = {1: ' g1', 2: ' g2', 3: ' g3'}.get(r, '')
    return (f'<div class="row{cls}"><span class="rk">{r}</span><span class="nm"{' style="font-size:14pt"' if len(n) > 12 else ''}>{n} {MED.get(r, "")}</span>'
            f'<span class="sc">{s}</span></div>')
head = '<div class="th"><span>อันดับ</span><span>ชื่อ</span><span>คะแนน</span></div>'
cols = ''.join(f'<div class="col">{head}{"".join(row(*x) for x in R[k:k + 7])}</div>' for k in (0, 7, 14))
html = f'''<!doctype html><meta charset=utf-8><title>ประกาศผลคะแนน ควิซ 1</title><style>
@font-face{{font-family:M;font-weight:600;src:url(ff/mali-thai-600-normal.woff2)}}
@font-face{{font-family:M;font-weight:600;src:url(ff/mali-latin-600-normal.woff2);unicode-range:U+0000-00FF}}
@font-face{{font-family:M;font-weight:700;src:url(ff/mali-thai-700-normal.woff2)}}
@font-face{{font-family:M;font-weight:700;src:url(ff/mali-latin-700-normal.woff2);unicode-range:U+0000-00FF}}
@page{{size:297mm 210mm;margin:0}}*{{box-sizing:border-box;margin:0}}
body{{font-family:M,sans-serif;font-weight:600;color:#23395d}}
.pg{{width:297mm;height:210mm;position:relative;overflow:hidden;background:radial-gradient(circle at 15% 20%,#fff4d6 0,#fffaf0 45%,#eef4ff 100%);padding:9mm 11mm}}
.dot{{position:absolute;border-radius:50%;opacity:.55}}
.hd{{text-align:center;position:relative}}
.hd h1{{font-size:28pt;font-weight:700;letter-spacing:.5pt;color:#23395d}}
.hd h1 span{{color:#e8a200}}
.hd p{{display:inline-block;margin-top:1mm;background:#23395d;color:#fff;border-radius:6mm;padding:1mm 7mm;font-size:12.5pt}}
.main{{display:flex;gap:6mm;margin-top:6mm}}
.col{{flex:1 1 0;min-width:0;display:flex;flex-direction:column;gap:2.2mm}}
.th{{display:flex;padding:0 5mm 0 3mm;font-size:12pt;color:#6b7891}}
.th span:nth-child(1){{width:16mm;text-align:center}}.th span:nth-child(2){{flex:1;padding-left:3mm}}.th span:nth-child(3){{width:18mm;text-align:center}}
.row{{background:#fff;border-radius:4mm;height:17mm;display:flex;align-items:center;padding:0 5mm 0 3mm;box-shadow:0 .6mm 1.8mm rgba(35,57,93,.12);border:.5mm solid #e3e9f3}}
.rk{{flex:none;width:14mm;display:flex;justify-content:center}}
.rk{{font-size:20pt;font-weight:700;color:#23395d}}
.nm{{flex:1;padding-left:2mm;font-size:16pt;font-weight:700;white-space:nowrap}}
.sc{{width:18mm;text-align:center;font-size:21pt;font-weight:700;background:#eef3fb;border-radius:3mm;padding:.5mm 0}}
.g1{{background:#fff3c4;border-color:#f2c230}}.g1 .sc{{background:#f2c230;color:#fff}}
.g2,.g3{{background:#f1f4f8;border-color:#b9c4d2}}.g2 .sc,.g3 .sc{{background:#9fb0c4;color:#fff}}
.ft{{position:absolute;bottom:5mm;left:0;right:0;text-align:center;font-size:10pt;color:#8a94a6;letter-spacing:.5pt}}
</style><body><div class="pg">
<div class="dot" style="width:40mm;height:40mm;background:#ffe08a;left:-14mm;top:-14mm"></div>
<div class="dot" style="width:26mm;height:26mm;background:#c9dcff;right:-8mm;top:6mm"></div>
<div class="dot" style="width:34mm;height:34mm;background:#ffd6e0;right:30mm;bottom:-20mm"></div>
<div class="hd"><h1>🏆 ประกาศผลคะแนน <span>ควิซ 1</span></h1><br><p>คะแนนเต็ม {FULL} คะแนน · ผู้ท้าชิง {len(D)} คน · อ่านจากบนลงล่าง ซ้ายไปขวา</p></div>
<div class="main">{cols}</div>
<div class="ft">เก่งมากทุกคน! พยายามต่อไปนะ ✨ · Math by T'Yasmin</div></div></body>'''
open('poster.html', 'w', encoding='utf-8').write(html)
print('ok')
