# ตัวอย่างการ์ดแบบอื่น 6 แบบ (A–C จดหมายถึงครู · D–F การ์ดเป้าหมาย) ใช้ CSS/สีชุดเดียวกับ cards.py
_s = open('cards.py', encoding='utf-8').read()
exec(_s[:_s.index('letter = (')])
CSS2 = CSS.replace('@page{size:297mm 210mm;margin:0}', '@page{size:148.5mm 210mm;margin:0}') + f'''
.ic{{display:flex;justify-content:space-between;margin-top:2mm}}.ic div{{display:flex;flex-direction:column;align-items:center;gap:.6mm;font-size:8.5pt;font-weight:500;color:#5B5680}}.ic svg{{width:20mm;height:16mm}}
.bx2{{display:flex;gap:3mm;align-items:flex-start;border-radius:4mm;padding:2.4mm 3.5mm 1mm;margin-top:3mm;border:.4mm solid {PK}}}
.bx2 svg{{flex:none;width:12mm;height:12mm;margin-top:1mm}}.bx2>div{{flex:1}}.bx2 small{{font-size:10pt;font-weight:600;color:{PK}}}
.bx2.bl{{border-color:{BL}}}.bx2.bl small{{color:{BL}}}.bx2.pu{{border-color:{PU}}}.bx2.pu small{{color:{PU}}}
.big .ln{{height:8.4mm}}
.stair{{display:flex;flex-direction:column;gap:2mm;margin-top:3mm}}
.stp{{border-radius:4mm;padding:1.6mm 3.5mm .6mm;border:.4mm solid {PU}}}.stp small{{font-size:9.5pt;font-weight:700}}
.stp .ln{{height:7mm}}
.stp.s0{{margin-left:0;margin-right:24mm;border:.6mm solid {PU};background:{PUL}}}.stp.s0 small{{color:{PU}}}
.stp.s3{{margin-left:8mm;margin-right:16mm;border-color:{PK}}}.stp.s3 small{{color:{PK}}}
.stp.s2{{margin-left:16mm;margin-right:8mm;border-color:{BL}}}.stp.s2 small{{color:{BL}}}
.stp.s1{{margin-left:24mm;margin-right:0;border-color:{PU}}}.stp.s1 small{{color:{PU}}}
.env{{margin-top:auto !important;display:flex;align-items:center;gap:3mm;margin-top:3mm;font-size:9.5pt;font-weight:500;color:#5B5680;background:{PKL};border-radius:4mm;padding:2mm 3mm}}.env svg{{flex:none;width:13mm}}
.mapw{{margin-top:2mm}}.mapw svg{{height:90mm;width:auto;display:block;margin:0 auto}}
.tiny{{font-size:8.5pt;color:#5B5680;font-weight:500;margin-top:1mm}}
'''
def S(w, h, b): return f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" font-family="Mali">{b}</svg>'
cloud = lambda x, y, s, f, c: f'<path transform="translate({x},{y}) scale({s})" d="M10,30 a10,10 0 0 1 4,-19 a14,14 0 0 1 26,-2 a11,11 0 0 1 10,21 z" fill="{f}" stroke="{c}" stroke-width="2.4" stroke-linejoin="round"/>'
def sun(x, y, r):
    import math
    rays = ''.join(f'<line x1="{x + (r + 3) * math.cos(a):.1f}" y1="{y + (r + 3) * math.sin(a):.1f}" x2="{x + (r + 9) * math.cos(a):.1f}" y2="{y + (r + 9) * math.sin(a):.1f}" stroke="{PK}" stroke-width="2.6" stroke-linecap="round"/>' for a in [i * math.pi / 4 for i in range(8)])
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PKL}" stroke="{PK}" stroke-width="2.6"/>' + rays
W1 = S(64, 50, sun(32, 25, 11))
W2 = S(64, 50, sun(24, 20, 9) + cloud(18, 14, .85, '#fff', BL))
W3 = S(64, 50, cloud(8, 2, .95, BLL, BL) + ''.join(f'<line x1="{x}" y1="36" x2="{x - 3}" y2="45" stroke="{BL}" stroke-width="2.6" stroke-linecap="round"/>' for x in (20, 30, 40)))
W4 = S(64, 50, cloud(8, 2, .95, PUL, PU) + f'<path d="M32,32 l-6,9 h6 l-4,8 l10,-11 h-6 l4,-6 z" fill="{PU}"/>')
STAR2 = lambda c: S(50, 50, f'<polygon points="25,4 31,18 46,19 34.5,29 38,44 25,36 12,44 15.5,29 4,19 19,18" fill="{c}" fill-opacity=".25" stroke="{c}" stroke-width="2.6" stroke-linejoin="round"/>')
WISH = S(50, 50, f'<path d="M8,10 h34 a5,5 0 0 1 5,5 v16 a5,5 0 0 1 -5,5 h-18 l-9,8 v-8 h-7 a5,5 0 0 1 -5,-5 v-16 a5,5 0 0 1 5,-5 z" fill="{PUL}" stroke="{PU}" stroke-width="2.6"/><text x="25" y="30" font-size="16" font-weight="700" fill="{PU}" text-anchor="middle">?</text>')
BOARD = S(50, 50, f'<rect x="4" y="6" width="42" height="28" rx="3" fill="{BLL}" stroke="{BL}" stroke-width="2.6"/><line x1="10" y1="15" x2="30" y2="15" stroke="{BL}" stroke-width="2"/><line x1="10" y1="22" x2="24" y2="22" stroke="{BL}" stroke-width="2"/><line x1="16" y1="34" x2="12" y2="46" stroke="{BL}" stroke-width="2.6"/><line x1="34" y1="34" x2="38" y2="46" stroke="{BL}" stroke-width="2.6"/>')
HEART = S(50, 50, f'<path d="M25,42 C8,30 4,20 10,12 C16,5 24,9 25,15 C26,9 34,5 40,12 C46,20 42,30 25,42 z" fill="{PKL}" stroke="{PK}" stroke-width="2.6" stroke-linejoin="round"/>')
BULB = S(50, 50, f'<circle cx="25" cy="20" r="13" fill="{PUL}" stroke="{PU}" stroke-width="2.6"/><rect x="19" y="33" width="12" height="8" rx="2" fill="#fff" stroke="{PU}" stroke-width="2.4"/>')
ENV = S(60, 42, f'<rect x="3" y="3" width="54" height="36" rx="4" fill="#fff" stroke="{PK}" stroke-width="2.6"/><path d="M3,6 L30,24 L57,6" fill="none" stroke="{PK}" stroke-width="2.6"/><path d="M30,30 c-6,-4 -8,-8 -4,-10 c2,-1 4,0 4,2 c0,-2 2,-3 4,-2 c4,2 2,6 -4,10 z" fill="{PK}"/>')
FLAG = S(40, 40, f'<line x1="10" y1="4" x2="10" y2="38" stroke="{PU}" stroke-width="3" stroke-linecap="round"/><path d="M11,5 h22 l-6,7 l6,7 h-22 z" fill="{PK}"/>')

def treasure():
    import math
    pts = [(40, 300), (120, 330), (205, 300), (240, 230), (170, 180), (90, 150), (120, 80), (215, 60)]
    d = 'M' + ' L'.join(f'{x},{y}' for x, y in pts) + ' L330,60'
    b = f'<path d="{d}" fill="none" stroke="{BL}" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"/>'
    cols = [PK, BL, PU] * 3
    for i, (x, y) in enumerate(pts):
        b += f'<circle cx="{x}" cy="{y}" r="17" fill="#fff" stroke="{cols[i]}" stroke-width="3"/><text x="{x}" y="{y + 6}" font-size="15" font-weight="700" fill="{cols[i]}" text-anchor="middle">{i + 1}</text>'
    b += f'<text x="40" y="340" font-size="12" font-weight="600" fill="#5B5680" text-anchor="middle">เริ่ม</text>'
    # ด่านยาก (ก้อนหิน) ระหว่างหมุด 4 กับ 5
    b += f'<path d="M262,195 q8,-26 26,-22 q18,-6 22,14 q10,6 4,16 h-52 z" fill="{PUL}" stroke="{PU}" stroke-width="2.6"/><text x="288" y="226" font-size="12" font-weight="700" fill="{PU}" text-anchor="middle">ด่านยาก!</text>'
    # หีบสมบัติ
    b += (f'<rect x="300" y="44" width="56" height="34" rx="4" fill="{PKL}" stroke="{PK}" stroke-width="3"/><path d="M300,52 q28,-26 56,0" fill="{PKL}" stroke="{PK}" stroke-width="3"/>'
          f'<rect x="322" y="54" width="12" height="12" rx="2" fill="{PK}"/><text x="328" y="100" font-size="12" font-weight="700" fill="{PK}" text-anchor="middle">สมบัติ</text>')
    b += f'<text x="150" y="376" font-size="11.5" font-weight="500" fill="#5B5680" text-anchor="middle">ทำการบ้านครบ 1 สัปดาห์ = ระบายหมุด 1 จุด</text>'
    return S(380, 385, b)

FOOT_L = '<div class="foot"><span class="nm">ชื่อ (ไม่ใส่ก็ได้) <i></i></span><span class="note">ครูอ่านทุกใบ ขอบคุณที่บอกครูนะ</span></div>'
SIG = '<div class="sig"><span>ลงชื่อฉัน <i></i></span><span>ครูยาสมิน <i></i></span><span>ผู้ปกครอง <i></i></span></div>'
NAME = '<div class="lead">ฉันชื่อ ……………………………… คนเจ๋งคลาสซิกม่า</div>'
V = {}
V['A'] = (TOP.format('จดหมายถึงครู') + '<h1>สภาพอากาศ<em>ในใจหนู</em></h1><div class="lead">ช่วงนี้ใจหนูเป็นแบบไหน บอกครูได้เลยนะ ไม่ต้องเขียนชื่อก็ได้จ้ะ</div>'
          '<div class="q"><b><i class="pk">1</i>วงกลมสภาพอากาศในใจหนูตอนเรียนซิกม่า</b><div class="ic">'
          + ''.join(f'<div>{w}{t}</div>' for w, t in ((W1, 'สดใส'), (W2, 'มีเมฆนิดหน่อย'), (W3, 'ฝนตก'), (W4, 'พายุเข้า'))) + '</div></div>'
          '<div class="q"><b><i class="bl">2</i>เล่าให้ครูฟังหน่อย</b>'
          '<div class="box"><small>อะไรทำให้ฟ้าในใจหนูสดใส</small>' + lines(1) + '</div>'
          '<div class="box"><small>อะไรทำให้ฝนตก (เรื่องที่ยากหรือไม่สบายใจ)</small>' + lines(1) + '</div>'
          '<div class="box"><small>ครูช่วย "กางร่ม" ให้หนูได้ยังไง</small>' + lines(1) + '</div>'
          '<div class="box"><small>อยากบอกครู / บอกเพื่อน ๆ ว่า</small>' + lines(2) + '</div></div>' + FOOT_L)
V['B'] = (TOP.format('จดหมายถึงครู') + '<h1>ดาว 2 ดวง<br><em>+ คำขอ 1 ข้อ</em></h1><div class="lead">เขียนสั้น ๆ ก็ได้นะ ครูอยากรู้ทุกคำเลย</div>'
          '<div class="big"><div class="bx2">' + STAR2(PK) + '<div><small>ดาวดวงที่ 1 · สิ่งที่หนูชอบในคลาสซิกม่า</small>' + lines(3) + '</div></div>'
          '<div class="bx2 bl">' + STAR2(BL) + '<div><small>ดาวดวงที่ 2 · สิ่งที่หนูทำได้ดีขึ้นแล้ว</small>' + lines(3) + '</div></div>'
          '<div class="bx2 pu">' + WISH + '<div><small>คำขอ 1 ข้อ · อยากให้ครูหรือคลาสเปลี่ยนอะไร</small>' + lines(3) + '</div></div></div>'
          '<div class="q"><b><i class="pk">+</i>วันนี้หนูให้คลาสกี่ดาว (ระบายเลย)</b><div class="stars" style="grid-template-columns:repeat(5,14mm);justify-content:center;gap:4mm">' + STAR * 5 + '</div></div>' + FOOT_L)
V['C'] = (TOP.format('จดหมายถึงครู') + '<h1>ถ้าหนูเป็น<em>ครูซิกม่า</em><br>1 วัน…</h1><div class="lead">ลองสลับบทบาทกันดูนะ ตอบแบบไหนก็ได้ ไม่มีคำตอบผิด</div>'
          '<div class="bx2 bl">' + BOARD + '<div><small>หนูจะสอนแบบไหน ให้เพื่อน ๆ สนุกและเข้าใจ</small>' + lines(2) + '</div></div>'
          '<div class="bx2 pu">' + BULB + '<div><small>หนูจะเพิ่มอะไรในคลาส (เกม กิจกรรม ขนม ฯลฯ)</small>' + lines(2) + '</div></div>'
          '<div class="bx2">' + HEART + '<div><small>หนูจะบอกนักเรียนที่รู้สึกว่ายากว่าอะไร</small>' + lines(3) + '</div></div>'
          '<div class="q"><b><i class="bl">+</i>เรื่องจริงจากหนู: ตอนนี้เรื่องไหนยากที่สุด</b>' + lines(3) + '</div>' + FOOT_L)
V['D'] = (TOP.format('ติดไว้ที่โต๊ะทำการบ้าน') + '<h1>บันได<em>สู่เป้าหมาย</em></h1>' + NAME +
          '<div class="stair"><div class="stp s0"><small>' + FLAG.replace('<svg ', '<svg style="width:6mm;height:6mm;vertical-align:-1.4mm" ') + ' ยอดบันได · เป้าหมายใหญ่ภายในเทอมนี้</small>' + lines(1) + '</div>'
          '<div class="stp s3"><small>ขั้นที่ 3 · ภายใน 1 เดือน ฉันจะ</small>' + lines(1) + '</div>'
          '<div class="stp s2"><small>ขั้นที่ 2 · ภายใน 2 สัปดาห์ ฉันจะ</small>' + lines(1) + '</div>'
          '<div class="stp s1"><small>ขั้นที่ 1 · สัปดาห์นี้ ฉันจะ (ง่าย ๆ ทำได้แน่!)</small>' + lines(1) + '</div></div>'
          '<div class="goal"><small>พลังพิเศษของฉัน: สิ่งที่ฉันทำได้ดีอยู่แล้ว</small>' + lines(1) + '</div>'
          '<div class="q"><b><i class="bl">!</i>เมื่อเจอโจทย์ยาก ฉันจะบอกตัวเองว่า…</b><div class="say"><span>ยังทำไม่ได้ ไม่ได้แปลว่าทำไม่ได้</span><span>ค่อย ๆ ก้าวทีละขั้น</span><span>ถามครูได้เสมอ</span></div></div>'
          '<div class="q"><b><i class="pu">✓</i>ขึ้นได้แล้วกี่ขั้น ระบายดาวเลย</b><div class="stars" style="grid-template-columns:repeat(4,14mm);justify-content:center;gap:5mm">'
          + ''.join(f'<div>{STAR}{t}</div>' for t in ('ขั้น 1', 'ขั้น 2', 'ขั้น 3', 'ยอด!')) + '</div></div><div style="flex:1"></div>' + SIG)
V['E'] = (TOP.format('จดหมายถึงตัวเองในอนาคต') + '<h1>ถึง <em>ฉัน</em><br>ตอนจบเทอม</h1><div class="lead">เขียนให้ตัวเองอ่านตอนจบเทอม ครูจะเก็บไว้ให้ และคืนในคาบสุดท้ายนะ</div>'
          '<div class="box"><small>ตอนนี้ (วันแรก ๆ ที่ซิกม่า) ฉันรู้สึกว่า</small>' + lines(2) + '</div>'
          '<div class="box"><small>ตอนจบเทอม ฉันหวังว่าตัวเองจะ</small>' + lines(2) + '</div>'
          '<div class="box"><small>ถ้าวันไหนท้อ ฉันอยากบอกตัวเองว่า</small>' + lines(2) + '</div>'
          '<div class="box"><small>สิ่งที่ฉันสัญญากับตัวเอง</small>' + lines(2) + '</div>'
          '<div class="env">' + ENV + '<span>เปิดอ่านวันที่ ……………………………<br>รักและเชื่อในตัวเองนะ — ลงชื่อ …………………………</span></div>')
V['F'] = (TOP.format('ติดไว้ที่โต๊ะทำการบ้าน') + '<h1>แผนที่<em>ล่าสมบัติ</em></h1>' + NAME +
          '<div class="goal pk"><small>สมบัติของฉัน (เป้าหมายภายในเทอมนี้)</small>' + lines(1) + '</div>'
          '<div class="mapw">' + treasure() + '</div>'
          '<div class="goal bl"><small>ถ้าเจอ "ด่านยาก" ฉันจะ…</small>' + lines(1) + '</div>'
          '<div class="goal"><small>อาวุธลับของฉัน (สิ่งที่ฉันทำได้ดีอยู่แล้ว)</small>' + lines(1) + '</div><div style="flex:1"></div>' + SIG)
for k, body in V.items():
    open(f'v_{k}.html', 'w', encoding='utf-8').write(f'<!doctype html><meta charset=utf-8><style>{CSS2}</style><body><div class="card" style="page-break-after:always">{body}</div><script>document.fonts.ready.then(()=>document.body.dataset.done=1)</script></body>')
print('ok', list(V))
