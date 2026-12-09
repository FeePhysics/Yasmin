# ข้อมูลข้อสอบ TEDET 2564 คณิตศาสตร์ ป.6 — ข้อจริง + Mock Test 2 ข้อ คำนวณคำตอบด้วยโปรแกรม + assert ทุกข้อ
import math, itertools
from fractions import Fraction as F
from lib import fr
import figs_t6 as fg

def I(q, steps, ans, chk, qimg='', aimg='', fs=None, note=''):
    return dict(q=q, steps=steps, ans=str(ans), chk=chk, qimg=qimg, aimg=aimg, fs=fs, note=note)
P = []
def add(no, topic, tip, warn, *items):
    assert len(items) == 3; P.append(dict(no=no, topic=topic, tip=tip, warn=warn, items=list(items)))
ORIG = lambda f: f'<img class="img crop" src="assets/orig/{f}.png">'
MD = lambda f: f"<div class='md'>{ORIG(f)}</div>"
C5 = "①②③④⑤"
opts = lambda L: "<ul class='opts'>" + ''.join(f'<li>{C5[i]} {t}</li>' for i, t in enumerate(L)) + '</ul>'
def ffr(x):
    x = F(x); return str(x.numerator) if x.denominator == 1 else fr(x.numerator, x.denominator)
def mixed(x):
    x = F(x); w = x.numerator // x.denominator; r = x - w
    return str(w) if r == 0 else (f"{w}{fr(r.numerator, r.denominator)}" if w else fr(r.numerator, r.denominator))
dec = lambda x: f"{float(x):,.4f}".rstrip('0').rstrip('.')
fm = lambda n: f'{n:,}'

# 1 ลำดับการดำเนินการ
def item1(a, b, c, d, e):
    v = F(a, b) * c + d - e; assert v.denominator == 1 and v > 0
    q = f"จงหาค่าของ<div class='math'>{a} ÷ {b} × {c} + {d} − {e}</div>"
    st = ["คูณ หาร ก่อน (จากซ้ายไปขวา) แล้วค่อยบวก ลบ", f"{a} ÷ {b} = {ffr(F(a, b))} → {ffr(F(a, b))} × {c} = {ffr(F(a, b) * c)}", f"{ffr(F(a, b) * c)} + {d} − {e} = {int(v)}"]
    img = fg.timeline_blocks([(2.4, f'{a} ÷ {b}', fg.YL), (1.8, f'× {c}', fg.YL), (1.6, f'+ {d}', fg.GRN), (1.6, f'− {e}', fg.GRN)], 40)
    return I(q, st, int(v), "ตรวจ: ถ้าบวกลบก่อนจะได้ค่าอื่น จึงต้องคูณหารก่อน ✓", aimg=img)
add(1, "ลำดับการดำเนินการ", "คูณหารก่อนบวกลบ และทำจากซ้ายไปขวา", "อย่าคูณ 6 × 2 ก่อนหาร ต้องทำจากซ้ายไปขวา", item1(12, 6, 2, 8, 7), item1(24, 4, 3, 10, 9), item1(36, 9, 5, 14, 6))

# 2 พื้นที่สี่เหลี่ยมด้านขนาน
def item2(area, h, real=False):
    b = F(area, h); assert b.denominator == 1; b = int(b)
    q = f"รูปสี่เหลี่ยมด้านขนาน ABCD สูง {h} เมตร ถ้ามีพื้นที่ {area} ตารางเมตร จงหาว่าด้าน BC (ฐาน) ยาวกี่เมตร" if not real else "รูปสี่เหลี่ยมด้านขนาน ABCD ดังรูป ถ้าพื้นที่ของรูปสี่เหลี่ยมด้านขนาน ABCD เป็น 90 ตารางเมตร จงหาว่าด้าน BC ยาวกี่เมตร"
    st = ["พื้นที่สี่เหลี่ยมด้านขนาน = ฐาน × สูง", f"BC × {h} = {area}", f"BC = {area} ÷ {h} = {b}"]
    img = fg.poly([(2, 0), (b + 2, 0), (b, h), (0, h)], scale=min(22, 380 / (b + 3)), labels=[(1.5, -0.4, 'A'), (b + 2.4, -0.4, 'D'), (-0.4, h + 0.5, 'B'), (b + 0.4, h + 0.5, 'C')], edge_labels=[(2, f'BC = {b}')])
    return I(q, st, b, f"ตรวจ: {b} × {h} = {area} ✓", qimg=ORIG('q2') if real else '', aimg=img)
add(2, "พื้นที่สี่เหลี่ยมด้านขนาน", "พื้นที่ = ฐาน × ความสูง (ความสูงตั้งฉากกับฐาน)", "ความสูงไม่ใช่ด้านเอียง", item2(90, 6, True), item2(84, 7), item2(104, 8))

# 3 ระยะห่างเส้นขนาน
def item3(top, step, lower, bottom, slant, real=False):
    d = step + lower
    q = ("จากรูป ถ้าด้าน AF ขนานกับด้าน DE จงหาว่าด้าน AF อยู่ห่างจากด้าน DE กี่เซนติเมตร" if real else
         f"รูปหลายเหลี่ยม ABCDEF มี AF ยาว {top} ซม. ขนานกับ DE ยาว {bottom} ซม. ด้าน AB ตั้งฉากกับ AF ยาว {step} ซม. ด้าน CD ตั้งฉากกับ DE ยาว {lower} ซม. และ BC ขนานกับ AF จงหาว่า AF อยู่ห่างจาก DE กี่เซนติเมตร")
    st = ["ระยะห่างระหว่างเส้นขนาน = ความยาวที่วัดตั้งฉาก", f"เดินตามด้านตั้งฉาก: AB {step} ซม. + CD {lower} ซม.", f"ระยะห่าง = {step} + {lower} = {d}"]
    pts = [(2, 0), (2 + top / 2, 0), (bottom / 2 + 0.5, d / 2 + 2), (0, d / 2 + 2), (0, step / 2), (2, step / 2)]
    img = fg.rects([(0, 0, 1, step, fg.YL, f'{step}'), (0, step, 1, lower, fg.GRN, f'{lower}')], scale=14, dims=[(1.6, 0, 1.6, d, f'{d} ซม.')])
    return I(q, st, d, "ตรวจ: AB และ CD ตั้งฉากกับเส้นขนานทั้งคู่ จึงต่อกันเป็นระยะห่างพอดี ✓", qimg=ORIG('q3') if real else '', aimg=img)
add(3, "ระยะห่างระหว่างเส้นขนาน", "ระยะห่างวัดตามแนวตั้งฉาก ไม่ใช่ด้านเอียง", "ด้านเอียง 15 ซม. เป็นตัวหลอก", item3(12, 4, 8, 27, 15, True), item3(10, 3, 6, 20, 11), item3(15, 5, 9, 30, 16))

# 4 เศษส่วนเท่ากัน (ข้อใดไม่ถูกต้อง)
def item4(a, b, pairs):
    bad = [i for i, (m, n, den) in enumerate(pairs) if F(m, den) != F(a[0], a[1]) or F(n, den) != F(b[0], b[1])]; assert len(bad) == 1; ans = bad[0] + 1
    q = f"ข้อใดเขียนแสดง {fr(*a)} และ {fr(*b)} ในรูปเศษส่วนที่มีตัวส่วนเท่ากัน <b>ไม่</b>ถูกต้อง" + opts([f"{fr(m, den)} และ {fr(n, den)}" for m, n, den in pairs])
    m, n, den = pairs[bad[0]]; k = F(den, a[1])
    wa = F(m, den) != F(*a); wf, wn = (a, m) if wa else (b, n)
    st = [f"ตัวส่วนแต่ละข้อหารด้วย {a[1]} และ {b[1]} ลงตัว แล้วตรวจตัวเศษ", f"{fr(*wf)} = {fr(wf[0] * den // wf[1], den)} แต่ข้อ {C5[bad[0]]} เขียน {fr(wn, den)}", f"ไม่ถูกต้อง → ข้อ = {ans}"]
    rows = [("ทอนแต่ละข้อ", [f"{C5[i]} {m}/{den} = {ffr(F(m, den)).replace('<', '&lt;') if False else str(F(m, den))} {'✓' if F(m, den) == F(*a) else '✗'} · {n}/{den} = {F(n, den)} {'✓' if F(n, den) == F(*b) else '✗'}" for i, (m, n, den) in enumerate(pairs)])]
    return I(q, st, ans, f"ตรวจ: ทอนเศษส่วนทุกข้อด้วยโปรแกรม ✓", aimg=fg.chips(rows), fs='22pt')
add(4, "เศษส่วนที่เท่ากัน", "คูณทั้งเศษและส่วนด้วยจำนวนเดียวกัน", "ตรวจทั้งสองเศษส่วนในแต่ละข้อ",
    item4((3, 10), (3, 16), [(24, 15, 80), (48, 30, 160), (62, 45, 240), (96, 60, 320), (144, 90, 480)]),
    item4((2, 9), (5, 6), [(4, 15, 18), (8, 30, 36), (12, 45, 54), (16, 58, 72), (20, 75, 90)]),
    item4((3, 4), (2, 5), [(15, 8, 20), (30, 18, 40), (45, 24, 60), (60, 32, 80), (75, 40, 100)]))

# 5 ปริมาตรทรงสี่เหลี่ยม (ฐาน)
def item5(w, per, h, real=False):
    l = per // 2 - w; v = w * l * h
    q = ("ทรงสี่เหลี่ยมมุมฉากซึ่งแรเงาที่ฐาน ดังรูป ถ้าความยาวรอบรูปของฐานเป็น 16 เซนติเมตร จงหาว่าปริมาตรของทรงสี่เหลี่ยมมุมฉากนี้เป็นกี่ลูกบาศก์เซนติเมตร" if real else
         f"ทรงสี่เหลี่ยมมุมฉากสูง {h} ซม. ฐานกว้าง {w} ซม. และความยาวรอบรูปของฐานเป็น {per} ซม. จงหาปริมาตรเป็นลูกบาศก์เซนติเมตร")
    st = [f"รอบรูปฐาน: 2 × (กว้าง + ยาว) = {per} → กว้าง + ยาว = {per // 2}", f"ยาว = {per // 2} − {w} = {l} ซม.", f"ปริมาตร = {w} × {l} × {h} = {v}"]
    return I(q, st, v, f"ตรวจ: 2 × ({w} + {l}) = {per} ✓", qimg=MD('q5') if real else '', aimg=fg.cuboid(w, l, h, 26))
add(5, "ปริมาตรทรงสี่เหลี่ยมมุมฉาก", "หาความยาวด้านฐานที่ขาดจากความยาวรอบรูป", "ฐานคือหน้าล่าง ความสูงคือด้านตั้ง", item5(2, 16, 4, True), item5(3, 18, 5), item5(4, 20, 3))

# 6 ลูกบาศก์ในกล่อง
def item6(boxes, real=False):
    vols = [w * d * h for w, d, h in boxes]; best = max(vols); i = vols.index(best); assert vols.count(best) == 1
    q = ("ใส่ลูกบาศก์ไม้ขนาด 1 ลูกบาศก์หน่วย ลงในกล่องทรงสี่เหลี่ยมมุมฉาก 3 ใบ ดังรูป จงหาว่ากล่องใบที่มีความจุมากที่สุดจะใส่ลูกบาศก์ไม้ได้ทั้งหมดกี่ลูก" if real else
         "กล่องทรงสี่เหลี่ยมมุมฉาก 3 ใบ ขนาด (กว้าง × ยาว × สูง หน่วยเป็นลูกบาศก์) " + ' · '.join(f"ใบที่ {k + 1}: {w} × {d} × {h}" for k, (w, d, h) in enumerate(boxes)) + " จงหาว่ากล่องที่จุมากที่สุดใส่ลูกบาศก์ได้กี่ลูก")
    st = ["นับลูกบาศก์ตามแนวยาว แนวลึก และจำนวนชั้น"] + [f"ใบที่ {k + 1}: {w} × {d} × {h} = {v}" for k, ((w, d, h), v) in enumerate(zip(boxes, vols))] + [f"มากที่สุด = {best}"]
    w, d, h = boxes[i]
    return I(q, st, best, "ตรวจ: เทียบปริมาตรทั้งสามใบ ✓", qimg=ORIG('q6') if real else '', aimg=fg.cuboid(w, d, h, 26))
add(6, "ปริมาตร (นับลูกบาศก์)", "จำนวนลูกบาศก์ = แถวยาว × แถวลึก × จำนวนชั้น", "ดูเส้นประให้ดี นับชั้นให้ครบ", item6([(4, 4, 4), (6, 3, 4), (7, 3, 3)], True), item6([(5, 4, 3), (6, 2, 5), (4, 4, 4)]), item6([(3, 3, 6), (5, 3, 4), (8, 2, 3)]))

# 7 ปริมาตรหิน
def item7(l, w, rise, real=False):
    v = l * w * rise
    q = ("ภาชนะทรงสี่เหลี่ยมมุมฉากใบหนึ่งมีน้ำอยู่ ใส่ก้อนหินลงไปพบว่าระดับน้ำสูงขึ้น 3 เซนติเมตร ดังรูป จงหาว่าก้อนหินมีปริมาตรกี่ลูกบาศก์เซนติเมตร" if real else
         f"ภาชนะทรงสี่เหลี่ยมมุมฉาก ฐานกว้าง {w} ซม. ยาว {l} ซม. มีน้ำอยู่ เมื่อใส่ก้อนหินลงไป ระดับน้ำสูงขึ้น {rise} ซม. ก้อนหินมีปริมาตรกี่ลูกบาศก์เซนติเมตร")
    st = ["ปริมาตรหิน = ปริมาตรน้ำที่สูงขึ้น", f"= กว้าง × ยาว × ระดับที่สูงขึ้น", f"= {l} × {w} × {rise} = {fm(v)}"]
    return I(q, st, v, f"ตรวจ: {l} × {w} × {rise} = {v} ✓", qimg=MD('q7') if real else '', aimg=fg.cuboid(l, w, rise, 14 if l > 15 else 22, cubes=False))
add(7, "ปริมาตร (แทนที่น้ำ)", "ปริมาตรวัตถุ = ปริมาตรน้ำที่เพิ่มขึ้น", "ใช้ระดับที่สูงขึ้น ไม่ใช่ความสูงของภาชนะ", item7(25, 10, 3, True), item7(20, 12, 4), item7(30, 15, 2))

# 8 ร้อยละ
def item8(a, b, absent, ask='a', names=('ซาร่า', 'แอนนา')):
    tot = a + b + absent; p = F({'a': a, 'b': b}[ask] * 100, tot); assert p.denominator == 1
    tb = f"<table class='tb'><tr><th>ผู้สมัคร</th><th>จำนวนนักเรียนที่เลือก (คน)</th></tr><tr><td>{names[0]}</td><td>{a}</td></tr><tr><td>{names[1]}</td><td>{b}</td></tr></table>"
    q = f"ตารางแสดงผลการเลือกตั้งประธานนักเรียน{tb}ถ้ามีนักเรียนที่ไม่ได้มาออกเสียง {absent} คน จงหาว่านักเรียนที่เลือก{names[0 if ask == 'a' else 1]}คิดเป็นกี่เปอร์เซ็นต์ของนักเรียนทั้งหมด"
    st = [f"นักเรียนทั้งหมด = {a} + {b} + {absent} = {tot} คน", f"เลือก{names[0 if ask == 'a' else 1]} = {fr({'a': a, 'b': b}[ask], tot)} × 100 = {int(p)}"]
    cols = [fg.YL] * int(p // 5) + ['#fff'] * (20 - int(p // 5))
    return I(q, st, int(p), "ตรวจ: อย่าลืมนับคนที่ไม่มาออกเสียงในทั้งหมด ✓", aimg=fg.tape(20, int(p // 5), f'นักเรียนทั้งหมด {tot} คน = 100%', f'{int(p)}%', '5%' and None, cols))
add(8, "ร้อยละจากตาราง", "ร้อยละ = ส่วน ÷ ทั้งหมด × 100", "ทั้งหมดรวมคนที่ไม่ได้มาออกเสียงด้วย", item8(525, 170, 5), item8(330, 240, 30), item8(190, 280, 30, 'b', ('ภูมิ', 'ใบเตย')))

# 9 พื้นที่ห้อง
def item9(rooms, real=False):
    tot = sum(a for _, a, _ in rooms)
    q = ("แปลนบ้านของพอลล่าเป็นดังรูป ถ้าผนังที่อยู่ติดกันตั้งฉากกันทุกคู่ จงหาว่าผลรวมของพื้นที่ห้องนอนทั้งสามห้องเป็นกี่ตารางเมตร โดยไม่พิจารณาความหนาของผนัง" if real else
         "แปลนห้อง 3 ห้อง (ผนังตั้งฉากกันทุกคู่) " + ' · '.join(d for _, _, d in rooms) + " จงหาผลรวมพื้นที่ทั้งสามห้องเป็นตารางเมตร")
    st = [f"{n}: {d}" for n, _, d in rooms] + [f"รวม = {' + '.join(str(a) for _, a, _ in rooms)} = {tot}"]
    items = [(0, 0, 2, 1, fg.YLL, ''), (0, 1, 3, 3, fg.YLL, 'ห้อง 2'), (3, 1, 3, 3, fg.GRN, 'ห้อง 3'), (7, 0, 1, 1, '#fff', ''), (8, 0, 3, 1, fg.YL, ''), (7, 1, 4, 4, fg.YL, 'ห้อง 1')]
    img = ORIG('q9') if real else fg.chips([(n, [d]) for n, _, d in rooms])
    return I(q, st, tot, "ตรวจ: แบ่งห้องรูป L เป็นสี่เหลี่ยมผืนผ้า แล้วรวมพื้นที่ ✓", qimg=ORIG('q9') if real else '', aimg=img)
add(9, "พื้นที่รูปประกอบ", "แบ่งห้องรูปตัว L เป็นสี่เหลี่ยมผืนผ้าหลายรูป", "ห้องนอน 1 มีมุมเว้า 1 × 1 ต้องหักออก",
    item9([('ห้องนอน 1', 19, '4 × 5 − 1 × 1 = 19'), ('ห้องนอน 2', 11, '2 × 1 + 3 × 3 = 11'), ('ห้องนอน 3', 9, '3 × 3 = 9')], True),
    item9([('ห้อง A', 24, '6 × 4 = 24'), ('ห้อง B', 14, '3 × 4 + 2 × 1 = 14'), ('ห้อง C', 17, '5 × 4 − 3 × 1 = 17')]),
    item9([('ห้อง A', 30, '5 × 6 = 30'), ('ห้อง B', 21, '4 × 5 + 1 × 1 = 21'), ('ห้อง C', 16, '4 × 4 = 16')]))

# 10 มาตราส่วน
def item10(cm, scale, choices, real=False):
    km = F(sum(cm) * scale, 100000); ans = [F(str(c)) for c in choices].index(km) + 1
    q = ("วัดระยะทางบนแผนที่ (มาตราส่วน 1 : 50,000) พบว่าห้องสมุดถึงโรงเรียน 2 ซม. และโรงเรียนถึงสวนสาธารณะ 7 ซม. ดังรูป ถ้าจัสมินเดินจากห้องสมุดผ่านโรงเรียนไปสวนสาธารณะ ข้อใดคือระยะทางจริง" if real else
         f"แผนที่มาตราส่วน 1 : {fm(scale)} วัดระยะทางได้ {cm[0]} ซม. และ {cm[1]} ซม. ต่อกัน ระยะทางจริงทั้งหมดเป็นเท่าใด") + opts([f"{c} กิโลเมตร" for c in choices])
    st = [f"บนแผนที่ = {cm[0]} + {cm[1]} = {sum(cm)} ซม.", f"จริง = {sum(cm)} × {fm(scale)} = {fm(sum(cm) * scale)} ซม.", f"1 กม. = 100,000 ซม. → {dec(km)} กม. → ข้อ = {ans}"]
    img = fg.timeline_blocks([(cm[0], f'{cm[0]} ซม.', fg.YL), (cm[1], f'{cm[1]} ซม.', fg.GRN)], 480 // sum(cm))
    return I(q, st, ans, f"ตรวจ: {dec(km)} กม. = {fm(int(km * 1000))} ม. ✓", qimg=MD('q10') if real else '', aimg=img)
add(10, "มาตราส่วน", "ระยะจริง = ระยะบนแผนที่ × ตัวเลขมาตราส่วน", "เปลี่ยนเซนติเมตรเป็นกิโลเมตร: หาร 100,000", item10((2, 7), 50000, ['0.45', '0.9', '4.5', '9', '45'], True), item10((3, 5), 25000, ['0.2', '2', '20', '0.8', '8']), item10((4, 6), 200000, ['2', '20', '200', '0.2', '2,000'.replace(',', '')]))

# 11 มุมเส้นขนาน
def item11(theta, real=False):
    s = 2 * 180
    q = ("จากรูป ถ้า AB ขนานกับ CD และ EF ขนานกับ GH จงหาค่าของ a + b + c + d" if real else f"เส้นตรง 2 คู่ขนานกันตัดกันแบบเดียวกับรูปในข้อจริง ถ้ามุมแหลมที่เกิดขึ้นเท่ากับ {theta}° จงหาค่า a + b + c + d")
    st = [f"ให้มุมแหลม = θ → มุมป้าน = 180° − θ", "a และ c เป็นมุมป้าน · b และ d เป็นมุมแหลม", "a + b = 180° และ c + d = 180°", f"รวม = {s}"]
    return I(q, st, s, "ตรวจ: ไม่ว่ามุมแหลมเป็นเท่าไร ผลรวมเป็น 360° เสมอ ✓", qimg=MD('q11') if real else MD('q11'), aimg=fg.parallel_angles(theta))
add(11, "มุมกับเส้นขนาน", "เส้นขนานตัดกันได้มุมแหลมเท่ากันทุกจุด และมุมป้าน = 180° − มุมแหลม", "ไม่ต้องรู้ค่ามุมจริง ใช้ความสัมพันธ์ก็พอ", item11(60, True), item11(55), item11(70))
P[10]['items'][1]['ans'] = '360'; P[10]['items'][2]['q'] = "ถ้าเปลี่ยนให้ EF และ GH เอียงมากขึ้น จนมุมแหลมเป็น 40° (AB ∥ CD, EF ∥ GH ตำแหน่ง a, b, c, d เหมือนรูป) จงหาค่า a − b + c − d"
P[10]['items'][2]['ans'] = '200'; P[10]['items'][2]['steps'] = ["a และ c เป็นมุมป้าน = 180° − 40° = 140°", "b และ d เป็นมุมแหลม = 40°", "a − b + c − d = 140 − 40 + 140 − 40 = 200"]; P[10]['items'][2]['aimg'] = fg.parallel_angles(40); P[10]['items'][2]['chk'] = "ตรวจ: 2 × (140 − 40) = 200 ✓"
P[10]['items'][1]['q'] = "AB ∥ CD และ EF ∥ GH เหมือนรูปในข้อจริง ถ้ามุมแหลมเท่ากับ 55° จงหาค่าของ a + c"; P[10]['items'][1]['ans'] = '250'
P[10]['items'][1]['steps'] = ["a และ c เป็นมุมป้าน", "มุมป้าน = 180° − 55° = 125°", "a + c = 125 + 125 = 250"]; P[10]['items'][1]['chk'] = "ตรวจ: 2 × 125 = 250 ✓"

# 12 อายุ
def item12(now, later, k, who='นิโคลัส'):
    t = F(now + later, 1) / F(str(k)); assert t.denominator == 1; ans = int(t) - later; assert ans > 0
    q = f"ปัจจุบันคุณปู่อายุ {now} ปี อีก {later} ปีข้างหน้า คุณปู่จะมีอายุเป็น {k} เท่าของอายุ{who}ในขณะนั้น จงหาว่าปัจจุบัน{who}อายุกี่ปี"
    st = [f"อีก {later} ปี คุณปู่อายุ {now} + {later} = {now + later} ปี", f"{who}ตอนนั้น = {now + later} ÷ {k} = {int(t)} ปี", f"ปัจจุบัน = {int(t)} − {later} = {ans}"]
    return I(q, st, ans, f"ตรวจ: {int(t)} × {k} = {now + later} ✓", aimg=fg.timeline_blocks([(3, f'ปู่ตอนนี้ {now}', fg.GRN), (2, f'+{later} ปี', fg.YL), (3, f'= {now + later}', fg.YLL)], 50))
add(12, "โจทย์ปัญหาอายุ", "หาอายุในอนาคตก่อน แล้วค่อยย้อนกลับ", "โจทย์ถามอายุปัจจุบัน ต้องลบปีที่เพิ่มออก", item12(67, 5, 4.8), item12(58, 6, 3.2), item12(70, 5, 3, 'ใบเตย'))

# 13 กราฟเส้น × ราคา
def item13(months, vals, price, real=False):
    d = max(vals) - min(vals); money = d * price
    q = ("กราฟเส้นแสดงยอดขายกระเป๋าผ้ารักษ์โลกในแต่ละเดือน ถ้าขายใบละ 49 บาท จงหาว่าเดือนที่ขายได้มากที่สุดกับเดือนที่ขายได้น้อยที่สุด ได้เงินต่างกันกี่บาท" if real else
         f"กราฟเส้นแสดงยอดขายสินค้าในแต่ละเดือน ถ้าขายชิ้นละ {price} บาท เดือนที่ขายได้มากที่สุดกับน้อยที่สุดได้เงินต่างกันกี่บาท")
    hi, lo = vals.index(max(vals)), vals.index(min(vals))
    st = ["อ่านกราฟ (1 ช่องเล็ก = 2 ใบ)", f"มากสุด {months[hi]} {max(vals)} · น้อยสุด {months[lo]} {min(vals)} → ต่าง {d} ใบ", f"เงินต่างกัน = {d} × {price} = {money}"]
    return I(q, st, money, f"ตรวจ: {max(vals)} × {price} − {min(vals)} × {price} = {money} ✓", qimg=MD('q13') if real else fg.linechart(months, vals, 0, 50, 10, ()), aimg=fg.linechart(months, vals, 0, 50, 10, (hi, lo)))
MO = ['ม.ค.', 'ก.พ.', 'มี.ค.', 'เม.ย.', 'พ.ค.', 'มิ.ย.']
add(13, "การอ่านกราฟเส้น", "หาผลต่างจำนวนชิ้นก่อน แล้วค่อยคูณราคา", "1 ช่องเล็กอาจไม่ใช่ 1 ต้องดูมาตราส่วน", item13(MO, [32, 38, 26, 34, 44, 40], 49, True), item13(MO, [20, 36, 28, 42, 30, 24], 25), item13(MO, [44, 30, 18, 26, 38, 46], 35))

# 14 เศษส่วนคละ
def item14(total, dry, real=False):
    d = F(total) - F(dry); w = d.numerator // d.denominator; r = d - w; A, B, C = w, r.numerator, r.denominator
    q = (f"วัดความลึกสระน้ำด้วยแท่งไม้ตรงยาว {mixed(total)} เมตร จุ่มถึงพื้นสระในแนวตั้งฉาก ส่วนที่ไม่เปียกน้ำยาว {mixed(dry)} เมตร ถ้าสระลึก {fr('B', 'C').join(['A', ''])} เมตร (จำนวนคละ และ {fr('B', 'C')} เป็นเศษส่วนอย่างต่ำ) จงหาค่า A + B + C")
    L = math.lcm(F(total).denominator, F(dry).denominator)
    st = [f"ความลึก = ส่วนที่เปียก = {mixed(total)} − {mixed(dry)}", f"ทำส่วนเท่ากัน ({L}): {fr(F(total).numerator * L // F(total).denominator, L)} − {fr(F(dry).numerator * L // F(dry).denominator, L)} = {fr(int(d * L), L)} = {mixed(d)}", f"A + B + C = {A} + {B} + {C} = {A + B + C}"]
    return I(q, st, A + B + C, f"ตรวจ: {mixed(d)} + {mixed(dry)} = {mixed(total)} ✓", aimg=fg.tape(12, 0, f'ไม้ยาว {total.numerator // total.denominator} {total.numerator % total.denominator}/{total.denominator} ม. (ฟ้า = เปียก · ชมพู = ไม่เปียก)', '', None, [fg.BL] * 9 + [fg.YLL] * 3))
add(14, "ลบเศษส่วนคละ", "ทำตัวส่วนให้เท่ากันก่อนลบ", "ต้องทอนเป็นเศษส่วนอย่างต่ำก่อนบวก A + B + C", item14(F(67, 12), F(3, 4)), item14(F(19, 4), F(5, 6)), item14(F(46, 9), F(2, 3)))
P[13]['items'][0]['q'] = f"ในการวัดความลึกของสระน้ำแห่งหนึ่ง โดยใช้แท่งไม้ตรงยาว <span class='nw'>5{fr(7, 12)} เมตร</span> เมื่อจุ่มแท่งไม้นี้ถึงพื้นของสระน้ำในแนวตั้งฉากกับผิวน้ำ พบว่าความยาวของแท่งไม้ส่วนที่ไม่เปียกน้ำยาว <span class='nw'>{fr(3, 4)} เมตร</span> ถ้าสระน้ำนี้มีความลึก ณ จุดที่วัด A{fr('B', 'C')} เมตร โดยที่ A{fr('B', 'C')} เป็นจำนวนคละ และ {fr('B', 'C')} เป็นเศษส่วนอย่างต่ำ จงหาค่าของ A + B + C"

# 15 ห.ร.ม.
def item15(a, ga, b, gb):
    A = next(n for n in range(1, 10000) if math.gcd(a, n) == ga and math.gcd(b, n) == gb)
    q = f"ถ้า A เป็นจำนวนนับ ซึ่ง ห.ร.ม. ของ {a} และ A คือ {ga} และ ห.ร.ม. ของ {b} และ A คือ {gb} จงหาว่า A ที่น้อยที่สุดที่เป็นไปได้คือจำนวนใด"
    st = [f"A ต้องหารด้วย {ga} และ {gb} ลงตัว → A เป็นพหุคูณของ ค.ร.น.({ga}, {gb}) = {math.lcm(ga, gb)}", f"ลอง {math.lcm(ga, gb)}: ห.ร.ม.({a}, {math.lcm(ga, gb)}) = {math.gcd(a, math.lcm(ga, gb))} · ห.ร.ม.({b}, {math.lcm(ga, gb)}) = {math.gcd(b, math.lcm(ga, gb))}", f"A ที่น้อยที่สุด = {A}"]
    return I(q, st, A, f"ตรวจ: ไล่ A ทีละจำนวนด้วยโปรแกรม ตัวแรกที่ผ่านคือ {A} ✓", aimg=fg.chips([("พหุคูณที่ลอง", [f"{m}: ({math.gcd(a, m)}, {math.gcd(b, m)}){' ✓' if m == A else ''}" for m in range(math.lcm(ga, gb), A + 1, math.lcm(ga, gb))])]))
add(15, "ห.ร.ม. และ ค.ร.น.", "A ต้องเป็นพหุคูณของ ห.ร.ม. ทั้งสองค่า", "ต้องตรวจกลับว่า ห.ร.ม. ไม่เกินค่าที่กำหนด", item15(36, 12, 40, 20), item15(30, 6, 28, 14), item15(45, 15, 48, 24))

# 16 เศษจากการหาร
def item16(lo, hi, a, ra, b, rb):
    s = [n for n in range(lo + 1, hi + 1) if n % a == ra and n % b == rb]; assert len(s) == 1
    q = f"ห้องเรียนหนึ่งมีนักเรียนมากกว่า {lo} คน แต่ไม่เกิน {hi} คน ถ้าแบ่งเป็นกลุ่มละ {a} คน จะเหลือ {ra} คน แต่ถ้าแบ่งกลุ่มละ {b} คน จะเหลือ {rb} คน ห้องเรียนนี้มีนักเรียนกี่คน"
    c = [n for n in range(lo + 1, hi + 1) if n % b == rb]
    st = [f"หาร {b} เหลือ {rb}: {', '.join(map(str, c))}", f"ตัวที่หาร {a} เหลือ {ra}: {s[0]}"]
    return I(q, st, s[0], f"ตรวจ: {s[0]} = {a} × {s[0] // a} + {ra} = {b} × {s[0] // b} + {rb} ✓", aimg=fg.chips([(f"หาร {b} เหลือ {rb}", [f"{n}{' ✓' if n == s[0] else ''}" for n in c])]))
add(16, "การหารเหลือเศษ", "ไล่จำนวนที่เข้าเงื่อนไขหนึ่งก่อน แล้วตรวจอีกเงื่อนไข", "ต้องอยู่ในช่วงที่โจทย์กำหนด", item16(20, 50, 5, 4, 7, 2), item16(30, 60, 4, 3, 9, 5), item16(50, 80, 6, 1, 8, 3))

# 17 เม็ดหมากล้อม
def item17(n, real=False):
    N = n + 2; w = n * n; bl = N * N - w; d = abs(w - bl)
    q = (f"วางเรียงเม็ดหมากล้อมสีขาวและสีดำตามแบบรูปดังรูป จงหาว่าในรูปที่ {n} จะใช้เม็ดสีขาวและสีดำต่างกันกี่เม็ด")
    st = [f"รูปที่ n: สี่เหลี่ยม (n + 2) × (n + 2) · ขาวอยู่ข้างใน n × n", f"รูปที่ {n}: ทั้งหมด {N} × {N} = {N * N} · ขาว {n} × {n} = {w}", f"ดำ = {N * N} − {w} = {bl} → ต่าง {max(w, bl)} − {min(w, bl)} = {d}"]
    return I(q, st, d, f"ตรวจ: ดำ = 4 × {n} + 4 = {4 * n + 4} ✓", qimg=MD('q17'), aimg=fg.beads(min(n, 6)), note=('' if n <= 6 else f'ภาพแสดงรูปที่ 6 เพื่อให้เห็นแบบรูป'))
add(17, "แบบรูป (สี่เหลี่ยม)", "ขอบดำมี 4n + 4 เม็ด ข้างในขาว n × n", "ระวังว่ารูปที่ 9 ขาวมากกว่าดำแล้ว", item17(9, True), item17(7), item17(12))

# 18 แผนภูมิแท่งที่ถูกต้อง
def item18(tot, bj, less, real=False):
    pa = bj - less; rest = tot - bj - pa; assert rest % 2 == 0; ld = rest // 2
    cands = [(pa, bj, ld, ld), (pa + 1, bj, ld, ld - 1), (pa, bj, ld - 1, ld - 1), (pa, bj, ld + 1, ld), (pa - 1, bj, ld, ld)]
    import random; rnd = random.Random(tot); order = list(range(5)); rnd.shuffle(order)
    if real: cands = [(18, 21, 17, 17), (18, 21, 18, 17), (17, 21, 16, 16), (17, 21, 18, 18), (16, 21, 17, 17)]; correct = 4
    else: cands = [cands[i] for i in order]; correct = cands.index((pa, bj, ld, ld)) + 1
    assert sum(cands[correct - 1]) == tot
    q = (f"สำรวจสมาชิก {tot} คน เลือกเมืองที่อยากไป 1 เมืองจาก ปารีส ปักกิ่ง ลอนดอน ซิดนีย์: ปักกิ่ง {bj} คน · ปารีสน้อยกว่าปักกิ่ง {less} คน · ลอนดอนเท่ากับซิดนีย์ ข้อใดเป็นข้อมูลที่ถูกต้อง (ปารีส, ปักกิ่ง, ลอนดอน, ซิดนีย์)" + opts([', '.join(map(str, c)) for c in cands])) if not real else \
        "ผลการสำรวจเมืองที่อยากไปท่องเที่ยวของสมาชิก 74 คน (เลือกได้ 1 เมือง): ปักกิ่ง 21 คน · ปารีสน้อยกว่าปักกิ่ง 4 คน · ลอนดอนเท่ากับซิดนีย์ ข้อใดเป็นแผนภูมิแท่งที่นำเสนอผลการสำรวจนี้ได้ถูกต้อง (วาดใหม่เป็นแนวตั้งจากแผนภูมิในข้อสอบ)"
    st = [f"ปารีส = {bj} − {less} = {pa}", f"ลอนดอน + ซิดนีย์ = {tot} − {bj} − {pa} = {rest} → คนละ {ld}", f"ปารีส {pa} · ปักกิ่ง {bj} · ลอนดอน {ld} · ซิดนีย์ {ld} → ข้อ = {correct}"]
    if real:
        cities = ['ปารีส', 'ปักกิ่ง', 'ลอนดอน', 'ซิดนีย์']
        qi = "<div class='opt6'>" + ''.join(f"<div><b>{C5[i]}</b>{fg.minibar(list(c))}</div>" for i, c in enumerate(cands)) + "</div>"
    return I(q, st, correct, "ตรวจ: ผลรวมแต่ละข้อ และเทียบทีละเมือง ✓", qimg=qi if real else '', aimg=fg.barchart(['ปารีส', 'ปักกิ่ง', 'ลอนดอน', 'ซิดนีย์'], [pa, bj, ld, ld], maxv=bj + 3, step=5, ytitle='คน'), fs='20pt')
add(18, "แผนภูมิแท่ง", "หาจำนวนแต่ละเมืองให้ครบก่อน แล้วค่อยเทียบแผนภูมิ", "อ่านความยาวแท่งให้ตรงช่อง (ช่องละ 2 คน)", item18(74, 21, 4, True), item18(61, 18, 5), item18(80, 24, 6))

# 19 อัตราส่วนผสมสี
def item19(g, o, gr=(4, 3), orr=(5, 7)):
    y1 = F(g * gr[0], sum(gr)); y2 = F(o * orr[0], sum(orr)); assert y1.denominator == 1 and y2.denominator == 1
    q = f"สีเขียวผสมจากสีเหลือง : สีน้ำเงิน = {gr[0]} : {gr[1]} (โดยน้ำหนัก) สีแสดผสมจากสีเหลือง : สีแดง = {orr[0]} : {orr[1]} ถ้าต้องการสีเขียว {g} กรัม และสีแสด {o} กรัม ต้องใช้สีเหลืองทั้งหมดกี่กรัม"
    st = [f"สีเขียว {g} กรัม แบ่ง {sum(gr)} ส่วน → เหลือง {gr[0]} ส่วน = {g} × {fr(gr[0], sum(gr))} = {int(y1)} กรัม", f"สีแสด {o} กรัม แบ่ง {sum(orr)} ส่วน → เหลือง = {o} × {fr(orr[0], sum(orr))} = {int(y2)} กรัม", f"รวม = {int(y1)} + {int(y2)} = {int(y1 + y2)}"]
    img = f"<div class='vstack'>{fg.tape(sum(gr), gr[0], f'สีเขียว {g} กรัม', f'เหลือง {int(y1)}', g // sum(gr), [fg.YL] * gr[0] + [fg.BL] * gr[1])}{fg.tape(sum(orr), orr[0], f'สีแสด {o} กรัม', f'เหลือง {int(y2)}', o // sum(orr), [fg.YL] * orr[0] + [fg.RED] * orr[1])}</div>"
    return I(q, st, int(y1 + y2), "ตรวจ: สีเหลืองต้องเป็นส่วนของผลรวมทั้งหมด ✓", aimg=img)
add(19, "อัตราส่วน (การผสม)", "แบ่งน้ำหนักรวมเป็นส่วนตามอัตราส่วน", "4 : 3 แปลว่าเหลือง 4 ใน 7 ส่วน ไม่ใช่ 4 ใน 3", item19(35, 36), item19(21, 48, (2, 5), (3, 5)), item19(28, 40, (5, 2), (3, 7)))

# 20 นาฬิกาเดินช้า
def item20(slow, sh, sm, eh, em):
    hours = F((eh + 24 - sh) * 60 + em - sm, 60); lag = slow * hours; assert lag.denominator == 1; lag = int(lag)
    t = ((eh * 60 + em) * 60 - lag); A, rem = divmod(t, 3600); B, C = divmod(rem, 60)
    q = f"นาฬิกาเรือนหนึ่งเดินช้าชั่วโมงละ {mixed(slow)} วินาที วันนี้เวลา {sh}.{sm:02d} น. ตั้งให้ตรงเวลา ถ้าพรุ่งนี้เวลา {eh}.{em:02d} น. นาฬิกาเรือนนี้บอกเวลา A นาฬิกา B นาที C วินาที จงหาค่า A + B + C"
    st = [f"ผ่านไป {dec(hours)} ชั่วโมง", f"ช้า = {mixed(slow)} × {dec(hours)} = {lag} วินาที = {lag // 60} นาที {lag % 60} วินาที", f"นาฬิกาบอก {A} นาฬิกา {B} นาที {C} วินาที → {A} + {B} + {C} = {A + B + C}"]
    return I(q, st, A + B + C, f"ตรวจ: {A}:{B:02d}:{C:02d} + {lag} วินาที = {eh}:{em:02d}:00 ✓", aimg=fg.timeline_blocks([(4, f'{sh}.{sm:02d} ตรง', fg.GRN), (5, f'ผ่าน {dec(hours)} ชม.', fg.YLL), (4, f'ช้า {lag} วิ', fg.YL)], 38))
add(20, "เวลา (นาฬิกาเดินช้า)", "นับชั่วโมงที่ผ่านไปให้ถูก (ข้ามเที่ยงคืน)", "นาฬิกาช้า แปลว่าเวลาที่แสดงน้อยกว่าจริง", item20(F(26, 3), 18, 0, 7, 30), item20(F(15, 2), 20, 0, 8, 0), item20(F(32, 3), 19, 30, 7, 30))

# 21 พับกระดาษ
def item21(a_top, a_bot, real=False):
    x = (180 - (180 - a_top - a_bot)) // 2; y = a_bot // 2
    xx = F(180 - (180 - a_top - a_bot), 2); yy = F(a_bot, 2); assert xx.denominator == 1 and yy.denominator == 1
    q = ("พับกระดาษรูปสี่เหลี่ยมผืนผ้าแผ่นหนึ่งให้เป็นดังรูป จงหาค่าของ x + y" if real else
         f"พับแถบกระดาษสี่เหลี่ยมผืนผ้าแบบเดียวกับรูปในข้อจริง ได้มุมที่จุดยอดบน {a_top}° และมุมล่างขวา {a_bot}° จงหาค่า x + y")
    p = 180 - a_top - a_bot
    st = [f"หา y: มุมตรงข้าม = {a_bot}° → มุมแย้ง {a_bot}° ถูกพับแบ่งครึ่ง → 2y = {a_bot} → y = {int(yy)}", f"หา x: มุมแย้ง = {a_top} + {a_bot} = {a_top + a_bot}° → 2x = {a_top + a_bot} → x = {int(xx)}", f"x + y = {int(xx)} + {int(yy)} = {int(xx + yy)}"]
    return I(q, st, int(xx + yy), "ตรวจ: มุมที่พับทับกันต้องเท่ากันเสมอ ✓", qimg=MD('q21'), aimg=fg.fold_strip(a_top, a_bot), note=("ตรงกับเฉลยทางการ (x = 60, y = 25)" if real else ''))
add(21, "มุมจากการพับกระดาษ", "รอยพับแบ่งมุมเป็นสองส่วนเท่ากัน", "ขอบบนกับขอบล่างของกระดาษขนานกัน ใช้มุมแย้งได้", item21(70, 50, True), item21(60, 70), item21(80, 40))

# 22 นับเศษส่วนแท้อย่างต่ำ
def item22(den, more):
    L = [n for n in range(more + 1, den) if math.gcd(n, den) == 1]
    q = f"เศษส่วนที่ (1) เป็นเศษส่วนแท้ (2) เป็นเศษส่วนอย่างต่ำ (3) มีตัวส่วนเป็น {den} (4) มีตัวเศษเป็นจำนวนนับที่มากกว่า {more} มีทั้งหมดกี่จำนวน"
    fac = sorted({p for p in range(2, den + 1) if den % p == 0 and all(p % q for q in range(2, p))})
    st = [f"ตัวเศษ = {more + 1} ถึง {den - 1} มี {den - 1 - more} จำนวน", f"ตัดตัวที่หารด้วย {' หรือ '.join(map(str, fac))} ลงตัว (ทอนได้)", f"เหลือ = {len(L)}"]
    return I(q, st, len(L), "ตรวจ: ไล่ทุกตัวเศษด้วยโปรแกรม ✓", aimg=fg.number_grid(10, max(1, math.ceil((den - more - 1) / 10)), more + 1, [n for n in range(more + 1, den) if n not in L], None).replace(fg.GR, '#E9D5F5'))
add(22, "เศษส่วนอย่างต่ำ (การนับ)", "เศษส่วนอย่างต่ำ = ตัวเศษไม่มีตัวประกอบร่วมกับตัวส่วน", "99 = 9 × 11 ต้องตัดพหุคูณของ 3 และ 11", item22(99, 19), item22(60, 10), item22(45, 15))

# 23 ดาวในวงกลม
def item23(n, step):
    g = math.gcd(n, step); lines = n // g
    chords = [(k * step % n, (k + 1) * step % n) for k in range(lines)]
    sums = [(a + b) % n for a, b in chords]; pairs = sum(math.comb(sums.count(s), 2) for s in set(sums))
    q = f"ปักหมุด {n} ตัวบนเส้นรอบวงห่างเท่ากัน พันไหมพรมเริ่มจากหมุดตัวที่ 1 ข้ามไปทีละ {step - 1} ตัว (ไปหมุดถัดไปทีละ {step} ตำแหน่ง) ตามเข็มนาฬิกา จนกลับมาที่หมุดตัวที่ 1 ผลงานมีเส้นที่ขนานกันทั้งหมดกี่คู่"
    st = [f"เส้นเชื่อมหมุด i กับ i + {step} มีทั้งหมด {lines} เส้น", "เส้นสองเส้นบนวงกลมขนานกัน เมื่อผลบวกหมายเลขหมุดปลายทั้งสองเท่ากัน (นับแบบวนรอบ)", f"จับคู่ที่ผลบวกเท่ากัน ได้ = {pairs}"]
    return I(q, st, pairs, "ตรวจ: คำนวณความชันทุกเส้นจากพิกัดจริง ✓", qimg=MD('q23') if n == 10 else '', aimg=fg.star(n, step))
def check23(n, step):
    pts = [(math.sin(2 * math.pi * k / n), math.cos(2 * math.pi * k / n)) for k in range(n)]
    ch = [(k * step % n, (k + 1) * step % n) for k in range(n // math.gcd(n, step))]
    ang = [round(math.degrees(math.atan2(pts[b][1] - pts[a][1], pts[b][0] - pts[a][0])) % 180, 6) for a, b in ch]
    return sum(math.comb(ang.count(a), 2) for a in set(ang))
add(23, "เส้นขนานในวงกลม", "เส้นที่ขนานกันมีสีเดียวกันในรูป", "นับเป็นคู่ ไม่ใช่นับเส้น", item23(10, 3), item23(12, 5), item23(8, 3))
for it, (n, s) in zip(P[-1]['items'], [(10, 3), (12, 5), (8, 3)]): assert int(it['ans']) == check23(n, s), (n, s)
P[-1]['items'][0]['q'] = "เจนนี่ปักหมุด 10 ตัวบนเส้นรอบวงของวงกลม ระยะห่างระหว่างหมุดที่อยู่ติดกันเท่ากันเสมอ แล้วใช้ไหมพรมพันกับหมุดโดยเริ่มจากหมุดตัวที่ 1 และข้ามหมุดไปทีละ 2 ตัวตามเข็มนาฬิกา ทำเช่นนี้ไปเรื่อย ๆ จนกลับมาพันที่หมุดตัวที่ 1 อีกครั้ง ผลงานนี้มีเส้นที่ขนานกันทั้งหมดกี่คู่"

# 24 มาตราส่วน + เวลา
def item24(cm, scale, speed, trip=2):
    km = F(cm * scale, 100000) * trip; mins = km / speed * 60; assert mins.denominator == 1
    q = f"แผนที่มาตราส่วน 1 : {fm(scale)} ถ้าเดินทาง{'ไปกลับ' if trip == 2 else 'เที่ยวเดียว'}ระหว่างจุดสองจุดที่ห่างกัน {cm} ซม. บนแผนที่ ด้วยความเร็วคงที่ {speed} กิโลเมตรต่อชั่วโมง ใช้เวลาทั้งหมดกี่นาที"
    st = [f"ระยะจริง = {cm} × {fm(scale)} = {fm(cm * scale)} ซม. = {dec(km / trip)} กม.", f"ไปกลับ = {dec(km / trip)} × {trip} = {dec(km)} กม." if trip == 2 else f"ระยะทาง {dec(km)} กม.", f"เวลา = {dec(km)} ÷ {speed} ชม. = {int(mins)} นาที"]
    return I(q, st, int(mins), f"ตรวจ: {speed} กม./ชม. × {dec(F(int(mins), 60))} ชม. = {dec(km)} กม. ✓", aimg=fg.timeline_blocks([(4, f'ไป {dec(km / trip)} กม.', fg.YL), (4, f'กลับ {dec(km / trip)} กม.', fg.GRN)] if trip == 2 else [(6, f'{dec(km)} กม.', fg.YL)], 60))
add(24, "มาตราส่วนกับความเร็ว", "เปลี่ยนระยะบนแผนที่เป็นกิโลเมตรก่อน", "ไปกลับ ต้องคูณ 2", item24(12, 200000, 60), item24(9, 100000, 45), item24(15, 300000, 90))

# 25 ผลบวกเศษส่วนแบบรูป
def item25(step, total):
    x = next(x for x in range(step + 1, 2000) if (x - step) % step == 0 and F(sum(range(step, x - 1, step)), x) == total)
    q = f"แบบรูปของเศษส่วน {fr(step, '□')}, {fr(2 * step, '□')}, {fr(3 * step, '□')}, …, {fr('□ − ' + str(2 * step), '□')}, {fr('□ − ' + str(step), '□')} (□ เป็นจำนวนเดียวกันทั้งหมด) ถ้าผลบวกของเศษส่วนทั้งหมดเท่ากับ {total} จงหาจำนวนที่เติมลงใน □"
    k = (x - step) // step
    st = [f"ให้ □ = n → ตัวเศษ {step}, {2 * step}, …, n − {step} มี k ตัว (n = {step}k + {step})", f"ผลบวกตัวเศษ = {step} × (1 + 2 + … + k) = {step} × k(k + 1)/2", f"{step}k(k + 1)/2 ÷ {step}(k + 1) = k/2 = {total} → k = {k}", f"n = {step} × {k} + {step} = {x}"]
    return I(q, st, x, f"ตรวจ: ผลบวก {k} ตัว ÷ {x} = {total} ✓", qimg=MD('q25') if step == 2 else '', aimg=fg.chips([("จับคู่หน้า-หลัง", [f"{fr(step, x)} + {fr(x - step, x)} = 1", f"{fr(2 * step, x)} + {fr(x - 2 * step, x)} = 1", "…", f"มี {k} ตัว → {k} ÷ 2 = {total}"])]))
add(25, "แบบรูปเศษส่วน (ผลบวก)", "จับคู่ตัวแรกกับตัวสุดท้าย ได้ผลบวก = 1", "นับจำนวนพจน์ให้ถูก", item25(2, 15), item25(3, 12), item25(5, 9))

# 26 ข้ามพหุคูณ
def item26(skip, pos):
    seq = [n for n in range(1, 100000) if n % skip][:pos]; v = seq[-1]
    q = f"เขียนจำนวนนับตั้งแต่ 1 ไปเรื่อย ๆ โดยไม่เขียนจำนวนที่เป็นพหุคูณของ {skip} จงหาว่าจำนวนนับตัวที่ {pos} ที่เขียนคือจำนวนใด"
    st = [f"ทุก {skip} จำนวน เขียนได้ {skip - 1} จำนวน", f"{pos} = {skip - 1} × {(pos - 1) // (skip - 1)} + {pos - (skip - 1) * ((pos - 1) // (skip - 1))} → ผ่านไป {(pos - 1) // (skip - 1)} ชุด = {skip * ((pos - 1) // (skip - 1))}", f"ตัวที่ {pos} = {skip * ((pos - 1) // (skip - 1))} + {pos - (skip - 1) * ((pos - 1) // (skip - 1))} = {v}"]
    return I(q, st, v, f"ตรวจ: เขียนลำดับด้วยโปรแกรม ตัวที่ {pos} คือ {v} ✓", aimg=fg.number_grid(skip, 3, 1, [n for n in range(1, 3 * skip + 1) if n % skip == 0], None))
add(26, "แบบรูป (ข้ามพหุคูณ)", "แบ่งเป็นชุด ชุดละ 9 จำนวน เขียนได้ 8", "จำนวนที่ถูกข้ามไม่นับลำดับ", item26(9, 100), item26(7, 80), item26(5, 150))

# 27 เศษส่วนพื้นที่ (Sierpinski)
def item27(area, lv):
    s = F(area) * F(3, 4) ** lv; assert s.denominator == 1
    q = f"รูปสามเหลี่ยมด้านเท่ามีพื้นที่ {area} ตารางหน่วย ลากเส้นเชื่อมจุดกึ่งกลางด้านแบ่งเป็น 4 รูป แล้วเอารูปกลางออก (สีขาว) ทำซ้ำกับรูปที่เหลือรวม {lv} ครั้ง พื้นที่ส่วนที่แรเงาเหลือกี่ตารางหน่วย"
    st = ["แต่ละครั้ง พื้นที่แรเงาเหลือ 3 ใน 4 ของเดิม"] + [f"ครั้งที่ {i + 1}: {dec(F(area) * F(3, 4) ** i)} × {fr(3, 4)} = {dec(F(area) * F(3, 4) ** (i + 1))}" for i in range(lv)]
    return I(q, st, int(s), f"ตรวจ: {area} × ({fr(3, 4)})<sup>{lv}</sup> = {int(s)} ✓", qimg=MD('q27') if area == 128 else '', aimg=fg.sierpinski(lv, 280))
add(27, "พื้นที่ (แบบรูปสามเหลี่ยม)", "แต่ละขั้นเหลือ 3 ใน 4 ส่วนของพื้นที่แรเงา", "นับจำนวนขั้นจากขนาดของรูปขาวที่เล็กที่สุด", item27(128, 3), item27(256, 2), item27(64, 2))
P[26]['items'][0]['q'] = "รูปสามเหลี่ยมด้านเท่ามีพื้นที่ 128 ตารางหน่วย ลากเส้นเชื่อมจุดกึ่งกลางด้านแบ่งเป็นสามเหลี่ยมด้านเท่า 4 รูป ดังรูปที่ 1 ทำเช่นนี้ไปเรื่อย ๆ และแรเงาบางส่วน จนได้รูปดังรูปที่ 2 จงหาว่าพื้นที่ส่วนที่แรเงาในรูปที่ 2 เป็นกี่ตารางหน่วย"
P[26]['items'][0]['note'] = "นับจากรูปที่ 2 ได้ว่ามีการแบ่ง 3 ขั้น (สามเหลี่ยมขาว 3 ขนาด)"

# 28 จำนวนพีทาโกรัส
def pyth(a):
    if a % 2: s = a * a; return (s - 1) // 2, (s + 1) // 2
    h = a * a // 2; return h // 2 - 1, h // 2 + 1
def item28(o, e):
    a, b = pyth(o); c, d = pyth(e); assert o * o + a * a == b * b and e * e + c * c == d * d; ans = c * d - a * b; assert 0 < ans < 1000
    q = f"ใช้ขั้นตอนสร้างจำนวนพีทาโกรัส (a คี่: แบ่ง a × a เป็นสองจำนวนต่างกัน 1 · a คู่: หาร a × a ด้วย 2 แล้วแบ่งเป็นสองจำนวนต่างกัน 2) ถ้าเลือก {o} ได้ {o}, a, b และเลือก {e} ได้ {e}, c, d (a < b, c < d) จงหาค่า (c × d) − (a × b)"
    st = [f"{o} × {o} = {o * o} → แบ่งต่างกัน 1: a = {a}, b = {b}", f"{e} × {e} = {e * e} → ÷ 2 = {e * e // 2} → แบ่งต่างกัน 2: c = {c}, d = {d}", f"(c × d) − (a × b) = {c * d} − {a * b} = {ans}"]
    return I(q, st, ans, f"ตรวจ: {o}² + {a}² = {b}² และ {e}² + {c}² = {d}² ✓", aimg=fg.chips([(f"{o}, {a}, {b}", [f"{o*o} + {a*a} = {b*b}"]), (f"{e}, {c}, {d}", [f"{e*e} + {c*c} = {d*d}"])]))
add(28, "จำนวนพีทาโกรัส", "แบ่งจำนวนออกเป็นสองส่วนที่ต่างกัน 1 หรือ 2 ตามวิธีในโจทย์", "จำนวนคู่ต้องหาร 2 ก่อนแบ่ง", item28(7, 12), item28(9, 14), item28(5, 10))
P[27]['items'][0]['q'] = ("ให้ A, B และ C เป็นจำนวนนับ ถ้า (A × A) + (B × B) = C × C เรียกว่าจำนวนพีทาโกรัส ขั้นตอนสร้างอย่างง่าย: ① เลือกจำนวนนับ a ที่มากกว่า 2 ② ถ้า a เป็นจำนวนคี่ ให้แบ่ง a × a เป็นสองจำนวนที่ต่างกัน 1 (เช่น 5 → 12, 13) "
                          "③ ถ้า a เป็นจำนวนคู่ ให้หาร a × a ด้วย 2 แล้วแบ่งผลหารเป็นสองจำนวนที่ต่างกัน 2 (เช่น 8 → 15, 17) ถ้าเลือก 7 ได้ 7, a, b (a < b) และเลือก 12 ได้ 12, c, d (c < d) จงหาค่าของ (c × d) − (a × b)")

# 29 ปรบมือ
def item29(n, p, q_, w1, w2, w3):
    c1 = sum(1 for k in range(1, n + 1) if k % p == 0 and k % q_); c2 = sum(1 for k in range(1, n + 1) if k % q_ == 0 and k % p); c3 = sum(1 for k in range(1, n + 1) if k % (p * q_) == 0)
    tot = c1 * w1 + c2 * w2 + c3 * w3
    q = f"พูดจำนวน 1 ถึง {n} จำนวนละครั้ง ถ้าเป็นพหุคูณของ {p} แต่ไม่ใช่ของ {q_} ปรบมือ {w1} ครั้ง · พหุคูณของ {q_} แต่ไม่ใช่ของ {p} ปรบมือ {w2} ครั้ง · พหุคูณของทั้ง {p} และ {q_} ปรบมือ {w3} ครั้ง พูดครบแล้วปรบมือทั้งหมดกี่ครั้ง"
    st = [f"พหุคูณของ {p * q_} (ทั้งสอง) = {c3} จำนวน", f"พหุคูณของ {p} อย่างเดียว = {n // p} − {c3} = {c1} · ของ {q_} อย่างเดียว = {n // q_} − {c3} = {c2}", f"ปรบมือ = {c1} × {w1} + {c2} × {w2} + {c3} × {w3} = {tot}"]
    return I(q, st, tot, "ตรวจ: ไล่ 1 ถึง n ด้วยโปรแกรม ✓", aimg=fg.chips([(f"พหุคูณ {p} อย่างเดียว ({c1})", [f'×{w1}']), (f"พหุคูณ {q_} อย่างเดียว ({c2})", [f'×{w2}']), (f"ทั้งสอง ({c3})", [str(k) for k in range(p * q_, n + 1, p * q_)] + [f'×{w3}'])]))
add(29, "พหุคูณและการนับ", "นับพหุคูณร่วมก่อน แล้วหักออกจากแต่ละกลุ่ม", "จำนวนที่เป็นพหุคูณของทั้งสองไม่นับซ้ำในกลุ่มอื่น", item29(100, 3, 7, 1, 2, 4), item29(100, 4, 5, 1, 3, 5), item29(120, 2, 9, 1, 2, 3))

# 30 แบบรูปสลับ
def item30(f_odd, f_even, pos, show=10):
    seq = [f_odd((i + 2) // 2) if i % 2 else f_even(i // 2) for i in range(1, pos + 1)]
    seq = [f_odd(k // 2 + 1) if k % 2 == 0 else f_even(k // 2 + 1) for k in range(pos)]
    v = seq[-1]; assert 0 < v < 1000
    tb = "<table class='tb'><tr><th>ตัวที่</th>" + ''.join(f'<td>{i}</td>' for i in range(1, show + 1)) + "<td>…</td></tr><tr><th>จำนวน</th>" + ''.join(f'<td>{x}</td>' for x in seq[:show]) + "<td>…</td></tr></table>"
    q = f"พิจารณาแบบรูปของจำนวนดังนี้{tb}จงหาว่าจำนวนในแบบรูปนี้ตัวที่ {pos} คือจำนวนใด"
    k = (pos + 1) // 2 if pos % 2 else pos // 2
    odd = [seq[i] for i in range(0, show, 2)]; even = [seq[i] for i in range(1, show, 2)]
    st = [f"ตัวที่คี่: {', '.join(map(str, odd))}, …", f"ตัวที่คู่: {', '.join(map(str, even))}, … (ผลต่าง {', '.join(str(b - a) for a, b in zip(even, even[1:]))})", f"ตัวที่ {pos} เป็นตัวที่ {k} ของกลุ่ม{'คี่' if pos % 2 else 'คู่'} = {v}"]
    return I(q, st, v, f"ตรวจ: สร้างแบบรูปด้วยโปรแกรม ตัวที่ {pos} คือ {v} ✓", aimg=fg.chips([("ตำแหน่งคี่", list(map(str, odd)) + ['…']), ("ตำแหน่งคู่", list(map(str, even)) + ['…'])]), fs='21pt')
add(30, "แบบรูปจำนวน (สลับสองชุด)", "แยกตำแหน่งคี่กับตำแหน่งคู่เป็นสองแบบรูป", "ตัวที่ 30 อยู่ตำแหน่งคู่ คือตัวที่ 15 ของชุดคู่",
    item30(lambda k: 2 ** k, lambda k: 3 + k * (k - 1), 30), item30(lambda k: 3 * k, lambda k: k * k, 24), item30(lambda k: 2 * k - 1, lambda k: 2 ** k, 18))

assert len(P) == 30 and [p['no'] for p in P] == list(range(1, 31))
EXPECT = [5, 15, 12, 3, 48, 72, 750, 75, 39, 3, 360, 10, 882, 15, 60, 44, 41, 4, 35, 38, 85, 48, 5, 48, 62, 112, 54, 695, 65, 213]
got = [p['items'][0]['ans'] for p in P]; assert got == [str(x) for x in EXPECT], [(i + 1, a, b) for i, (a, b) in enumerate(zip(got, EXPECT)) if a != str(b)]
for p in P:
    for it in p['items']: assert it['ans'].isdigit() and int(it['ans']) > 0 and len(it['ans']) <= 3, (p['no'], it['ans'])
    assert len({(it['q'], it['qimg']) for it in p['items']}) == 3, p['no']
if __name__ == '__main__':
    for p in P: print(p['no'], [i['ans'] for i in p['items']])
