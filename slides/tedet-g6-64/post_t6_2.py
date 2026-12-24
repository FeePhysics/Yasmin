# ทดสอบหลังติว ชุดที่ 2 · TEDET ป.6 2564 (ข้อ 17, 18, 19, 23, 24, 26, 27)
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

def fig_plan():  # แปลน 12 × 7 ม.: ก 5×4, ข (12−5)×4, ทางเดินกว้าง 1, ค 6×2, ห้องน้ำ
    u = 56; ox, oy = 150, 100
    P_ = lambda x, y: (ox + x * u, oy + y * u)
    G = '#777'
    ext = lambda x1, y1, x2, y2: f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{G}" stroke-width="1.3" stroke-dasharray="4 4"/>'
    b = ('<defs><pattern id="ht" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
         '<rect width="12" height="12" fill="#ececec"/><line x1="0" y1="0" x2="0" y2="12" stroke="#b0b0b0" stroke-width="3"/></pattern></defs>')
    b += poly([P_(0, 4), P_(12, 4), P_(12, 5), P_(0, 5)], 'url(#ht)', 0)
    b += poly([P_(6, 5), P_(12, 5), P_(12, 7), P_(6, 7)], 'url(#ht)', 0)
    for r in ([(0, 0), (5, 0), (5, 4), (0, 4)], [(5, 0), (12, 0), (12, 4), (5, 4)], [(0, 5), (6, 5), (6, 7), (0, 7)],
              [(0, 4), (12, 4), (12, 5), (0, 5)], [(6, 5), (12, 5), (12, 7), (6, 7)]):
        b += poly([P_(*q) for q in r], 'none', 4)
    for (x, y), t in ((P_(2.5, 2.3), 'ห้อง ก'), (P_(8.5, 2.3), 'ห้อง ข'), (P_(3, 6.3), 'ห้อง ค')): b += tx(x, y, t, 36)
    for (x, y), t in ((P_(6, 4.68), 'ทางเดิน'), (P_(9, 6.3), 'ห้องน้ำ')):
        b += f'<rect x="{x - 70:.1f}" y="{y - 33:.1f}" width="140" height="44" rx="8" fill="#fff"/>' + tx(x, y, t, 31)
    # เส้นประต่อ
    for x in (0, 5): b += ext(*P_(x, 0), *P_(x, -0.75))
    for y in (0, 4, 5, 7): b += ext(*P_(0, y), *P_(-0.85, y))
    for x in (0, 6, 12): b += ext(*P_(x, 7), *P_(x, 8.55 if x != 6 else 7.75))
    # เส้นบอกระยะ
    b += dim(*P_(0, -0.55), *P_(5, -0.55), '5 ม.', fs=36, pos=-1)
    b += dim(*P_(-0.65, 0), *P_(-0.65, 4), '4 ม.', side=-1, fs=36)
    b += dim(*P_(-0.65, 4), *P_(-0.65, 5), '1 ม.', side=-1, fs=33)
    b += dim(*P_(-0.65, 5), *P_(-0.65, 7), '2 ม.', side=-1, fs=36)
    b += dim(*P_(0, 7.55), *P_(6, 7.55), '6 ม.', fs=36, pos=1)
    b += dim(*P_(0, 8.4), *P_(12, 8.4), '12 ม.', fs=36, pos=1)
    return S(ox + 12 * u + 30, oy + 8.4 * u + 66, b, 80, 0, 0)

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

# ---------------- ข้อเสมือน ชุดที่ 2 (จากข้อ 17, 18, 19, 23, 24, 26, 27 ที่ครูวงไว้) ----------------
def fig_sier():  # รูปที่ 1, 2 (สามเหลี่ยมแบ่งย่อย ระบาย 3 มุม)
    def tri(x, y, s, lv):
        h = s * math.sqrt(3) / 2
        if lv == 0: return poly([(x, y), (x + s, y), (x + s / 2, y - h)], '#9a9a9a', 1.6)
        return tri(x, y, s / 2, lv - 1) + tri(x + s / 2, y, s / 2, lv - 1) + tri(x + s / 4, y - h / 2, s / 2, lv - 1)
    s = 230; h = s * math.sqrt(3) / 2; b = ''
    for k, x0 in ((1, 20), (2, 300)):
        b += poly([(x0, h + 20), (x0 + s, h + 20), (x0 + s / 2, 20)], '#fff', 2.6) + tri(x0, h + 20, s, k)
        b += tx(x0 + s / 2, h + 62, f'รูปที่ {k}', 24)
    return S(550, h + 80, b, 70)
def fig_pins(n=12, step=5, draw=3):
    cx, cy, r = 190, 175, 135; b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{K}" stroke-width="2"/>'
    P_ = lambda i: (cx + r * math.sin(2 * math.pi * (i - 1) / n), cy - r * math.cos(2 * math.pi * (i - 1) / n))
    i = 1
    for _ in range(draw):
        j = (i - 1 + step) % n + 1; b += ln(*P_(i), *P_(j), 3); i = j
    for i in range(1, n + 1):
        x, y = P_(i); b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{K}"/>'
        tx_, ty_ = cx + (r + 26) * math.sin(2 * math.pi * (i - 1) / n), cy - (r + 26) * math.cos(2 * math.pi * (i - 1) / n)
        b += tx(tx_, ty_ + 9, i, 24)
    return S(380, 355, b, 52)
def fig_tiles():
    u = 22; b = ''; x0 = 10
    for n in (1, 2, 3):
        m = n + 2
        for r in range(m):
            for c in range(m):
                inner = 0 < r < m - 1 and 0 < c < m - 1
                b += f'<rect x="{x0 + c * u}" y="{130 - m * u + r * u}" width="{u}" height="{u}" fill="{"#f2f2f2" if inner else "#555"}" stroke="{K}" stroke-width="1.4"/>'
        b += tx(x0 + m * u / 2, 160, f'รูปที่ {n}', 17)
        x0 += m * u + 34
    b += tx(x0 - 8, 110, '…', 30)
    return S(x0 + 16, 172, b, 66)
def fig_scale():
    b = ln(70, 80, 470, 80, 3)
    for x, t in ((70, 'บ้านคุณยาย'), (470, 'สวนทุเรียน')): b += f'<circle cx="{x}" cy="80" r="9" fill="{K}"/>' + tx(x, 48, t, 24)
    b += tx(270, 118, '16 ซม.', 26)
    b += f'<rect x="95" y="145" width="350" height="44" rx="8" fill="#fff" stroke="{K}" stroke-width="1.8"/>' + tx(270, 176, 'มาตราส่วน 1 : 150,000', 23)
    return S(540, 200, b, 66)
def bar_chart(vals, labs, mx=20):
    x0, y0, gap = 118, 10, 42; bw = 200 / mx; b = ''
    for v in range(0, mx + 1, 5):
        b += ln(x0 + v * bw, y0, x0 + v * bw, y0 + gap * len(vals), 1.2 if v % 10 == 0 else .6) + tx(x0 + v * bw, y0 + gap * len(vals) + 30, v, 23, w=600)
    for i, (v, l) in enumerate(zip(vals, labs)):
        y = y0 + i * gap + 7
        b += f'<rect x="{x0}" y="{y}" width="{v * bw:.1f}" height="{gap - 14}" fill="#9a9a9a" stroke="{K}" stroke-width="1.3"/>' + tx(x0 - 8, y + 22, l, 25, 'end', 600)
    b += ln(x0, y0 - 4, x0, y0 + gap * len(vals), 2.2)
    return S(352, y0 + gap * len(vals) + 38, b, 36)

Q = []
def add(src, topic, q, ans, fig='', mc=False): Q.append(dict(src=src, topic=topic, q=q, ans=ans, fig=fig, mc=mc))

# 1 ← ข้อ 19 อัตราส่วน (การผสมสี)
red = Fr(40) * Fr(3, 8) + Fr(27) * Fr(2, 9); assert red == 21
add(19, 'อัตราส่วน (การผสม)', "<div class='box'>• สีม่วง เกิดจากการผสมสีแดงกับสีน้ำเงิน ในอัตราส่วนโดยน้ำหนักเป็น 3 : 5<br>• สีส้ม เกิดจากการผสมสีแดงกับสีเหลือง ในอัตราส่วนโดยน้ำหนักเป็น 2 : 7</div>ถ้าน้องพลอยต้องการสีม่วง 40 กรัม และสีส้ม 27 กรัม จงหาว่าน้องพลอยต้องใช้สีแดงทั้งหมดกี่กรัม", int(red))
# 2 ← ข้อ 27 พื้นที่แบบรูปสามเหลี่ยม
area = Fr(256) * Fr(3, 4) ** 3; assert area == 108
add(27, 'พื้นที่ (แบบรูปสามเหลี่ยม)', "แผ่นกระดาษรูปสามเหลี่ยมด้านเท่ามีพื้นที่ 256 ตารางเซนติเมตร ลากเส้นเชื่อมจุดกึ่งกลางของแต่ละด้าน ได้สามเหลี่ยมด้านเท่าเล็ก 4 รูป แล้วระบายสีเฉพาะ 3 รูปที่มุม ได้รูปที่ 1 จากนั้นทำแบบเดียวกันกับสามเหลี่ยมที่ระบายสีทุกรูป ได้รูปที่ 2 ดังรูป ถ้าทำเช่นนี้ไปเรื่อย ๆ จงหาว่าพื้นที่ส่วนที่ระบายสีใน<u>รูปที่ 3</u> เป็นกี่ตารางเซนติเมตร", int(area), fig_sier())
# 3 ← ข้อ 24 มาตราส่วนกับความเร็ว
km = 16 * 150000 / 100000; mins = km * 2 / 72 * 60; assert km == 24 and mins == 40
add(24, 'มาตราส่วนกับความเร็ว', "แผนที่ฉบับหนึ่งใช้มาตราส่วน 1 : 150,000 วัดระยะทางจากบ้านคุณยายถึงสวนทุเรียนบนแผนที่ได้ 16 เซนติเมตร ดังรูป ถ้าคุณพ่อขับรถจากบ้านคุณยายไปสวนทุเรียนแล้วขับกลับตามเส้นทางเดิม ด้วยอัตราเร็วคงที่ 72 กิโลเมตรต่อชั่วโมง จงหาว่าคุณพ่อใช้เวลาขับรถทั้งหมดกี่นาที", int(mins), fig_scale())
# 4 ← ข้อ 18 แผนภูมิแท่ง (ตัวเลือก)
FR = ['มะม่วง', 'ทุเรียน', 'เงาะ', 'มังคุด']
mm = 19; tu = mm - 6; ng = mk = (60 - mm - tu) // 2; assert mm + tu + ng + mk == 60 and ng == 14
cands = [(19, 14, 13, 14), (13, 19, 14, 14), (19, 13, 14, 14), (19, 13, 15, 15), (19, 13, 14, 12)]
assert cands.index((mm, tu, ng, mk)) == 2 and sum(1 for c in cands if c == (mm, tu, ng, mk)) == 1
grid = "<div class='bopts'>" + ''.join(f"<div><span class='cn'>{CIRC[i]}</span>{bar_chart(c, FR)}</div>" for i, c in enumerate(cands)) + "</div>"
add(18, 'แผนภูมิแท่ง', "<div class='box'>ครูสำรวจผลไม้ที่นักเรียน 60 คนชอบมากที่สุด โดยแต่ละคนเลือกได้ 1 ชนิด พบว่า<br>• นักเรียนชอบมะม่วง 19 คน<br>• นักเรียนที่ชอบทุเรียน น้อยกว่านักเรียนที่ชอบมะม่วงอยู่ 6 คน<br>• นักเรียนที่ชอบเงาะ มีจำนวนเท่ากับนักเรียนที่ชอบมังคุด</div>ข้อใดเป็นแผนภูมิแท่งที่นำเสนอผลการสำรวจนี้ได้ถูกต้อง <span style='font-size:.9em'>(แกนนอนคือจำนวนนักเรียน หน่วยเป็นคน)</span>", 3, grid, True)
# 5 ← ข้อ 26 แบบรูป (ข้ามพหุคูณ)
seq = [k for k in range(1, 500) if k % 7]; assert seq[99] == 116
add(26, 'แบบรูป (ข้ามพหุคูณ)', "น้องต้นเขียนจำนวนนับตั้งแต่ 1 ไปเรื่อย ๆ โดย<u>ไม่เขียน</u>จำนวนที่เป็นพหุคูณของ 7 ได้ดังนี้<div class='math'>1, 2, 3, 4, 5, 6, 8, 9, 10, …</div>จงหาว่าจำนวนที่น้องต้นเขียนเป็นตัวที่ 100 คือจำนวนใด", seq[99])
# 6 ← ข้อ 23 เส้นขนานในวงกลม
n, st = 10, 7  # ข้าม 6 ตัว ตามเข็มนาฬิกา = เลื่อนไป 7 ตำแหน่ง
pts = [(math.sin(2 * math.pi * i / n), math.cos(2 * math.pi * i / n)) for i in range(n)]
ch = []; i = 0
while True:
    j = (i + st) % n; ch.append((i, j)); i = j
    if i == 0: break
assert len(ch) == 10
def par(a, b):
    (p, q), (r, s) = a, b
    v1 = (pts[q][0] - pts[p][0], pts[q][1] - pts[p][1]); v2 = (pts[s][0] - pts[r][0], pts[s][1] - pts[r][1])
    return abs(v1[0] * v2[1] - v1[1] * v2[0]) < 1e-9
pairs = sum(par(ch[a], ch[b]) for a in range(len(ch)) for b in range(a + 1, len(ch))); assert pairs == 5
chain = ' → '.join(str(a + 1) for a, _ in ch) + ' → 1'; assert chain.startswith('1 → 8 → 5 → 2')
add(23, 'เส้นขนานในวงกลม', "น้องมายด์ปักหมุด 10 ตัวบนเส้นรอบวงของวงกลม โดยหมุดที่อยู่ติดกันห่างเท่ากันทุกคู่ แล้วพันด้ายจากหมุดตัวที่ 1 โดย<u>ข้ามหมุดไปทีละ 6 ตัว</u>ตามเข็มนาฬิกา (1 → 8 → 5 → …) ดังรูป ทำเช่นนี้ไปเรื่อย ๆ จนกลับมาที่หมุดตัวที่ 1 จงหาว่าเส้นด้ายในผลงานนี้มีเส้นที่ขนานกันทั้งหมดกี่คู่", pairs, fig_pins(10, 7))
# 7 ← ข้อ 17 แบบรูป (สี่เหลี่ยม)
k = 10; tot = (k + 2) ** 2; wh = k * k; bl = tot - wh; assert bl == 4 * k + 4
add(17, 'แบบรูป (สี่เหลี่ยม)', "ปูกระเบื้องสีขาวและสีดำเป็นรูปสี่เหลี่ยมจัตุรัสตามแบบรูปดังรูป จงหาว่าในรูปที่ 10 ใช้กระเบื้องสีขาวและสีดำต่างกันกี่แผ่น", wh - bl, fig_tiles())

assert sorted(q['src'] for q in Q) == [17, 18, 19, 23, 24, 26, 27]
EXPECT = [21, 108, 40, 3, 116, 5, 56]
assert [q['ans'] for q in Q] == EXPECT, [q['ans'] for q in Q]
SOL = [
 f"สีม่วง 40 กรัม แบ่ง 8 ส่วน → แดง 3 ส่วน = 15 กรัม · สีส้ม 27 กรัม แบ่ง 9 ส่วน → แดง 2 ส่วน = 6 กรัม · รวม 15 + 6 = 21",
 f"ทุกครั้งที่ทำ ส่วนที่ระบายเหลือ {fr(3, 4)} ของเดิม · รูปที่ 1: 256 × {fr(3, 4)} = 192 · รูปที่ 2: 192 × {fr(3, 4)} = 144 · รูปที่ 3: 144 × {fr(3, 4)} = 108",
 "ระยะจริง 16 × 150,000 = 2,400,000 ซม. = 24 กม. · ไปกลับ 48 กม. · เวลา 48 ÷ 72 ชม. = 40 นาที",
 "ทุเรียน 19 − 6 = 13 · เงาะ + มังคุด = 60 − 19 − 13 = 28 → คนละ 14 · มะม่วง 19, ทุเรียน 13, เงาะ 14, มังคุด 14 → ③",
 "ทุก 7 จำนวน เขียนได้ 6 จำนวน · 100 = 6 × 16 + 4 → ผ่าน 16 ชุด · 16 × 7 = 112 · ตัวที่ 100 = 112 + 4 = 116",
 "ต่อเส้นครบ 10 เส้น · 1→8→5→2→9→6→3→10→7→4→1 · คู่ที่ขนานกัน 5 คู่ ได้แก่ · 1–8 กับ 3–6,  5–8 กับ 3–10 · 2–5 กับ 7–10,  2–9 กับ 4–7 · 6–9 กับ 1–4",
 "รูปที่ n: ทั้งหมด (n + 2) × (n + 2) · ขาว n × n · รูปที่ 10: ทั้งหมด 12 × 12 = 144 · ขาว 10 × 10 = 100 · ดำ 144 − 100 = 44 · ต่างกัน 100 − 44 = 56",
]
assert len(SOL) == len(Q)
for q, t in zip(Q, SOL): q['sol'] = t

EXTRA_CSS = """.box{border:.35mm solid #444;border-radius:2.5mm;padding:1.5mm 3mm;margin:1.5mm 0 2mm;line-height:1.45}
.bopts{display:grid;grid-template-columns:1fr 1fr;gap:3mm 1mm;text-align:left;margin-top:2mm}.bopts>div{display:flex;align-items:flex-start;gap:1mm}
.bopts .cn{font-size:13pt;font-weight:600;line-height:1}.bopts svg{filter:grayscale(1);flex:none;width:29.5mm !important;max-width:none !important}"""
CSS = CSS + EXTRA_CSS
# ---------------- จัดหน้า ----------------
GRADE = 'ประถมศึกษาปีที่ 6'; SET = 'ทดสอบหลังติว ชุดที่ 2'; N = len(Q); MIN = 25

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
 const G=[3,4];let k=0;for(const gn of G){if(k)newPage(false);const g=QS.slice(k,k+gn),sp=Math.ceil(gn/2),first=!k;k+=gn;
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

render(['q', 'sheet'], 'post_t6_2.html')
render(['key'], 'post_t6_2_key.html')
print('ok', N)
