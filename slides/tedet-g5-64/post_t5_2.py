# ทดสอบหลังติว ชุดที่ 2 · TEDET ป.5 2564 (ข้อเสมือนของข้อ 16–30)
# ข้อเสมือน: เรียงลำดับตามข้อจริง · เปลี่ยนตัวเลข/สถานการณ์ ไม่ซ้ำข้อจริงและข้อเสมือนชุดที่ 1–2
# ใช้ตัวสร้างโจทย์ (itemN) ใน data_ted ที่คำนวณคำตอบ + assert ไว้แล้ว · จัดหน้าแบบเดียวกับ ทดสอบหลังติว ป.6
import re, json
from fractions import Fraction as Fr
_src = open('exam_t5.py', encoding='utf-8').read()
exec(_src[:_src.index('def build')])          # CSS, numfmt, fix_opts, size_fig, fig10, D (data_ted), mock_t5
from mock_t5 import f11, f13, D13
from lib import fr


K_ = '#222'
def fig_line(days, vals):
    u = 7.2; x0, yb = 92, 330; top = 1000; lo = 500
    Y = lambda v: yb - 40 - (v - lo) / 50 * 24 if v else yb
    X = lambda i: x0 + 70 + i * 110
    t = lambda x, y, s, a='middle', fs=24: f'<text x="{x}" y="{y}" font-size="{fs}" font-weight="600" text-anchor="{a}" fill="{K_}">{s}</text>'
    L = lambda a, b, c, d, w=1.2: f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{K_}" stroke-width="{w}"/>'
    b = ''
    v = lo
    while v <= top: b += L(x0, Y(v), x0 + 450, Y(v), 2 if v % 250 == 0 else .8); v += 50
    for i in range(len(days)): b += L(X(i), Y(top), X(i), yb, .9)
    b += L(x0, Y(top) - 20, x0, Y(lo) + 8, 2.6) + L(x0, yb - 14, x0, yb, 2.6) + L(x0, yb, x0 + 470, yb, 2.6)
    b += f'<polyline points="{x0},{Y(lo) + 8} {x0 - 10},{Y(lo) + 14} {x0 + 10},{yb - 22} {x0},{yb - 14}" fill="none" stroke="{K_}" stroke-width="2.4"/>'
    for v in (lo, 750, top): b += t(x0 - 10, Y(v) + 8, f'{v:,}', 'end')
    b += t(x0 - 10, yb + 8, '0', 'end')
    for i, d in enumerate(days): b += t(X(i), yb + 32, d, 'middle', 23)
    b += f'<polyline points="{" ".join(f"{X(i)},{Y(v):.1f}" for i, v in enumerate(vals))}" fill="none" stroke="{K_}" stroke-width="3"/>'
    b += ''.join(f'<circle cx="{X(i)}" cy="{Y(v):.1f}" r="5.5" fill="{K_}"/>' for i, v in enumerate(vals))
    b += t(x0 - 70, Y(top) - 30, 'ปริมาณน้ำส้ม (มิลลิลิตร)', 'start', 23) + t(x0 + 480, yb + 8, 'วัน', 'start', 23)
    return f'<svg style="width:74mm" viewBox="0 0 600 {yb + 48}" xmlns="http://www.w3.org/2000/svg">{b}</svg>'


def fig_bar(names, vals, top=14):
    K = '#222'; x0, yb, u, cw = 70, 300, 18, 92
    t = lambda x, y, s, a='middle', fs=24: f'<text x="{x}" y="{y}" font-size="{fs}" font-weight="600" text-anchor="{a}" fill="{K}">{s}</text>'
    b = ''.join(f'<line x1="{x0}" y1="{yb - v * u}" x2="{x0 + cw * len(names) + 10}" y2="{yb - v * u}" stroke="#999" stroke-width="{1.2 if v % 2 == 0 else .5}"/>' for v in range(1, top + 1))
    b += ''.join(t(x0 - 10, yb - v * u + 8, v, 'end') for v in range(0, top + 1, 2))
    for i, (n, v) in enumerate(zip(names, vals)):
        cx = x0 + cw * i + cw / 2
        if v: b += f'<rect x="{cx - 22}" y="{yb - v * u}" width="44" height="{v * u}" fill="#ccc" stroke="{K}" stroke-width="2.5"/>'
        b += t(cx, yb + 32, n, 'middle', 23)
    b += f'<line x1="{x0}" y1="{yb - top * u - 14}" x2="{x0}" y2="{yb}" stroke="{K}" stroke-width="2.6"/><line x1="{x0}" y1="{yb}" x2="{x0 + cw * len(names) + 20}" y2="{yb}" stroke="{K}" stroke-width="2.6"/>'
    b += t(x0 - 50, yb - top * u - 26, 'จำนวนนักเรียน (คน)', 'start', 23) + t(x0 + cw * len(names) + 26, yb + 8, 'ผลไม้', 'start', 22)
    return f'<svg style="width:70mm" viewBox="0 0 {x0 + cw * len(names) + 90} {yb + 46}" xmlns="http://www.w3.org/2000/svg">{b}</svg>'

Q = []
def add(src, topic, it, fig=None, mc=False, sol=None):
    fig = size_fig(it['qimg']) if fig is None else fig
    Q.append(dict(src=src, topic=topic, q=it['q'], ans=int(it['ans']), fig=fig, mc=mc, sol=sol or ' · '.join(re.sub(r' ?✓', '', x) for x in it['steps'])))
used = {n: {int(D.P[n - 1]['items'][j]['ans']) for j in range(3)} for n in range(16, 31)}   # คำตอบข้อจริง + ข้อเสมือน 1–2
from mock_t5 import f21
import figs_ted as fg

add(16, 'จำนวนเรียงกันสองจำนวน', D.item16(1332))
add(17, 'ทศนิยม (เลื่อนจุด)', D.item17('61.56'))
# 18: หาชุดตัวเลขที่มีคำตอบเดียว (ตัวคูณ 57□ × □6)
t, m = 576, 46; p1, p2, pr = t * 6, t * 4, t * m
add(18, 'การคูณ (หาเลขที่หายไป)', D.item18(57, 6, p1 % 10, int(str(p2)[0]), p2 % 10, int(str(pr)[0]), pr % 100))
add(19, 'รูปหลายเหลี่ยมด้านเท่า', D.item19(30, 55, 5))
add(20, 'ความยาวรอบรูปน้อยที่สุด', D.item20(4, 20))
it = D.item21(31, 10)
it['q'] = it['q'].replace("<div class='math'>", "<div class='math stones'>")
add(21, 'ระบบจำนวน (หมากล้อม)', it)
it = D.item22(8, 384); add(22, 'แบบรูปเรขาคณิต (ขั้นบันได)', it, fig=size_fig(it['qimg'].replace('q22.png', 'q22c.png')))
add(23, 'แบบรูปในตาราง', D.item23(14, 11))
# 24: ทศนิยมตำแหน่งที่สามเป็นเลขคู่ที่ไม่ใช่ 0
nums = [f"2.{a}{b}{c}" for a in range(10) for b in range(10) for c in (2, 4, 6, 8)]; z = sum(x.count('0') for x in nums)
add(24, 'การนับเลขโดด', dict(q='เขียนทศนิยมสามตำแหน่งทุกจำนวนที่มากกว่า 2 แต่น้อยกว่า 3 และทศนิยมตำแหน่งที่สามเป็นเลขคู่ที่ไม่ใช่ศูนย์ จงหาว่าต้องเขียนเลขโดดศูนย์ทั้งหมดกี่ตัว',
     ans=z, qimg='', steps=[]), sol=f'หลักที่สามเป็น 2, 4, 6, 8 → มี 10 × 10 × 4 = {len(nums)} จำนวน · ตำแหน่งที่ 1 เป็น 0: 1 × 10 × 4 = 40 · ตำแหน่งที่ 2 เป็น 0: 10 × 1 × 4 = 40 · รวม 40 + 40 = {z}')
add(25, 'แบบรูปเศษส่วน', D.item25(3, 6, 700, 4))
it = D.item26(30, 4, 12, 1)
it['q'] = ('แผนภูมิแท่งแสดงผลการสำรวจผลไม้ที่ชอบของนักเรียน 30 คน โดยให้นักเรียนแต่ละคนเลือกผลไม้เพียง 1 ชนิดเท่านั้น แต่ยังใส่ข้อมูลไม่สมบูรณ์ ดังรูป และมีข้อมูลเพิ่มเติม ดังนี้'
           "<div class='cond'>• นักเรียนที่ชอบองุ่นมากกว่านักเรียนที่ชอบกล้วยอยู่ 1 คน<br>• นักเรียนที่ชอบมะม่วงมากกว่านักเรียนที่ชอบแอปเปิล<br>• นักเรียนที่ชอบส้มมากกว่านักเรียนที่ชอบมะม่วง</div>"
           'จงหาว่าเมื่อเติมข้อมูลในแผนภูมิแท่งให้สมบูรณ์ จะมีแผนภูมิแท่งที่แตกต่างกันทั้งหมดกี่แบบ')
add(26, 'แผนภูมิแท่งและเงื่อนไข', it, fig=fig_bar(['แอปเปิล', 'มะม่วง', 'ส้ม', 'กล้วย', 'องุ่น'], [4, None, 12, None, None]))
it = D.item27(3, 6); add(27, 'การนับรูปสี่เหลี่ยมจัตุรัส', it, fig=size_fig(fg.dot_squares(3, 6, [])))
add(28, 'ค่าเฉลี่ย (อสมการ)', D.item28([22, 16, 13, 21], 19))
add(29, 'แบบรูปเศษส่วน (จัดกลุ่ม)', D.item29(5, 6))
add(30, 'แบบรูปในตาราง (ชิ้นส่วน T)', D.item30(9, 139), fig=fig30(9))


SOL = {
 16: 'สองหน้าที่เปิดเป็นเลขเรียงกัน · 36 × 37 = 1,332 · 36 + 37 = 73',
 17: 'ค่าผิด = 10 เท่าของค่าถูก → ต่างกัน 9 เท่า · ค่าถูก = 61.56 ÷ 9 = 6.84 → abc = 684',
 18: '576 × 46 = 26,496 · แถวกลาง 3,456 และ 2,304 · เลขที่เติม 6, 4, 3, 4, 5, 3, 0, 6, 4 รวม 35',
 19: 'ด้านละ (55 − 30) ÷ 5 = 5 ซม. · 30 ÷ 5 = 6 ด้าน, 55 ÷ 5 = 11 ด้าน · 6 + 11 = 17',
 20: 'จัด 4 × 5 แผ่น (ใกล้จัตุรัสที่สุด) · รอบรูป = 2 × (4 + 5) × 4 = 72',
 21: '31 − 10 = 21 = 16 + 4 + 1 → ①③⑤ · 1 × 3 × 5 = 15',
 22: 'รูปที่ 8 รอบรูปเท่าจัตุรัส 8 × 8 = 32 ด้าน · 384 ÷ 32 = 12',
 23: 'แถวที่ 14 หลักที่ 1 = 13 × 13 + 1 = 170 · หลักที่ 11 = 170 + 10 = 180',
 24: 'มี 10 × 10 × 4 = 400 จำนวน · ตำแหน่งที่ 1 เป็น 0: 40 ตัว · ตำแหน่งที่ 2 เป็น 0: 40 ตัว · รวม 80',
 25: f'เศษ +6 ส่วน −4 → เข้าใกล้กัน 10 · เริ่มห่าง 697 → ต้องผ่าน 70 รอบ · ตัวที่ 71 = {fr(423, 420)} > 1',
 26: 'มะม่วง + 2 × กล้วย = 13 · 4 < มะม่วง < 12 → 5, 7, 9, 11 · 4 แบบ',
 27: 'ตั้งตรง 1×1: 10 รูป, 2×2: 4 รูป · เอียง 4 รูป · รวม 18',
 28: 'นัด 6–9 รวม 72 (เฉลี่ย 18) · 5 นัดแรกรวมไม่เกิน 89 · นัดที่ 10 ≥ 191 − 89 − 72 = 30',
 29: f'จัดกลุ่มตามผลบวกเศษ + ส่วน · {fr(5, 6)} อยู่กลุ่มผลบวก 11 เป็นตัวที่ 5 · 1 + 2 + … + 8 + 5 = 41',
 30: 'หัวซ้าย: 4x + 35 = 139 → x = 26 · ปิด 26, 35, 44 และ 34 · ส่วนลวดลาย = 34',
}
for q in Q: q['sol'] = SOL[q['src']]
assert [q['src'] for q in Q] == list(range(16, 31))
EXPECT = [73, 684, 35, 17, 72, 15, 12, 180, 80, 71, 4, 18, 30, 41, 34]
got = [q['ans'] for q in Q]
assert all(e is None or e == g for e, g in zip(EXPECT, got)), got
for q in Q: assert q['ans'] not in used[q['src']], (q['src'], q['ans'], used[q['src']])   # ไม่ซ้ำคำตอบเดิม
assert all(0 < q['ans'] < 1000 for q in Q)
print(got)

# ---------------- จัดหน้า ----------------
GRADE = 'ประถมศึกษาปีที่ 5'; SET = 'ชุดฝึกทำ ชุดที่ 2'; DUE = 'วันจันทร์ที่ 4 มกราคม 2570'; N = len(Q); MIN = 45
def render(pages, out, title_sheet=True, start=0):
    qs = ''
    for n, it in enumerate(Q, 1):
        q = numfmt(one_line_math(fix_opts(it['q'])))
        fig = it['fig']
        if fig and "<ul class='opts" in q:
            i = q.index("<ul class='opts"); body = q[:i] + f'<div class="fig">{fig}</div>' + q[i:]
        else: body = q + (f'<div class="fig">{fig}</div>' if fig else '')
        qs += f'<div class="q" data-n="{n}"><div class="n">{n}</div><div class="b">{body}</div></div>'
    title = f'''<div class="title"><h1>ชุดฝึกทำเพื่อเสริมความเข้าใจ</h1><div class="msg">โจทย์คล้าย TEDET ชั้นประถมศึกษาปีที่ 5 ปี 2564</div>
<h2>วิชาคณิตศาสตร์ ชั้น{GRADE}</h2><div class="set">{SET}</div><div class="due"><b>กำหนดส่ง</b>{DUE}</div></div>
<div class="who"><div>ชื่อ-นามสกุล</div><div>โรงเรียน</div></div>'''
    note = f'''<div class="note"><b>คำชี้แจง</b><ol>
<li>ชุดฝึกทำนี้มีทั้งหมด {N} ข้อ</li>
<li>ทุกข้อเป็นแบบคำนวณหาคำตอบ คำตอบที่ได้จะเป็นจำนวนที่ไม่เกิน 3 หลัก คือ หลักหน่วย หลักสิบ และหลักร้อย</li>
<li>แสดงวิธีคิดในช่องว่างของแต่ละข้อ แล้วเขียนคำตอบลงในกระดาษคำตอบหน้าสุดท้าย</li>
<li>กำหนดส่ง <b>{DUE}</b></li></ol></div>'''
    half = (N + 1) // 2
    rows = lambda f: ''.join(f(n, it) for n, it in enumerate(Q, 1))
    sheet_row = lambda n, it: f'<div class="row"><span class="k">{n}</span>' + (f'<span class="mc">{"".join(CIRC)}</span>' if it['mc'] else '<span class="bx"></span>') + '</div>'
    key_row = lambda n, it: f'<div class="row"><span class="k">{n}</span><span class="a">{CIRC[it["ans"] - 1] if it["mc"] else it["ans"]}</span><span class="s">{it["topic"]} · ข้อจริง {it["src"]}</span></div>'
    sheet = f'<div class="sheet"><h3>กระดาษคำตอบ · {SET}</h3><div class="due sd"><b>กำหนดส่ง</b>{DUE}</div><div class="who"><div>ชื่อ-นามสกุล</div><div>โรงเรียน</div></div><div class="grid" style="grid-template-rows:repeat({half},1fr)">{rows(sheet_row)}</div></div>'
    key_row2 = lambda n, it: (f'<div class="kr"><div class="kh"><span class="k">{n}</span><span class="a">{CIRC[it["ans"] - 1] if it["mc"] else it["ans"]}</span>'
        f'<span class="s">{it["topic"]} · ข้อจริง {it["src"]}</span></div><div class="ks">{"".join(f'<div>{numfmt(x)}</div>' for x in it["sol"].split(" · "))}</div></div>')
    key = (f'<div class="sheet"><h3>เฉลยพร้อมวิธีคิด · {SET}</h3><div class="grid kg" style="grid-template-columns:minmax(0,1fr) minmax(0,1fr);grid-template-rows:repeat({half},1fr)">{rows(key_row2)}</div></div>'
        '<style>.kr{border-bottom:.25mm dotted #aaa;padding:.5mm 0;display:flex;flex-direction:column;justify-content:center}'
        '.kh{display:flex;align-items:center;gap:3mm}.kh .k{flex:0 0 7.5mm;height:7.5mm;border:.4mm solid #222;border-radius:1.8mm;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:11pt}'
        '.kh .a{font-weight:700;font-size:15pt;min-width:11mm}.kh .s{font-size:10pt;color:#555}'
        '.ks .nw{display:inline-block;max-width:100%}.ks{margin:.6mm 0 0 10.5mm;font-size:10.6pt;line-height:1.3;background:#f4f4f4;border-radius:1.5mm;padding:1mm 2.5mm}</style>')
    hd = f'<div class="hd"><span>วิชาคณิตศาสตร์ {GRADE}</span><span>{SET}</span></div>'
    js = """<script>
document.fonts.ready.then(()=>{
 const pool=document.getElementById('pool'),T=document.getElementById('tpl'),HD=T.dataset.hd;let pg=+(T.dataset.start||0),cols=[];
 function newPage(first){pg++;const p=document.createElement('div');p.className='page';
   p.innerHTML=`${HD}<div class="frame">${first?T.dataset.title:''}<div class="cols"><div class="col"></div><div class="col"></div></div></div><div class="ft">${pg}<small>Sigma Junior Class</small></div>`;
   document.body.insertBefore(p,pool);cols=[...p.querySelectorAll('.col')];
   if(first)cols[0].insertAdjacentHTML('beforeend',T.dataset.note);}
 function plain(html){pg++;const p=document.createElement('div');p.className='page';
   p.innerHTML=`${HD}<div class="frame">${html}</div><div class="ft">${pg}<small>Sigma Junior Class</small></div>`;document.body.insertBefore(p,pool);}
 const sec=JSON.parse(T.dataset.pages);
 if(sec.includes('q')){
 pool.querySelectorAll('.math,table.tb,table.mt').forEach(el=>{const pw=el.parentElement.clientWidth,w=el.getBoundingClientRect().width;if(w>pw)el.style.zoom=(pw/w*0.97).toFixed(3);});
 newPage(true);
 const over=c=>c.scrollHeight>c.clientHeight+1;
 const QS=[...pool.querySelectorAll('.q')];let bad=[];
 const G=[5,5,5];let k=0;for(const gn of G){if(k)newPage(false);const g=QS.slice(k,k+gn),sp=Math.ceil(gn/2),first=!k;k+=gn;
   const tries=gn==5?[3,2,4]:first?[2,1,3]:[2,3,1];let ok=false;
   for(const t of tries){g.forEach((q,i)=>cols[i<t?0:1].appendChild(q));if(!cols.some(over)){ok=true;break;}}
   if(!ok){g.forEach((q,i)=>cols[i<sp?0:1].appendChild(q));bad.push(pg);}}
 document.body.dataset.over=bad.join(',');
 document.querySelectorAll('.col').forEach(c=>c.querySelectorAll('.q').forEach(q=>q.classList.add('grow')));}
 sec.filter(s=>s!=='q').forEach(id=>plain(document.getElementById(id).innerHTML));
 pool.remove();document.body.dataset.pages=pg;document.body.dataset.done=1;});
</script>"""
    esc = lambda s: s.replace('&', '&amp;').replace('"', '&quot;')
    html = (f'<!doctype html><meta charset=utf-8><title>{SET} · TEDET ป.5 2564</title><style>{CSS}ul.opts.c1 li{{white-space:nowrap;font-size:.9em}}.ks{{font-size:10.2pt !important;line-height:1.25 !important}}.due{{display:inline-flex;align-items:center;gap:2.5mm;margin-top:1.6mm;border:.35mm solid #222;border-radius:2mm;padding:.4mm 3.5mm;font-size:12.5pt}}.due b{{border-right:.35mm solid #222;padding-right:2.5mm}}.sheet .due.sd{{display:flex;width:max-content;margin:0 auto 2mm}}.math.stones{{white-space:nowrap;font-family:DejaVu Sans,sans-serif;font-size:12.5pt;font-weight:400;letter-spacing:0;padding-left:1mm;padding-right:1mm}}.cond{{border:.3mm solid #444;border-radius:2mm;padding:1mm 3mm;margin:1.5mm 0;line-height:1.45}}</style><body>'
            f'<div id="tpl" data-start="{start}" data-pages="{esc(json.dumps(pages))}" data-hd="{esc(hd)}" data-title="{esc(title)}" data-note="{esc(note)}"></div>'
            f'<template id="sheet">{sheet}</template><template id="key">{key}</template>'
            f'<div id="pool">{qs}</div>{js}</body>')
    open(out, 'w', encoding='utf-8').write(html)

render(['q', 'sheet'], 'post_t5_2.html')
render(['key'], 'post_t5_2_key.html')
print('ok', N)
