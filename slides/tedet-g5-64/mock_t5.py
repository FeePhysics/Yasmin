"""รูปประกอบโจทย์ข้อเสมือน ป.5 2564 — แก้ qimg/q ใน data_ted.P ตรง ๆ"""
import data_ted as D
import figs_ted as fg
from figs_ted import svg, T, R, L

def MK(no, j, qimg, q=None):
    it = D.P[no - 1]['items'][j]; it['qimg'] = qimg
    if q: it['q'] = q

# 11 รูปมุมฉาก (ไม่บอก AB)
def f11(H, notch, w):
    pts = [(0, 0), (w, 0), (w, 2), (4, 2), (4, 5), (4 + notch, 5), (4 + notch, 7), (4 + notch - 1.5, 7), (4 + notch - 1.5, 9), (4 + notch - 3, 9), (4 + notch - 3, H), (0, H)]
    return fg.poly(pts, scale=min(24, 420 / (w + 1)), labels=[(0, -0.6, 'A'), (w, -0.6, 'B')], edge_labels=[(0, 'AB = ?'), (4, f'{notch}'), (11, f'{H}')])
for j, (H, n, per) in ((1, (10, 6, 60)), (2, (14, 7, 80))):
    w = (per - 2 * H - 2 * n) // 2; assert str(w) == str(D.P[10]['items'][j]['ans'])
    MK(11, j, f11(H, n, w), f"รูปเรขาคณิตดังรูป (ด้านที่อยู่ติดกันตั้งฉากกันทุกคู่) สูง {H} เซนติเมตร ช่องเว้าลึก {n} เซนติเมตร ถ้ามีความยาวรอบรูป {per} เซนติเมตร จงหาว่า ด้าน AB ยาวกี่เซนติเมตร")

# 13 กระดาษตาราง + แท่งวันจันทร์
def f13(days, k, rows=10):
    u = 14; cw = 90; x0, y0 = 40, 14; b = ''
    for c, d in enumerate(days):
        for r in range(rows): b += R(x0 + c * cw + 8, y0 + r * u, cw - 16, u, '#fff', 1, '#bbb')
        b += T(x0 + c * cw + cw / 2, y0 + rows * u + 26, d, 17)
    b += R(x0 + 8, y0 + (rows - k) * u, cw - 16, k * u, fg.YL, 2.5, fg.OL)
    for r in range(k): b += L(x0 + 8, y0 + (rows - r) * u, x0 + cw - 8, y0 + (rows - r) * u, fg.OL, 1.2)
    b += L(x0, y0 + rows * u, x0 + len(days) * cw, y0 + rows * u, fg.K, 2.5)
    return svg(x0 + len(days) * cw + 10, y0 + rows * u + 40, b).replace('class="img"', 'style="height:44mm;width:auto"')
D13 = ('จันทร์', 'อังคาร', 'พุธ', 'พฤหัสบดี', 'ศุกร์')
for j in (1, 2):
    it = D.P[12]['items'][j]; k = 4 if j == 1 else 3
    MK(13, j, f13(D13, k), it['q'].replace('ถ้าเขียนแผนภูมิแท่ง', 'ถ้าเขียนแผนภูมิแท่งดังรูป '))

# 21 สมการเม็ดหมาก
def f21(a, c):
    bits = lambda v: [int(x) for x in f'{v:05b}']
    def grp(x0, bs=None, lab=None):
        s = ''
        for i in range(5):
            x = x0 + i * 40
            if bs is None: s += f'<circle cx="{x}" cy="50" r="17" fill="#fff" stroke="{fg.OL}" stroke-width="2.5" stroke-dasharray="5 4"/>' + T(x, 57, '①②③④⑤'[i], 18, fill=fg.OL)
            else: s += f'<circle cx="{x}" cy="50" r="17" fill="{fg.K if bs[i] else "#fff"}" stroke="{fg.K}" stroke-width="2.5"/>'
        return s
    b = grp(30, bits(a)) + T(245, 60, '−', 34) + grp(285, None) + T(500, 60, '=', 34) + grp(540, bits(c))
    return svg(730, 90, b).replace('class="img"', 'style="height:24mm;width:auto;max-width:100%"')
for j, (a, c) in ((1, (29, 10)), (2, (30, 7))):
    it = D.P[20]['items'][j]; import re
    MK(21, j, f21(a, c), re.sub(r"<div class='math'>.*?</div>", 'ประโยคสัญลักษณ์ดังรูปเป็นจริง ', it['q']))

# 26 แผนภูมิที่ยังไม่สมบูรณ์
for j, (ap, ora) in ((1, (3, 9)), (2, (2, 8))):
    MK(26, j, fg.barchart(['แอปเปิล', 'มะม่วง', 'ส้ม', 'กล้วย', 'องุ่น'], [ap, None, ora, None, None], maxv=ora + 2, step=2, ytitle='คน'))

# 27 กระดานจุด
for j, (r, c) in ((1, (3, 5)), (2, (4, 4))):
    MK(27, j, fg.dot_squares(r, c, []))

# 30 ตารางเลข + ชิ้นส่วนตัว T 4 แบบ (รวมเป็น svg เดียว)
import re
def tpieces():
    u = 26; b = ''
    shapes = [([(0, 1), (1, 0), (1, 1), (1, 2)], (0, 1)), ([(0, 1), (1, 1), (2, 1), (1, 0)], (1, 0)),
              ([(0, 0), (0, 1), (0, 2), (1, 1)], (1, 1)), ([(0, 0), (1, 0), (2, 0), (1, 1)], (1, 1))]
    defs = f'<defs><pattern id="hz" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="{fg.YL}"/><line x1="0" y1="0" x2="0" y2="8" stroke="{fg.OL}" stroke-width="3"/></pattern></defs>'
    for k, (cells, head) in enumerate(shapes):
        ox, oy = 14 + (k % 2) * 112, 10 + (k // 2) * 96
        for (r, c) in cells: b += R(ox + c * u, oy + r * u, u, u, 'url(#hz)' if (r, c) == head else '#fff', 2.5)
    return defs + b, 238, 200
def f30(cols):
    g = fg.number_grid(cols, 3)
    w, h = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', g).groups())
    inner = re.sub(r'^<svg[^>]*>|</svg>$', '', g)
    pb, pw, ph = tpieces(); H = max(h, ph)
    return svg(w + 30 + pw, H, f'<g transform="translate(0,{(H - h) / 2})">{inner}</g><g transform="translate({w + 30},0)">{pb}</g>')
for j, cols in ((1, 7), (2, 10)):
    MK(30, j, f30(cols))
