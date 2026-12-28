# สไลด์ติวซ่อม 10 หัวข้อ · Sigma Junior Class · A4 แนวนอน (สอนใน GoodNotes)
# ต่อหัวข้อ 6 สไลด์: โจทย์ติวซ่อม → คิดด้วยภาพ → ข้อเสมือน 1 → เฉลย → ข้อเสมือน 2 → เฉลย
# โจทย์ติวซ่อมดึงจาก retutor_t6.py (ตรงกับชุดติวซ่อมที่แจก) · ข้อเสมือนคำนวณ + assert ที่นี่
# โทนสี: น้ำเงินเข้ม (ตัวอักษร) + เขียวหัวเป็ด (เน้น) + เทาอ่อน · สีส้มอ่อนใช้เฉพาะกล่อง "ระวัง"
import re, math
from fractions import Fraction as Fr
_s = open('retutor_t6.py', encoding='utf-8').read()
exec(_s[:_s.index('# ---------------- จัดหน้า (รูปแบบ B)')])          # Q (โจทย์ 10 ข้อ), fig_*, fr, numfmt ...
RQ = Q

INK, TEAL, TL2, TL3, GR, GR2, AMB, AMB2 = '#1E2B3C', '#0F766E', '#CDE7E3', '#EEF7F5', '#94A3B8', '#E2E8F0', '#C2410C', '#FFF1E6'
FONT = 'PX, sans-serif'
def SV(w, h, b): return f'<svg viewBox="0 0 {w:.0f} {h:.0f}" xmlns="http://www.w3.org/2000/svg" font-family="{FONT}">{b}</svg>'
def T(x, y, s, fs=24, c=INK, a='middle', w=600): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" font-weight="{w}" fill="{c}" text-anchor="{a}">{s}</text>'
def Ln(x1, y1, x2, y2, c=INK, w=2, d=''): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"{f" stroke-dasharray={chr(34)}{d}{chr(34)}" if d else ""} stroke-linecap="round"/>'
def Rc(x, y, w, h, f='none', c=INK, sw=2, r=0): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{f}" stroke="{c}" stroke-width="{sw}"/>'
def Pg(pts, f='none', c=INK, sw=2, op=1): return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{f}" fill-opacity="{op}" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round"/>'
def chip(x, y, w, h, s, f=TEAL, c='#fff', fs=24, st='none'): return Rc(x, y, w, h, f, st, 2, h / 2 if h < 60 else 12) + T(x + w / 2, y + h / 2 + fs * .36, s, fs, c)
def arrowh(x1, y1, x2, y2, c=TEAL, w=3):
    a = math.atan2(y2 - y1, x2 - x1); s = 11
    p1 = (x2 - s * math.cos(a - .45), y2 - s * math.sin(a - .45)); p2 = (x2 - s * math.cos(a + .45), y2 - s * math.sin(a + .45))
    return Ln(x1, y1, x2, y2, c, w) + Pg([(x2, y2), p1, p2], c, c, 1)
HATCH = (f'<defs><pattern id="hh" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="10" height="10" fill="#F1F5F9"/>'
         f'<line x1="0" y1="0" x2="0" y2="10" stroke="{GR}" stroke-width="2.4"/></pattern></defs>')

# ---------- ทรงสี่เหลี่ยมมุมฉากแบบสามมิติ ----------
def iso(ox, oy, u):
    return lambda x, y, z: (ox + x * u + y * u * .55, oy - z * u - y * u * .4)
def box3(P, L, W, H, ff=TL3, ft=TL2, fs='#B9DCD6', c=INK, sw=2.4, grid=False, gc='#7FB8AF'):
    b = Pg([P(0, 0, 0), P(L, 0, 0), P(L, 0, H), P(0, 0, H)], ff, c, sw) + Pg([P(0, 0, H), P(L, 0, H), P(L, W, H), P(0, W, H)], ft, c, sw) + Pg([P(L, 0, 0), P(L, W, 0), P(L, W, H), P(L, 0, H)], fs, c, sw)
    if grid:
        for i in range(1, L): b += Ln(*P(i, 0, 0), *P(i, 0, H), gc, 1.2) + Ln(*P(i, 0, H), *P(i, W, H), gc, 1.2)
        for k in range(1, H): b += Ln(*P(0, 0, k), *P(L, 0, k), gc, 1.2) + Ln(*P(L, 0, k), *P(L, W, k), gc, 1.2)
        for j in range(1, W): b += Ln(*P(0, j, H), *P(L, j, H), gc, 1.2) + Ln(*P(L, j, 0), *P(L, j, H), gc, 1.2)
    return b

# ---------- ภาพวิธีคิด (V*) และรูปโจทย์ใหม่ ----------
def V_pct(a, b, no, names, ask):
    tot = a + b + no; k = a if ask == 0 else b; p = k * 100 // tot
    W = 640; segs = [(a, f'{names[0]} {a}', TEAL if ask == 0 else GR2, '#fff' if ask == 0 else INK), (b, f'{names[1]} {b}', TEAL if ask == 1 else GR2, '#fff' if ask == 1 else INK), (no, f'ไม่มา {no}', 'url(#hh)', INK)]
    x = 20; s = HATCH
    for v, t, f, c in segs:
        w = W * v / tot; s += Rc(x, 40, w, 64, f, '#fff', 3) + (T(x + w / 2, 82, t, 22 if w > 150 else 17, c) if w > 70 else T(x + w / 2, 30, t, 17, INK)); x += w
    s += Rc(20, 40, W, 64, 'none', INK, 2.4, 8) + Ln(20, 124, 20 + W, 124, INK, 2) + Ln(20, 116, 20, 132) + Ln(20 + W, 116, 20 + W, 132)
    s += T(20 + W / 2, 158, f'ทั้งหมด {a} + {b} + {no} = {tot} คน  →  100%', 24, INK)
    cs = 21; gx, gy = 20 + W / 2 - 5 * cs - 150, 190
    for i in range(100):
        r, c = divmod(i, 10); s += Rc(gx + c * cs, gy + r * cs, cs - 3, cs - 3, TEAL if i < p else GR2, 'none', 0, 3)
    s += T(gx + 10 * cs + 30, gy + 70, f'{k} จาก {tot} คน', 24, INK, 'start') + T(gx + 10 * cs + 30, gy + 112, f'= {p} ใน 100', 30, TEAL, 'start', 700) + T(gx + 10 * cs + 30, gy + 150, f'= {p}%', 30, TEAL, 'start', 700)
    return SV(W + 40, gy + 10 * cs + 10, s)

def V_age(now, d, k, who, past=False):
    fut = now - d if past else now + d; kid = Fr(fut) / Fr(k); ans = int(kid) + (d if past else -d)
    s = ''; y1, y2 = 70, 250
    s += T(30, y1 + 8, 'คุณปู่/ยาย', 22, INK, 'start') + T(30, y2 + 8, who, 22, INK, 'start')
    s += chip(170, y1 - 32, 150, 64, f'{now} ปี', INK, '#fff', 28) + chip(470, y1 - 32, 150, 64, f'{fut} ปี', TL2, INK, 28)
    s += arrowh(330, y1, 460, y1) + T(395, y1 - 16, f'{"−" if past else "+"} {d} ปี', 22, TEAL)
    s += T(245, 22, 'ตอนนี้', 19, GR) + T(545, 22, f'{"เมื่อ " + str(d) + " ปีก่อน" if past else "อีก " + str(d) + " ปี"}', 19, GR)
    s += arrowh(545, y1 + 36, 545, y2 - 38) + T(560, (y1 + y2) / 2 + 8, f'÷ {k}', 26, TEAL, 'start', 700)
    s += chip(470, y2 - 32, 150, 64, f'{int(kid)} ปี', TL2, INK, 28) + arrowh(460, y2, 330, y2) + T(395, y2 - 16, f'{"+" if past else "−"} {d} ปี', 22, TEAL)
    s += chip(170, y2 - 32, 150, 64, f'{ans} ปี', TEAL, '#fff', 28)
    return SV(700, 300, s), ans

def Q_cubes(dims):
    # วาง 2 ใบบน 1 ใบล่าง ให้รูปใหญ่พอนับลูกบาศก์ได้
    u = 30; s = ''; ws = [w * u + d * u * .55 for w, d, h in dims]; hs = [h * u + d * u * .4 for w, d, h in dims]
    rowh = max(hs[:2]) + 60; Wt = ws[0] + ws[1] + 60
    pos = [(10, 10 + max(hs[:2])), (10 + ws[0] + 60, 10 + max(hs[:2])), ((Wt - ws[2]) / 2, 10 + rowh + hs[2])]
    for i, ((w, d, h), (x, y)) in enumerate(zip(dims, pos)):
        P = iso(x, y, u); s += box3(P, w, d, h, '#fff', '#F1F5F9', '#E2E8F0', INK, 2.2, True, '#94A3B8')
        s += T(x + w * u / 2, y + 34, f'ลังที่ {i + 1}', 24, INK)
    return SV(Wt + 20, pos[2][1] + 50, s)
def V_cubes(dims):
    vols = [w * d * h for w, d, h in dims]; best = vols.index(max(vols)); s = ''; x0 = 10
    for i, ((w, d, h), v) in enumerate(zip(dims, vols)):
        u = 22; P = iso(x0 + 10, 250, u)
        hi = i == best
        s += box3(P, w, d, h, TL3 if hi else '#F8FAFC', TL2 if hi else GR2, '#B9DCD6' if hi else '#CBD5E1', TEAL if hi else INK, 2.6 if hi else 2, True, '#7FB8AF' if hi else '#CBD5E1')
        cx = x0 + 10 + (w * u + d * u * .55) / 2
        s += T(cx, 292, f'{w} × {d} × {h}', 22, INK) + T(cx, 326, f'= {v}', 26, TEAL if hi else INK, 'middle', 700)
        s += T(cx, 358, f'ลังที่ {i + 1}', 19, GR)
        x0 += w * u + d * u * .55 + 50
    return SV(x0, 370, s)

def tank(L, W, H, lv0, lv1, solve=False, mode='rise'):
    u = min(14, 380 / (L + W * .55)); P = iso(40, (80 if solve else 30) + H * u + W * u * .4, u); s = ''
    water = (TL3, TL2, '#B9DCD6') if solve else ('#EEF2F6', '#E2E8F0', '#D5DCE5')
    s += Pg([P(0, 0, 0), P(L, 0, 0), P(L, 0, lv0), P(0, 0, lv0)], water[0], 'none', 0) + Pg([P(L, 0, 0), P(L, W, 0), P(L, W, lv0), P(L, 0, lv0)], water[2], 'none', 0)
    sf, ss = (TEAL, TEAL) if solve else ('#CBD5E1', '#B8C2CF')
    s += Pg([P(0, 0, lv0), P(L, 0, lv0), P(L, 0, lv1), P(0, 0, lv1)], sf, 'none', 0, .55 if solve else 1) + Pg([P(L, 0, lv0), P(L, W, lv0), P(L, W, lv1), P(L, 0, lv1)], ss, 'none', 0, .75 if solve else 1)
    s += Pg([P(0, 0, lv1), P(L, 0, lv1), P(L, W, lv1), P(0, W, lv1)], TL2 if solve else '#E2E8F0', INK, 1.4, .9)
    s += Ln(*P(0, 0, lv0), *P(L, 0, lv0), INK, 1.6, '7 5') + Ln(*P(L, 0, lv0), *P(L, W, lv0), INK, 1.6, '7 5')
    cx, cy = P(L * .3, W * .35, 0)
    s += f'<path d="M{cx - 24:.1f},{cy:.1f} q4,-26 16,-22 q6,-16 18,-6 q12,-6 14,12 q6,4 2,16 z" fill="#64748B" stroke="{INK}" stroke-width="2"/>'
    for a, c in ((P(0, 0, 0), P(L, 0, 0)), (P(L, 0, 0), P(L, W, 0)), (P(L, W, 0), P(L, W, H)), (P(0, 0, 0), P(0, 0, H)), (P(L, 0, 0), P(L, 0, H)), (P(0, 0, H), P(L, 0, H)), (P(L, 0, H), P(L, W, H)), (P(L, W, H), P(0, W, H)), (P(0, W, H), P(0, 0, H))):
        s += Ln(*a, *c, INK, 2.8)
    x1, y1 = P(0, 0, 0); x2, _ = P(L, 0, 0); s += T((x1 + x2) / 2, y1 + 34, f'{L} ซม.', 26)
    x1, y1 = P(L, 0, 0); x2, y2 = P(L, W, 0); s += T((x1 + x2) / 2 + 14, (y1 + y2) / 2 + 26, f'{W} ซม.', 26, INK, 'start')
    xa, ya = P(L, W, lv1); _, yb = P(L, W, lv0); xr = xa + 18
    s += Ln(xr, ya, xr, yb, TEAL if solve else INK, 2.2) + Ln(xr - 6, ya, xr + 6, ya, TEAL if solve else INK, 2.2) + Ln(xr - 6, yb, xr + 6, yb, TEAL if solve else INK, 2.2)
    if mode == 'rise': s += T(xr + 14, (ya + yb) / 2 + 9, f'สูงขึ้น {lv1 - lv0} ซม.', 23, TEAL if solve else INK, 'start')
    else:
        _, y0 = P(L, W, 0); s += T(xr + 14, ya - 4, f'หลังใส่ {lv1} ซม.', 21, INK, 'start') + T(xr + 14, yb + 22, f'ก่อนใส่ {lv0} ซม.', 21, INK, 'start')
    if solve:
        xt, yt = P(0, W, H); s += chip(xt - 20, yt - 58, 300, 42, 'ชั้นสีเขียวเข้ม = ปริมาตรวัตถุ', '#fff', TEAL, 19, TEAL)
    return SV(P(L, W, 0)[0] + 210, P(0, 0, 0)[1] + 50, s)

def V_base(w, per, h):
    l = per // 2 - w; u = 26; s = ''
    ox, oy = 40, 60
    s += Rc(ox, oy, l * u, w * u, TL2, INK, 2.6, 4)
    s += T(ox + l * u / 2, oy - 14, f'ยาว = ? ', 24, TEAL) + T(ox - 12, oy + w * u / 2 + 8, f'{w}', 24, INK, 'end')
    s += T(ox + l * u / 2, oy + w * u + 36, f'รอบรูป {per} = 2 × (กว้าง + ยาว)', 22, INK)
    s += T(ox + l * u / 2, oy + w * u + 72, f'กว้าง + ยาว = {per} ÷ 2 = {per // 2}', 22, INK)
    s += T(ox + l * u / 2, oy + w * u + 108, f'ยาว = {per // 2} − {w} = {l}', 26, TEAL, 'middle', 700)
    s += T(ox + l * u / 2, 22, 'มองฐานจากด้านบน', 18, GR)
    bx = ox + l * u + 90; P = iso(bx, 60 + h * 22 + w * 22 * .4, 22)
    s += box3(P, l, w, h, TL3, '#F8FAFC', '#B9DCD6', INK, 2.4, True)
    s += Pg([P(0, 0, 0), P(l, 0, 0), P(l, w, 0), P(0, w, 0)], TEAL, 'none', 0, .25)
    x1, y1 = P(0, 0, 0); x2, _ = P(l, 0, 0); s += T((x1 + x2) / 2, y1 + 32, f'{l}', 24, TEAL, 'middle', 700)
    x1, y1 = P(l, 0, 0); x2, y2 = P(l, w, 0); s += T((x1 + x2) / 2 + 12, (y1 + y2) / 2 + 24, f'{w}', 24, INK, 'start')
    x1, y1 = P(l, w, 0); _, y2 = P(l, w, h); s += T(x1 + 12, (y1 + y2) / 2 + 8, f'{h}', 24, INK, 'start')
    s += T((P(0, 0, 0)[0] + P(l, w, h)[0]) / 2, P(0, 0, 0)[1] + 74, f'{l} × {w} × {h} = {l * w * h}', 26, TEAL, 'middle', 700)
    return SV(P(l, w, 0)[0] + 50, max(oy + w * u + 125, P(0, 0, 0)[1] + 90), s)

def area(poly):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]))) / 2
def plan(sp, solve=False, u=50):
    ox, oy = 100, 70; P = lambda x, y: (ox + x * u, oy + y * u); s = HATCH
    for poly, lab in sp['hatch']:
        s += Pg([P(*q) for q in poly], 'url(#hh)', INK, 3)
    for poly, lab in sp['rooms']:
        s += Pg([P(*q) for q in poly], TL2 if solve else '#fff', INK, 3)
    for poly, lab in sp['hatch']:
        cx = sum(x for x, _ in poly) / len(poly); cy = sum(y for _, y in poly) / len(poly); x, y = P(cx, cy)
        tw = len(lab) * 11 + 18; s += Rc(x - tw / 2, y - 19, tw, 34, '#fff', 'none', 0, 6) + T(x, y + 8, lab, 22, INK)
    for poly, lab in sp['rooms']:
        cx, cy = sp['lab'][lab]; x, y = P(cx, cy)
        s += T(x, y + (0 if solve else 10), lab, 30, INK)
        if solve: s += T(x, y + 34, f'{sp["calc"][lab]}', 24, TEAL, 'middle', 700)
    for x1, y1, x2, y2, t, sd in sp['dims']:
        (a1, b1), (a2, b2) = P(x1, y1), P(x2, y2)
        if y1 == y2:
            yy = b1 + sd * 26; s += Ln(a1, yy, a2, yy, INK, 1.6) + Ln(a1, yy - 7, a1, yy + 7, INK, 1.6) + Ln(a2, yy - 7, a2, yy + 7, INK, 1.6)
            s += T((a1 + a2) / 2, yy + (-10 if sd < 0 else 30), t, 26)
        else:
            xx = a1 + sd * 26; s += Ln(xx, b1, xx, b2, INK, 1.6) + Ln(xx - 7, b1, xx + 7, b1, INK, 1.6) + Ln(xx - 7, b2, xx + 7, b2, INK, 1.6)
            s += T(xx + sd * 10, (b1 + b2) / 2 + 9, t, 26, INK, 'start' if sd > 0 else 'end')
    return SV(ox + sp['W'] * u + 90, oy + sp['H'] * u + (sp.get('bot', 2) * 32) + 30, s)

def map_fig(A, B, cm, scale, solve=False, speed=None, trip=2):
    s = Ln(70, 70, 570, 70, INK, 3)
    for x, t in ((70, A), (570, B)): s += f'<circle cx="{x}" cy="70" r="9" fill="{INK}"/>' + T(x, 40, t, 24)
    s += T(320, 104, f'{cm} ซม. บนแผนที่', 22)
    if not solve:
        s += Rc(170, 130, 300, 44, '#fff', INK, 1.8, 10) + T(320, 160, f'มาตราส่วน 1 : {scale:,}', 21)
        return SV(640, 190, s)
    km = Fr(cm * scale, 100000); tot = km * trip; mins = tot / speed * 60
    s += T(320, 148, f'{cm} × {scale:,} = {cm * scale:,} ซม. = {km} กม.', 22, TEAL, 'middle', 700)
    y = 196
    s += arrowh(70, y, 560, y) + T(315, y - 10, f'ไป {km} กม.', 20, TEAL)
    if trip == 2: s += arrowh(570, y + 34, 80, y + 34, INK) + T(325, y + 66, f'กลับ {km} กม.', 20, INK)
    s += T(320, y + 108, f'รวม {tot} กม.  ÷  {speed} กม./ชม.', 22)
    cx, cy, r = 320, y + 200, 62; f = mins / 60
    s += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#F8FAFC" stroke="{INK}" stroke-width="2.4"/>'
    a = 2 * math.pi * float(f); x2, y2 = cx + r * math.sin(a), cy - r * math.cos(a)
    s += f'<path d="M{cx},{cy} L{cx},{cy - r} A{r},{r} 0 {1 if f > .5 else 0} 1 {x2:.1f},{y2:.1f} Z" fill="{TEAL}" fill-opacity=".8"/>'
    for i in range(12): aa = i * math.pi / 6; s += Ln(cx + (r - 8) * math.sin(aa), cy - (r - 8) * math.cos(aa), cx + r * math.sin(aa), cy - r * math.cos(aa), INK, 2)
    s += T(cx + r + 24, cy - 6, f'{tot}/{speed} ชม.', 20, INK, 'start') + T(cx + r + 24, cy + 30, f'= {mins} นาที', 28, TEAL, 'start', 700)
    return SV(640, cy + r + 20, s)

def tri_stage(x, y, s_, lv, fill):
    h = s_ * math.sqrt(3) / 2
    if lv == 0: return Pg([(x, y), (x + s_, y), (x + s_ / 2, y - h)], fill, INK, 1.2)
    return tri_stage(x, y, s_ / 2, lv - 1, fill) + tri_stage(x + s_ / 2, y, s_ / 2, lv - 1, fill) + tri_stage(x + s_ / 4, y - h / 2, s_ / 2, lv - 1, fill)
def V_sier(A, lv, unshaded=False):
    n = lv + 1; sz = min(150, 760 / n - 40); s = ''; x = 20; base = 40 + sz * .87
    vals = [Fr(A) * Fr(3, 4) ** i for i in range(n)]
    for i in range(n):
        s += Pg([(x, base), (x + sz, base), (x + sz / 2, base - sz * .87)], '#fff', INK, 2) + tri_stage(x, base, sz, i, TEAL if i == lv else TL2)
        s += T(x + sz / 2, base + 34, 'เริ่ม' if i == 0 else f'รูปที่ {i}', 19, GR) + T(x + sz / 2, base + 68, f'{vals[i]}', 26, TEAL if i == lv else INK, 'middle', 700)
        if i < n - 1: s += arrowh(x + sz + 6, base - sz * .35, x + sz + 34, base - sz * .35) + T(x + sz + 20, base - sz * .35 - 14, '× ¾', 17, TEAL)
        x += sz + 40
    if unshaded: s += T(x / 2, base + 112, f'ส่วนที่ไม่ระบาย = {A} − {vals[-1]} = {A - vals[-1]}', 24, TEAL, 'middle', 700)
    return SV(x, base + (124 if unshaded else 84), s)

def V_tiles(n):
    m = n + 2; cs = min(22, 300 / m); s = ''; ox, oy = 20, 20
    for r in range(m):
        for c in range(m):
            inner = 0 < r < m - 1 and 0 < c < m - 1
            s += Rc(ox + c * cs, oy + r * cs, cs, cs, '#fff' if inner else '#334155', '#CBD5E1' if inner else '#fff', 1)
    s += Rc(ox + cs, oy + cs, n * cs, n * cs, TEAL, TEAL, 2.2).replace(f'fill="{TEAL}"', f'fill="{TEAL}" fill-opacity=".14"')
    X = ox + m * cs + 40
    s += T(X, 60, f'รูปที่ {n}: ทั้งหมด {m} × {m} = {m * m} แผ่น', 24, INK, 'start')
    s += Rc(X, 92, 26, 26, TEAL, TEAL, 1, 4).replace(f'fill="{TEAL}"', f'fill="{TEAL}" fill-opacity=".25"') + T(X + 40, 114, f'ขาว (ข้างใน) {n} × {n} = {n * n}', 24, TEAL, 'start', 700)
    s += Rc(X, 140, 26, 26, '#334155', '#334155', 1, 4) + T(X + 40, 162, f'ดำ (ขอบ) {m * m} − {n * n} = {m * m - n * n}', 24, INK, 'start', 700)
    s += T(X, 206, f'ตรวจ: ขอบ = 4 × {n} + 4 = {4 * n + 4} ✓', 20, GR, 'start')
    d = abs(n * n - (m * m - n * n)); s += T(X, 256, f'ต่างกัน {max(n * n, 4 * n + 4)} − {min(n * n, 4 * n + 4)} = {d}', 28, TEAL, 'start', 700)
    return SV(X + 440, max(oy + m * cs + 20, 280), s)

def V_seq(fo, fe, pos, show=10):
    seq = [fo(i // 2 + 1) if i % 2 == 0 else fe(i // 2 + 1) for i in range(pos)]
    odd = seq[0:show:2]; even = seq[1:show:2]; s = ''; cw = 74
    for r, (nm, vals, f, c) in enumerate((('ตำแหน่งคี่', odd, '#fff', INK), ('ตำแหน่งคู่', even, TL2, INK))):
        y = 40 + r * 120; s += T(20, y + 36, nm, 22, INK, 'start')
        for i, v in enumerate(vals):
            x = 150 + i * (cw + 30); s += Rc(x, y, cw, 54, f, TEAL, 2.2, 12) + T(x + cw / 2, y + 37, v, 26)
            s += T(x + cw / 2, y - 8, f'ตัวที่ {2 * i + 1 + r}', 15, GR)
            if i: s += T(x - 15, y + 82, f'{v - vals[i - 1]:+d}', 17, TEAL)
        s += T(150 + len(vals) * (cw + 30) + 6, y + 36, '…', 26, INK, 'start')
    k = (pos + 1) // 2; grp = 'คี่' if pos % 2 else 'คู่'
    s += chip(150, 290, 560, 56, f'ตัวที่ {pos} = ตัวที่ {k} ของชุด{grp} = {seq[-1]}', TEAL, '#fff', 25)
    return SV(760, 360, s), seq

# ---------- ข้อมูล 10 หัวข้อ: (โจทย์ติวซ่อม, ข้อเสมือน 1, ข้อเสมือน 2) ----------
def it(q, ans, steps, vis, fig=''): return dict(q=q, ans=ans, steps=steps, vis=vis, fig=fig)
TOP = []
def topic(name, tip, warn, *items):
    assert len(items) == 3; TOP.append(dict(name=name, tip=tip, warn=warn, items=list(items)))
ptab = lambda h, rows: "<table class='tb'><tr>" + ''.join(f'<th>{x}</th>' for x in h) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>' for r in rows) + '</table>'

# 1 ร้อยละจากตาราง
def pct(a, b, no, names, ask, title, place, q=None):
    tot = a + b + no; k = (a, b)[ask]; p = Fr(k * 100, tot); assert p.denominator == 1
    q = q or f"ตารางแสดงผลการ{title}{ptab([place, 'จำนวนนักเรียนที่เลือก (คน)'], [[names[0], a], [names[1], b]])}ถ้ามีนักเรียนที่ไม่ได้มาลงคะแนน {no} คน จงหาว่านักเรียนที่เลือก{names[ask]}คิดเป็นกี่เปอร์เซ็นต์ของนักเรียนทั้งหมด"
    st = [f'นับคนทั้งหมด <b>รวมคนที่ไม่มาด้วย</b>: {a} + {b} + {no} = {tot}', f'{names[ask]} {k} คน จาก {tot} คน → {fr(k, tot)}', f'{fr(k, tot)} × 100 = {int(p)}']
    return it(q, int(p), st, V_pct(a, b, no, names, ask))
r = RQ[0]
topic('ร้อยละจากตาราง', 'ร้อยละ = ส่วนที่ถาม ÷ ทั้งหมด × 100', 'ทั้งหมดต้องรวมคนที่ไม่ได้มาลงคะแนนด้วย',
      pct(285, 195, 20, ('ต้นกล้า', 'ข้าวหอม'), 0, '', '', q=r['q']),
      pct(252, 128, 20, ('เพลงลูกทุ่ง', 'เพลงป๊อป'), 0, 'โหวตเพลงประจำงานกีฬาสี', 'เพลง'),
      pct(140, 95, 15, ('ไปสวนสัตว์', 'ไปพิพิธภัณฑ์'), 1, 'โหวตสถานที่ทัศนศึกษา', 'สถานที่'))
# 2 โจทย์ปัญหาอายุ
def age(now, d, k, who, past=False, q=None):
    vis, ans = V_age(now, d, k, who, past); fut = now - d if past else now + d; kid = Fr(fut) / Fr(k); assert kid.denominator == 1
    q = q or (f"ปัจจุบันคุณยายอายุ {now} ปี เมื่อ {d} ปีที่แล้ว คุณยายมีอายุเป็น {k} เท่าของอายุ{who}ในขณะนั้น จงหาว่าปัจจุบัน{who}อายุกี่ปี" if past else
              f"ปัจจุบันคุณตาอายุ {now} ปี อีก {d} ปีข้างหน้า คุณตาจะมีอายุเป็น {k} เท่าของอายุ{who}ในขณะนั้น จงหาว่าปัจจุบัน{who}อายุกี่ปี")
    st = [f'{"ย้อนไป" if past else "เดินหน้า"} {d} ปี: {now} {"−" if past else "+"} {d} = {fut}', f'{who}ตอนนั้น = {fut} ÷ {k} = {int(kid)}', f'กลับมาปัจจุบัน: {int(kid)} {"+" if past else "−"} {d} = {ans}']
    return it(q, ans, st, vis)
topic('โจทย์ปัญหาอายุ', 'ไปหาอายุ "ตอนนั้น" ก่อน แล้วค่อยย้อนกลับมาปัจจุบัน', 'โจทย์ถามอายุปัจจุบัน อย่าตอบอายุตอนนั้น',
      age(69, 3, '4.8', 'น้องภูมิ', q=RQ[1]['q']), age(62, 2, '3.2', 'น้องข้าวปั้น'), age(75, 3, '2.4', 'พี่ฟ้า', past=True))
# 3 ปริมาตร (นับลูกบาศก์)
def cubes(dims, q=None):
    vols = [w * d * h for w, d, h in dims]; assert vols.count(max(vols)) == 1
    q = q or "นำลูกบาศก์ขนาด 1 ลูกบาศก์หน่วย มาเรียงใส่ลังทรงสี่เหลี่ยมมุมฉาก 3 ใบ ดังรูป จงหาว่าลังใบที่มีความจุมากที่สุดจะใส่ลูกบาศก์ได้ทั้งหมดกี่ลูก"
    st = ['นับ 3 ทิศ: ยาว × ลึก × สูง (จำนวนชั้น)', ' · '.join(f'ลัง {i + 1} = {v}' for i, v in enumerate(vols)), f'มากที่สุด = {max(vols)} ลูก']
    return it(q, max(vols), st, V_cubes(dims), Q_cubes(dims))
topic('ปริมาตร (นับลูกบาศก์)', 'จำนวนลูกบาศก์ = แถวยาว × แถวลึก × จำนวนชั้น', 'นับด้านลึกจากด้านข้างของกล่องให้ครบ',
      cubes([(5, 3, 5), (4, 4, 5), (6, 3, 4)], RQ[2]['q']), cubes([(6, 4, 3), (5, 5, 3), (4, 4, 4)]), cubes([(3, 3, 8), (6, 2, 7), (5, 4, 4)]))
# 4 ปริมาตร (แทนที่น้ำ)
def water(L, W, lv0, lv1, H, mode='rise', what='ก้อนหิน', q=None):
    v = L * W * (lv1 - lv0)
    q = q or (f"ตู้ปลาทรงสี่เหลี่ยมมุมฉาก ฐานกว้าง {W} ซม. ยาว {L} ซม. มีน้ำอยู่ เมื่อใส่{what}ลงไปจนจมมิดน้ำ ระดับน้ำสูงขึ้น {lv1 - lv0} ซม. ดังรูป จงหาว่า{what}มีปริมาตรกี่ลูกบาศก์เซนติเมตร" if mode == 'rise' else
              f"ภาชนะทรงสี่เหลี่ยมมุมฉาก ฐานกว้าง {W} ซม. ยาว {L} ซม. เดิมมีน้ำสูง {lv0} ซม. เมื่อใส่{what}ลงไปจนจมมิดน้ำ ระดับน้ำสูงเป็น {lv1} ซม. ดังรูป จงหาว่า{what}มีปริมาตรกี่ลูกบาศก์เซนติเมตร")
    st = [f'{what}ดันน้ำขึ้นมา → ปริมาตร{what} = ชั้นน้ำที่เพิ่ม', f'ความหนาชั้นน้ำ = {lv1 - lv0} ซม.' + ('' if mode == 'rise' else f' ({lv1} − {lv0})'), f'{L} × {W} × {lv1 - lv0} = {v}']
    return it(q, v, st, tank(L, W, H, lv0, lv1, True, mode), tank(L, W, H, lv0, lv1, False, mode))
topic('ปริมาตร (แทนที่น้ำ)', 'ปริมาตรวัตถุ = ปริมาตรน้ำที่สูงขึ้น', 'ใช้ "ระดับที่สูงขึ้น" ไม่ใช่ความสูงของตู้',
      water(24, 12, 9, 12, 18, q=RQ[3]['q'], what='หินตกแต่ง'), water(16, 12, 10, 14, 20, what='ตุ๊กตาเซรามิก'), water(25, 8, 12, 15, 20, 'lv', 'ลูกเหล็ก'))
# 5 ปริมาตรจากความยาวรอบรูปฐาน
def base(w, per, h, what, q=None):
    l = per // 2 - w; v = l * w * h; assert l > w
    q = q or f"{what}ทรงสี่เหลี่ยมมุมฉาก มีฐานเป็นส่วนที่แรเงา ดังรูป ถ้าความยาวรอบรูปของฐานเป็น {per} เซนติเมตร จงหาว่า{what}ใบนี้มีปริมาตรกี่ลูกบาศก์เซนติเมตร"
    st = [f'ความยาวรอบรูป = 2 × (กว้าง + ยาว) → กว้าง + ยาว = {per // 2}', f'ยาว = {per // 2} − {w} = {l}', f'ปริมาตร = {l} × {w} × {h} = {v}']
    return it(q, v, st, V_base(w, per, h), fig_cuboid(w, l, h))
topic('ปริมาตรทรงสี่เหลี่ยมมุมฉาก', 'หาด้านที่ขาดจากความยาวรอบรูปฐานก่อน', 'รอบรูปมีด้านละ 2 ด้าน ต้อง ÷ 2 ก่อนลบ',
      base(3, 24, 7, '', RQ[4]['q']), base(4, 22, 5, 'กล่องขนม'), base(5, 26, 6, 'กล่องรองเท้า'))
# 6 พื้นที่รูปประกอบ (แปลน)
def plan_item(sp, intro, names, q=None):
    tot = 0
    for poly, lab in sp['rooms']:
        a = area(poly); assert a == int(a); tot += int(a)
    q = q or f"{intro} ส่วนที่แรเงาคือ{sp['hn']} ถ้าผนังที่อยู่ติดกันตั้งฉากกันทุกคู่ จงหาว่าผลรวมของพื้นที่{names} เป็นกี่ตารางเมตร โดยไม่พิจารณาความหนาของผนัง"
    st = sp['steps'] + [f'รวม = {" + ".join(str(int(area(p))) for p, _ in sp["rooms"])} = {tot}']
    return it(q, tot, st, plan(sp, True), plan(sp))
SP0 = dict(W=11, H=8, hn='', rooms=[([(0, 0), (4, 0), (4, 5), (0, 5)], 'ห้อง ก'), ([(4, 0), (8, 0), (8, 1), (11, 1), (11, 5), (4, 5)], 'ห้อง ข'), ([(0, 6), (6, 6), (6, 8), (0, 8)], 'ห้อง ค')],
           hatch=[([(8, 0), (11, 0), (11, 1), (8, 1)], 'ห้องเก็บของ'), ([(0, 5), (11, 5), (11, 6), (0, 6)], 'ทางเดิน'), ([(6, 6), (11, 6), (11, 8), (6, 8)], 'ห้องน้ำ')],
           lab={'ห้อง ก': (2, 2.3), 'ห้อง ข': (7.5, 2.6), 'ห้อง ค': (3, 6.9)}, calc={'ห้อง ก': '4 × 5 = 20', 'ห้อง ข': '7 × 5 − 3 × 1 = 32', 'ห้อง ค': '6 × 2 = 12'},
           dims=[(0, 0, 4, 0, '4 ม.', -1), (8, 0, 11, 0, '3 ม.', -1), (11, 0, 11, 1, '1 ม.', 1), (0, 0, 0, 5, '5 ม.', -1), (0, 5, 0, 6, '1 ม.', -1), (0, 6, 0, 8, '2 ม.', -1), (0, 8, 6, 8, '6 ม.', 1), (0, 8, 11, 8, '11 ม.', 2.4)],
           steps=['ห้อง ข กว้าง 11 − 4 = 7 ม. แล้วหักมุมเว้า 3 × 1', 'ก = 20 · ข = 35 − 3 = 32 · ค = 12'])
SP1 = dict(W=10, H=7, hn='ทางเดิน ห้องน้ำ และห้องเก็บของ', rooms=[([(0, 0), (4, 0), (4, 4), (0, 4)], 'ห้อง ก'), ([(4, 0), (8, 0), (8, 1), (10, 1), (10, 4), (4, 4)], 'ห้อง ข'), ([(0, 5), (5, 5), (5, 7), (0, 7)], 'ห้อง ค')],
           hatch=[([(8, 0), (10, 0), (10, 1), (8, 1)], 'เก็บของ'), ([(0, 4), (10, 4), (10, 5), (0, 5)], 'ทางเดิน'), ([(5, 5), (10, 5), (10, 7), (5, 7)], 'ห้องน้ำ')],
           lab={'ห้อง ก': (2, 1.8), 'ห้อง ข': (7, 2.2), 'ห้อง ค': (2.5, 5.9)}, calc={'ห้อง ก': '4 × 4 = 16', 'ห้อง ข': '6 × 4 − 2 × 1 = 22', 'ห้อง ค': '5 × 2 = 10'},
           dims=[(0, 0, 4, 0, '4 ม.', -1), (8, 0, 10, 0, '2 ม.', -1), (10, 0, 10, 1, '1 ม.', 1), (0, 0, 0, 4, '4 ม.', -1), (0, 4, 0, 5, '1 ม.', -1), (0, 5, 0, 7, '2 ม.', -1), (0, 7, 5, 7, '5 ม.', 1), (0, 7, 10, 7, '10 ม.', 2.4)],
           steps=['ห้อง ข กว้าง 10 − 4 = 6 ม. แล้วหักมุมเว้า 2 × 1', 'ก = 16 · ข = 24 − 2 = 22 · ค = 10'])
SP2 = dict(W=12, H=7, hn='ทางเดิน ห้องน้ำ และตู้เสื้อผ้า', rooms=[([(0, 0), (5, 0), (5, 3), (4, 3), (4, 4), (0, 4)], 'ห้อง ก'), ([(5, 0), (12, 0), (12, 4), (5, 4)], 'ห้อง ข'), ([(0, 5), (7, 5), (7, 7), (0, 7)], 'ห้อง ค')],
           hatch=[([(4, 3), (5, 3), (5, 4), (4, 4)], 'ตู้'), ([(0, 4), (12, 4), (12, 5), (0, 5)], 'ทางเดิน'), ([(7, 5), (12, 5), (12, 7), (7, 7)], 'ห้องน้ำ')],
           lab={'ห้อง ก': (2.2, 1.7), 'ห้อง ข': (8.5, 1.9), 'ห้อง ค': (3.5, 5.9)}, calc={'ห้อง ก': '5 × 4 − 1 × 1 = 19', 'ห้อง ข': '7 × 4 = 28', 'ห้อง ค': '7 × 2 = 14'},
           dims=[(0, 0, 5, 0, '5 ม.', -1), (0, 0, 12, 0, '12 ม.', -2.2), (0, 0, 0, 4, '4 ม.', -1), (0, 4, 0, 5, '1 ม.', -1), (0, 5, 0, 7, '2 ม.', -1), (0, 7, 7, 7, '7 ม.', 1), (5, 3, 5, 4, '1 ม.', 1)],
           steps=['ห้อง ข กว้าง 12 − 5 = 7 ม. · ห้อง ก มีตู้ 1 × 1 ต้องหักออก', 'ก = 20 − 1 = 19 · ข = 28 · ค = 14'], bot=1)
topic('พื้นที่รูปประกอบ (แปลนห้อง)', 'แบ่งเป็นสี่เหลี่ยมผืนผ้า หาด้านที่ไม่บอกจากผลต่าง', 'มุมเว้า/ห้องแรเงาที่อยู่ในห้อง ต้องหักออก',
      plan_item(SP0, '', '', RQ[5]['q']), plan_item(SP1, 'แปลนชั้นล่างของบ้านเป็นดังรูป', 'ห้อง ก ห้อง ข และห้อง ค'), plan_item(SP2, 'แปลนชั้นสองของบ้านเป็นดังรูป', 'ห้อง ก ห้อง ข และห้อง ค'))
# 7 มาตราส่วนกับความเร็ว
def speed(A, B, cm, sc, sp, trip, veh, q=None):
    km = Fr(cm * sc, 100000); mins = km * trip / sp * 60; assert mins.denominator == 1
    q = q or f"แผนที่ฉบับหนึ่งใช้มาตราส่วน 1 : {sc:,} วัดระยะทางจาก{A}ถึง{B}บนแผนที่ได้ {cm} เซนติเมตร ดังรูป ถ้า{veh}เดินทางจาก{A}ไป{B}{'แล้วกลับตามเส้นทางเดิม' if trip == 2 else ' (เที่ยวเดียว)'} ด้วยอัตราเร็วคงที่ {sp} กิโลเมตรต่อชั่วโมง จงหาว่าใช้เวลาทั้งหมดกี่นาที"
    st = [f'ระยะจริง = {cm} × {sc:,} = {cm * sc:,} ซม. = {km} กม. (1 กม. = 100,000 ซม.)', (f'ไปกลับ = {km} × 2 = {km * 2} กม.' if trip == 2 else f'เที่ยวเดียว = {km} กม.'), f'เวลา = {km * trip} ÷ {sp} ชม. = {fr((km * trip / sp).numerator, (km * trip / sp).denominator)} ชม. = {mins} นาที']
    return it(q, int(mins), st, map_fig(A, B, cm, sc, True, sp, trip), map_fig(A, B, cm, sc))
topic('มาตราส่วนกับความเร็ว', 'แผนที่ → ระยะจริง (กม.) → เวลา (ชม.) → นาที', 'ไปกลับต้องคูณ 2 · คำตอบเป็นนาที ต้อง × 60',
      speed('โรงเรียน', 'น้ำตก', 9, 200000, 48, 2, '', RQ[6]['q']), speed('บ้าน', 'ทะเล', 8, 250000, 80, 2, 'คุณพ่อขับรถ'), speed('สถานี', 'วัด', 7, 300000, 36, 1, 'รถไฟ'))
# 8 พื้นที่ (แบบรูปสามเหลี่ยม)
def sier(A, lv, unsh=False, q=None):
    v = Fr(A) * Fr(3, 4) ** lv; ans = A - v if unsh else v; assert ans.denominator == 1
    q = q or (f"กระดาษรูปสามเหลี่ยมด้านเท่ามีพื้นที่ {A} ตารางเซนติเมตร ลากเส้นเชื่อมจุดกึ่งกลางของแต่ละด้าน ได้สามเหลี่ยมเล็ก 4 รูป แล้วระบายสีเฉพาะ 3 รูปที่มุม ได้รูปที่ 1 ทำแบบเดียวกันกับสามเหลี่ยมที่ระบายสีทุกรูป ได้รูปที่ 2 ดังรูป ถ้าทำเช่นนี้ไปเรื่อย ๆ จงหาว่า"
              + (f"ใน<u>รูปที่ {lv}</u> พื้นที่ส่วนที่<u>ไม่ได้ระบายสี</u>เป็นกี่ตารางเซนติเมตร" if unsh else f"พื้นที่ส่วนที่ระบายสีใน<u>รูปที่ {lv}</u> เป็นกี่ตารางเซนติเมตร"))
    st = [f'ทำ 1 ครั้ง ส่วนที่ระบายเหลือ {fr(3, 4)} ของเดิม', ' → '.join(str(Fr(A) * Fr(3, 4) ** i) for i in range(lv + 1)), (f'ไม่ระบาย = {A} − {v} = {ans}' if unsh else f'รูปที่ {lv} = {v}')]
    return it(q, int(ans), st, V_sier(A, lv, unsh), fig_sier())
topic('พื้นที่ (แบบรูปสามเหลี่ยม)', 'ทุกครั้งที่ทำ พื้นที่ที่ระบายเหลือ ¾ ของเดิม', 'นับให้ถูกว่าต้องคูณ ¾ กี่ครั้ง (เท่ากับเลขรูปที่)',
      sier(320, 3, q=RQ[7]['q']), sier(256, 4), sier(192, 2, True))
# 9 แบบรูป (สี่เหลี่ยม)
def tiles(n, q=None):
    wh, bl = n * n, (n + 2) ** 2 - n * n; assert bl == 4 * n + 4
    q = q or f"ปูกระเบื้องสีขาวและสีดำเป็นรูปสี่เหลี่ยมจัตุรัสตามแบบรูปดังรูป จงหาว่าใน<u>รูปที่ {n}</u> ใช้กระเบื้องสีขาวและสีดำต่างกันกี่แผ่น"
    st = [f'รูปที่ n: ทั้งหมด (n + 2) × (n + 2) · ข้างในขาว n × n', f'รูปที่ {n}: ขาว {wh} · ดำ {(n + 2) ** 2} − {wh} = {bl}', f'ต่างกัน {max(wh, bl)} − {min(wh, bl)} = {abs(wh - bl)}']
    return it(q, abs(wh - bl), st, V_tiles(n), fig_tiles())
topic('แบบรูป (สี่เหลี่ยม)', 'ดูจากรูปเล็ก ๆ ก่อน: ขอบ (n + 2) ด้าน · ข้างใน n × n', 'รูปเล็กดำมากกว่าขาว รูปใหญ่ขาวมากกว่าดำ',
      tiles(11, RQ[8]['q']), tiles(8), tiles(13))
# 10 แบบรูปจำนวน (สลับสองชุด)
def seq_item(fo, fe, pos, q=None):
    vis, seq = V_seq(fo, fe, pos)
    tb = "<table class='tb'><tr><th>ตัวที่</th>" + ''.join(f'<td>{i}</td>' for i in range(1, 11)) + "<td>…</td></tr><tr><th>จำนวน</th>" + ''.join(f'<td>{x}</td>' for x in seq[:10]) + "<td>…</td></tr></table>"
    q = q or f"พิจารณาแบบรูปของจำนวนต่อไปนี้{tb}จงหาว่าจำนวนในแบบรูปนี้<u>ตัวที่ {pos}</u> คือจำนวนใด"
    k = (pos + 1) // 2; g = 'คี่' if pos % 2 else 'คู่'
    st = ['แยกตำแหน่งคี่ กับตำแหน่งคู่ ออกเป็น 2 แบบรูป', f'ตัวที่ {pos} เป็นตำแหน่ง{g} → ตัวที่ {k} ของชุด{g}', f'ชุด{g} ตัวที่ {k} = {seq[-1]}']
    return it(q, seq[-1], st, vis)
topic('แบบรูปจำนวน (สลับสองชุด)', 'แยกตำแหน่งคี่–คู่ แล้วหากฎของแต่ละชุด', 'ตัวที่ 26 คือตัวที่ 13 ของชุดคู่ ไม่ใช่ตัวที่ 26',
      seq_item(lambda k: 2 * k + 1, lambda k: k * (k + 1), 26, RQ[9]['q']), seq_item(lambda k: 4 * k, lambda k: k * k, 30), seq_item(lambda k: k * k + 1, lambda k: 3 * k, 25))

# ---------- ตรวจคำตอบ ----------
for t, rq in zip(TOP, RQ):
    m = t['items'][0]; assert m['ans'] == rq['ans'], (t['name'], m['ans'], rq['ans']); m['q'] = rq['q']
    if not m['fig']: m['fig'] = rq['fig']
ANS = [[i['ans'] for i in t['items']] for t in TOP]
assert ANS == [[57, 63, 38], [12, 18, 33], [80, 75, 84], [864, 768, 600], [189, 140, 240], [64, 48, 61], [45, 30, 35], [135, 81, 84], [73, 28, 113], [182, 225, 170]], ANS
USED = [{75, 55, 56, 65}, {10, 14, 20, 26}, {72, 64, 60}, {750, 960, 900}, {48, 90, 72, 120}, {39, 55, 67, 60}, {48, 24, 60, 40}, {54, 144, 36, 108}, {41, 17, 92, 56}, {213, 144, 512}]
for a, u in zip(ANS, USED):
    assert len(set(a)) == 3 and not (set(a[1:]) & (u | {a[0]})) and all(0 < x < 1000 for x in a)

# ---------- จัดหน้าสไลด์ ----------
def ff(fam, file, w):
    return ''.join(f"@font-face{{font-family:{fam};font-weight:{w};src:url(ff2/{file}-{sc}-{w}-normal.woff2){';unicode-range:U+0000-00FF' if sc == 'latin' else ''}}}" for sc in ('thai', 'latin'))
CSS = ff('PX', 'ibm-plex-sans-thai', 400) + ff('PX', 'ibm-plex-sans-thai', 600) + f'''
@font-face{{font-family:THSarabun;font-weight:400;src:url(ff/THSarabunNew-webfont.woff)}}@font-face{{font-family:THSarabun;font-weight:600 700;src:url(ff/THSarabunNew_bold-webfont.woff)}}
@page{{size:297mm 210mm;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:PX,sans-serif;color:{INK};background:#fff}}
.sl{{width:297mm;height:210mm;position:relative;overflow:hidden;display:flex;flex-direction:column;padding:11mm 14mm 12mm;page-break-after:always;background:#fff}}
.hd{{display:flex;align-items:center;gap:5mm;margin-bottom:6mm}}
.hd .n{{font-size:22pt;font-weight:600;color:#fff;background:{INK};border-radius:3mm;width:15mm;height:15mm;display:flex;align-items:center;justify-content:center;flex:none}}
.hd .tt{{flex:1;min-width:0}}.hd .tt small{{display:block;font-size:8.5pt;letter-spacing:1.2mm;color:{GR};font-weight:600}}
.hd .tt b{{font-size:21pt;font-weight:600;line-height:1.3}}
.hd .tag{{font-size:12pt;font-weight:600;border:.45mm solid {INK};border-radius:6mm;padding:1mm 5mm;white-space:nowrap}}
.hd .tag.t{{background:{TEAL};border-color:{TEAL};color:#fff}}.hd .tag.m{{border-color:{TEAL};color:{TEAL}}}
.ft{{position:absolute;left:14mm;right:14mm;bottom:5.5mm;display:flex;justify-content:space-between;font-size:8.5pt;color:{GR}}}
.ft:before{{content:"";position:absolute;left:0;right:0;top:-2.5mm;border-top:.3mm solid {GR2}}}
/* โจทย์ */
.qb{{flex:1;min-height:0;display:flex;gap:8mm}}
.qt{{flex:1;min-width:0;display:flex;flex-direction:column;gap:5mm}}
.qx{{font-size:var(--fs,21pt);line-height:1.6;font-weight:400}}
.qx .num{{font-weight:600}}.qx u{{text-decoration-thickness:.4mm;text-underline-offset:1.2mm}}
.qf{{flex:0 0 46%;min-width:0;display:flex;align-items:center;justify-content:center;background:#F8FAFC;border-radius:6mm;padding:6mm}}
.qf svg,.qf img{{width:100% !important;height:auto;max-height:122mm;display:block}}
.qf svg:not([font-family]) text{{font-family:THSarabun,sans-serif}}
.wa{{flex:1;min-height:22mm;border:.4mm dashed #CBD5E1;border-radius:5mm;position:relative}}
.wa:before{{content:"พื้นที่เขียนวิธีคิด";position:absolute;left:5mm;top:3mm;font-size:10pt;color:{GR}}}
.ab{{position:absolute;right:5mm;bottom:5mm;display:flex;align-items:center;gap:3mm;font-size:13pt;font-weight:600}}.ab i{{display:inline-block;width:38mm;height:13mm;border:.5mm solid {INK};border-radius:3mm}}
table.tb{{border-collapse:collapse;margin:3mm 0;font-size:.85em}}table.tb th,table.tb td{{border:.35mm solid {INK};padding:.6mm 4mm;text-align:center}}table.tb th{{background:#F1F5F9;font-weight:600}}
.fr{{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;line-height:1.1;font-size:.8em;margin:0 .8mm}}.fr i{{font-style:normal;padding:0 .9mm;font-weight:600}}.fr i:first-child{{border-bottom:.35mm solid currentColor}}
/* เฉลย */
.sb{{flex:1;min-height:0;display:flex;gap:7mm}}
.sv{{flex:1.35;min-width:0;display:flex;align-items:center;justify-content:center;background:#F8FAFC;border-radius:6mm;padding:5mm}}
.sv svg{{width:100%;height:100%;max-height:140mm;display:block}}
.ss{{flex:1;min-width:0;display:flex;flex-direction:column;gap:3.5mm;justify-content:center}}
.st{{display:flex;gap:3.5mm;align-items:flex-start;font-size:var(--fs,15.5pt);line-height:1.5}}
.st>i{{flex:none;font-style:normal;width:9mm;height:9mm;border-radius:50%;border:.5mm solid {TEAL};color:{TEAL};font-weight:600;font-size:13pt;display:flex;align-items:center;justify-content:center;margin-top:.6mm}}
.st b{{font-weight:600;color:{TEAL}}}
.an{{display:flex;align-items:center;gap:4mm;margin-top:2mm}}
.an span{{font-size:13pt;font-weight:600;color:{GR}}}.an b{{font-size:30pt;font-weight:600;color:#fff;background:{TEAL};border-radius:4mm;padding:0 7mm;line-height:1.45}}
.wn{{border:.4mm solid {AMB};background:{AMB2};border-radius:4mm;padding:2.2mm 4mm;font-size:13pt;line-height:1.5}}.wn:before{{content:"ระวัง  ";font-weight:600;color:{AMB}}}
.tp{{font-size:13pt;color:{TEAL};font-weight:600;border-left:1mm solid {TEAL};padding-left:3mm;line-height:1.5}}
/* ปก + สารบัญ */
.cv{{justify-content:center;padding:20mm 24mm}}
.cv small{{font-size:11pt;letter-spacing:2mm;color:{GR};font-weight:600}}
.cv h1{{font-size:44pt;font-weight:600;line-height:1.25;margin:4mm 0 2mm}}.cv h1 em{{font-style:normal;color:{TEAL}}}
.cv p{{font-size:15pt;color:#475569;line-height:1.6}}
.cv .flow{{display:flex;gap:2.5mm;margin-top:12mm;flex-wrap:wrap;align-items:center;font-size:12pt;font-weight:600}}
.cv .flow span{{border:.4mm solid {INK};border-radius:6mm;padding:1mm 4.5mm}}.cv .flow span.t{{background:{TEAL};border-color:{TEAL};color:#fff}}.cv .flow i{{font-style:normal;color:{GR}}}
.cv .bar{{position:absolute;left:0;top:0;bottom:0;width:9mm;background:{TEAL}}}
.toc{{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-flow:column;grid-template-rows:repeat(5,1fr);gap:4mm 8mm}}
.toc div{{display:flex;align-items:center;gap:5mm;border:.35mm solid {GR2};border-radius:5mm;padding:0 5mm}}
.toc b{{font-size:22pt;font-weight:600;color:{TEAL};width:12mm}}.toc span{{font-size:15pt;font-weight:600}}.toc em{{display:block;font-style:normal;font-size:10.5pt;color:#64748B;font-weight:400}}
'''
NS = 2 + 6 * len(TOP)
def HD(i, title, tag, cls=''): return f'<div class="hd"><span class="n">{i:02d}</span><div class="tt"><small>SIGMA JUNIOR CLASS · ติวซ่อมเสริม</small><b>{title}</b></div><span class="tag {cls}">{tag}</span></div>'
def FT(k): return f'<div class="ft"><span>Sigma Junior Class · ครูยาสมิน</span><span>{k} / {NS}</span></div>'
def qslide(i, t, item, tag, cls, k):
    fig = f'<div class="qf">{item["fig"]}</div>' if item['fig'] else ''
    return f'<section class="sl">{HD(i, t["name"], tag, cls)}<div class="qb"><div class="qt"><div class="qx">{numfmt(item["q"])}</div><div class="wa"><div class="ab">คำตอบ <i></i></div></div></div>{fig}</div>{FT(k)}</section>'
def sslide(i, t, item, tag, k, main=False):
    st = ''.join(f'<div class="st"><i>{j}</i><div>{s}</div></div>' for j, s in enumerate(item['steps'], 1))
    extra = (f'<div class="tp">{t["tip"]}</div>' if main else '') + st + f'<div class="an"><span>คำตอบ</span><b>{item["ans"]}</b></div>' + (f'<div class="wn">{t["warn"]}</div>' if main else '')
    return f'<section class="sl">{HD(i, t["name"], tag, "t")}<div class="sb"><div class="sv">{item["vis"]}</div><div class="ss">{extra}</div></div>{FT(k)}</section>'
S_ = []
S_.append(f'<section class="sl cv"><div class="bar"></div><small>SIGMA JUNIOR CLASS</small><h1>ติวซ่อมเสริม<br><em>10 หัวข้อที่ต้องเน้น</em></h1><p>คณิตศาสตร์ · โจทย์คล้ายข้อสอบ TEDET ปี 2564<br>ทุกหัวข้อ: โจทย์ติวซ่อม พร้อมภาพอธิบาย และข้อเสมือนอีก 2 ข้อ</p>'
          f'<div class="flow"><span>โจทย์ติวซ่อม</span><i>→</i><span class="t">คิดด้วยภาพ</span><i>→</i><span>ข้อเสมือน 1</span><i>→</i><span class="t">เฉลย</span><i>→</i><span>ข้อเสมือน 2</span><i>→</i><span class="t">เฉลย</span></div>{FT(1)}</section>')
toc = ''.join(f'<div><b>{i:02d}</b><span>{t["name"]}<em>{t["tip"]}</em></span></div>' for i, t in enumerate(TOP, 1))
S_.append(f'<section class="sl"><div class="hd"><div class="tt"><small>SIGMA JUNIOR CLASS · ติวซ่อมเสริม</small><b>10 หัวข้อที่เราจะติวกัน</b></div></div><div class="toc">{toc}</div>{FT(2)}</section>')
k = 2
for i, t in enumerate(TOP, 1):
    a, m1, m2 = t['items']
    for sl in (qslide(i, t, a, 'โจทย์ติวซ่อม', '', k + 1), sslide(i, t, a, 'คิดด้วยภาพ', k + 2, True),
               qslide(i, t, m1, 'ข้อเสมือน 1', 'm', k + 3), sslide(i, t, m1, 'เฉลยข้อเสมือน 1', k + 4),
               qslide(i, t, m2, 'ข้อเสมือน 2', 'm', k + 5), sslide(i, t, m2, 'เฉลยข้อเสมือน 2', k + 6)):
        S_.append(sl)
    k += 6
assert len(S_) == NS
JS = """<script>document.fonts.ready.then(()=>{
 document.querySelectorAll('.qt').forEach(q=>{const x=q.querySelector('.qx'),w=q.querySelector('.wa');let f=21;while(w.getBoundingClientRect().height<40*3.78&&f>14){f-=.5;x.style.setProperty('--fs',f+'pt');}
   x.querySelectorAll('table').forEach(t=>{if(t.getBoundingClientRect().width>x.clientWidth)t.style.zoom=(x.clientWidth/t.getBoundingClientRect().width*.97).toFixed(3)});});
 document.querySelectorAll('.ss').forEach(s=>{let f=15.5;while(s.scrollHeight>s.clientHeight+1&&f>11){f-=.5;s.style.setProperty('--fs',f+'pt');}});
 document.body.dataset.done=1;});</script>"""
open('retutor_deck.html', 'w', encoding='utf-8').write(f'<!doctype html><meta charset=utf-8><title>ติวซ่อมเสริม 10 หัวข้อ</title><style>{CSS}</style><body>{"".join(S_)}{JS}</body>')
print('slides', NS, ANS)
