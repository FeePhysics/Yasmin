# ภาพอธิบายสำหรับหน้าเฉลย TEDET ป.5 2564 (SVG) — ลายเส้นชัด สีเขียวขี้ม้า/เหลือง
import math
K = '#111111'; OL = '#5E6E2B'; YL = '#F2C230'; YLL = '#FFF1B8'; GRN = '#DDE8B8'; RED = '#D9534F'; GR = '#A8A8A8'; BL = '#7FA7D9'
F = 'font-family="Mali, sans-serif" font-weight="700"'
def svg(w, h, b): return f'<svg class="img" viewBox="0 0 {w:.0f} {h:.0f}" xmlns="http://www.w3.org/2000/svg">{b}</svg>'
def T(x, y, s, size=20, anchor='middle', fill=K): return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{size}" text-anchor="{anchor}" fill="{fill}">{s}</text>'
def R(x, y, w, h, fill='#fff', sw=2.5, stroke=K, rx=0): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def L(x1, y1, x2, y2, c=K, w=2.5, dash=''): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"{" stroke-dasharray=" + chr(34) + dash + chr(34) if dash else ""}/>'

def tape(n, shade, label_total='', label_shade='', unit=None, colors=None, W=520):
    """แถบเศษส่วน n ช่อง ระบาย shade ช่องแรก (หรือรายการสีต่อช่อง)"""
    cw = W / n; b = ''
    for i in range(n):
        fill = (colors[i] if colors else (YL if i < shade else '#fff'))
        b += R(10 + i * cw, 40, cw, 54, fill)
        if unit is not None: b += T(10 + i * cw + cw / 2, 75, unit, 17)
    if label_total: b += L(10, 112, 10 + W, 112, OL, 2) + T(10 + W / 2, 136, label_total, 19, fill=OL)
    if label_shade and shade: b += L(10, 26, 10 + shade * cw, 26, RED, 2) + (T(10 + shade * cw / 2, 20, label_shade, 18, fill=RED) if shade * cw > 120 else T(10, 18, label_shade, 18, 'start', RED))
    return svg(W + 20, 146 if label_total else 104, b)

def numline(lo, hi, step, marks, hl=(), fmt=lambda v: f'{v:g}'):
    """เส้นจำนวน marks = [(ค่า, ป้าย, สี)]"""
    W = 560; X = lambda v: 30 + (v - lo) / (hi - lo) * (W - 60); b = L(20, 70, W - 10, 70, K, 3)
    v = lo; k = 0
    while v <= hi + 1e-9:
        b += L(X(v), 62, X(v), 78, K, 2) + T(X(v), 100, fmt(round(v, 6)), 15); v = lo + (k := k + 1) * step
    for a, c_ in hl: b += f'<rect x="{X(a):.1f}" y="58" width="{X(c_) - X(a):.1f}" height="24" fill="{YLL}" stroke="{YL}" stroke-width="2"/>'
    b += L(20, 70, W - 10, 70, K, 3)
    last = -999; lvl = 0
    for val, lab, col in sorted(marks):
        lvl = (lvl + 1) % 2 if X(val) - last < 34 else 0; last = X(val)
        b += f'<circle cx="{X(val):.1f}" cy="70" r="8" fill="{col}" stroke="#fff" stroke-width="2"/>' + T(X(val), 44 - 22 * lvl, lab, 16, fill=col)
    return svg(W, 112, b)

def rects(items, W=None, H=None, scale=16, pad=30, dims=()):
    """items: [(x, y, w, h, fill, label)] หน่วยจริง · dims: [(x1,y1,x2,y2,text)] เส้นบอกความยาว"""
    xs = [x + w for x, y, w, h, *_ in items]; ys = [y + h for x, y, w, h, *_ in items]
    W = W or max(xs); H = H or max(ys); s = scale; b = ''
    for x, y, w, h, fill, lab in items:
        b += R(pad + x * s, pad + y * s, w * s, h * s, fill, 3)
        if lab: b += T(pad + (x + w / 2) * s, pad + (y + h / 2) * s + 7, lab, 18)
    for x1, y1, x2, y2, t in dims:
        b += L(pad + x1 * s, pad + y1 * s, pad + x2 * s, pad + y2 * s, RED, 2)
        b += T(pad + (x1 + x2) / 2 * s + (14 if x1 == x2 else 0), pad + (y1 + y2) / 2 * s - (8 if y1 == y2 else -6), t, 16, 'start' if x1 == x2 else 'middle', RED)
    return svg(W * s + 2 * pad + 50, H * s + 2 * pad, b)

def poly(pts, scale=16, pad=34, labels=(), edge_labels=(), fill=YLL):
    """รูปหลายเหลี่ยมจากจุด (หน่วยจริง แกน y ลง)"""
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; s = scale
    P = ' '.join(f'{pad + x * s:.1f},{pad + y * s:.1f}' for x, y in pts)
    b = f'<polygon points="{P}" fill="{fill}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'
    fs_ = max(18, s * 1.3)
    for (x, y, t) in labels: b += T(pad + x * s, pad + y * s, t, fs_)
    for i, t in edge_labels:
        p, q = pts[i], pts[(i + 1) % len(pts)]; mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        dx, dy = (0, -10) if p[1] == q[1] else (14, 6)
        b += T(pad + mx * s + dx, pad + my * s + dy, t, fs_, 'start' if p[0] == q[0] else 'middle', RED)
    return svg(max(xs) * s + 2 * pad + 4 * fs_, max(ys) * s + 2 * pad + fs_, b)

def linechart(days, vals, lo, hi, step, hl=()):
    W, H = 520, 260; x0, y0, x1, y1 = 70, 20, W - 20, H - 40
    Y = lambda v: y1 - (v - lo) / (hi - lo) * (y1 - y0); X = lambda i: x0 + (i + 0.5) * (x1 - x0) / len(days)
    b = ''
    v = lo
    while v <= hi + 1e-9: b += L(x0, Y(v), x1, Y(v), '#ccc', 1) + T(x0 - 8, Y(v) + 5, f'{v:,.0f}', 13, 'end'); v += step
    b += L(x0, y1, x1, y1, K, 2.5) + L(x0, y0, x0, y1, K, 2.5)
    pts = ' '.join(f'{X(i):.1f},{Y(v):.1f}' for i, v in enumerate(vals))
    b += f'<polyline points="{pts}" fill="none" stroke="{OL}" stroke-width="4"/>'
    for i, (d, v) in enumerate(zip(days, vals)):
        c = RED if i in hl else OL
        b += f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="7" fill="{c}"/>' + T(X(i), Y(v) - 14, f'{v:,}', 15, fill=c) + T(X(i), y1 + 24, d, 15)
    return svg(W, H, b)

def shade_grid(cells, R_, C_, u=30):
    """cells: dict (r,c)-> 'f' เต็ม / 'tl','tr','bl','br' ครึ่งสามเหลี่ยม (มุมที่แรเงา)"""
    b = ''
    for (r, c), k in cells.items():
        x, y = 10 + c * u, 10 + r * u
        if k == 'f': b += f'<rect x="{x}" y="{y}" width="{u}" height="{u}" fill="{GR}"/>'
        else:
            pts = {'tl': [(x, y), (x + u, y), (x, y + u)], 'tr': [(x, y), (x + u, y), (x + u, y + u)], 'bl': [(x, y), (x, y + u), (x + u, y + u)], 'br': [(x + u, y), (x + u, y + u), (x, y + u)]}[k]
            b += f'<polygon points="{" ".join(f"{a},{c2}" for a, c2 in pts)}" fill="{YL}"/>'
    for r in range(R_ + 1): b += L(10, 10 + r * u, 10 + C_ * u, 10 + r * u, K, 1.2)
    for c in range(C_ + 1): b += L(10 + c * u, 10, 10 + c * u, 10 + R_ * u, K, 1.2)
    return svg(20 + C_ * u, 20 + R_ * u, b)

def barchart(labels, vals, unit_h=None, maxv=None, hl=None, step=None, ytitle=''):
    n = len(labels); W = 90 * n + 80; H = 270; x0, y1, y0 = 60, H - 40, 26; maxv = maxv or max(vals) * 1.2
    Y = lambda v: y1 - v / maxv * (y1 - y0); b = L(x0, y1, W - 10, y1, K, 2.5) + L(x0, y0, x0, y1, K, 2.5)
    if step:
        v = 0
        while v <= maxv + 1e-9: b += L(x0, Y(v), W - 10, Y(v), '#ddd', 1) + T(x0 - 8, Y(v) + 5, f'{v:g}', 13, 'end'); v += step
    for i, (lab, v) in enumerate(zip(labels, vals)):
        x = x0 + 25 + i * 90; c = YL if i == hl else GRN
        if v is not None: b += R(x, Y(v), 46, y1 - Y(v), c, 2.5, OL) + T(x + 23, Y(v) - 8, f'{v:g}', 16)
        b += T(x + 23, y1 + 24, lab, 15)
    if ytitle: b += T(x0, 16, ytitle, 13, 'start', OL)
    return svg(W, H, b)

def timeline_blocks(blocks, scale=34):
    """blocks: [(ความยาว, ป้าย, สี)] ต่อกันเป็นแถว"""
    x = 10; b = ''
    for w, lab, c in blocks:
        b += R(x, 30, w * scale, 52, c, 2.5, OL, 6) + T(x + w * scale / 2, 63, lab, 15); x += w * scale
    return svg(x + 10, 100, b)

def meet(top, bottom, gap, labels):
    """หินย้อยลงจากเพดาน หินงอกขึ้นจากพื้น"""
    W, H = 420, 300; b = R(10, 10, W - 20, 20, GR, 0) + R(10, H - 30, W - 20, 20, GR, 0)
    b += f'<polygon points="140,30 180,30 160,{30 + top}" fill="{BL}" stroke="{K}" stroke-width="2.5"/>' + f'<polygon points="140,{H - 30} 180,{H - 30} 160,{H - 30 - bottom}" fill="{YL}" stroke="{K}" stroke-width="2.5"/>'
    b += L(160, 30 + top, 160, H - 30 - bottom, RED, 3, '8 6') + T(172, (30 + top + H - 30 - bottom) / 2 + 6, gap, 18, 'start', RED)
    for (x, y, t, c) in labels: b += T(x, y, t, 16, 'start', c)
    return svg(W, H, b)

def stones(bits, vals=(16, 8, 4, 2, 1), circ=('①', '②', '③', '④', '⑤')):
    b = ''
    for i, (bit, v) in enumerate(zip(bits, vals)):
        x = 50 + i * 78
        b += f'<circle cx="{x}" cy="60" r="26" fill="{K if bit else "#fff"}" stroke="{K}" stroke-width="3"/>' + T(x, 20, circ[i], 18, fill=OL) + T(x, 112, v, 20, fill=RED if bit else GR)
    return svg(50 + 5 * 78 - 10, 124, b)

def regpoly(n, s_lab, r=70, cx=90, cy=90):
    pts = [(cx + r * math.cos(-math.pi / 2 + 2 * math.pi * k / n), cy + r * math.sin(-math.pi / 2 + 2 * math.pi * k / n)) for k in range(n)]
    b = f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{YLL}" stroke="{K}" stroke-width="3"/>' + T(cx, cy + 7, f'{n} ด้าน', 18) + T(cx, 2 * cy + 14, s_lab, 15, fill=RED)
    return f'<g>{b}</g>'
def two_polys(n1, n2, l1, l2):
    return svg(400, 210, regpoly(n1, l1) + f'<g transform="translate(210,0)">{regpoly(n2, l2)}</g>')

def spiral_table(n, hl=None, show=6):
    def val(r, c):
        m = max(r, c)
        return (m - 1) ** 2 + c if r == m else m * m - (r - 1)
    u = 40; b = ''
    for r in range(1, show + 1):
        for c in range(1, show + 1):
            x, y = 10 + c * u, 10 + r * u; v = val(r, c); m = max(r, c)
            b += R(x, y, u, u, YL if hl == (r, c) else (GRN if m % 2 else '#fff'), 1.5) + T(x + u / 2, y + u / 2 + 6, v, 14)
    for k in range(1, show + 1): b += T(10 + k * u + u / 2, 10 + u / 2 + 6, k, 13, fill=OL) + T(10 + u / 2, 10 + k * u + u / 2 + 6, k, 13, fill=OL)
    return svg(20 + (show + 1) * u, 20 + (show + 1) * u, b)

def number_grid(cols, rows, start=1, piece=None, hatch=None):
    u = 42; b = ''
    for r in range(rows):
        for c in range(cols):
            v = start + r * cols + c; x, y = 10 + c * u, 10 + r * u
            fill = '#fff'
            if piece and v in piece: fill = GR
            if hatch == v: fill = YL
            b += R(x, y, u, u, fill, 1.5) + T(x + u / 2, y + u / 2 + 6, v, 15)
    return svg(20 + cols * u, 20 + rows * u, b)

def dot_squares(R_, C_, sq):
    """sq: list of 4-point squares to draw"""
    g = 56; P = 24; b = ''; cols = [RED, OL, '#3D7CC9', '#B8901A']
    for k, s in enumerate(sq):
        b += f'<polygon points="{" ".join(f"{P + x * g},{P + y * g}" for x, y in s)}" fill="none" stroke="{cols[k % 4]}" stroke-width="4"/>'
    for y in range(R_):
        for x in range(C_): b += f'<circle cx="{P + x * g}" cy="{P + y * g}" r="7" fill="{K}"/>'
    return svg(2 * P + (C_ - 1) * g, 2 * P + (R_ - 1) * g, b)

def chips(groups):
    out = ''.join(f"<div class='chg'><b>{t}</b>" + ''.join(f"<span class='chp'>{x}</span>" for x in it) + "</div>" for t, it in groups)
    return f"<div class='chips'>{out}</div>"

def mult_table(rows, width):
    """rows: list of strings (ช่องที่เติมใส่ [x])"""
    out = "<table class='mt'>"
    for r in rows:
        cells = list(r.rjust(width))
        out += '<tr>' + ''.join(f"<td class='{'fill' if ch.islower() or ch == '#' else ''}'>{(str(ord(ch) - 97) if 'a' <= ch <= 'j' else ch.upper()) if ch != ' ' else ''}</td>" for ch in cells) + '</tr>'
    return out + '</table>'

def staircase(n, s_lab=''):
    u = 26; b = ''
    for c in range(n):
        for r in range(c + 1): b += R(10 + c * u, 10 + (n - 1 - r) * u, u, u, YLL, 1.5)
    pts = [(0, n)] + [p for c in range(n) for p in ((c, n - c - 1), (c + 1, n - c - 1))] + [(n, n)]
    b += f'<polyline points="{" ".join(f"{10 + x * u},{10 + y * u}" for x, y in pts)}" fill="none" stroke="{RED}" stroke-width="3"/>'
    b += L(10, 10, 10, 10 + n * u, OL, 2, '6 5') + L(10, 10, 10 + n * u, 10, OL, 2, '6 5')
    b += T(10 + n * u / 2, 10 + n * u + 26, f'= สี่เหลี่ยมจัตุรัส {n}×{n}', 16, fill=OL)
    return svg(20 + n * u + 20, 20 + n * u + 32, b)
