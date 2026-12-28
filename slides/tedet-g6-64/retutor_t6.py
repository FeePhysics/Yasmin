# ชุดติวซ่อม 10 ข้อ · Sigma Junior ป.5 · ข้อเสมือนของหัวข้อที่ห้องทำได้น้อยใน TEST (ข้อคล้าย TEDET 64)
# เลือกจากชีต "P.5–STD Performance Overview" แท็บ TEST: 10 ข้อที่ห้องถูกต่ำสุด (≤ 33%)
# โจทย์ใหม่ทุกข้อ ตัวเลขไม่ซ้ำข้อจริง ข้อเสมือนในสไลด์ และทดสอบหลังติวชุดที่ 1–2
import re, math
from fractions import Fraction as Fr
_s = open('post_t6_2.py', encoding='utf-8').read()
exec(_s[:_s.index('# ---------------- จัดหน้า')])          # ได้ CSS, numfmt, one_line_math, tx, ln, poly, dim, S, fig_* ทั้งหมด
EXAM_CSS = CSS
Q = []
def add(src, test, pct, topic, q, ans, sol, fig=''):
    Q.append(dict(src=src, test=test, pct=pct, topic=topic, q=q, ans=ans, sol=sol, fig=fig))

# ---------- รูปใหม่ ----------
def fig_plan2():  # แปลน 11 × 8 ม.: ก 4×5 · ข 7×5 เว้ามุม 3×1 (ห้องเก็บของ) · ทางเดินกว้าง 1 · ค 6×2 · ห้องน้ำ
    u = 52; ox, oy = 150, 100
    P_ = lambda x, y: (ox + x * u, oy + y * u)
    G = '#777'
    ext = lambda x1, y1, x2, y2: f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{G}" stroke-width="1.3" stroke-dasharray="4 4"/>'
    b = ('<defs><pattern id="ht2" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
         '<rect width="12" height="12" fill="#ececec"/><line x1="0" y1="0" x2="0" y2="12" stroke="#b0b0b0" stroke-width="3"/></pattern></defs>')
    for r in ([(8, 0), (11, 0), (11, 1), (8, 1)], [(0, 5), (11, 5), (11, 6), (0, 6)], [(6, 6), (11, 6), (11, 8), (6, 8)]):
        b += poly([P_(*q) for q in r], 'url(#ht2)', 0)
    for r in ([(0, 0), (4, 0), (4, 5), (0, 5)], [(4, 0), (8, 0), (8, 1), (11, 1), (11, 5), (4, 5)], [(8, 0), (11, 0), (11, 1), (8, 1)],
              [(0, 5), (11, 5), (11, 6), (0, 6)], [(0, 6), (6, 6), (6, 8), (0, 8)], [(6, 6), (11, 6), (11, 8), (6, 8)]):
        b += poly([P_(*q) for q in r], 'none', 4)
    for (x, y), t in ((P_(2, 2.8), 'ห้อง ก'), (P_(7.5, 3.2), 'ห้อง ข'), (P_(3, 7.3), 'ห้อง ค')): b += tx(x, y, t, 36)
    for (x, y), t, w in ((P_(5.5, 5.68), 'ทางเดิน', 140), (P_(8.5, 7.3), 'ห้องน้ำ', 140), (P_(9.5, .66), 'ห้องเก็บของ', 150)):
        b += f'<rect x="{x - w / 2:.1f}" y="{y - 26:.1f}" width="{w}" height="36" rx="7" fill="#fff"/>' + tx(x, y, t, 31 if w == 140 else 22)
    for x in (0, 4, 8, 11): b += ext(*P_(x, 0), *P_(x, -0.75))
    for y in (0, 5, 6, 8): b += ext(*P_(0, y), *P_(-0.85, y))
    for y in (0, 1): b += ext(*P_(11, y), *P_(11.85, y))
    for x in (0, 6, 11): b += ext(*P_(x, 8), *P_(x, 9.55 if x != 6 else 8.75))
    b += dim(*P_(0, -0.55), *P_(4, -0.55), '4 ม.', fs=36, pos=-1)
    b += dim(*P_(8, -0.55), *P_(11, -0.55), '3 ม.', fs=36, pos=-1)
    b += dim(*P_(11.65, 0), *P_(11.65, 1), '1 ม.', side=1, fs=33)
    b += dim(*P_(-0.65, 0), *P_(-0.65, 5), '5 ม.', side=-1, fs=36)
    b += dim(*P_(-0.65, 5), *P_(-0.65, 6), '1 ม.', side=-1, fs=33)
    b += dim(*P_(-0.65, 6), *P_(-0.65, 8), '2 ม.', side=-1, fs=36)
    b += dim(*P_(0, 8.55), *P_(6, 8.55), '6 ม.', fs=36, pos=1)
    b += dim(*P_(0, 9.4), *P_(11, 9.4), '11 ม.', fs=36, pos=1)
    return S(ox + 11 * u + 120, oy + 9.4 * u + 66, b, 80, 0, 0)

def fig_scale2(A, B, cm, scale):
    b = ln(70, 80, 470, 80, 3)
    for x, t in ((70, A), (470, B)): b += f'<circle cx="{x}" cy="80" r="9" fill="{K}"/>' + tx(x, 48, t, 24)
    b += tx(270, 118, f'{cm} ซม.', 26)
    b += f'<rect x="95" y="145" width="350" height="44" rx="8" fill="#fff" stroke="{K}" stroke-width="1.8"/>' + tx(270, 176, f'มาตราส่วน 1 : {scale:,}', 23)
    return S(540, 200, b, 66)

# ---------- โจทย์ 10 ข้อ (เรียงตามกลุ่มเนื้อหา) ----------
# 1 ← TEST 1 / TEDET ข้อ 8 ร้อยละจากตาราง
a, b_, no = 285, 195, 20; tot = a + b_ + no; assert tot == 500 and a * 100 % tot == 0
add(8, 1, 24, 'ร้อยละจากตาราง',
    f"ตารางแสดงผลการเลือกหัวหน้าห้องของนักเรียนชั้น ป.6<table class='tb'><tr><th>ผู้สมัคร</th><th>จำนวนนักเรียนที่เลือก (คน)</th></tr><tr><td>ต้นกล้า</td><td>{a}</td></tr><tr><td>ข้าวหอม</td><td>{b_}</td></tr></table>"
    f"ถ้ามีนักเรียนที่ไม่ได้มาลงคะแนน {no} คน จงหาว่านักเรียนที่เลือกต้นกล้าคิดเป็นกี่เปอร์เซ็นต์ของนักเรียนทั้งหมด",
    a * 100 // tot, f"ทั้งหมด = {a} + {b_} + {no} = {tot} คน (รวมคนที่ไม่มา) · ต้นกล้า = {fr(a, tot)} × 100 = 57%")
# 2 ← TEST 5 / TEDET ข้อ 6 ปริมาตร (นับลูกบาศก์)
dims = [(5, 3, 5), (4, 4, 5), (6, 3, 4)]; vols = [w * d * h for w, d, h in dims]; assert vols.count(max(vols)) == 1
add(6, 5, 24, 'ปริมาตร (นับลูกบาศก์)',
    "นำลูกบาศก์ไม้ขนาด 1 ลูกบาศก์หน่วย มาใส่ลงในลังทรงสี่เหลี่ยมมุมฉาก 3 ใบ ดังรูป จงหาว่าลังใบที่มีความจุมากที่สุดจะใส่ลูกบาศก์ไม้ได้ทั้งหมดกี่ลูก",
    max(vols), ' · '.join(f"ลังที่ {i + 1}: {w} × {d} × {h} = {v}" for i, ((w, d, h), v) in enumerate(zip(dims, vols))) + f" → มากสุด {max(vols)}", fig_boxes(dims).replace('width:72mm', 'width:84mm'))
# 3 ← TEST 12 / TEDET ข้อ 7 ปริมาตร (แทนที่น้ำ)
L_, W_, rise = 24, 12, 3
add(7, 12, 33, 'ปริมาตร (แทนที่น้ำ)',
    f"ตู้กระจกทรงสี่เหลี่ยมมุมฉากใบหนึ่งมีน้ำอยู่ เมื่อนำหินตกแต่งใส่ลงไปจนจมมิดน้ำ พบว่าระดับน้ำสูงขึ้น {rise} เซนติเมตร ดังรูป จงหาว่าหินตกแต่งมีปริมาตรกี่ลูกบาศก์เซนติเมตร",
    L_ * W_ * rise, f"ปริมาตรหิน = ปริมาตรน้ำที่สูงขึ้น = {L_} × {W_} × {rise} = {L_ * W_ * rise} · ใช้ระดับที่สูงขึ้น ไม่ใช่ความสูงตู้", fig_tank(L_, W_, 18, rise, 9).replace('style="width:72mm"', 'style="width:76mm"'))
# 4 ← TEST 13 / TEDET ข้อ 5 ปริมาตรจากความยาวรอบรูปฐาน
wd, hh, per = 3, 7, 24; l_ = per // 2 - wd; assert l_ == 9
add(5, 13, 14, 'ปริมาตรทรงสี่เหลี่ยมมุมฉาก',
    f"กล่องดินสอทรงสี่เหลี่ยมมุมฉาก มีฐานเป็นส่วนที่แรเงา ดังรูป ถ้าความยาวรอบรูปของฐานเป็น {per} เซนติเมตร จงหาว่ากล่องดินสอใบนี้มีปริมาตรกี่ลูกบาศก์เซนติเมตร",
    wd * l_ * hh, f"กว้าง + ยาว = {per} ÷ 2 = {per // 2} → ยาว = {per // 2} − {wd} = {l_} · ปริมาตร = {l_} × {wd} × {hh} = {wd * l_ * hh}", fig_cuboid(wd, l_, hh))
# 5 ← TEST 11 / TEDET ข้อ 9 พื้นที่รูปประกอบ (แปลน)
ga, gb, gc = 4 * 5, (11 - 4) * 5 - 3 * 1, 6 * 2; assert (ga, gb, gc) == (20, 32, 12)
add(9, 11, 19, 'พื้นที่รูปประกอบ',
    "แปลนชั้นล่างของห้องสมุดเป็นดังรูป ส่วนที่แรเงาคือทางเดิน ห้องน้ำ และห้องเก็บของ ถ้าผนังที่อยู่ติดกันตั้งฉากกันทุกคู่ จงหาว่าผลรวมของพื้นที่ห้อง ก ห้อง ข และห้อง ค เป็นกี่ตารางเมตร โดยไม่พิจารณาความหนาของผนัง",
    ga + gb + gc, "ก = 4 × 5 = 20 · ข = (11 − 4) × 5 − 3 × 1 = 35 − 3 = 32 (หักห้องเก็บของ) · ค = 6 × 2 = 12 → รวม 64", fig_plan2())
# 6 ← TEST 9 / TEDET ข้อ 12 โจทย์ปัญหาอายุ
now, later, k = 69, 3, '4.8'; t = Fr(now + later) / Fr(k); assert t.denominator == 1
add(12, 9, 29, 'โจทย์ปัญหาอายุ',
    f"ปัจจุบันคุณปู่อายุ {now} ปี อีก {later} ปีข้างหน้า คุณปู่จะมีอายุเป็น {k} เท่าของอายุน้องภูมิในขณะนั้น จงหาว่าปัจจุบันน้องภูมิอายุกี่ปี",
    int(t) - later, f"อีก {later} ปี ปู่อายุ {now} + {later} = {now + later} · ภูมิตอนนั้น = {now + later} ÷ {k} = {int(t)} · ปัจจุบัน = {int(t)} − {later} = {int(t) - later}")
# 7 ← TEST 17 / TEDET ข้อ 24 มาตราส่วนกับความเร็ว
cm, sc, sp = 9, 200000, 48; km = Fr(cm * sc, 100000); mins = km * 2 / sp * 60; assert km == 18 and mins.denominator == 1
add(24, 17, 14, 'มาตราส่วนกับความเร็ว',
    f"แผนที่ฉบับหนึ่งใช้มาตราส่วน 1 : 200,000 วัดระยะทางจากโรงเรียนถึงน้ำตกบนแผนที่ได้ {cm} เซนติเมตร ดังรูป ถ้ารถตู้พานักเรียนไปเที่ยวน้ำตกแล้วกลับโรงเรียนตามเส้นทางเดิม ด้วยอัตราเร็วคงที่ {sp} กิโลเมตรต่อชั่วโมง จงหาว่ารถตู้ใช้เวลาเดินทางทั้งหมดกี่นาที",
    int(mins), f"ระยะจริง {cm} × 200,000 = 1,800,000 ซม. = 18 กม. · ไปกลับ 36 กม. · เวลา 36 ÷ 48 = {fr(3, 4)} ชม. = 45 นาที", fig_scale2('โรงเรียน', 'น้ำตก', cm, sc))
# 8 ← TEST 16 / TEDET ข้อ 27 พื้นที่ (แบบรูปสามเหลี่ยม)
ar = Fr(320) * Fr(3, 4) ** 3; assert ar == 135
add(27, 16, 14, 'พื้นที่ (แบบรูปสามเหลี่ยม)',
    "กระดาษรูปสามเหลี่ยมด้านเท่ามีพื้นที่ 320 ตารางเซนติเมตร ลากเส้นเชื่อมจุดกึ่งกลางของแต่ละด้าน ได้สามเหลี่ยมด้านเท่าเล็ก 4 รูป แล้วระบายสีเฉพาะ 3 รูปที่มุม ได้รูปที่ 1 จากนั้นทำแบบเดียวกันกับสามเหลี่ยมที่ระบายสีทุกรูป ได้รูปที่ 2 ดังรูป ถ้าทำเช่นนี้ไปเรื่อย ๆ จงหาว่าพื้นที่ส่วนที่ระบายสีใน<u>รูปที่ 3</u> เป็นกี่ตารางเซนติเมตร",
    int(ar), f"ทำแต่ละครั้ง ส่วนที่ระบายเหลือ {fr(3, 4)} ของเดิม · รูปที่ 1: 320 × {fr(3, 4)} = 240 · รูปที่ 2: 240 × {fr(3, 4)} = 180 · รูปที่ 3: 180 × {fr(3, 4)} = 135", fig_sier())
# 9 ← TEST 21 / TEDET ข้อ 17 แบบรูป (สี่เหลี่ยม)
n = 11; wh, bl = n * n, (n + 2) ** 2 - n * n; assert bl == 4 * n + 4
add(17, 21, 33, 'แบบรูป (สี่เหลี่ยม)',
    f"ปูกระเบื้องสีขาวและสีดำเป็นรูปสี่เหลี่ยมจัตุรัสตามแบบรูปดังรูป จงหาว่าใน<u>รูปที่ {n}</u> ใช้กระเบื้องสีขาวและสีดำต่างกันกี่แผ่น",
    wh - bl, f"รูปที่ n: ทั้งหมด (n + 2) × (n + 2) · ขาว n × n · รูปที่ 11: ทั้งหมด 13 × 13 = 169 · ขาว 11 × 11 = 121 · ดำ 169 − 121 = 48 · ต่างกัน 121 − 48 = 73", fig_tiles())
# 10 ← TEST 19 / TEDET ข้อ 30 แบบรูปจำนวน (สลับสองชุด)
f_odd, f_even, pos = (lambda k: 2 * k + 1), (lambda k: k * (k + 1)), 26
seq = [f_odd(i // 2 + 1) if i % 2 == 0 else f_even(i // 2 + 1) for i in range(pos)]
assert seq[:10] == [3, 2, 5, 6, 7, 12, 9, 20, 11, 30]
tb = "<table class='tb'><tr><th>ตัวที่</th>" + ''.join(f'<td>{i}</td>' for i in range(1, 11)) + "<td>…</td></tr><tr><th>จำนวน</th>" + ''.join(f'<td>{x}</td>' for x in seq[:10]) + "<td>…</td></tr></table>"
add(30, 19, 29, 'แบบรูปจำนวน (สลับสองชุด)', f"พิจารณาแบบรูปของจำนวนต่อไปนี้{tb}จงหาว่าจำนวนในแบบรูปนี้<u>ตัวที่ {pos}</u> คือจำนวนใด",
    seq[-1], f"ตัวที่คี่: 3, 5, 7, 9, 11, … · ตัวที่คู่: 2, 6, 12, 20, 30, … = 1×2, 2×3, 3×4, … · ตัวที่ 26 = ตัวที่ 13 ของชุดคู่ = 13 × 14 = {seq[-1]}")

Q = [Q[i] for i in (0, 5, 1, 2, 3, 4, 6, 7, 8, 9)]   # ย้ายข้ออายุ (สั้น) ขึ้นหน้า 1 ให้ช่องวิธีคิดพอทั้งสองหน้า
EXPECT = [57, 12, 80, 864, 189, 64, 45, 135, 73, 182]
assert [q['ans'] for q in Q] == EXPECT, [q['ans'] for q in Q]
assert len(set(EXPECT)) == 10 and all(0 < x < 1000 for x in EXPECT)
# ห้ามซ้ำคำตอบเดิม: ข้อจริง + ข้อเสมือน 2 ข้อ (data_t6) + ทดสอบหลังติวชุดที่ 1–2
USED = {8: {75, 55, 56, 65}, 6: {72, 64, 60}, 7: {750, 960, 900}, 5: {48, 90, 72, 120}, 9: {39, 55, 67, 60},
        12: {10, 14, 20, 26}, 24: {48, 24, 60, 40}, 27: {54, 144, 36, 108}, 17: {41, 17, 92, 56}, 30: {213, 144, 512}}
for q in Q: assert q['ans'] not in USED[q['src']], q
# ห้องถูก % ตรงกับชีต (นับจากแถวรายข้อ 21 คน)
assert [q['pct'] for q in Q] == [24, 29, 24, 33, 14, 19, 14, 14, 33, 29]

# ---------------- จัดหน้า (รูปแบบ B) ----------------
_p = open('../tedet-g5-64/practice_2.py', encoding='utf-8').read()
LAY = _p[_p.index("LAY = '''") + 9:_p.index("'''", _p.index("LAY = '''") + 9)]
LAY = LAY.replace('grid-template-rows:repeat(8,1fr)', 'grid-template-rows:repeat(6,1fr)')
LAY += '''.tg{float:right;font-size:7.6pt;font-weight:600;border:.25mm solid #000;border-radius:3mm;padding:0 2.2mm;margin:0 0 1mm 2mm;line-height:1.6}
.hint{display:flex;align-items:stretch;margin:4mm 0 0;border:.35mm solid #000;border-radius:2.5mm;overflow:hidden;font-size:9.6pt;line-height:1.5}
.hint .t{font-weight:600;padding:1.2mm 4.5mm;border-right:.35mm solid #000;white-space:nowrap;display:flex;align-items:center}
.hint .d{flex:1;padding:1.2mm 4.5mm;color:#222}
.kr .s .tp b{color:#c8102e;font-weight:600}'''
def ff(fam, file, w):
    return ''.join(f"@font-face{{font-family:{fam};font-weight:{w};src:url(ff2/{file}-{sc}-{w}-normal.woff2){';unicode-range:U+0000-00FF' if sc == 'latin' else ''}}}" for sc in ('thai', 'latin'))
CSS2 = ff('PX', 'ibm-plex-sans-thai', 400) + ff('PX', 'ibm-plex-sans-thai', 600) + EXAM_CSS + LAY

NQ = len(Q); NPG = 3
LAYOUT = [([1, 2, 3], [4, 5]), ([6, 7], [8, 9, 10])]
assert sorted(x for p in LAYOUT for c in p for x in c) == list(range(1, NQ + 1))
TITLE = 'ชุดติวซ่อมเสริม'; SUB = 'คณิตศาสตร์ · 10 หัวข้อที่ต้องเน้น · โจทย์คล้ายข้อสอบ TEDET ปี 2564'

def card(n):
    it = Q[n - 1]
    body = f'<span class="tg">{it["topic"]}</span>' + numfmt(one_line_math(it['q'])) + (f'<div class="fig">{it["fig"]}</div>' if it['fig'] else '')
    return f'<div class="it" data-n="{n}"><div class="qq"><span class="no">{n}</span><div class="tx">{body}</div></div><div class="sp"></div></div>'
HD = lambda tag, sub: (f'<div class="hd"><div><div class="br">SIGMA JUNIOR CLASS</div><h1>{TITLE}</h1><h2>{SUB}</h2></div>'
                       f'<div class="r"><b>{tag}</b><br>{sub}</div></div>')
MINI = lambda: f'<div class="hd mini"><div class="t"><small>SIGMA JUNIOR CLASS</small>{TITLE}</div><div class="r">{NQ} ข้อ</div></div>'
HINT = lambda t, d: f'<div class="hint"><div class="t">{t}</div><div class="d">{d}</div></div>'
INFO = f'<div class="info"><span>ชื่อ-นามสกุล</span><i></i><span>ชั้น</span><i style="flex:.3"></i><span>คะแนน</span><i style="flex:.18"></i><span>/ {NQ}</span></div>'
FT = lambda p: f'<div class="ft"><span>Sigma Junior Class · ครูยาสมิน</span><span>{p}</span></div>'

pages = []
for p, (L, R) in enumerate(LAYOUT, 1):
    top = (HD('ติวซ่อม', f'{NQ} ข้อ') + HINT('คำชี้แจง', 'อ่านโจทย์ให้ครบ แสดงวิธีคิดในกรอบทุกข้อ แล้วเขียนคำตอบในกระดาษคำตอบหน้าสุดท้าย') + INFO
           + '<div class="nt">ทุกข้อเป็นแบบคำนวณหาคำตอบ คำตอบเป็นจำนวนนับไม่เกิน 3 หลัก</div>') if p == 1 else MINI()
    pages.append(f'<div class="pg">{top}<div class="cols"><div class="col">{"".join(map(card, L))}</div><div class="col">{"".join(map(card, R))}</div></div>{FT(f"หน้า {p}/{NPG}")}</div>')
rows = ''.join(f'<div class="ar"><span class="k">{n}</span><span class="bx"></span><span class="c">ครูตรวจ<i></i></span></div>' for n in range(1, NQ + 1))
rows += f'<div class="ar" style="border:0"><div class="score" style="width:100%">คะแนนรวม <i></i> / {NQ}</div></div>'
pages.append(f'<div class="pg">{HD("กระดาษคำตอบ", f"{NQ} ข้อ")}{HINT("ส่งงาน", "ส่งพร้อมหน้าที่แสดงวิธีคิด")}{INFO}<div class="ag">{rows}</div>'
             f'<div class="sign"><span>วันที่ <i></i></span><span>ลงชื่อผู้ปกครอง <i></i></span><span>ผู้ตรวจ <i></i></span></div>{FT(f"หน้า {NPG}/{NPG}")}</div>')
assert len(pages) == NPG

def kstep(s): return ' · '.join(f'<span class="st">{numfmt(x)}</span>' for x in s.split(' · '))
krows = ''.join(f'<div class="kr"><span class="k">{n}</span><span class="a">{it["ans"]}</span><span class="s"><span class="tp">{it["topic"]} · TEST ข้อ {it["test"]} (ห้องถูก <b>{it["pct"]}%</b>) · TEDET ข้อ {it["src"]} — </span>{kstep(it["sol"])}</span></div>' for n, it in enumerate(Q, 1))
keypg = f'<div class="pg">{HD("เฉลย", "สำหรับครู")}<div class="kl">{krows}</div>{FT("เฉลย")}</div>'

JS = """<script>document.fonts.ready.then(()=>{document.querySelectorAll('.tx .math,.tx table').forEach(el=>{const pw=el.closest('.tx').clientWidth,w=el.getBoundingClientRect().width;if(w>pw)el.style.zoom=(pw/w*0.97).toFixed(3);});document.body.dataset.done=1;});</script>"""
W = lambda b: f'<!doctype html><meta charset=utf-8><title>{TITLE}</title><style>{CSS2}</style><body>{b}{JS}</body>'
open('retutor.html', 'w', encoding='utf-8').write(W(''.join(pages)))
open('retutor_key.html', 'w', encoding='utf-8').write(W(keypg))
print('ok', EXPECT)
