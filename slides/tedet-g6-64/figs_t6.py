# ภาพอธิบายเพิ่มเติมสำหรับ TEDET ป.6 2564
import math
from figs_ted import *

def cuboid(w, d, h, u=34, labels=True, fill=YLL, cubes=True):
    """ทรงสี่เหลี่ยมมุมฉากแบบมองเฉียง w กว้าง, d ลึก, h สูง (หน่วย)"""
    dx, dy = 0.5 * u, -0.35 * u; ox, oy = 20, 20 + d * -dy + h * u
    P = lambda x, y, z: (ox + x * u + y * dx, oy - z * u + y * dy)
    pg = lambda pts, f: f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="{f}" stroke="{K}" stroke-width="2.5" stroke-linejoin="round"/>'
    b = pg([P(0, 0, 0), P(w, 0, 0), P(w, 0, h), P(0, 0, h)], fill) + pg([P(w, 0, 0), P(w, d, 0), P(w, d, h), P(w, 0, h)], GRN) + pg([P(0, 0, h), P(w, 0, h), P(w, d, h), P(0, d, h)], '#fff')
    if cubes:
        for i in range(1, w): b += L(*P(i, 0, 0), *P(i, 0, h), GR, 1.2) + L(*P(i, 0, h), *P(i, d, h), GR, 1.2)
        for k in range(1, h): b += L(*P(0, 0, k), *P(w, 0, k), GR, 1.2) + L(*P(w, 0, k), *P(w, d, k), GR, 1.2)
        for j in range(1, d): b += L(*P(w, j, 0), *P(w, j, h), GR, 1.2) + L(*P(0, j, h), *P(w, j, h), GR, 1.2)
    if labels:
        b += T((P(0, 0, 0)[0] + P(w, 0, 0)[0]) / 2, P(0, 0, 0)[1] + 24, f'{w}', 18, fill=RED) + T(P(w, d / 2, 0)[0] + 16, P(w, d / 2, 0)[1] + 14, f'{d}', 18, 'start', RED) + T(P(0, 0, h / 2)[0] - 10, P(0, 0, h / 2)[1] + 6, f'{h}', 18, 'end', RED)
    Wd = P(w, d, 0)[0] + 50; Hd = oy + 34
    return svg(Wd, Hd, b)

def parallel_angles(theta=60, labels=(('a', 'obtuse'), ('b', 'acute'), ('c', 'obtuse'), ('d', 'acute'))):
    W, H = 460, 230; y1, y2 = 70, 160; t = math.radians(theta)
    b = L(30, y1, W - 30, y1) + L(30, y2, W - 30, y2)
    for x0 in (170, 320):
        b += L(x0 - 120 / math.tan(t), y2 + 50, x0 + (y2 - y1 + 50) / math.tan(t) * 0 + 120 / math.tan(t) + (y2 - y1) / math.tan(t), y1 - 50, K, 2.5)
    def X(x0, y): return x0 + (y2 - y) / math.tan(t)
    b += T(X(170, y1) - 26, y1 - 12, f'{180 - theta}°', 17, fill=OL) + T(X(170, y1) + 26, y1 + 22, f'{theta}°', 17, fill=RED)
    b += T(X(320, y1) + 26, y1 - 12, f'{theta}°', 17, fill=RED) + T(X(170, y2) - 30, y2 + 24, f'{theta}°', 17, fill=RED) + T(X(320, y2) + 30, y2 + 24, f'{180 - theta}°', 17, fill=OL)
    return svg(W, H, b)

def star(n, step, hl_pairs=True):
    cx = cy = 130; r = 110; pts = [(cx + r * math.sin(2 * math.pi * k / n), cy - r * math.cos(2 * math.pi * k / n)) for k in range(n)]
    cols = [RED, OL, '#3D7CC9', '#B8901A', '#8E44AD', '#16A085', '#D35400']
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GR}" stroke-width="2"/>'
    chords = [(k, (k + step) % n) for k in range(n)]
    for i, j in chords:
        s = (i + j) % n; c = cols[s % len(cols)] if hl_pairs else K
        b += L(*pts[i], *pts[j], c, 2.6)
    for k, (x, y) in enumerate(pts): b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{K}"/>' + T(cx + (r + 16) * math.sin(2 * math.pi * k / n), cy - (r + 16) * math.cos(2 * math.pi * k / n) + 6, k + 1, 15)
    return svg(260, 260, b)

def sierpinski(levels, size=300):
    h = size * math.sqrt(3) / 2; b = f'<polygon points="10,{h + 10} {size + 10},{h + 10} {size / 2 + 10},10" fill="{YL}" stroke="{K}" stroke-width="2"/>'
    def rec(x, y, s, lv):
        nonlocal b
        if lv == 0: return
        hh = s * math.sqrt(3) / 2
        b += f'<polygon points="{x + s / 4},{y - hh / 2} {x + 3 * s / 4},{y - hh / 2} {x + s / 2},{y}" fill="#fff" stroke="{K}" stroke-width="1.2"/>'
        rec(x, y, s / 2, lv - 1); rec(x + s / 2, y, s / 2, lv - 1); rec(x + s / 4, y - hh / 2, s / 2, lv - 1)
    rec(10, h + 10, size, levels)
    return svg(size + 20, h + 20, b)

def beads(n, inner=True):
    N = n + 2; u = 30; b = ''
    for r in range(N):
        for c in range(N):
            white = inner and 0 < r < N - 1 and 0 < c < N - 1
            b += f'<circle cx="{20 + c * u}" cy="{20 + r * u}" r="11" fill="{"#fff" if white else K}" stroke="{K}" stroke-width="2"/>'
    return svg(40 + (N - 1) * u, 40 + (N - 1) * u, b)

def fold_strip(a70, a50):
    """แสดงมุมบนแถบกระดาษ: มุมที่จุดยอดบนและล่าง"""
    W, H = 460, 200; b = R(20, 50, 420, 110, '#fff', 2, K) + L(20, 50, 440, 50, K, 2, '7 6') + L(20, 160, 440, 160, K, 2, '7 6')
    V = (230, 50); P = (160, 160); Q = (300, 160)
    b += f'<polygon points="{V[0]},{V[1]} {P[0]},{P[1]} {Q[0]},{Q[1]}" fill="{YLL}" stroke="{K}" stroke-width="2.5"/>'
    b += T(V[0], V[1] + 34, f'{a70}°', 16) + T(P[0] + 22, P[1] - 10, f'{180 - a70 - a50}°', 16, fill=RED) + T(Q[0] - 22, Q[1] - 10, f'{a50}°', 16, fill=RED)
    return svg(W, H, b)

def minibar(vals, names=('ปารีส', 'ปักกิ่ง', 'ลอนดอน', 'ซิดนีย์'), maxv=24):
    """แผนภูมิแท่งแนวตั้งขนาดเล็ก ตัวอักษรใหญ่ (สำหรับตัวเลือกในโจทย์)"""
    W, H = 276, 268; x0, y0, y1 = 36, 34, 214; Y = lambda v: y1 - v / maxv * (y1 - y0)
    b = ''
    for v in range(0, maxv + 1, 5): b += L(x0, Y(v), W - 4, Y(v), '#ddd', 1.5) + T(x0 - 5, Y(v) + 6, v, 16, 'end', '#555')
    b += L(x0, y1, W - 4, y1, K, 2.5) + L(x0, y0 - 8, x0, y1, K, 2.5)
    for i, (n, v) in enumerate(zip(names, vals)):
        x = x0 + 8 + i * 58
        b += R(x, Y(v), 44, y1 - Y(v), GRN, 2.5, OL) + T(x + 22, Y(v) - 6, v, 26, fill=OL) + T(x + 22, y1 + 22 + (i % 2) * 24, n, 20)
    return svg(W, H + 20, b)
