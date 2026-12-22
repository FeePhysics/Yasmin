# โปสเตอร์ประกาศอันดับคะแนน ควิซ 1 (A4 แนวนอน)
D = [('ฤชนันท์', 11), ('นิอัซชาห์', 11), ('นูรีณ', 9), ('วัลฮาน', 6), ('อัฟรีน', 8), ('ฟาคิร', 9), ('อินชาน', 12), ('คอลดูน', 4),
     ('อิมติซาล', 3), ('มุรชิด', 6), ('มุนอิม', 4), ('ฟีรดาวส์', 9), ('อินอาม กอเส็ม', 8), ('อินอาม สนอยายา', 7), ('พชร', 4),
     ('ซุลฟีกอร', 4), ('ริชาน', 7), ('ฮาวา', 4), ('อุมัร', 6), ('อิลดา', 2), ('เราะห์มัต', 5)]
FULL = 14
assert len(D) == 21
S = sorted(D, key=lambda x: -x[1])  # sorted คงลำดับเดิมเมื่อคะแนนเท่ากัน
R = []
for i, (n, s) in enumerate(S):
    R.append((i + 1 if i == 0 or s != S[i - 1][1] else R[-1][0], n, s))
assert [r[0] for r in R] == [1, 2, 2, 4, 4, 4, 7, 7, 9, 9, 11, 11, 11, 14, 15, 15, 15, 15, 15, 20, 21]
top, rest = R[:3], R[3:]
half = (len(rest) + 1) // 2
def row(r, n, s):
    return (f'<div class="row"><span class="rk">{r}</span><span class="nm">{n}</span>'
            f'<span class="bar"><i style="width:{s / FULL * 100:.1f}%"></i></span><span class="sc">{s}</span></div>')
cols = ''.join(f'<div class="col">{"".join(row(*x) for x in part)}</div>' for part in (rest[:half], rest[half:]))
def pod(r, n, s, cls, h):
    medal = {1: '🥇', 2: '🥈'}.get(r, '🥉')
    return (f'<div class="pd {cls}"><div class="md">{medal}</div><div class="pn">{n}</div><div class="ps">{s} <small>คะแนน</small></div>'
            f'<div class="blk" style="height:{h}mm"><b>{r}</b></div></div>')
podium = pod(*top[1], 'p2', 58) + pod(*top[0], 'p1', 80) + pod(*top[2], 'p2', 58)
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
.hd h1{{font-size:30pt;font-weight:700;letter-spacing:.5pt;color:#23395d}}
.hd h1 span{{color:#e8a200}}
.hd p{{display:inline-block;margin-top:1mm;background:#23395d;color:#fff;border-radius:6mm;padding:1mm 7mm;font-size:12.5pt}}
.main{{display:flex;gap:8mm;margin-top:6mm;height:150mm}}
.left{{width:98mm;background:#fff;border-radius:6mm;box-shadow:0 1mm 3mm rgba(35,57,93,.12);padding:6mm 4mm 0;overflow:hidden;display:flex;flex-direction:column}}
.left h2{{text-align:center;font-size:15pt;font-weight:700;color:#e8a200}}
.pods{{flex:1;display:flex;align-items:flex-end;justify-content:center;gap:2mm}}
.pd{{width:29mm;text-align:center;display:flex;flex-direction:column;align-items:center}}
.md{{font-size:30pt;line-height:1.1}}.p1 .md{{font-size:40pt}}
.pn{{font-weight:700;font-size:14pt;line-height:1.2;margin-top:1mm}}.p1 .pn{{font-size:17pt}}
.ps{{font-size:11pt;color:#555;margin:.5mm 0 1.5mm}}.ps small{{font-size:8.5pt}}
.blk{{width:100%;border-radius:3mm 3mm 0 0;display:flex;justify-content:center;padding-top:2mm}}
.blk b{{font-size:34pt;font-weight:700;color:#fff}}
.p1 .blk{{background:linear-gradient(#f7c948,#e8a200)}}.p2 .blk{{background:linear-gradient(#cfd8e3,#9aa8b8)}}
.right{{flex:1;display:flex;gap:5mm}}
.col{{flex:1;display:flex;flex-direction:column;gap:2.2mm}}
.row{{background:#fff;border-radius:4mm;height:14.3mm;display:flex;align-items:center;gap:3mm;padding:0 4mm 0 2.5mm;box-shadow:0 .6mm 1.8mm rgba(35,57,93,.1)}}
.rk{{flex:none;width:9.5mm;height:9.5mm;border-radius:50%;background:#e9eef7;color:#23395d;font-weight:700;font-size:12pt;display:flex;align-items:center;justify-content:center}}
.nm{{width:41mm;font-size:12.5pt;font-weight:700;white-space:nowrap}}
.bar{{flex:1;height:3.2mm;background:#edf1f7;border-radius:2mm;overflow:hidden}}
.bar i{{display:block;height:100%;background:linear-gradient(90deg,#7fb3ff,#23395d);border-radius:2mm}}
.sc{{width:8mm;text-align:right;font-size:14pt;font-weight:700}}
.ft{{position:absolute;bottom:5mm;left:0;right:0;text-align:center;font-size:10pt;color:#8a94a6;letter-spacing:.5pt}}
</style><body><div class="pg">
<div class="dot" style="width:40mm;height:40mm;background:#ffe08a;left:-14mm;top:-14mm"></div>
<div class="dot" style="width:26mm;height:26mm;background:#c9dcff;right:-8mm;top:6mm"></div>
<div class="dot" style="width:34mm;height:34mm;background:#ffd6e0;right:30mm;bottom:-20mm"></div>
<div class="hd"><h1>🏆 ประกาศผลคะแนน <span>ควิซ 1</span></h1><br><p>คะแนนเต็ม {FULL} คะแนน · ผู้ท้าชิง {len(D)} คน</p></div>
<div class="main"><div class="left"><h2>⭐ 3 อันดับแรก ⭐</h2><div class="pods">{podium}</div></div>
<div class="right">{cols}</div></div>
<div class="ft">เก่งมากทุกคน! พยายามต่อไปนะ ✨ · Math by T'Yasmin</div></div></body>'''
open('poster.html', 'w', encoding='utf-8').write(html)
print('ok')
