# ทดสอบหลังติว ชุดที่ 1 · TEDET ป.6 2564 (ข้อ 1–10, 12, 13, 14 ที่ครูวงไว้)
# ข้อเสมือน: เปลี่ยนตัวเลข เปลี่ยนสถานการณ์ และสลับลำดับข้อ · จัดหน้าแบบเดียวกับข้อสอบเสมือน ป.5
import re, json, math
from fractions import Fraction as Fr

# ใช้ CSS / ฟังก์ชันจัดตัวเลข ชุดเดียวกับข้อสอบเสมือน ป.5
_src = open('../tedet-g5-64/exam_t5.py', encoding='utf-8').read()
_src = _src[:_src.index('def fig30')].replace('import mock_t5', '#').replace('import data_ted as D', '#')
exec(_src)

K = '#222'; FZ = 1.28  # ขยายตัวอักษรในรูปทั้งหมด
def S(w, h, body, mm, x0=0, y0=0):
    return f'<svg style="width:{mm}mm" viewBox="{x0} {y0} {w} {h}" xmlns="http://www.w3.org/2000/svg">{body}</svg>'
def tx(x, y, t, fs=22, a='middle', w=700, extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs * FZ:.1f}" font-weight="{w}" text-anchor="{a}" fill="{K}" {extra}>{t}</text>'
def ln(x1, y1, x2, y2, sw=2.2, dash=''):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{K}" stroke-width="{sw}"{d}/>'
def poly(pts, fill='#fff', sw=3, dash=''):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{fill}" stroke="{K}" stroke-width="{sw}" stroke-linejoin="round"{d}/>'
def dim(x1, y1, x2, y2, t, off=0, side=1, fs=22, pos=0):
    """เส้นบอกระยะ มีขีดปลาย + ข้อความกลางเส้น"""
    b = ln(x1, y1, x2, y2, 1.8)
    vx, vy = x2 - x1, y2 - y1; L_ = math.hypot(vx, vy); nx, ny = -vy / L_, vx / L_
    for x, y in ((x1, y1), (x2, y2)): b += ln(x - nx * 6, y - ny * 6, x + nx * 6, y + ny * 6, 1.8)
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    if abs(vy) < 1e-6 and pos: b += tx(mx, my + (-14 if pos < 0 else fs * FZ * .95), t, fs)
    elif abs(vy) < 1e-6: f2 = fs * FZ; b += f'<rect x="{mx - len(t) * f2 * .27:.1f}" y="{my - f2 * .55:.1f}" width="{len(t) * f2 * .54:.1f}" height="{f2 * 1.1:.1f}" fill="#fff"/>' + tx(mx, my + f2 * .33, t, fs)
    else: b += tx(mx + side * 10, my + fs * .35, t, fs, 'start' if side > 0 else 'end')
    return b
def sq_mark(x, y, dx, dy, s=11):
    return f'<polyline points="{x + dx * s},{y} {x + dx * s},{y + dy * s} {x},{y + dy * s}" fill="none" stroke="{K}" stroke-width="1.6"/>'

# ---------------- รูปประกอบ ----------------
def fig_hexa():  # เส้นขนาน: PQ 6, RS 9, PU 10, UT 17, ST 23 → ระยะห่าง 15
    u = 15; ox, oy = 100, 40
    P_ = lambda x, y: (ox + x * u, oy + y * u)
    pts = {'P': (5, 0), 'U': (15, 0), 'T': (23, 15), 'S': (0, 15), 'R': (0, 6), 'Q': (5, 6)}
    order = ['P', 'U', 'T', 'S', 'R', 'Q']
    b = poly([P_(*pts[k]) for k in order], '#fff', 3)
    off = {'P': (-6, -10, 'end'), 'U': (8, -10, 'start'), 'T': (10, 22, 'start'), 'S': (-10, 22, 'end'), 'R': (-10, 4, 'end'), 'Q': (8, 26, 'start')}
    for k, (dx, dy, a) in off.items():
        x, y = P_(*pts[k]); b += tx(x + dx, y + dy, k, 24, a)
    x, y = P_(5, 0); b += sq_mark(x, y, 1, 1)
    x, y = P_(5, 6); b += sq_mark(x, y, -1, -1)
    x, y = P_(0, 6); b += sq_mark(x, y, 1, 1)
    x, y = P_(0, 15); b += sq_mark(x, y, 1, -1)
    x1, y1 = P_(5, 0); x2, y2 = P_(15, 0); b += tx((x1 + x2) / 2, y1 - 12, '10 ซม.', 22)
    x, y1 = P_(5, 0)[0], P_(5, 0)[1]; b += tx(x + 10, (y1 + P_(5, 6)[1]) / 2 + 8, '6 ซม.', 22, 'start')
    x, y1 = P_(0, 6); b += tx(x - 10, (y1 + P_(0, 15)[1]) / 2 + 8, '9 ซม.', 22, 'end')
    x1, y1 = P_(15, 0); x2, y2 = P_(23, 15); b += tx((x1 + x2) / 2 + 16, (y1 + y2) / 2, '17 ซม.', 22, 'start')
    x1, y1 = P_(0, 15); x2, _ = P_(23, 15); b += tx((x1 + x2) / 2, y1 + 32, '23 ซม.', 22)
    return S(ox + 23 * u + 130, oy + 15 * u + 60, b, 68)

def fig_para():  # สี่เหลี่ยมด้านขนาน KLMN สูง 8 ม.
    u = 17; ox, oy = 30, 40
    P_ = lambda x, y: (ox + x * u, oy + y * u)
    K_, N_, M_, L_ = P_(4, 0), P_(21, 0), P_(17, 8), P_(0, 8)
    b = poly([K_, N_, M_, L_], '#eee', 3)
    hx = P_(6, 0)[0]
    b += ln(hx, K_[1], hx, L_[1], 2, '7 5') + sq_mark(hx, L_[1], 1, -1)
    b += tx(hx + 10, (K_[1] + L_[1]) / 2 + 8, '8 ม.', 23, 'start')
    for (x, y), t, dx, dy, a in ((K_, 'K', -6, -8, 'end'), (N_, 'N', 8, -8, 'start'), (M_, 'M', 8, 24, 'start'), (L_, 'L', -8, 24, 'end')):
        b += tx(x + dx, y + dy, t, 24, a)
    return S(ox + 21 * u + 40, oy + 8 * u + 40, b, 58)

def fig_cuboid(w, L, h):  # ทรงสี่เหลี่ยมมุมฉาก ฐานแรเงา · บอกกว้าง (ลึก) และสูง
    u = 22; dx, dy = 0.6 * u, -0.45 * u; ox, oy = 30, 30 - dy * w
    P_ = lambda x, y, z: (ox + x * u + y * dx, oy + (h - z) * u + y * dy)
    b = poly([P_(0, 0, 0), P_(L, 0, 0), P_(L, w, 0), P_(0, w, 0)], '#cfcfcf', 0)
    b += ln(*P_(0, w, 0), *P_(L, w, 0), 2, '6 5') + ln(*P_(0, w, 0), *P_(0, 0, 0), 2, '6 5') + ln(*P_(0, w, 0), *P_(0, w, h), 2, '6 5')
    b += poly([P_(0, 0, 0), P_(L, 0, 0), P_(L, 0, h), P_(0, 0, h)], 'none', 3)
    b += poly([P_(L, 0, 0), P_(L, w, 0), P_(L, w, h), P_(L, 0, h)], 'none', 3)
    b += poly([P_(0, 0, h), P_(L, 0, h), P_(L, w, h), P_(0, w, h)], 'none', 3)
    x1, y1 = P_(L, w, 0); x2, y2 = P_(L, w, h); b += tx(x1 + 10, (y1 + y2) / 2 + 8, f'{h} ซม.', 23, 'start')
    x1, y1 = P_(L, 0, 0); x2, y2 = P_(L, w, 0); b += tx((x1 + x2) / 2 + 12, (y1 + y2) / 2 + 22, f'{w} ซม.', 23, 'start')
    x1, y1 = P_(L / 2, 0, 0); b += tx(x1, y1 + 30, 'ฐาน (แรเงา)', 20, w=600)
    W_, H_ = P_(L, w, 0)[0] + 105, P_(0, 0, 0)[1] + 52
    return S(W_, H_, b, 58)

def fig_tank(L, W, H, rise, level):  # ตู้ปลา + ปะการัง น้ำสูงขึ้น
    u = 9; dx, dy = 0.55 * u, -0.4 * u; ox, oy = 30, 30 - dy * W
    P_ = lambda x, y, z: (ox + x * u + y * dx, oy + (H - z) * u + y * dy)
    b = ''
    for z, fill, op in ((level + rise, '#dcdcdc', 1), (level, '#bdbdbd', 1)):
        b += poly([P_(0, 0, 0), P_(L, 0, 0), P_(L, 0, z), P_(0, 0, z)], fill, 0)
        b += poly([P_(L, 0, 0), P_(L, W, 0), P_(L, W, z), P_(L, 0, z)], fill, 0)
    b += poly([P_(0, 0, level + rise), P_(L, 0, level + rise), P_(L, W, level + rise), P_(0, W, level + rise)], '#e8e8e8', 1.6)
    b += ln(*P_(0, 0, level), *P_(L, 0, level), 1.6, '6 4') + ln(*P_(L, 0, level), *P_(L, W, level), 1.6, '6 4')
    # ปะการัง
    cx, cy = P_(L * .35, W * .3, 0)
    b += f'<path d="M{cx - 26},{cy} q6,-40 14,-18 q4,-30 12,-6 q8,-34 14,0 q10,-26 12,10 z" fill="#888" stroke="{K}" stroke-width="2"/>'
    for a, c in ((P_(0, 0, 0), P_(L, 0, 0)), (P_(L, 0, 0), P_(L, W, 0)), (P_(L, W, 0), P_(L, W, H)), (P_(0, 0, 0), P_(0, 0, H)), (P_(L, 0, 0), P_(L, 0, H)),
                 (P_(0, 0, H), P_(L, 0, H)), (P_(L, 0, H), P_(L, W, H)), (P_(L, W, H), P_(0, W, H)), (P_(0, W, H), P_(0, 0, H))):
        b += ln(*a, *c, 3)
    x1, y1 = P_(0, 0, 0); x2, _ = P_(L, 0, 0); b += tx((x1 + x2) / 2, y1 + 30, f'{L} ซม.', 23)
    x1, y1 = P_(L, 0, 0); x2, y2 = P_(L, W, 0); b += tx((x1 + x2) / 2 + 14, (y1 + y2) / 2 + 24, f'{W} ซม.', 23, 'start')
    xa, ya = P_(L, W, level + rise); _, yb = P_(L, W, level)
    b += ln(xa + 16, ya, xa + 16, yb, 2) + ln(xa + 10, ya, xa + 22, ya, 2) + ln(xa + 10, yb, xa + 22, yb, 2)
    b += tx(xa + 32, (ya + yb) / 2 - 2, 'สูงขึ้น', 21, 'start') + tx(xa + 32, (ya + yb) / 2 + 26, f'{rise} ซม.', 21, 'start')
    return S(P_(L, W, 0)[0] + 115, P_(0, 0, 0)[1] + 52, b, 72)

def fig_plan():  # แปลนห้องเรียน 3 ห้อง: ก 5×4, ข 3×4 − 1×1, ค 4×6 − 1×2
    u = 52; ox, oy = 150, 95
    P_ = lambda x, y: (ox + x * u, oy + y * u)
    G = '#777'
    ext = lambda x1, y1, x2, y2: f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{G}" stroke-width="1.3" stroke-dasharray="4 4"/>'
    b = ('<defs><pattern id="ht" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
         '<rect width="10" height="10" fill="#e6e6e6"/><line x1="0" y1="0" x2="0" y2="10" stroke="#9a9a9a" stroke-width="3"/></pattern></defs>')
    # ส่วนแรเงา
    b += poly([P_(7, 2), P_(8, 2), P_(8, 3), P_(7, 3)], 'url(#ht)', 2.4)
    b += poly([P_(8, 0), P_(9, 0), P_(9, 2), P_(8, 2)], 'url(#ht)', 2.4)
    # ห้อง
    b += poly([P_(0, 2), P_(5, 2), P_(5, 6), P_(0, 6)], 'none', 4)
    b += poly([P_(5, 2), P_(7, 2), P_(7, 3), P_(8, 3), P_(8, 6), P_(5, 6)], 'none', 4)
    b += poly([P_(9, 0), P_(12, 0), P_(12, 6), P_(8, 6), P_(8, 2), P_(9, 2)], 'none', 4)
    for (x, y), t in ((P_(2.5, 4.25), 'ห้อง ก'), (P_(6.5, 4.75), 'ห้อง ข'), (P_(10.5, 3.6), 'ห้อง ค')): b += tx(x, y, t, 36)
    # ป้ายชี้ห้องเก็บของ (ส่วนแรเงาในห้อง ข)
    b += f'<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{K}"/></marker></defs>'
    b += tx(*P_(3.2, 0.95), 'ห้องเก็บของ', 32) + tx(*P_(3.2, 1.7), '(1 ม. × 1 ม.)', 29, w=600)
    x1, y1 = P_(5.25, 1.05); x2, y2 = P_(7.1, 2.4)
    b += f'<path d="M{x1:.1f},{y1:.1f} Q{x2 - 10:.1f},{y1:.1f} {x2:.1f},{y2:.1f}" fill="none" stroke="{K}" stroke-width="2.6" marker-end="url(#ar)"/>'
    # เส้นต่อ (ประ) จากมุมไปหาเส้นบอกระยะ
    for x in (8, 9, 12): b += ext(*P_(x, 0), *P_(x, -0.75))
    b += ext(*P_(8, 0), *P_(-0.85, 0))
    for x in (0, 5, 8, 12): b += ext(*P_(x, 6), *P_(x, 7.95 if x in (0, 12) else 6.7))
    b += ext(*P_(0, 2), *P_(-0.85, 2)) + ext(*P_(0, 6), *P_(-0.85, 6))
    b += ext(*P_(12, 0), *P_(12.85, 0)) + ext(*P_(12, 6), *P_(12.85, 6))
    # เส้นบอกระยะ
    b += dim(*P_(8, -0.55), *P_(9, -0.55), '1 ม.', fs=33, pos=-1) + dim(*P_(9, -0.55), *P_(12, -0.55), '3 ม.', fs=36, pos=-1)
    b += dim(*P_(-0.65, 0), *P_(-0.65, 2), '2 ม.', side=-1, fs=36)
    b += dim(*P_(-0.65, 2), *P_(-0.65, 6), '4 ม.', side=-1, fs=36)
    b += dim(*P_(12.65, 0), *P_(12.65, 6), '6 ม.', fs=36)
    b += dim(*P_(5, 6.5), *P_(8, 6.5), '3 ม.', fs=36, pos=1)
    b += dim(*P_(0, 7.75), *P_(12, 7.75), '12 ม.', fs=36, pos=1)
    return S(ox + 12 * u + 145, oy + 7.75 * u + 62, b, 84, 0, 0)

def fig_map():
    b = ln(40, 70, 230, 70, 3) + ln(230, 70, 540, 70, 3)
    for x, t in ((40, 'บ้าน'), (230, 'ตลาด'), (540, 'วัด')):
        b += f'<circle cx="{x}" cy="70" r="9" fill="{K}"/>' + tx(x, 40, t, 24)
    b += tx(135, 104, '6 ซม.', 22) + tx(385, 104, '10 ซม.', 22)
    b += f'<rect x="130" y="140" width="320" height="38" rx="8" fill="#fff" stroke="{K}" stroke-width="1.8"/>' + tx(290, 167, 'มาตราส่วน 1 : 25,000', 21)
    return S(580, 192, b, 68)

def fig_line(months, vals):
    x0, y0, W, H = 70, 40, 470, 260; top = 50
    X = lambda i: x0 + 40 + i * (W - 70) / (len(vals) - 1); Y = lambda v: y0 + H - v / top * H
    b = ''
    for v in range(0, top + 1, 2):
        b += ln(x0, Y(v), x0 + W, Y(v), 2 if v % 10 == 0 else .7)
    for i in range(len(vals)): b += ln(X(i), y0, X(i), y0 + H, .9)
    b += ln(x0, y0 - 10, x0, y0 + H, 2.4) + ln(x0, y0 + H, x0 + W + 10, y0 + H, 2.4)
    for v in range(0, top + 1, 10): b += tx(x0 - 10, Y(v) + 8, v, 21, 'end', 600)
    for i, m in enumerate(months): b += tx(X(i), y0 + H + 30, m, 21, w=600)
    b += f'<polyline points="{" ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(vals))}" fill="none" stroke="{K}" stroke-width="3.2"/>'
    for i, v in enumerate(vals): b += f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="4.5" fill="{K}"/>'
    b += tx(x0 - 50, y0 - 16, 'จำนวนแก้วน้ำที่ขายได้ (ใบ)', 21, 'start') + tx(x0 + W + 14, y0 + H + 8, 'เดือน', 20, 'start', 600)
    return S(x0 + W + 85, y0 + H + 50, b, 74)

def fig_boxes(dims):
    import figs_t6 as fg
    from qfig_t6 import _nest
    s = _nest([fg.cuboid(w, d, h, 24, labels=False) for w, d, h in dims], 40, [f'ลังที่ {i + 1}' for i in range(len(dims))])
    return re.sub(r'^<svg class="img"', '<svg style="width:72mm"', s)

def opts(*xs): return "<ul class='opts'>" + ''.join(f'<li>{CIRC[i]} {x}</li>' for i, x in enumerate(xs)) + '</ul>'
def fr(a, b): return f'<span class="fr"><i>{a}</i><i>{b}</i></span>'
def mixed(w, a, b): return f"<span class='nw'>{w}{fr(a, b)}</span>"

# ---------------- ข้อเสมือน 13 ข้อ (สลับลำดับจากข้อสอบจริง) ----------------
Q = []
def add(src, topic, q, ans, fig='', mc=False): Q.append(dict(src=src, topic=topic, q=q, ans=ans, fig=fig, mc=mc))

# 1 ← ข้อ 8 ร้อยละจากตาราง
fb, bd, no = 260, 136, 4; tot = fb + bd + no; assert tot == 400 and fb * 100 % tot == 0
add(8, 'ร้อยละจากตาราง', f"ตารางแสดงผลการสำรวจกีฬาที่นักเรียนชั้น ป.6 ชอบมากที่สุด<table class='tb'><tr><th>กีฬา</th><th>จำนวนนักเรียน (คน)</th></tr><tr><td>ฟุตบอล</td><td>{fb}</td></tr><tr><td>แบดมินตัน</td><td>{bd}</td></tr></table>ถ้ามีนักเรียนที่ไม่ได้ตอบแบบสำรวจ {no} คน จงหาว่านักเรียนที่ชอบฟุตบอลคิดเป็นกี่เปอร์เซ็นต์ของนักเรียนทั้งหมด", fb * 100 // tot)
# 2 ← ข้อ 3 ระยะห่างระหว่างเส้นขนาน
assert 8 ** 2 + 15 ** 2 == 17 ** 2 and 5 + 10 + 8 == 23
add(3, 'ระยะห่างระหว่างเส้นขนาน', "แผ่นป้ายรูปหกเหลี่ยม PQRSTU ดังรูป ถ้าด้าน PU ขนานกับด้าน ST จงหาว่าด้าน PU อยู่ห่างจากด้าน ST กี่เซนติเมตร", 6 + 9, fig_hexa())
# 3 ← ข้อ 14 ลบเศษส่วนคละ
r = Fr(25, 4) - Fr(17, 6); A_ = r.numerator // r.denominator; f_ = r - A_
add(14, 'ลบเศษส่วนคละ', f"น้องมะลิมีเชือกยาว {mixed(6, 1, 4)} เมตร ตัดไปผูกว่าว {mixed(2, 5, 6)} เมตร ถ้าเชือกที่เหลือยาว <span class='nw'>A{fr('B', 'C')}</span> เมตร โดยที่ <span class='nw'>A{fr('B', 'C')}</span> เป็นจำนวนคละ และ {fr('B', 'C')} เป็นเศษส่วนอย่างต่ำ จงหาค่าของ A + B + C", A_ + f_.numerator + f_.denominator)
# 4 ← ข้อ 10 มาตราส่วน (ตัวเลือก)
cm = 6 + 10; km = Fr(cm * 25000, 100000); assert km == 4
add(10, 'มาตราส่วน', "แผนที่หมู่บ้านใช้มาตราส่วน 1 : 25,000 วัดระยะทางบนแผนที่จากบ้านถึงตลาดได้ 6 เซนติเมตร และจากตลาดถึงวัดได้ 10 เซนติเมตร ดังรูป ถ้าแก้วปั่นจักรยานจากบ้านผ่านตลาดไปวัดตามเส้นทางนี้ ข้อใดคือระยะทางจริงที่แก้วปั่นจักรยาน"
    + opts('0.4 กิโลเมตร', '4 กิโลเมตร', '40 กิโลเมตร', '1.6 กิโลเมตร', '16 กิโลเมตร'), 2, fig_map(), True)
# 5 ← ข้อ 6 ปริมาตร (นับลูกบาศก์)
dims = [(5, 3, 4), (4, 4, 4), (7, 3, 3)]
add(6, 'ปริมาตร (นับลูกบาศก์)', "ร้านของเล่นใส่ลูกเต๋าขนาด 1 ลูกบาศก์หน่วย ลงในลังทรงสี่เหลี่ยมมุมฉาก 3 ใบ ดังรูป จงหาว่าลังใบที่มีความจุมากที่สุดจะใส่ลูกเต๋าได้ทั้งหมดกี่ลูก", max(w * d * h for w, d, h in dims), fig_boxes(dims))
# 6 ← ข้อ 1 ลำดับการดำเนินการ
v = 36 // 4 * 2 - 9 + 6
add(1, 'ลำดับการดำเนินการ', "จงหาค่าของ <div class='math'>36 ÷ 4 × 2 − 9 + 6</div>", v)
# 7 ← ข้อ 13 การอ่านกราฟเส้น
mon = ['ก.ค.', 'ส.ค.', 'ก.ย.', 'ต.ค.', 'พ.ย.', 'ธ.ค.']; vals = [26, 34, 42, 30, 22, 38]; price = 35
add(13, 'การอ่านกราฟเส้น', f"กราฟเส้นแสดงจำนวนแก้วน้ำลายการ์ตูนที่ร้านค้าแห่งหนึ่งขายได้ในแต่ละเดือน ถ้าร้านขายแก้วน้ำใบละ {price} บาท จงหาว่าเดือนที่ขายได้มากที่สุดกับเดือนที่ขายได้น้อยที่สุด ร้านได้เงินต่างกันกี่บาท", (max(vals) - min(vals)) * price, fig_line(mon, vals))
# 8 ← ข้อ 2 พื้นที่สี่เหลี่ยมด้านขนาน
add(2, 'พื้นที่สี่เหลี่ยมด้านขนาน', "สวนดอกไม้รูปสี่เหลี่ยมด้านขนาน KLMN ดังรูป ถ้าสวนดอกไม้นี้มีพื้นที่ 136 ตารางเมตร จงหาว่าด้าน LM ยาวกี่เมตร", 136 // 8, fig_para())
# 9 ← ข้อ 12 โจทย์ปัญหาอายุ
then = Fr(70 - 6) / Fr('3.2'); assert then.denominator == 1
add(12, 'โจทย์ปัญหาอายุ', "ปัจจุบันคุณตาอายุ 70 ปี เมื่อ 6 ปีที่แล้ว คุณตามีอายุเป็น 3.2 เท่าของอายุพี่มายด์ในขณะนั้น จงหาว่าปัจจุบันพี่มายด์อายุกี่ปี", int(then) + 6)
# 10 ← ข้อ 4 เศษส่วนที่เท่ากัน (ตัวเลือก)
pairs = [(10, 9, 24), (20, 18, 48), (30, 27, 72), (40, 30, 96), (50, 45, 120)]
ok = [Fr(a, d) == Fr(5, 12) and Fr(b, d) == Fr(3, 8) for a, b, d in pairs]; assert ok.count(False) == 1
add(4, 'เศษส่วนที่เท่ากัน', f"ครูให้นักเรียนเขียน {fr(5, 12)} และ {fr(3, 8)} ให้อยู่ในรูปเศษส่วนที่มีตัวส่วนเท่ากัน ข้อใด<u>ไม่</u>ถูกต้อง"
    + opts(*[f"{fr(a, d)} และ {fr(b, d)}" for a, b, d in pairs]), ok.index(False) + 1, mc=True)
# 11 ← ข้อ 9 พื้นที่รูปประกอบ (แปลน)
area = 5 * 4 + (3 * 4 - 1) + (4 * 6 - 1 * 2)
add(9, 'พื้นที่รูปประกอบ', "แปลนชั้นล่างของอาคารเรียนเป็นดังรูป ส่วนที่แรเงาคือบันไดและห้องเก็บของ ถ้าผนังที่อยู่ติดกันตั้งฉากกันทุกคู่ จงหาว่าผลรวมของพื้นที่ห้อง ก ห้อง ข และห้อง ค เป็นกี่ตารางเมตร โดยไม่พิจารณาความหนาของผนัง", area, fig_plan())
# 12 ← ข้อ 7 ปริมาตร (แทนที่น้ำ)
add(7, 'ปริมาตร (แทนที่น้ำ)', "ตู้ปลาทรงสี่เหลี่ยมมุมฉากใบหนึ่งมีน้ำอยู่ เมื่อนำปะการังเทียมใส่ลงไปจนจมมิดน้ำ พบว่าระดับน้ำสูงขึ้น 2 เซนติเมตร ดังรูป จงหาว่าปะการังเทียมมีปริมาตรกี่ลูกบาศก์เซนติเมตร", 30 * 15 * 2, fig_tank(30, 15, 20, 2, 11))
# 13 ← ข้อ 5 ปริมาตรทรงสี่เหลี่ยมมุมฉาก
wd, hh, per = 3, 5, 22; ln_ = per // 2 - wd
add(5, 'ปริมาตรทรงสี่เหลี่ยมมุมฉาก', f"กล่องของขวัญทรงสี่เหลี่ยมมุมฉาก มีฐานเป็นส่วนที่แรเงา ดังรูป ถ้าความยาวรอบรูปของฐานเป็น {per} เซนติเมตร จงหาว่ากล่องของขวัญใบนี้มีปริมาตรกี่ลูกบาศก์เซนติเมตร", wd * ln_ * hh, fig_cuboid(wd, ln_, hh))

# 14 ← ข้อ 16 การหารเหลือเศษ
cand = [n for n in range(51, 101) if n % 7 == 4 and n % 9 == 2]; assert cand == [74]
add(16, 'การหารเหลือเศษ', "แม่ค้ามีส้มเขียวหวานมากกว่า 50 ผล แต่ไม่เกิน 100 ผล ถ้าแบ่งใส่ถุง ถุงละ 7 ผล จะเหลือ 4 ผล แต่ถ้าแบ่งใส่ถุง ถุงละ 9 ผล จะเหลือ 2 ผล จงหาว่าแม่ค้ามีส้มเขียวหวานทั้งหมดกี่ผล", cand[0])

assert sorted(q['src'] for q in Q) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14, 16]
assert all(q['mc'] or 0 < q['ans'] < 1000 for q in Q)
EXPECT = [65, 15, 20, 2, 64, 15, 700, 17, 26, 4, 53, 900, 120, 74]
assert [q['ans'] for q in Q] == EXPECT, [q['ans'] for q in Q]

SOL = [
 f"ทั้งหมด 260 + 136 + 4 = 400 คน · ฟุตบอล {fr(260, 400)} × 100 = 65%",
 "ระยะห่าง = PQ + RS · = 6 + 9 = 15 ซม.",
 f"{mixed(6, 1, 4)} − {mixed(2, 5, 6)} = {fr(75, 12)} − {fr(34, 12)} · = {fr(41, 12)} = {mixed(3, 5, 12)} · A + B + C = 3 + 5 + 12 = 20",
 "บนแผนที่ 6 + 10 = 16 ซม. · จริง 16 × 25,000 = 400,000 ซม. · = 4 กม. → ②",
 "ลังที่ 1: 5 × 3 × 4 = 60 · ลังที่ 2: 4 × 4 × 4 = 64 · ลังที่ 3: 7 × 3 × 3 = 63 → 64",
 "คูณหารซ้ายไปขวาก่อน · 36 ÷ 4 × 2 = 9 × 2 = 18 · 18 − 9 + 6 = 15",
 "มากสุด ก.ย. 42 ใบ, น้อยสุด พ.ย. 22 ใบ · (42 − 22) × 35 = 700",
 "พื้นที่ = ฐาน × สูง · LM = 136 ÷ 8 = 17 ม.",
 "6 ปีที่แล้ว ตาอายุ 64 · พี่มายด์ 64 ÷ 3.2 = 20 · ปัจจุบัน 20 + 6 = 26",
 f"{fr(5, 12)} = {fr(40, 96)} ✓ · แต่ {fr(3, 8)} = {fr(36, 96)} ไม่ใช่ {fr(30, 96)} → ④",
 "ก = (12 − 3 − 4) × 4 = 20 · ข = 3 × 4 − 1 = 11 · ค = 4 × 6 − 1 × 2 = 22 → รวม 53",
 "ปริมาตรปะการัง = ปริมาตรน้ำที่สูงขึ้น · = 30 × 15 × 2 = 900",
 "ยาว + กว้าง = 22 ÷ 2 = 11 → ยาว = 8 · ปริมาตร 8 × 3 × 5 = 120",
 "หาร 9 เหลือ 2: 56, 65, 74, 83, 92 · ตัวที่หาร 7 เหลือ 4 คือ 74",
]
assert len(SOL) == len(Q)
for q, t in zip(Q, SOL): q['sol'] = t

# ---------------- จัดหน้า ----------------
GRADE = 'ประถมศึกษาปีที่ 6'; SET = 'ทดสอบหลังติว ชุดที่ 1'; N = len(Q); MIN = 45

def render(pages, out, title_sheet=True):
    qs = ''
    for n, it in enumerate(Q, 1):
        q = numfmt(one_line_math(fix_opts(it['q'])))
        fig = it['fig']
        if fig and "<ul class='opts" in q:
            i = q.index("<ul class='opts"); body = q[:i] + f'<div class="fig">{fig}</div>' + q[i:]
        else: body = q + (f'<div class="fig">{fig}</div>' if fig else '')
        qs += f'<div class="q" data-n="{n}"><div class="n">{n}</div><div class="b">{body}</div></div>'
    title = f'''<div class="title"><h1>ข้อสอบเสมือนเพื่อทดสอบความเข้าใจ</h1><div class="msg">ข้อสอบคล้าย TEDET ชั้นประถมศึกษาปีที่ 6 ปี 2564</div>
<h2>วิชาคณิตศาสตร์ ชั้น{GRADE}</h2><div class="set">{SET}</div></div>
<div class="who"><div>ชื่อ-นามสกุล</div><div>โรงเรียน</div></div>'''
    note = f'''<div class="note"><b>คำชี้แจง</b><ol>
<li>ข้อสอบคณิตศาสตร์ มีทั้งหมด {N} ข้อ</li>
<li>กรณีที่ข้อสอบเป็นแบบมีตัวเลือก ให้ตอบหมายเลขข้อที่ถูกต้องที่สุดเพียงข้อเดียว</li>
<li>กรณีที่ข้อสอบต้องคำนวณหาคำตอบ คำตอบที่ได้จะเป็นจำนวนที่ไม่เกิน 3 หลักเท่านั้น คือ หลักหน่วย หลักสิบ และหลักร้อย</li>
<li>เวลาในการทำข้อสอบคณิตศาสตร์ {MIN} นาที</li></ol></div>'''
    half = (N + 1) // 2
    rows = lambda f: ''.join(f(n, it) for n, it in enumerate(Q, 1))
    sheet_row = lambda n, it: f'<div class="row"><span class="k">{n}</span>' + (f'<span class="mc">{"".join(CIRC)}</span>' if it['mc'] else '<span class="bx"></span>') + '</div>'
    key_row = lambda n, it: f'<div class="row"><span class="k">{n}</span><span class="a">{CIRC[it["ans"] - 1] if it["mc"] else it["ans"]}</span><span class="s">{it["topic"]} · ข้อจริง {it["src"]}</span></div>'
    sheet = f'<div class="sheet"><h3>กระดาษคำตอบ · {SET}</h3><div class="who"><div>ชื่อ-นามสกุล</div><div>โรงเรียน</div></div><div class="grid" style="grid-template-rows:repeat({half},1fr)">{rows(sheet_row)}</div></div>'
    key_row2 = lambda n, it: (f'<div class="kr"><div class="kh"><span class="k">{n}</span><span class="a">{CIRC[it["ans"] - 1] if it["mc"] else it["ans"]}</span>'
        f'<span class="s">{it["topic"]} · ข้อจริง {it["src"]}</span></div><div class="ks">{"".join(f'<div>{numfmt(x)}</div>' for x in it["sol"].split(" · "))}</div></div>')
    key = (f'<div class="sheet"><h3>เฉลยพร้อมวิธีคิด · {SET}</h3><div class="grid kg" style="grid-template-columns:minmax(0,1fr) minmax(0,1fr);grid-template-rows:repeat({half},1fr)">{rows(key_row2)}</div></div>'
        '<style>.kr{border-bottom:.25mm dotted #aaa;padding:.5mm 0;display:flex;flex-direction:column;justify-content:center}'
        '.kh{display:flex;align-items:center;gap:3mm}.kh .k{flex:0 0 7.5mm;height:7.5mm;border:.4mm solid #222;border-radius:1.8mm;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:11pt}'
        '.kh .a{font-weight:700;font-size:15pt;min-width:11mm}.kh .s{font-size:10pt;color:#555}'
        '.ks .nw{display:inline-block;max-width:100%}.ks{margin:.6mm 0 0 10.5mm;font-size:11.5pt;line-height:1.35;background:#f4f4f4;border-radius:1.5mm;padding:1mm 2.5mm}</style>')
    hd = f'<div class="hd"><span>วิชาคณิตศาสตร์ {GRADE}</span><span>{SET}</span></div>'
    js = """<script>
document.fonts.ready.then(()=>{
 const pool=document.getElementById('pool'),T=document.getElementById('tpl'),HD=T.dataset.hd;let pg=0,cols=[];
 function newPage(first){pg++;const p=document.createElement('div');p.className='page';
   p.innerHTML=`${HD}<div class="frame">${first?T.dataset.title:''}<div class="cols"><div class="col"></div><div class="col"></div></div></div><div class="ft">${pg}<small>Math by T'Yasmin</small></div>`;
   document.body.insertBefore(p,pool);cols=[...p.querySelectorAll('.col')];
   if(first)cols[0].insertAdjacentHTML('beforeend',T.dataset.note);}
 function plain(html){pg++;const p=document.createElement('div');p.className='page';
   p.innerHTML=`${HD}<div class="frame">${html}</div><div class="ft">${pg}<small>Math by T'Yasmin</small></div>`;document.body.insertBefore(p,pool);}
 const sec=JSON.parse(T.dataset.pages);
 if(sec.includes('q')){
 pool.querySelectorAll('.math,table.tb,table.mt').forEach(el=>{const pw=el.parentElement.clientWidth,w=el.getBoundingClientRect().width;if(w>pw)el.style.zoom=(pw/w*0.97).toFixed(3);});
 newPage(true);
 const over=c=>c.scrollHeight>c.clientHeight+1;
 const QS=[...pool.querySelectorAll('.q')];let bad=[];
 const G=[4,5,5];let k=0;for(const gn of G){if(k)newPage(false);const g=QS.slice(k,k+gn),sp=Math.ceil(gn/2),first=!k;k+=gn;
   const tries=gn==5?[3,2,4]:first?[2,1,3]:[2,3,1];let ok=false;
   for(const t of tries){g.forEach((q,i)=>cols[i<t?0:1].appendChild(q));if(!cols.some(over)){ok=true;break;}}
   if(!ok){g.forEach((q,i)=>cols[i<sp?0:1].appendChild(q));bad.push(pg);}}
 document.body.dataset.over=bad.join(',');
 document.querySelectorAll('.col').forEach(c=>c.querySelectorAll('.q').forEach(q=>q.classList.add('grow')));}
 sec.filter(s=>s!=='q').forEach(id=>plain(document.getElementById(id).innerHTML));
 pool.remove();document.body.dataset.pages=pg;document.body.dataset.done=1;});
</script>"""
    esc = lambda s: s.replace('&', '&amp;').replace('"', '&quot;')
    html = (f'<!doctype html><meta charset=utf-8><title>{SET} · TEDET ป.6 2564</title><style>{CSS}</style><body>'
            f'<div id="tpl" data-pages="{esc(json.dumps(pages))}" data-hd="{esc(hd)}" data-title="{esc(title)}" data-note="{esc(note)}"></div>'
            f'<template id="sheet">{sheet}</template><template id="key">{key}</template>'
            f'<div id="pool">{qs}</div>{js}</body>')
    open(out, 'w', encoding='utf-8').write(html)

render(['q', 'sheet'], 'post_t6_1.html')
render(['key'], 'post_t6_1_key.html')
print('ok', N)
