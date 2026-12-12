# สไลด์ TEDET ป.5 2564 แบบ "เน้นภาพ + สัญลักษณ์"
# ต่อข้อ 8 หน้า: ข้อจริง → วิธีคิด 1/3 → 2/3 → 3/3 → Mock 1 → เฉลย → Mock 2 → เฉลย
# ใช้ CSS/ฟอนต์/สี/หน้าปก/เหรียญคำตอบ ชุดเดิมจาก build_t6.py
import re, html, sys
sys.path.insert(0, '.')
SRC = open('build_ted.py').read()
head = SRC[:SRC.index('slides=[]')]
exec(head)                                   # css, medal, CHECK, deco, bind, fsize, ALL ...
cv1 = re.search(r"^cv1 = (.*)$", SRC, re.M).group(1); cv1 = eval(cv1)
cover = eval(re.search(r"^cover = (.*)$", SRC, re.M).group(1))
cover = cover.replace('ข้อจริง → เฉลย → Mock Test 1 → เฉลย → Mock Test 2 → เฉลย', 'ข้อจริง → วิธีคิดด้วยภาพ 3 หน้า → Mock Test 1 → เฉลย → Mock Test 2 → เฉลย')
cv1 = cv1.replace('ข้อจริง 30 ข้อ · Mock Test 60 ข้อ · เฉลยด้วยภาพทุกข้อ', 'ข้อจริง 30 ข้อ · วิธีคิดด้วยภาพ 90 หน้า · Mock Test 60 ข้อ')
import think_t5 as TK
import mock_t5  # รูปประกอบโจทย์ข้อเสมือน (แก้ข้อมูลใน data_ted.P)
from think_t5 import tl, row, col, pill

css += r"""
/* ---------- หน้าวิธีคิด ---------- */
.sl.t .bar h1{font-size:23pt}
.tbody{flex:1;min-height:0;display:flex;gap:5mm}
.stg{flex:1;min-width:0;min-height:0;background:#fff;border:1.6px solid #DAE2F5;border-radius:7mm;box-shadow:0 1.4mm 0 #DCE6FA;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:5mm 7mm;position:relative;font-size:22pt;font-weight:600;color:#2A2D6E;overflow:hidden}
.side{flex:0 0 56mm;display:flex;flex-direction:column;justify-content:flex-end;align-items:center}
.side .medal{width:54mm}
.caps{display:flex;gap:4mm;justify-content:center;flex-wrap:wrap;flex:0 0 auto}
.cap{background:linear-gradient(90deg,#EAF0FD,#FDEFF5);border:1.4px solid #AFC8F5;border-radius:8mm;padding:1.6mm 7mm;font-size:18pt;font-weight:700;color:#2A2D6E}
.cap:before{content:"💡 ";}
.row{display:flex;align-items:center;justify-content:center;gap:3mm;flex-wrap:nowrap}
.col{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3mm}
.tl{display:inline-flex;flex-direction:column;align-items:center;justify-content:center;min-width:17mm;height:17mm;padding:0 3.5mm;border-radius:4mm;font-weight:700;font-size:27pt;color:#fff;background:#4F8FE0;box-shadow:0 1.2mm 0 rgba(42,45,110,.18);line-height:1;white-space:nowrap}
.tl small{font-size:11pt;font-weight:600;margin-top:1mm}
.tl:has(.fr){flex-direction:row;height:auto;min-height:17mm;padding:1.5mm 4mm}.tl.lg:has(.fr){min-height:24mm}
.tl.n{background:#3B3F9E}.tl.p{background:#E98AB2}.tl.v{background:#9A6AD0}.tl.l{background:#DCE6FA;color:#2A2D6E}
.tl.pl{background:#FCE3EE;color:#5A2A44}.tl.w{background:#fff;color:#2A2D6E;border:.7mm solid #AFC8F5}.tl.g{background:#E9E9F0;color:#8A8AA0;box-shadow:none}.tl.r{background:#D9534F}
.tl.ye{background:#F4C95D;color:#2A2D6E}.tl.re{background:#E06C5A}.tl.bu{background:#7FB2F0;color:#2A2D6E}
.tl.sm{min-width:11mm;height:11mm;font-size:17pt;border-radius:3mm;padding:0 2.4mm}
.tl.lg{min-width:24mm;height:24mm;font-size:38pt;border-radius:5mm}
.tl .fr{font-size:.7em}
.row.lg .tl{min-width:21mm;height:21mm;font-size:34pt}
.op{font-size:28pt;font-weight:700;color:#3B3F9E;padding:0 .5mm}
.arr{display:inline-flex;flex-direction:column;align-items:center;font-size:28pt;font-weight:700;color:#9A6AD0;line-height:1}
.arr small{font-size:14pt;color:#C9608E;margin-bottom:.6mm;white-space:nowrap}
.pill{display:inline-block;border-radius:8mm;padding:1.4mm 6mm;font-weight:700;font-size:19pt;background:#3B3F9E;color:#fff;box-shadow:0 1mm 0 rgba(42,45,110,.18);white-space:nowrap}
.pill.p{background:#E98AB2}.pill.v{background:#9A6AD0}.pill.l{background:#EAF0FD;color:#2A2D6E;box-shadow:none;border:1.4px solid #AFC8F5}
.pill.pk{background:#FDEFF5;color:#5A2A44;border:1.4px solid #E98AB2;box-shadow:none}
.eqb{font-size:29pt;font-weight:700;color:#2A2D6E;white-space:nowrap}.eqb mark{background:#3B3F9E;color:#fff;border-radius:3mm;padding:0 3mm}
.eqb.sm{font-size:22pt}
.lbl{font-size:16pt;color:#4B4F8A;font-weight:700;text-align:center}
.bx{display:flex;flex-direction:column;align-items:center;gap:3mm;background:#EEF3FE;border:1.4px solid #AFC8F5;border-radius:6mm;padding:4mm 6mm}
.bx.pk{background:#FDEFF5;border-color:#E98AB2}.bx.bl{background:#EEF3FE}.bx.cr{background:#FBF5EA;border-color:#F3E3C3}
.fig{display:flex;align-items:center;justify-content:center;min-width:0}
.fig svg,.fig img{height:var(--h,70mm);width:auto;max-width:100%;display:block;object-fit:contain}
.ck{position:relative;display:flex;flex-direction:column;align-items:center;gap:1mm;border-radius:5mm;padding:2.5mm 4mm 2mm;border:1.6px solid #AFC8F5;background:#EEF3FE;min-width:30mm}
.ck b{font-size:19pt;white-space:nowrap}.ck span{font-size:13pt;color:#4B4F8A;white-space:nowrap}
.ck i{font-style:normal;font-weight:700;font-size:22pt;width:10mm;height:10mm;border-radius:50%;display:flex;align-items:center;justify-content:center;color:#fff;background:#4F8FE0}
.ck.ng{background:#FDEFF5;border-color:#D9534F}.ck.ng i{background:#D9534F}
.seg{width:205mm;display:flex;flex-direction:column;align-items:stretch;gap:1.5mm}
.sgr{display:flex;height:18mm;border-radius:4mm;overflow:hidden;border:.7mm solid #3B3F9E}
.sg{display:flex;align-items:center;justify-content:center;font-weight:700;font-size:20pt;color:#fff;background:#4F8FE0;border-right:.6mm solid #fff;white-space:nowrap;min-width:12mm}
.sg:last-child{border-right:none}
.sg.p{background:#E98AB2}.sg.v{background:#9A6AD0}.sg.n{background:#3B3F9E}.sg.g{background:#CFCFDB;color:#2A2D6E}.sg.w{background:#fff;color:#2A2D6E}.sg.ye{background:#F4C95D;color:#2A2D6E}.sg.re{background:#E06C5A}.sg.bu{background:#7FB2F0;color:#2A2D6E}.sg.l{background:#DCE6FA;color:#2A2D6E}
.sgt{text-align:center;font-weight:700;font-size:18pt;color:#3B3F9E;border-top:.6mm solid #3B3F9E;padding-top:1mm;margin:0 2mm}
table.tg{border-collapse:separate;border-spacing:0;font-size:19pt;font-weight:700;border-radius:4mm;overflow:hidden;border:1.4px solid #AFC8F5}
table.tg th{background:#3B3F9E;color:#fff;padding:1.4mm 6mm;font-size:16pt}
table.tg td{padding:1.2mm 6mm;text-align:center;border-top:1px solid #DAE2F5;background:#fff}
table.tg tr:nth-child(odd) td{background:#F5F8FE}
/*big md*/.prob.below .pimg:has(.opt6){width:100%}.opt6{display:grid;grid-template-columns:repeat(5,1fr);gap:1mm 4mm;width:100%}.opt6 div{display:flex;flex-direction:column;align-items:center;gap:0}.opt6 b{font-size:18pt;color:#6B3FA0}.opt6 svg.img{height:52mm !important;width:auto !important;max-width:100%}
.prob .pimg .md img.crop{height:64mm !important;max-height:64mm !important}
table.ck4 td:nth-child(3){color:#3B3F9E}.okk{color:#fff;background:#4F8FE0;border-radius:50%;display:inline-flex;width:9mm;height:9mm;align-items:center;justify-content:center}.ngg{color:#fff;background:#D9534F;border-radius:50%;display:inline-flex;width:9mm;height:9mm;align-items:center;justify-content:center}
table.tg td.h{background:#FCE3EE !important;color:#C9608E}

.sti{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:5mm;max-width:100%}
/* ---------- ลองทำเอง / เฉลย Mock ---------- */
.mks{flex:1;min-height:0;display:flex;flex-direction:column;gap:5mm}
.mk{flex:1;min-height:0;display:flex;gap:5mm;align-items:stretch;background:#fff;border:1.6px solid #E6D9F7;border-radius:6mm;box-shadow:0 1.3mm 0 #E6D9F7;padding:4mm 6mm;position:relative;overflow:hidden}
.mk .mn{flex:0 0 12mm;height:12mm;border-radius:50%;background:#9A6AD0;color:#fff;font-weight:700;font-size:19pt;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 1mm #F1E9FB}
.mk .mq{flex:1;min-width:0;font-size:var(--fs,21pt);font-weight:600;line-height:1.5;color:#2A2D6E;display:flex;flex-direction:column;justify-content:center}
.mk .mq ul.opts{display:flex;flex-wrap:wrap;gap:1mm 5mm;list-style:none;margin:1mm 0 0;padding:0;font-size:.85em}
.mk .mq ul.opts li{background:#F3EEFB;border-radius:3mm;padding:0 3mm}
.mk .mq .math{margin-top:1mm}
.mk .mq .tb{font-size:.8em;margin:1mm 0}
.mk .mh{flex:0 0 auto;max-width:42%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2mm;background:#FCF8FE;border-radius:5mm;padding:2mm 4mm;border:1.4px dashed #DCC8F2}
.mk .mh:before{content:"คำใบ้";font-size:12pt;font-weight:700;color:#9A6AD0}
.mk .mh .row{flex-wrap:wrap}
.mk .mh img{max-height:44mm;max-width:100%;width:auto;height:auto}.mk .mh svg{width:72mm;max-height:44mm;height:auto}
.mk .ma{position:absolute;right:6mm;bottom:3mm;display:flex;align-items:center;gap:2mm;font-size:13pt;font-weight:700;color:#6B3FA0}
.mk .ma span{display:inline-block;width:40mm;height:9mm;border:1.6px solid #9A6AD0;border-radius:3mm;background:#fff}
.mk.has-a .mq{padding-bottom:9mm}
.mk .mv{flex:0 0 auto;width:38%;display:flex;align-items:center;justify-content:center;background:#FCF8FE;border-radius:5mm;padding:2mm}
.mk .mv svg,.mk .mv img{width:100%;height:100%;display:block;object-fit:contain}.mk .mv>*{max-height:100%}
.mk .mv .vstack svg{max-height:34mm}.mk .mv .chips{font-size:17pt}.mk .mv table.tg{font-size:14pt}.mk .mv table.tg th{font-size:13pt;padding:.6mm 3mm}.mk .mv table.tg td{padding:.3mm 3mm}
.mk .ms{flex:1;min-width:0;display:flex;flex-direction:column;justify-content:center;gap:2mm;font-size:var(--fs,19pt);font-weight:600;color:#2A2D6E;line-height:1.4}
.mk .ms div{background:#F5F8FE;border-radius:3mm;padding:.8mm 3mm}
.mk .ms div:last-child{background:#FDEFF5}
.mk .ms mark{background:#FCE3EE;border:1px solid #E98AB2;border-radius:2mm;padding:0 1.5mm}
.ans .hint{margin-right:auto;display:flex;align-items:center;gap:3mm;background:#FCF8FE;border:1.4px dashed #DCC8F2;border-radius:5mm;padding:1.2mm 4mm;zoom:.8;max-width:150mm}
.ans .hint:before{content:"💡 คำใบ้";font-size:15pt;font-weight:700;color:#9A6AD0;white-space:nowrap}
.ans .hint .col{flex-direction:row}.ans .hint svg,.ans .hint img{height:18mm;width:auto}
.sl.q.mock .prob .pimg svg.img{height:78mm !important;width:auto;max-width:100%}
.sl.q.mock .prob.below .pimg svg.img{height:60mm !important}
.sl.a2.one .mk{flex:1;padding:6mm 7mm;gap:7mm}
.sl.a2.one .mk .mv{width:46%}
.sl.a2.one .mk.wide{flex-direction:column}.sl.a2.one .mk.wide .mv{width:auto;flex:0 1 auto;height:62mm;min-height:0}.sl.a2.one .mk.wide .ms{flex:1 1 auto}
.sl.a2.one .mk .ms{gap:3mm}.sl.a2.one .mk .ms div{padding:1.6mm 4mm;border-radius:4mm}
.mk .mr{flex:0 0 36mm;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1mm}
.mk .mr small{font-size:13pt;font-weight:700;color:#6B3FA0}
.mk .mr b{min-width:30mm;text-align:center;font-size:30pt;font-weight:700;color:#fff;background:linear-gradient(160deg,#B58FE0,#6B3FA0);border-radius:6mm;padding:1mm 4mm;box-shadow:0 1.2mm 0 #4E2C78}
"""

BELOW = {25, 29}
slides = [cv1, cover]
total = 2 + 30 * 8
n = 2
FT = lambda n: f'<div class="ft"><span>สไลด์ {n} / {total}</span><span class="brand">Math by T’Yasmin</span></div>'
def bar(no, h1, sub, tag, kind='real'):
    return f'<div class="bar"><span class="no">{no}</span><div><h1>{h1}</h1><span class="sub">{sub}</span></div><span class="tag">{tag}</span></div>'
PAL = {'#4F8FE0': '#5E6E2B', '#3B3F9E': '#3F4F1E', '#DCE6FA': '#E6E9D2', '#E98AB2': '#E2B42A', '#FCE3EE': '#FBEFC2', '#9A6AD0': '#A88418',
       '#6B3FA0': '#7A5C0E', '#FBF5EA': '#FAF5E6', '#2A2D6E': '#2E3A12', '#AFC8F5': '#B8C27E', '#DAE2F5': '#DCDDC4', '#7FB2F0': '#8A9A48',
       '#C3A3E8': '#D4B13C', '#B58FE0': '#C9A43A', '#F1E9FB': '#F7EED0', '#E6D9F7': '#EFE2AE', '#DCC8F2': '#EAD58C', '#FCF8FE': '#FFFBEF',
       '#EEF3FE': '#F1F3E4', '#FDEFF5': '#FCF4D9', '#EAF0FD': '#EEF0DD', '#F5F8FE': '#F6F7EC', '#F3EEFB': '#F3F1E2', '#4B4F8A': '#4A5426',
       '#C9608E': '#B8901A', '#F7A8C8': '#F2C230', '#E4EAFA': '#E6E9D2', '#5A2A44': '#4A3A10', '#4E2C78': '#5C4508', '#EEE4FA': '#F3E8BE',
       '#6C7FD8': '#6F7F35', '#F8BBD5': '#F6D66A', '#FAD1E3': '#F9E49A', '#A47CD8': '#B8962A', '#E2EBFC': '#E4E8CC', '#C9D8F5': '#D9DDBC',
       '#F4C95D': '#F4C95D'}
_PRE = re.compile('|'.join(re.escape(k) for k in PAL), re.I)
def recolor(s):
    s = _PRE.sub(lambda m: PAL[m.group(0).upper()], s)
    return s.replace('rgba(42,45,110', 'rgba(46,58,18').replace('rgba(59,63,158', 'rgba(63,79,30').replace('rgba(107,63,160', 'rgba(168,132,24')
def aspect(s):
    mm = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s)
    return float(mm.group(1)) / float(mm.group(2)) if mm else 1
def plain(s): return re.sub('<[^>]+>', '', s)
for no in range(1, 31):
    p = ALL[no]; it = p['items'][0]; topic = html.escape(p['topic'])
    # 1) ข้อจริง
    n += 1
    img = f'<div class="pimg">{it["qimg"]}</div>' if it['qimg'] else ''
    below = ' below' if (no in BELOW and it['qimg']) else ''
    fs = it['fs'] and int(it['fs'].replace('pt', '')) or fsize(it['q'])
    slides.append(f'<section class="sl q real">{bar(no, f"ข้อ {no} · ข้อจริง", topic, "ข้อจริง · TEDET 2564")}<div class="prob{below}" data-fs="{fs}" style="--fs:{fs}pt"><div class="ptxt">{bind(it["q"])}</div>{img}</div><div class="work"><span>วิธีคิด</span></div><div class="ans">ตอบ<span class="box"></span></div>{FT(n)}</section>')
    # 2-4) วิธีคิด
    pages = TK.TH.get(no) or [('(ร่าง)', '', [])] * 3; assert len(pages) == 3, no
    for k, (title, body, caps) in enumerate(pages, 1):
        n += 1
        cp = ''.join(f'<span class="cap">{c}</span>' for c in caps)
        side = f'<div class="side"><div class="medal">{medal(it["ans"], "real")}</div></div>' if k == 3 else ''
        slides.append(f'<section class="sl t real">{bar(no, title, f"ข้อ {no} · {topic}", f"วิธีคิด {k}/3")}<div class="tbody"><div class="stg"><div class="sti">{body}</div></div>{side}</div><div class="caps">{cp}</div>{FT(n)}</section>')
    # 5-8) Mock 1 → เฉลย → Mock 2 → เฉลย (ข้อละ 1 สไลด์)
    for j in (1, 2):
        m = p['items'][j]; n += 1
        hint = TK.HINT.get(no, ('', ''))[j - 1]
        qi = m['qimg']; pim = f'<div class="pimg">{qi}</div>' if qi else ''
        bl = ' below' if qi and ('opt6' in qi or aspect(qi) > 2.4) else ''
        fs = m['fs'] and int(m['fs'].replace('pt', '')) or fsize(m['q'])
        hb = f'<div class="hint">{hint}</div>' if hint else ''
        slides.append(f'<section class="sl q mock">{bar(no, f"ข้อ {no} · Mock Test {j}", topic, "Mock Test " + str(j))}<div class="prob{bl}" data-fs="{fs}" style="--fs:{fs}pt"><div class="ptxt">{bind(m["q"])}</div>{pim}</div><div class="work"><span>วิธีคิด</span></div><div class="ans">{hb}ตอบ<span class="box"></span></div>{FT(n)}</section>')
        n += 1
        stp = ''.join(f'<div>{s}</div>' for s in m['steps'])
        vv = TK.MV.get(no, (None, None))[j - 1] or m['aimg']
        vis = f'<div class="mv">{vv}</div>' if vv else ''
        wide = ' wide' if vv and '<svg' in vv and aspect(vv) > 1.7 else ''
        slides.append(f'<section class="sl a2 mock one">{deco()}{bar(no, f"ข้อ {no} · เฉลย Mock Test {j}", topic, CHECK + "เฉลย Mock " + str(j))}<div class="tbody"><div class="mk{wide}">{vis}<div class="ms" data-fs="22">{stp}</div></div><div class="side"><div class="medal">{medal(m["ans"], "mock")}</div></div></div>{FT(n)}</section>')
assert n == total, (n, total)
js = """<script>
document.fonts.ready.then(()=>{
 const MIN=36*3.78;
 document.querySelectorAll('.math').forEach(m=>{let f=parseFloat(getComputedStyle(m).fontSize);while(m.scrollWidth>m.clientWidth+1&&f>12){f-=1;m.style.fontSize=f+'px';}});
 document.querySelectorAll('.sl.q .prob').forEach(p=>{const s=p.closest('.sl'),w=s.querySelector('.work');let fs=parseFloat(p.dataset.fs);while(w.clientHeight<MIN&&fs>12){fs-=1;p.style.setProperty('--fs',fs+'pt');}p.dataset.final=fs;});
 const fitbox=(el,box,min)=>{let fs=parseFloat(el.dataset.fs);el.style.setProperty('--fs',fs+'pt');while((box.scrollHeight>box.clientHeight+1||el.scrollHeight>el.clientHeight+1||el.scrollWidth>el.clientWidth+1)&&fs>min){fs-=.5;el.style.setProperty('--fs',fs+'pt');}el.dataset.final=fs;};
 document.querySelectorAll('.mk .mv').forEach(mv=>{const c=mv.firstElementChild;if(!c||/^(svg|img)$/i.test(c.tagName)||c.querySelector('svg'))return;let z=1;const ov=()=>mv.scrollHeight>mv.clientHeight+1||mv.scrollWidth>mv.clientWidth+1;while(!ov()&&z<2.4){z+=.05;c.style.zoom=z;}while(ov()&&z>.5){z-=.03;c.style.zoom=z;}});
 document.querySelectorAll('.mk .mq,.mk .ms').forEach(el=>fitbox(el,el.closest('.mk'),13));
 document.querySelectorAll('.stg').forEach(st=>{const si=st.querySelector('.sti');let s=1;const cs=getComputedStyle(st);const W=st.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight),H=st.clientHeight-parseFloat(cs.paddingTop)-parseFloat(cs.paddingBottom);
   const over=()=>{const r=si.getBoundingClientRect();return r.height>H-8||r.width>W-8||[...si.querySelectorAll('.row')].some(k=>k.scrollWidth>k.clientWidth+2)};
   while(!over()&&s<1.75){s+=0.03;si.style.zoom=s;} while(over()&&s>0.5){s-=0.02;si.style.zoom=s;} st.dataset.zoom=s.toFixed(2);});
 document.body.dataset.done=1;});
</script>"""
OUT = (f'<!doctype html><meta charset=utf-8><title>สไลด์ติว TEDET ป.5 2564 · เน้นภาพ</title><style>{css}</style>' + ''.join(slides) + js)
open('deck_v.html', 'w').write(recolor(OUT))
print('slides', len(slides))
