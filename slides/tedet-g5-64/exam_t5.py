# ข้อสอบเสมือน TEDET ป.5 2564 — จัดหน้าแบบกระดาษข้อสอบจริง (A4 แนวตั้ง 2 คอลัมน์)
# ชุดที่ 1 = Mock Test 1 ของทุกข้อ · ชุดที่ 2 = Mock Test 2 · หน้าท้าย: กระดาษคำตอบ + เฉลย
import re, sys
import mock_t5  # noqa: F401  (ใส่รูปประกอบให้ข้อเสมือนใน data_ted.P)
import data_ted as D

FONT = ''.join(f"@font-face{{font-family:Sarabun;font-weight:{w};src:url(ff/sarabun-{s}-{w}-normal.woff2);{r}}}"
               for w in (400, 600, 700) for s, r in (('thai', 'unicode-range:U+0E01-0E5B,U+200B-200D,U+25CC'), ('latin', '')))
CSS = FONT + """
@page{size:210mm 297mm;margin:0}
*{box-sizing:border-box}
body{margin:0;font-family:Sarabun,sans-serif;font-size:12.5pt;color:#000;background:#fff;line-height:1.45}
#pool{position:absolute;left:-9999px;top:0;width:80mm}
.page{width:210mm;height:297mm;position:relative;page-break-after:always;overflow:hidden}
.page .hd{position:absolute;left:12mm;top:5mm;font-size:9.5pt}
.page .frame{position:absolute;left:12mm;right:12mm;top:11mm;bottom:16mm;border:.35mm solid #000;display:flex;flex-direction:column;padding:4mm 5mm 3mm}
.page .ft{position:absolute;left:0;right:0;bottom:6mm;text-align:center;font-size:10pt;line-height:1.2}
.page .ft small{display:block;font-size:8pt;color:#555;letter-spacing:.3mm}
.title{text-align:center;margin-bottom:3mm}
.title img{height:19mm}
.title h1{font-size:14.5pt;margin:1.5mm 0 0;font-weight:700}
.title h2{font-size:13.5pt;margin:0;font-weight:700}
.title .set{display:inline-block;margin-top:1mm;border:.35mm solid #000;border-radius:5mm;padding:0 5mm;font-weight:700;font-size:12pt}
.who{display:flex;border:.35mm solid #000;margin:0 0 3mm}
.who div{flex:1;padding:1mm 2mm;font-size:12pt}.who div+div{border-left:.35mm solid #000;flex:.8}
.cols{flex:1;min-height:0;display:flex;gap:0}
.col{flex:1;min-width:0;display:flex;flex-direction:column;padding:0 4mm;overflow:hidden}
.col+.col{border-left:.35mm solid #000}
.note{border:.35mm solid #000;padding:2mm 3mm;font-size:10.5pt;line-height:1.4;margin:1mm 0 4mm}
.note b{text-decoration:underline}.note ol{margin:.5mm 0 0;padding-left:4.5mm}
.q{flex:0 0 auto;display:flex;gap:1.5mm;padding:1mm 0 3mm}
.q.grow{flex-grow:1}
.q .n{flex:0 0 7mm;text-align:right;padding-right:1mm}
.q .b{flex:1;min-width:0}
.q .fig{text-align:center;margin:2mm 0 1mm}
.q .fig svg,.q .fig img{filter:grayscale(1) contrast(1.05);max-width:100%;height:auto}
.fr{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;line-height:1.05;font-size:.88em;margin:0 .6mm}
.fr i{font-style:normal;padding:0 .6mm}.fr i:first-child{border-bottom:.3mm solid #000}
.nw,.math.one{white-space:nowrap}
.math{display:table;margin:2mm auto;border:.35mm solid #000;border-radius:4mm;padding:1.2mm 6mm;text-align:center}
table.tb{border-collapse:collapse;margin:2mm auto;font-size:10.5pt;line-height:1.2}
table.tb th,table.tb td{border:.3mm solid #000;padding:1mm 1.6mm;text-align:center;font-weight:400}
table.tb th{background:#e6e6e6}
table.mt{border-collapse:separate;border-spacing:1mm;margin:2mm auto}
table.mt td{width:6mm;height:6.5mm;text-align:center;padding:0}
table.mt td.fill{border:.35mm solid #000}
table.mt td.fill{font-size:0}
ul.opts{list-style:none;padding:0;margin:1.5mm 0 0 1mm;display:grid;gap:1mm 2mm}
ul.opts.c1{grid-template-columns:1fr}ul.opts.c3{grid-template-columns:repeat(3,1fr)}
/* กระดาษคำตอบ / เฉลย */
.sheet{flex:1;display:flex;flex-direction:column}
.sheet h3{text-align:center;font-size:15pt;margin:1mm 0 3mm}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:0 8mm;flex:1}
.row{display:flex;align-items:center;gap:3mm;border-bottom:.25mm dashed #999;padding:1.2mm 0}
.row .k{width:10mm;text-align:right;font-weight:700}
.row .bx{width:34mm;height:8.5mm;border:.35mm solid #000;border-radius:1mm}
.row .mc{display:flex;gap:2.5mm;font-size:14pt}
.row .a{font-weight:700;font-size:13.5pt}
.row .s{font-size:10pt;color:#333}
"""

CIRC = '①②③④⑤'

def plain(s): return re.sub('<[^>]+>', '', s)

def fix_opts(q):
    def rep(m):
        items = re.findall(r'<li>(.*?)</li>', m.group(1), re.S)
        c = 'c3' if max(len(plain(i)) for i in items) <= 9 else 'c1'
        return f"<ul class='opts {c}'>" + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
    return re.sub(r"<ul class='opts'>(.*?)</ul>", rep, q, flags=re.S)

def size_fig(f):
    if not f: return ''
    if f.startswith('<img'):
        return re.sub(r'class="[^"]*"', 'style="width:68mm"', f)
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', f)
    a = float(m.group(1)) / float(m.group(2))
    w = min(70, 46 * a)
    f = re.sub(r'^<svg (class="[^"]*"|style="[^"]*")', f'<svg style="width:{w:.0f}mm"', f)
    return f

def one_line_math(q):
    return re.sub(r"<div class='math'>(.*?)</div>", lambda m: f"<div class='math{' one' if len(plain(m.group(1))) < 45 else ''}'>{m.group(1)}</div>", q, flags=re.S)

def fig30(cols):
    import figs_ted as fg
    g = size_fig(fg.number_grid(cols, 3))
    pb, pw, ph = mock_t5.tpieces()
    return g + f'<div style="margin-top:2mm">{fg.svg(pw, ph, pb).replace("class=\"img\"", "style=\"width:30mm\"")}</div>'

def is_mc(it): return "class='opts'" in it['q']

def ans_txt(it):
    a = str(it['ans'])
    return CIRC[int(a) - 1] if is_mc(it) and a.isdigit() and 1 <= int(a) <= 5 else a

def build(j):
    items = [D.P[n]['items'][j] for n in range(30)]
    qs = ''
    for n, it in enumerate(items, 1):
        q = one_line_math(fix_opts(it['q']))
        fig = fig30(7 if j == 1 else 10) if n == 30 else size_fig(it['qimg'])
        # ข้อที่ตัวเลือกอยู่ท้ายโจทย์ ให้รูปอยู่ก่อนตัวเลือก
        if fig and "<ul class='opts" in q:
            i = q.index("<ul class='opts"); body = q[:i] + f'<div class="fig">{fig}</div>' + q[i:]
        else:
            body = q + (f'<div class="fig">{fig}</div>' if fig else '')
        qs += f'<div class="q" data-n="{n}"><div class="n">{n}.</div><div class="b">{body}</div></div>'
    title = f'''<div class="title"><img src="assets/logo.png"><h1>แบบทดสอบเสมือนจริง แนวการประเมิน TEDET ประจำปี 2564</h1>
<h2>วิชาคณิตศาสตร์ ชั้นประถมศึกษาปีที่ 5</h2><div class="set">ข้อสอบเสมือน ชุดที่ {j}</div></div>
<div class="who"><div>ชื่อ-นามสกุล</div><div>โรงเรียน</div></div>'''
    note = '''<div class="note"><b>คำชี้แจง</b><ol>
<li>ข้อสอบคณิตศาสตร์ มีทั้งหมด 30 ข้อ</li>
<li>กรณีที่ข้อสอบเป็นแบบมีตัวเลือก ให้ตอบหมายเลขข้อที่ถูกต้องที่สุดเพียงข้อเดียว</li>
<li>กรณีที่ข้อสอบต้องคำนวณหาคำตอบ คำตอบที่ได้จะเป็นจำนวนที่ไม่เกิน 3 หลักเท่านั้น คือ หลักหน่วย หลักสิบ และหลักร้อย</li>
<li>เวลาในการทำข้อสอบคณิตศาสตร์ 90 นาที</li></ol></div>'''
    def rows(f):
        return ''.join(f(n, it) for n, it in enumerate(items, 1))
    sheet_row = lambda n, it: (f'<div class="row"><span class="k">{n}.</span>' +
        (f'<span class="mc">{"".join(CIRC)}</span>' if is_mc(it) else '<span class="bx"></span>') + '</div>')
    key_row = lambda n, it: f'<div class="row"><span class="k">{n}.</span><span class="a">{ans_txt(it)}</span><span class="s">{D.P[n-1]["topic"] if "topic" in D.P[n-1] else ""}</span></div>'
    sheet = f'<div class="sheet"><h3>กระดาษคำตอบ · ข้อสอบเสมือน ชุดที่ {j}</h3><div class="who"><div>ชื่อ-นามสกุล</div><div>โรงเรียน</div></div><div class="grid">{rows(sheet_row)}</div></div>'
    key = f'<div class="sheet"><h3>เฉลย · ข้อสอบเสมือน ชุดที่ {j}</h3><div class="grid">{rows(key_row)}</div></div>'
    js = """<script>
document.fonts.ready.then(()=>{
 const pool=document.getElementById('pool'),T=document.getElementById('tpl');let pg=0,cols=[],ci=0;
 const MINH=58*3.78;
 function newPage(first){pg++;const p=document.createElement('div');p.className='page';
   p.innerHTML=`<div class="hd">วิชาคณิตศาสตร์ ประถมศึกษาปีที่ 5 · ข้อสอบเสมือน ชุดที่ ${T.dataset.set}</div><div class="frame">${first?T.dataset.title:''}<div class="cols"><div class="col"></div><div class="col"></div></div></div><div class="ft">${pg}<small>Math by T'Yasmin</small></div>`;
   document.body.insertBefore(p,pool);cols=[...p.querySelectorAll('.col')];ci=0;
   if(first)cols[0].insertAdjacentHTML('beforeend',T.dataset.note);}
 pool.querySelectorAll('.math,table.tb,table.mt').forEach(el=>{const pw=el.parentElement.clientWidth,w=el.getBoundingClientRect().width;if(w>pw)el.style.zoom=(pw/w*0.97).toFixed(3);});
 newPage(true);
 const over=c=>c.scrollHeight>c.clientHeight+1;
 [...pool.querySelectorAll('.q')].forEach(q=>{
   q.style.minHeight=Math.max(MINH,0)+'px';
   for(;;){const c=cols[ci];c.appendChild(q);if(!over(c)||c.children.length===1)break;
     q.remove();if(ci===0)ci=1;else newPage(false);}
 });
 document.querySelectorAll('.col').forEach(c=>c.querySelectorAll('.q').forEach(q=>q.classList.add('grow')));
 ['sheet','key'].forEach(id=>{pg++;const p=document.createElement('div');p.className='page';
   p.innerHTML=`<div class="hd">วิชาคณิตศาสตร์ ประถมศึกษาปีที่ 5 · ข้อสอบเสมือน ชุดที่ ${T.dataset.set}</div><div class="frame">${document.getElementById(id).innerHTML}</div><div class="ft">${pg}<small>Math by T'Yasmin</small></div>`;
   document.body.insertBefore(p,pool);});
 pool.remove();document.body.dataset.pages=pg;document.body.dataset.done=1;});
</script>"""
    esc = lambda s: s.replace('&', '&amp;').replace('"', '&quot;')
    html = (f'<!doctype html><meta charset=utf-8><title>ข้อสอบเสมือน TEDET ป.5 2564 ชุดที่ {j}</title><style>{CSS}</style><body>'
            f'<div id="tpl" data-set="{j}" data-title="{esc(title)}" data-note="{esc(note)}"></div>'
            f'<template id="sheet">{sheet}</template><template id="key">{key}</template>'
            f'<div id="pool">{qs}</div>{js}</body>')
    open(f'exam_t5_{j}.html', 'w').write(html)

for j in (1, 2):
    build(j)
print('ok')
