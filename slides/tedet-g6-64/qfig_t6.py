# รูปประกอบโจทย์ข้อเสมือน (Mock) ของ TEDET ป.6 2564
# - ข้อที่เป็นรูปเรขาคณิตจากข้อสอบ: ใช้รูปต้นฉบับ แล้วปิดตัวเลขเดิม เขียนตัวเลขของข้อเสมือนทับ
# - ข้ออื่น: วาดรูปใหม่ด้วย SVG ตามตัวเลขของข้อเสมือน
import math
from PIL import Image
from figs_ted import svg, T, L, R, K
import figs_t6 as fg

ORIG = 'assets/orig/'
NV, B1, B2, PK, PK2 = '#3B3F9E', '#4F8FE0', '#DCE6FA', '#E98AB2', '#FCE3EE'
FONT = "font-family=\"Mali, sans-serif\" font-weight=\"500\""

def _bg(im, x0, y0, x1, y1):
    """สีพื้นหลังในกรอบ = ค่ากลางของพิกเซลสว่าง"""
    px = [p for p in im.crop((int(x0), int(y0), int(x1), int(y1))).getdata() if sum(p) / 3 > 150]
    if not px: return '#ffffff'
    px.sort(key=sum); r, g, b = px[len(px) // 2]
    return f'#{r:02x}{g:02x}{b:02x}'

def overlay(name, patches, extra_h=0, lines=()):
    """patches: (cx, cy, w, h, angle, text, size, dx, dy) — ปิดสี่เหลี่ยม (หมุนได้) แล้วเขียนข้อความ"""
    im = Image.open(ORIG + name + '.png').convert('RGB'); W, H = im.size
    b = f'<rect width="{W}" height="{H + extra_h}" fill="#fff"/><image href="{ORIG}{name}.png" width="{W}" height="{H}"/>'
    for cx, cy, w, h, ang, txt, size, dx, dy in patches:
        r = max(w, h) / 2
        col = _bg(im, max(cx - r, 0), max(cy - r, 0), min(cx + r, W), min(cy + r, H))
        b += f'<g transform="translate({cx},{cy}) rotate({ang})"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="{col}"/></g>'
    for x1, y1, x2, y2 in lines: b += L(x1, y1, x2, y2, '#111', 2.4)
    for cx, cy, w, h, ang, txt, size, dx, dy in patches:
        b += f'<g transform="translate({cx},{cy}) rotate({ang})"><text x="{dx}" y="{dy + size * .36:.1f}" {FONT} font-size="{size}" text-anchor="middle" fill="#1a1a1a">{txt}</text></g>'
    return svg(W, H + extra_h, b)

# ---------- รูปจากต้นฉบับ (เปลี่ยนตัวเลข) ----------
def q2(h): return overlay('q2', [(262, 128, 52, 40, 0, f'{h} ม.', 30, 0, 0)])
def q3(top, step, lower, bottom, slant):
    return overlay('q3', [(270, 27, 106, 38, 0, f'{top} ซม.', 30, 0, 0), (206, 92, 80, 32, 0, f'{step} ซม.', 28, 0, 0),
                          (28, 200, 84, 36, -90, f'{lower} ซม.', 28, 0, 0), (474, 144, 104, 34, 53.6, f'{slant} ซม.', 28, 0, -6),
                          (282, 298, 108, 34, 0, f'{bottom} ซม.', 28, 0, 0)], extra_h=14, lines=[(382, 50, 550, 274)])
def q5(w, h): return overlay('q5', [(276, 110, 94, 36, 0, f'{h} ซม.', 30, 0, 0), (58, 352, 94, 40, 0, f'{w} ซม.', 30, 0, 0)])
def q7(l, w): return overlay('q7', [(161, 262, 96, 34, 0, f'{l} ซม.', 28, 0, 0), (360, 222, 84, 32, -50, f'{w} ซม.', 26, 0, 0)])
def q10(a, b, scale):
    return overlay('q10', [(166, 380, 66, 28, 0, f'{a} ซม.', 26, 0, 0), (396, 268, 76, 32, -38, f'{b} ซม.', 26, 0, 0),
                           (522, 459, 170, 38, 0, f'1 : {scale:,}', 30, 0, 0)])
def q21(top, br): return overlay('q21', [(306, 156, 52, 30, 0, f'{top}°', 28, 0, 0), (466, 267, 58, 34, 0, f'{br}°', 28, 0, 0)])

# ---------- วาดใหม่ ----------
def _nest(parts, gap=40, cap=None, cap_size=26):
    """วางรูป svg หลายรูปเรียงแนวนอน พร้อมคำบรรยายใต้รูป"""
    import re
    x = 0; b = ''; Hm = 0; dims = []
    for s in parts:
        w, h = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s).groups()); dims.append((w, h)); Hm = max(Hm, h)
    for i, (s, (w, h)) in enumerate(zip(parts, dims)):
        inner = s[s.index('>') + 1:s.rindex('</svg>')]
        b += f'<svg x="{x}" y="{Hm - h}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>'
        if cap: b += f'<text x="{x + w / 2}" y="{Hm + cap_size + 8}" {FONT} font-size="{cap_size}" font-weight="700" text-anchor="middle" fill="{NV}">{cap[i]}</text>'
        x += w + gap
    return svg(x - gap, Hm + (cap_size + 18 if cap else 0), b)

def boxes(dims):
    """กล่องลูกบาศก์ 3 ใบ (ข้อ 6) — นับลูกบาศก์ได้จากเส้นแบ่ง"""
    return _nest([fg.cuboid(w, d, h, 26, labels=False) for w, d, h in dims], 40, [f'ใบที่ {i + 1}' for i in range(len(dims))])

def room(w, h, mod=None, u=40, name=''):
    """ห้องรูปสี่เหลี่ยม: mod=('+',pw,ph) ยื่นออกด้านบนซ้าย · ('-',nw,nh) เว้ามุมบนขวา"""
    ox, oy = 60, 40; ph = mod[2] if mod and mod[0] == '+' else 0
    P = lambda x, y: f'{ox + x * u:.0f},{oy + y * u:.0f}'
    if mod and mod[0] == '+':
        _, pw, _ = mod; pts = [(0, 0), (pw, 0), (pw, ph), (w, ph), (w, ph + h), (0, ph + h)]
    elif mod and mod[0] == '-':
        _, nw, nh = mod; pts = [(0, 0), (w - nw, 0), (w - nw, nh), (w, nh), (w, h), (0, h)]
    else: pts = [(0, 0), (w, 0), (w, h), (0, h)]
    Ht = ph + h
    b = ''
    for i in range(1, int(w) + 1):
        b += L(ox + i * u, oy, ox + i * u, oy + Ht * u, '#C9D8F5', 1.2)
    for j in range(1, int(Ht) + 1):
        b += L(ox, oy + j * u, ox + w * u, oy + j * u, '#C9D8F5', 1.2)
    clip = f'<clipPath id="c{name}{w}{h}"><polygon points="{" ".join(P(*p) for p in pts)}"/></clipPath>'
    b = clip + f'<polygon points="{" ".join(P(*p) for p in pts)}" fill="{B2}"/>' + f'<g clip-path="url(#c{name}{w}{h})">{b}</g>'
    b += f'<polygon points="{" ".join(P(*p) for p in pts)}" fill="none" stroke="{NV}" stroke-width="4" stroke-linejoin="round"/>'
    t = lambda x, y, s, a='middle', c=NV: f'<text x="{x:.0f}" y="{y:.0f}" {FONT} font-size="24" font-weight="700" text-anchor="{a}" fill="{c}">{s}</text>'
    b += t(ox + w * u / 2, oy + Ht * u + 30, f'{w} ม.') + t(ox + w * u + 8, oy + (ph + h / 2) * u + 8, f'{h} ม.', 'start')
    if mod and mod[0] == '+':
        _, pw, _ = mod; b += t(ox + pw * u / 2, oy - 10, f'{pw} ม.', c=PK) + t(ox + pw * u + 8, oy + ph * u / 2 + 8, f'{ph} ม.', 'start', PK)
    if mod and mod[0] == '-':
        _, nw, nh = mod; b += t(ox + (w - nw / 2) * u, oy + nh * u - 10, f'{nw} ม.', c=PK) + t(ox + (w - nw) * u - 8, oy + nh * u / 2 + 8, f'{nh} ม.', 'end', PK)
    b += t(ox + w * u / 2, oy + (ph + h / 2) * u + 8, name)
    return svg(ox + w * u + 70, oy + Ht * u + 44, b)

def rooms(specs):
    return _nest([room(w, h, mod, name=n) for n, w, h, mod in specs], 10)

def pins(n, step, k=3):
    """หมุดบนวงกลม + เส้นไหมพรม k เส้นแรก (ข้อ 23)"""
    cx = cy = 170; r = 130
    pt = lambda i: (cx + r * math.sin(2 * math.pi * i / n), cy - r * math.cos(2 * math.pi * i / n))
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#555" stroke-width="2.5"/>'
    b += '<defs><marker id="ah%d" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="%s"/></marker></defs>' % (n, NV)
    for j in range(k):
        (x1, y1), (x2, y2) = pt(j * step), pt((j + 1) * step)
        b += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2 - (x2 - x1) * .04:.1f}" y2="{y2 - (y2 - y1) * .04:.1f}" stroke="{NV}" stroke-width="3" marker-end="url(#ah{n})"/>'
    for i in range(n):
        x, y = pt(i); tx, ty = cx + (r + 24) * math.sin(2 * math.pi * i / n), cy - (r + 24) * math.cos(2 * math.pi * i / n)
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#111"/>' + f'<text x="{tx:.1f}" y="{ty + 8:.1f}" {FONT} font-size="22" text-anchor="middle" fill="#111">{i + 1}</text>'
    return svg(2 * cx, 2 * cy, b)

def tri_steps(lv):
    """รูปที่ 1 (แบ่ง 1 ครั้ง) และรูปสุดท้าย (แบ่ง lv ครั้ง) — ข้อ 27"""
    return _nest([fg.sierpinski(1, 260), fg.sierpinski(lv, 260)], 60, ['รูปที่ 1', 'รูปที่ 2'])

def bar_opts(cands, maxv):
    C5 = "①②③④⑤"
    return "<div class='opt6'>" + ''.join(f"<div><b>{C5[i]}</b>{fg.minibar(list(c), maxv=maxv)}</div>" for i, c in enumerate(cands)) + "</div>"
