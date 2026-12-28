# ทดสอบหลังติว ชุดที่ 1 · TEDET ป.5 2564 (ข้อ 1–15 ยกเว้นข้อ 12)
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

Q = []
def add(src, topic, it, fig=None, mc=False, sol=None):
    fig = size_fig(it['qimg']) if fig is None else fig
    Q.append(dict(src=src, topic=topic, q=it['q'], ans=int(it['ans']), fig=fig, mc=mc, sol=sol or ' · '.join(it['steps'])))
used = {n: {str(D.P[n - 1]['items'][j]['ans']) for j in range(3)} for n in range(1, 16)}   # คำตอบข้อจริง + ข้อเสมือน 1–2

add(1, 'การเปรียบเทียบทศนิยม', D.item1([('of', 10, '4.5'), ('of', 100, '4.05'), ('x', 10, '0.0045'), ('x', 100, '0.405'), ('x', 1000, '0.0045')]), mc=True,
    sol='① 0.45 &nbsp;② 0.0405 &nbsp;③ 0.045 · ④ 40.5 &nbsp;⑤ 4.5 · น้อยที่สุด 0.0405 → ②')
it = D.item2(D.DAYS, [650, 900, 550, 750])
it['q'] = 'กราฟเส้นแสดงปริมาณน้ำส้มที่ต้นกล้าดื่มในวันจันทร์ วันอังคาร วันพุธ และวันพฤหัสบดี จงหาว่าวันที่ต้นกล้าดื่มน้ำส้มมากที่สุดกับวันที่ดื่มน้ำส้มน้อยที่สุด ดื่มน้ำส้มต่างกันกี่มิลลิลิตร'
add(2, 'การอ่านกราฟเส้น', it, fig=fig_line(D.DAYS, [650, 900, 550, 750]), sol='1 ช่องเล็ก = 50 มิลลิลิตร · มากสุด อังคาร 900 · น้อยสุด พุธ 550 · 900 − 550 = 350')
add(3, 'เศษส่วนคละ × จำนวนนับ', D.item3(2, 1, 4, 160), sol=f'2{fr(1, 4)} × 160 = {fr(9, 4)} × 160 = 360 · ผลลัพธ์น้อยที่สุดคือ 1 → A = 360')
add(4, 'อสมการทศนิยม', D.item4('8.25', '3.47', '-', '2.38', '3.05', 6), sol='8.25 − 3.47 = 4.78 · 2.38 + 3.05 = 5.43 · 4.78 < 4.□6 < 5.43 → □ = 8, 9 · 8 + 9 = 17')
C5 = {(r, c): 'f' for r in range(2, 5) for c in range(1, 5)}
C5.update({(1, 2): 'f', (1, 3): 'f', (1, 1): 'br', (1, 4): 'bl', (0, 2): 'br', (0, 3): 'bl',
           (1, 7): 'br', (1, 8): 'bl', (2, 7): 'tr', (2, 8): 'tl', (4, 6): 'f', (4, 7): 'f', (4, 8): 'f', (4, 9): 'f', (3, 6): 'br', (3, 9): 'bl'})
add(5, 'พื้นที่บนกระดาษกราฟ', D.item5(C5, 5, 11), sol='ช่องเต็ม 18 ช่อง · ครึ่งช่อง 10 ชิ้น = 5 ช่อง · 18 + 5 = 23')
add(6, 'ลบเศษส่วนคละ', D.item6(8, 3, 4, 1, 2, 6), sol=f'8{fr("★", 6)} − 3{fr("▲", 6)} = 4{fr(1, 2)} = 4{fr(3, 6)} · ยืม 1: {fr("6 + ★ − ▲", 6)} = {fr(3, 6)} → ▲ = ★ + 3 · ได้ (1, 4), (2, 5) → มากสุด 2 + 5 = 7')
add(7, 'ความยาวด้านจากรูปที่ต่อกัน', D.item7(6), sol='จัตุรัสเล็กด้านละ 6 → ขวาบนด้านละ 12 · จัตุรัสใหญ่ด้านละ 12 + 6 = 18 · ABCD = 30 × 18 = 540')
add(8, 'เศษส่วนของจำนวน', D.item8(3, 5, 12, 160, 'มะลิ'), sol=f'{fr(3, 12)} + {fr(5, 12)} = {fr(8, 12)} ของทั้งเล่ม · 8 ส่วน = 160 → 1 ส่วน = 20 · ทั้งเล่ม 12 × 20 = 240')
add(9, 'เศษส่วนจากข้อมูล', D.item9(15, 20, 10, 'y', [(1, 4), (5, 12), (1, 3), (2, 5), (1, 2)]), mc=True,
    sol=f'สีฟ้า 15 + 10 = 25 · ทั้งหมด 15 + 20 + 25 = 60 · สีเหลือง {fr(20, 60)} = {fr(1, 3)} → ③')
it = D.item10(9, 14, 141)
it['q'] = it['q'].replace('จงหาความยาวรอบรูป', 'จงหาว่ารูปหกเหลี่ยมนี้มีความยาวรอบรูปกี่เซนติเมตร')
add(10, 'พื้นที่และความยาวรอบรูป', it, fig=fig10(9, 14, 12), sol='ผืนผ้ากว้าง 14 − 9 = 5 · 141 − 81 = 60 → สูง 60 ÷ 5 = 12 · รอบรูป = 2 × (14 + 12) = 52')
it = D.item11(11, 5, 66)
it['q'] = 'รูปเรขาคณิตดังรูป (ด้านที่อยู่ติดกันตั้งฉากกันทุกคู่) สูง 11 เซนติเมตร ช่องเว้าลึก 5 เซนติเมตร ถ้ามีความยาวรอบรูป 66 เซนติเมตร จงหาว่า ด้าน AB ยาวกี่เซนติเมตร'
add(11, 'ความยาวรอบรูปมุมฉาก', it, fig=size_fig(f11(11, 5, 17)), sol='แนวตั้ง 11 + 11 = 22 · แนวนอน 2 × AB + 5 + 5 · 2 × AB = 66 − 22 − 10 = 34 → AB = 17')
it = D.item13([40, None, 70, 50, 80], 300, 4)
it['q'] = it['q'].replace('ถ้าเขียนแผนภูมิแท่ง', 'ถ้าเขียนแผนภูมิแท่งดังรูป ')
add(13, 'แผนภูมิแท่ง (มาตราส่วน)', it, fig=f13(D13, 4).replace('height:44mm;width:auto', 'width:72mm;height:auto'), sol='อังคาร = 300 − 40 − 70 − 50 − 80 = 60 · 40 นาที = 4 ช่อง → 1 ช่อง = 10 นาที · 60 ÷ 10 = 6 ช่อง')
add(14, 'กำไรจากราคาขาย', D.item14(140, 1, 7, 2600, 'ข้าวกล่อง'), sol=f'กำไรต่อชุด {fr(1, 7)} × 140 = 20 บาท · 2,600 ÷ 20 = 130 ชุด')
add(15, 'เวลา (ตัดและพัก)', D.item15(7, 1, 1, 5, 1, 2), sol='7 ท่อน ตัด 6 ครั้ง พัก 5 ครั้ง · ตัด 1 ครั้ง = 72 วินาที, พัก = 30 วินาที · 6 × 72 + 5 × 30 = 432 + 150 = 582')

assert [q['src'] for q in Q] == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 14, 15]
EXPECT = [2, 350, 360, 17, 23, 7, 540, 240, 3, 52, 17, 6, 130, 582]
assert [q['ans'] for q in Q] == EXPECT, [q['ans'] for q in Q]
for q in Q: assert str(q['ans']) not in used[q['src']] or q['mc'], (q['src'], q['ans'])   # ไม่ซ้ำคำตอบเดิม
assert all(q['mc'] or 0 < q['ans'] < 1000 for q in Q)

# ---------------- จัดหน้า ----------------
GRADE = 'ประถมศึกษาปีที่ 5'; SET = 'ทดสอบหลังติว ชุดที่ 1'; N = len(Q); MIN = 45
def render(pages, out, title_sheet=True, start=0):
    qs = ''
    for n, it in enumerate(Q, 1):
        q = numfmt(one_line_math(fix_opts(it['q'])))
        fig = it['fig']
        if fig and "<ul class='opts" in q:
            i = q.index("<ul class='opts"); body = q[:i] + f'<div class="fig">{fig}</div>' + q[i:]
        else: body = q + (f'<div class="fig">{fig}</div>' if fig else '')
        qs += f'<div class="q" data-n="{n}"><div class="n">{n}</div><div class="b">{body}</div></div>'
    title = f'''<div class="title"><h1>ข้อสอบเสมือนเพื่อทดสอบความเข้าใจ</h1><div class="msg">ข้อสอบคล้าย TEDET ชั้นประถมศึกษาปีที่ 5 ปี 2564</div>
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
    html = (f'<!doctype html><meta charset=utf-8><title>{SET} · TEDET ป.5 2564</title><style>{CSS}ul.opts.c1 li{{white-space:nowrap;font-size:.9em}}</style><body>'
            f'<div id="tpl" data-start="{start}" data-pages="{esc(json.dumps(pages))}" data-hd="{esc(hd)}" data-title="{esc(title)}" data-note="{esc(note)}"></div>'
            f'<template id="sheet">{sheet}</template><template id="key">{key}</template>'
            f'<div id="pool">{qs}</div>{js}</body>')
    open(out, 'w', encoding='utf-8').write(html)

render(['q', 'sheet'], 'post_t5_1.html')
render(['key'], 'post_t5_1_key.html', start=4)
print('ok', N)
