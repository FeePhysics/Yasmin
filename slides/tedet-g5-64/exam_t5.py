# ข้อสอบเสมือน TEDET ป.5 2564 — จัดหน้าแบบกระดาษข้อสอบจริง (A4 แนวตั้ง 2 คอลัมน์)
# ชุดที่ 1 = Mock Test 1 ของทุกข้อ · ชุดที่ 2 = Mock Test 2 · หน้าท้าย: กระดาษคำตอบ + เฉลย
import re, sys, json
import mock_t5  # noqa: F401  (ใส่รูปประกอบให้ข้อเสมือนใน data_ted.P)
import data_ted as D

# ฟอนต์ TH Sarabun New (ฟอนต์แห่งชาติ SIPA) — ตัวเล็กกว่าฟอนต์ทั่วไป จึงขยายทุกขนาด × FS
FONT = ("@font-face{font-family:THSarabun;font-weight:400;src:url(ff/THSarabunNew-webfont.woff)}"
        "@font-face{font-family:THSarabun;font-weight:600 700;src:url(ff/THSarabunNew_bold-webfont.woff)}"
        # ตัวเลขในรูปประกอบใช้ Noto Sans Thai Looped (ตัวใหญ่ อ่านชัดในขนาดเล็ก)
        + ''.join(f"@font-face{{font-family:Looped;font-weight:{w};src:url(ff/noto-sans-thai-looped-{s}-{w}-normal.woff2)}}" for w in (400, 600, 700) for s in ('thai', 'latin')))
FS = 1.04
CSS = FONT + """
@page{size:210mm 297mm;margin:0}
*{box-sizing:border-box}
body{margin:0;font-family:THSarabun,sans-serif;font-size:12.5pt;color:#1b1b1b;background:#fff;line-height:1.55;font-variant-numeric:tabular-nums lining-nums}
#pool{position:absolute;left:-9999px;top:0;width:80mm}
.page{width:210mm;height:297mm;position:relative;page-break-after:always;overflow:hidden}
.page .hd{position:absolute;left:12mm;right:12mm;top:4.5mm;font-size:9pt;color:#444;display:flex;justify-content:space-between}
.page .frame{position:absolute;left:12mm;right:12mm;top:11mm;bottom:16mm;border:.35mm solid #222;border-radius:2mm;display:flex;flex-direction:column;padding:4mm 4mm 3mm}
.page .ft{position:absolute;left:0;right:0;bottom:5.5mm;text-align:center;font-size:10.5pt;line-height:1.25;font-weight:600}
.page .ft small{display:block;font-size:7.5pt;color:#777;letter-spacing:.4mm;font-weight:400}
.title{text-align:center;margin-bottom:3mm;line-height:1.45}
.title img{height:17mm}
.title h1{font-size:17pt;margin:1mm 0 0;font-weight:700}
.title .msg{display:inline-block;margin:1mm 0 1.5mm;padding:.6mm 5mm;border:.3mm dashed #555;border-radius:4mm;font-size:12pt;color:#333}
.title h2{font-size:13pt;margin:0;font-weight:600}
.title .set{display:inline-block;margin-top:1.5mm;background:#222;color:#fff;border-radius:5mm;padding:.3mm 6mm;font-weight:700;font-size:11.5pt}
.who{display:flex;border:.35mm solid #222;border-radius:1.5mm;margin:0 0 3mm;overflow:hidden}
.who div{flex:1;padding:1.5mm 3mm;font-size:11.5pt;color:#333}.who div+div{border-left:.35mm solid #222;flex:.8}
.cols{flex:1;min-height:0;display:flex;gap:0}
.col{flex:1;min-width:0;display:flex;flex-direction:column;padding:0 4.5mm;overflow:hidden}
.col+.col{border-left:.3mm solid #222}
.note{border:.35mm solid #222;border-radius:2mm;padding:2mm 3.5mm;font-size:10pt;line-height:1.55;margin:1mm 0 4mm;background:#f5f5f5}
.note b{font-size:11pt}.note ol{margin:.5mm 0 0;padding-left:4.5mm}
.q{flex:0 0 auto;display:flex;gap:2.2mm;padding:1.5mm 0 3mm;border-bottom:.25mm dotted #b5b5b5}
.q:last-child{border-bottom:0}
.q.grow{flex-grow:1}
.q .n{flex:0 0 7.5mm;height:7.5mm;margin-top:.6mm;border:.4mm solid #222;border-radius:1.8mm;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:11.5pt;line-height:1}
.q .b{flex:1;min-width:0}
.num{font-weight:600;white-space:nowrap}
.q .fig{text-align:center;margin:2.5mm 0 1.5mm}
.q .fig svg text{font-family:THSarabun,sans-serif !important;font-weight:600}
.q .fig svg,.q .fig img{filter:grayscale(1) contrast(1.05);max-width:100%;height:auto}
.fr{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;line-height:1.1;font-size:.92em;margin:0 .8mm}
.fr i{font-style:normal;padding:0 .9mm;font-weight:600}.fr i:first-child{border-bottom:.35mm solid #1b1b1b;padding-bottom:.2mm}
.nw,.math.one{white-space:nowrap}
.math{display:table;margin:2.5mm auto;border:.35mm solid #222;border-radius:3mm;padding:1.2mm 3mm;text-align:center;font-size:13pt;word-spacing:.6mm;background:#f5f5f5}
table.tb{border-collapse:collapse;margin:2.5mm auto;font-size:11pt;line-height:1.35}
table.tb th,table.tb td{border:.3mm solid #222;padding:1mm 1.2mm;text-align:center;font-weight:400}
table.tb th{background:#e8e8e8;font-weight:600}
table.mt{border-collapse:separate;border-spacing:1.3mm;margin:2.5mm auto;font-size:13.5pt}
table.mt td{width:7mm;height:7.5mm;text-align:center;padding:0;font-weight:600}
table.mt td.fill{border:.4mm solid #222;border-radius:1mm;font-size:0}
ul.opts{list-style:none;padding:0;margin:2mm 0 0;display:grid;gap:1.5mm 3mm}
ul.opts li{display:flex;align-items:flex-start;gap:1.5mm;line-height:1.45}
ul.opts li .c{flex:0 0 auto;font-size:14pt;line-height:1}
ul.opts.c1{grid-template-columns:1fr}ul.opts.c2{grid-template-columns:1fr 1fr}ul.opts.c3{grid-template-columns:repeat(3,1fr)}
/* กระดาษคำตอบ / เฉลย */
.sheet{flex:1;display:flex;flex-direction:column}
.sheet h3{text-align:center;font-size:15pt;margin:1mm 0 3mm}
.grid{display:grid;grid-template-columns:1fr 1fr;grid-auto-flow:column;grid-template-rows:repeat(15,1fr);gap:0 10mm;flex:1}
.row{display:flex;align-items:center;gap:3.5mm;border-bottom:.25mm dotted #aaa;padding:1mm 0}
.row .k{flex:0 0 8mm;height:8mm;border:.4mm solid #222;border-radius:1.8mm;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:11pt}
.row .bx{width:36mm;height:9mm;border:.35mm solid #222;border-radius:1.5mm}
.row .mc{display:flex;gap:3mm;font-size:16pt}
.row .a{font-weight:700;font-size:15pt;min-width:12mm}
.row .s{font-size:9.5pt;color:#444}
"""

CSS = re.sub(r"font-size:([\d.]+)pt", lambda m: f"font-size:{float(m.group(1)) * FS:.1f}pt", CSS)

CIRC = '①②③④⑤'

def plain(s): return re.sub('<[^>]+>', '', s)

def fix_opts(q):
    def rep(m):
        items = re.findall(r'<li>(.*?)</li>', m.group(1), re.S)
        L = max(len(plain(i)) for i in items)
        c = 'c3' if L <= 9 else 'c2' if L <= 16 else 'c1'
        li = lambda i: f'<li><span class="c">{i[0]}</span><span>{i[1:].strip()}</span></li>' if i and i[0] in CIRC else f'<li>{i}</li>'
        return f"<ul class='opts {c}'>" + ''.join(li(i) for i in items) + '</ul>'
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

def numfmt(q):
    # ตัวเลขในโจทย์: ตัวหนาเล็กน้อย ไม่ตัดบรรทัด · เว้นวรรคเครื่องหมายให้เท่ากัน
    parts = re.split(r'(<[^>]+>)', q); out = []
    for t in parts:
        if t.startswith('<'): out.append(t); continue
        t = re.sub(r'\s*([×÷=<>+−])\s*(?=[\d(□A-Za-z<])', lambda m: f'\u00a0{m.group(1)} ', t) if re.search(r'\d\s*[×÷=+−]', t) else t
        t = re.sub(r'(?<![\w.])(\d[\d,]*(?:\.[\d□]+)?)', r'<span class="num">\1</span>', t)
        out.append(t)
    return ''.join(out)

def one_line_math(q):
    return re.sub(r"<div class='math'>(.*?)</div>", lambda m: f"<div class='math{' one' if len(plain(m.group(1))) < 45 else ''}'>{m.group(1)}</div>", q, flags=re.S)

def fig30(cols):
    import figs_ted as fg
    g = size_fig(fg.number_grid(cols, 3))
    pb, pw, ph = mock_t5.tpieces()
    return g + f'<div style="margin-top:2mm">{fg.svg(pw, ph, pb).replace("class=\"img\"", "style=\"width:40mm\"")}</div>'

def fig10(sq, W, h):
    # สี่เหลี่ยมจัตุรัส + ผืนผ้า วาดใหม่ให้ตัวเลขใหญ่ อ่านง่าย ไม่ทับเส้น
    u = 15; x0, yb = 70, 30 + h * u; K = '#222'
    b = f'<rect x="{x0}" y="{yb - sq * u}" width="{sq * u}" height="{sq * u}" fill="#fff" stroke="{K}" stroke-width="3"/>'
    b += f'<rect x="{x0 + sq * u}" y="{yb - h * u}" width="{(W - sq) * u}" height="{h * u}" fill="#fff" stroke="{K}" stroke-width="3"/>'
    T = lambda x, y, t, a='middle': f'<text x="{x}" y="{y}" font-size="24" font-weight="700" text-anchor="{a}" fill="{K}">{t}</text>'
    # ด้านของจัตุรัส (ซ้าย)
    xl = x0 - 14
    b += f'<line x1="{xl}" y1="{yb - sq * u}" x2="{xl}" y2="{yb}" stroke="{K}" stroke-width="1.8"/>'
    b += ''.join(f'<line x1="{xl - 6}" y1="{y}" x2="{xl + 6}" y2="{y}" stroke="{K}" stroke-width="1.8"/>' for y in (yb - sq * u, yb))
    b += T(xl - 10, yb - sq * u / 2 + 8, f'{sq} ซม.', 'end')
    # ความกว้างรวม (ล่าง)
    yd = yb + 18
    b += f'<line x1="{x0}" y1="{yd}" x2="{x0 + W * u}" y2="{yd}" stroke="{K}" stroke-width="1.8"/>'
    b += ''.join(f'<line x1="{x}" y1="{yd - 6}" x2="{x}" y2="{yd + 6}" stroke="{K}" stroke-width="1.8"/>' for x in (x0, x0 + W * u))
    b += T(x0 + W * u / 2, yd + 32, f'{W} ซม.')
    w = x0 + W * u + 20
    return f'<svg style="width:{min(72, (w + 50) / 5.2):.0f}mm" viewBox="-50 0 {w + 50} {yd + 44}" xmlns="http://www.w3.org/2000/svg">{b}</svg>'

def is_mc(it): return "class='opts'" in it['q']

def ans_txt(it):
    a = str(it['ans'])
    return CIRC[int(a) - 1] if is_mc(it) and a.isdigit() and 1 <= int(a) <= 5 else a

def build(j, N=30, pages=('sheet', 'key'), out=None):
    items = [D.P[n]['items'][j] for n in range(N)]
    qs = ''
    for n, it in enumerate(items, 1):
        q = numfmt(one_line_math(fix_opts(it['q'])))
        fig = fig30(7 if j == 1 else 10) if n == 30 else fig10(*((8, 14, 9) if j == 1 else (10, 17, 11))) if n == 10 else size_fig(it['qimg'])
        # ข้อที่ตัวเลือกอยู่ท้ายโจทย์ ให้รูปอยู่ก่อนตัวเลือก
        if fig and "<ul class='opts" in q:
            i = q.index("<ul class='opts"); body = q[:i] + f'<div class="fig">{fig}</div>' + q[i:]
        else:
            body = q + (f'<div class="fig">{fig}</div>' if fig else '')
        qs += f'<div class="q" data-n="{n}"><div class="n">{n}</div><div class="b">{body}</div></div>'
    title = f'''<div class="title"><h1>ข้อสอบเสมือนเพื่อทดสอบความเข้าใจ</h1><div class="msg">✏️ ข้อสอบชุดนี้ให้หนู ๆ ทำเองไม่ถามผู้ปกครอง เพื่อทบทวนความเข้าใจน๊า</div>
<h2>วิชาคณิตศาสตร์ ชั้นประถมศึกษาปีที่ 5</h2><div class="set">ข้อสอบเสมือน ชุดที่ {j}</div></div>
<div class="who"><div>ชื่อ-นามสกุล</div><div>โรงเรียน</div></div>'''
    note = f'''<div class="note"><b>คำชี้แจง</b><ol>
<li>ข้อสอบคณิตศาสตร์ มีทั้งหมด {N} ข้อ</li>
<li>กรณีที่ข้อสอบเป็นแบบมีตัวเลือก ให้ตอบหมายเลขข้อที่ถูกต้องที่สุดเพียงข้อเดียว</li>
<li>กรณีที่ข้อสอบต้องคำนวณหาคำตอบ คำตอบที่ได้จะเป็นจำนวนที่ไม่เกิน 3 หลักเท่านั้น คือ หลักหน่วย หลักสิบ และหลักร้อย</li>
<li>เวลาในการทำข้อสอบคณิตศาสตร์ {N * 3} นาที</li></ol></div>'''
    def rows(f):
        return ''.join(f(n, it) for n, it in enumerate(items, 1))
    sheet_row = lambda n, it: (f'<div class="row"><span class="k">{n}</span>' +
        (f'<span class="mc">{"".join(CIRC)}</span>' if is_mc(it) else '<span class="bx"></span>') + '</div>')
    key_row = lambda n, it: f'<div class="row"><span class="k">{n}</span><span class="a">{ans_txt(it)}</span><span class="s">{D.P[n-1]["topic"] if "topic" in D.P[n-1] else ""}</span></div>'
    sheet = f'<div class="sheet"><h3>กระดาษคำตอบ · ข้อสอบเสมือน ชุดที่ {j}</h3><div class="who"><div>ชื่อ-นามสกุล</div><div>โรงเรียน</div></div><div class="grid" style="grid-template-rows:repeat({(N + 1) // 2},1fr)">{rows(sheet_row)}</div></div>'
    key = f'<div class="sheet"><h3>เฉลย · ข้อสอบเสมือน ชุดที่ {j}</h3><div class="grid" style="grid-template-rows:repeat({(N + 1) // 2},1fr)">{rows(key_row)}</div></div>'
    js = """<script>
document.fonts.ready.then(()=>{
 const pool=document.getElementById('pool'),T=document.getElementById('tpl');let pg=0,cols=[],ci=0;
 const MINH=52*3.78;
 function newPage(first){pg++;const p=document.createElement('div');p.className='page';
   p.innerHTML=`<div class="hd"><span>วิชาคณิตศาสตร์ ประถมศึกษาปีที่ 5</span><span>ข้อสอบเสมือน ชุดที่ ${T.dataset.set}</span></div><div class="frame">${first?T.dataset.title:''}<div class="cols"><div class="col"></div><div class="col"></div></div></div><div class="ft">${pg}<small>Math by T'Yasmin</small></div>`;
   document.body.insertBefore(p,pool);cols=[...p.querySelectorAll('.col')];ci=0;
   if(first)cols[0].insertAdjacentHTML('beforeend',T.dataset.note);}
 pool.querySelectorAll('.math,table.tb,table.mt').forEach(el=>{const pw=el.parentElement.clientWidth,w=el.getBoundingClientRect().width;if(w>pw)el.style.zoom=(pw/w*0.97).toFixed(3);});
 newPage(true);
 const over=c=>c.scrollHeight>c.clientHeight+1;
 // หน้าละ 5 ข้อ: หน้าแรก (มีคำชี้แจง) ซ้าย 2 ขวา 3 · หน้าถัดไป ซ้าย 3 ขวา 2
 const QS=[...pool.querySelectorAll('.q')];let bad=[];
 for(let k=0;k<QS.length;k+=5){if(k)newPage(false);const g=QS.slice(k,k+5),sp=k?3:2;
   const tries=k?[3,2,4,1]:[2,1,3];let ok=false;
   for(const t of tries){g.forEach((q,i)=>cols[i<t?0:1].appendChild(q));if(!cols.some(over)){ok=true;break;}}
   if(!ok){g.forEach((q,i)=>cols[i<sp?0:1].appendChild(q));bad.push(pg);}}
 document.body.dataset.over=bad.join(',');
 document.querySelectorAll('.col').forEach(c=>c.querySelectorAll('.q').forEach(q=>q.classList.add('grow')));
 JSON.parse(T.dataset.pages).forEach(id=>{pg++;const p=document.createElement('div');p.className='page';
   p.innerHTML=`<div class="hd"><span>วิชาคณิตศาสตร์ ประถมศึกษาปีที่ 5</span><span>ข้อสอบเสมือน ชุดที่ ${T.dataset.set}</span></div><div class="frame">${document.getElementById(id).innerHTML}</div><div class="ft">${pg}<small>Math by T'Yasmin</small></div>`;
   document.body.insertBefore(p,pool);});
 pool.remove();document.body.dataset.pages=pg;document.body.dataset.done=1;});
</script>"""
    esc = lambda s: s.replace('&', '&amp;').replace('"', '&quot;')
    html = (f'<!doctype html><meta charset=utf-8><title>ข้อสอบเสมือน TEDET ป.5 2564 ชุดที่ {j}</title><style>{CSS}</style><body>'
            f'<div id="tpl" data-pages="{esc(json.dumps(list(pages)))}" data-set="{j}" data-title="{esc(title)}" data-note="{esc(note)}"></div>'
            f'<template id="sheet">{sheet}</template><template id="key">{key}</template>'
            f'<div id="pool">{qs}</div>{js}</body>')
    open(out or f'exam_t5_{j}.html', 'w').write(html)

if __name__ == '__main__':
    for j in (1, 2):
        build(j)
    build(1, 15, ('sheet',), 'exam_t5_1_15.html')
if __name__ == '__main__':
    print('ok')
