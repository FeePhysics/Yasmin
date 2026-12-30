# รายงานผลการเรียนรายบุคคล (รูปภาพ) · Sigma Junior Class
import sys
exec(open('data.py', encoding='utf-8').read())
TESTS = TESTS[:2]  # ใช้เฉพาะชีต TEST (ทดสอบหลังติว ชุดที่ 1–2)
_a = open('analyze.py', encoding='utf-8').read().split("if __name__")[0]
exec(_a[_a.index('\n') + 1:])
MONTH = 'ธันวาคม 2569'
# ความเห็นครู / การขาดเรียน (ไฟล์ notes.py ไม่ขึ้น git) : COMMENT = {ชื่อ: ข้อความ}, ABSENT = {ชื่อ: จำนวนครั้ง หรือข้อความ}
COMMENT, ABSENT, PREVIEW = {}, {}, False
import os
if os.path.exists('notes.py'): exec(open('notes.py', encoding='utf-8').read())
GROUPS = [(7, 'กลุ่มบน', 'top'), (14, 'กลุ่มกลาง', 'mid'), (99, 'กลุ่มเสริม', 'sup')]
import math
import re
def J(h):
    '''จัดคำไทยให้ตัดบรรทัดเฉพาะช่องว่างระหว่างวลี (ไม่ตัดกลางคำ/กลางวลี)'''
    out = []
    for t in re.split(r'(<[^>]+>|&[a-z]+;)', h):
        if not t or t[0] in '<&': out.append(t); continue
        t = re.sub(r'\(([^)]*)\)', lambda m: '(' + (m.group(1).replace(' ', '\u00a0') if len(m.group(1)) <= 14 else m.group(1)) + ')', t)
        t = re.sub(r'(?<=\d) (?=[\u0E00-\u0E7F.]{1,6}(?:[\s),]|$)|ครั้ง|ข้อ|ชุด|คน|บาท|วัน|เท่า|นาที)|(?<=\S) (?=[\d(→=+–-])|(?<=[→=+–-]) ', '\u00a0', t)
        out.append(re.sub(r'(?<=\S)(?=\S)', '\u2060', t))
    return ''.join(out)
TIPS = {
 'ปริมาตร': 'ฝึกวาดรูปทรงก่อนคำนวณ และท่องสูตร กว้าง × ยาว × สูง ให้แม่น',
 'พื้นที่': 'ฝึกแบ่งรูปประกอบเป็นสี่เหลี่ยม/สามเหลี่ยมย่อย แล้วค่อยรวมพื้นที่',
 'แบบรูปและการให้เหตุผล': 'ฝึกเขียนรูปที่ 1, 2, 3 ลงตาราง แล้วหาว่าเพิ่มขึ้นทีละเท่าไร',
 'เศษส่วนและทศนิยม': 'ทบทวนการทำตัวส่วนให้เท่ากัน และการแปลงจำนวนคละ',
 'ร้อยละ อัตราส่วน มาตราส่วน': 'ฝึกตั้งอัตราส่วนเป็นตาราง และแปลงหน่วย ซม. → กม. ให้คล่อง',
 'เรขาคณิต (เส้น มุม รูปร่าง)': 'ทบทวนมุมแย้ง มุมภายใน และผลบวกมุมในรูปหลายเหลี่ยม',
 'สถิติ (กราฟและแผนภูมิ)': 'ฝึกอ่านค่าบนแกนให้ละเอียดก่อนตอบ',
 'จำนวนและการคำนวณ': 'ฝึกคิดเลขเร็ววันละ 10 ข้อ และตรวจทานลำดับการคำนวณ',
 'โจทย์ปัญหาประยุกต์': 'ฝึกขีดเส้นใต้ข้อมูลสำคัญ แล้วเขียนสิ่งที่โจทย์ถามก่อนคิด',
}
def build(j):
    s = student(j); nm = NAMES[j]
    a, b = s['ov']; pct = round(100 * a / b)
    tied = sum(round(100*p) == round(100*OVP[j]) for p in OVP) - 1
    trs = ''
    for name, sc, tot, avg, rk, n in s['tests']:
        if sc is None:
            trs += f'<tr><td>{name}</td><td colspan="3" class="mut">ไม่ได้เข้าสอบ</td></tr>'; continue
        w, aw = 100 * sc / tot, 100 * avg / tot
        trs += (f'<tr><td>{name}</td><td class="sc"><b>{sc}</b> / {tot}</td>'
                f'<td><div class="bar"><i style="width:{w:.0f}%"></i><u style="left:{aw:.0f}%"></u></div><span class="mut">เฉลี่ยห้อง {avg:.1f}</span></td>'
                f'<td class="rk">{rk}<small>/{n}</small></td></tr>')
    items = []  # (ข้อ, หัวข้อ, ผล, %ห้อง, ชุด)
    for ti, (name, rows, tp) in enumerate(TESTS):
        for q, (r, t) in enumerate(zip(rows, tp)):
            if r[j] == '-': continue
            cls = [x for x in r if x != '-']; p = sum(x == '1' for x in cls) / len(cls)
            items.append((q + 1, t, r[j], p, ti))
    from collections import OrderedDict
    def group(xs):
        g = OrderedDict()
        for it in xs: g.setdefault(TOP2CAT[it[1]], []).append(it[1])
        return [f'<b>{c}</b>: {", ".join(dict.fromkeys(v))}' for c, v in g.items()]
    right = [it for it in items if it[2] == '1']; wrong = [it for it in items if it[2] != '1']
    hard = [it[1] for it in right if it[3] < .5]; care = [it[1] for it in wrong if it[3] >= .6]
    good = [it[1] for it in right if it[3] >= .5]
    gc = [c for c, v in s['cat'].items() if v[2] >= .7]
    st = ([f'ทำได้ดีในหมวด {", ".join(gc)}'] if gc else []) + ([f'ทำ<b>ข้อยาก</b>ได้ (เพื่อนทำได้ไม่ถึงครึ่งห้อง): {", ".join(hard)}'] if hard else [])
    if not gc:
        bc = max(s['cat'].items(), key=lambda x: (x[1][2], x[1][0]))
        if bc[1][0] > 0: st.insert(0, f'หมวดที่ทำได้ดีที่สุด: <b>{bc[0]}</b> ({bc[1][0]}/{bc[1][1]} ข้อ)')
    if good and len(st) < 2: st.append(f'ทำข้อพื้นฐานได้ถูก: {", ".join(list(dict.fromkeys(good))[:4])}')
    st = st or ['—']
    wcat = OrderedDict()
    for it in wrong:
        if it[3] < .6: wcat.setdefault(TOP2CAT[it[1]], 0); wcat[TOP2CAT[it[1]]] += 1
    ws = sorted(wcat.items(), key=lambda x: -x[1])
    wk = [f'<b>{c}</b> (พลาด {k} ข้อ)' for c, k in ws[:3]]
    if len(ws) == 4: wk.append(f'<b>{ws[3][0]}</b> (พลาด {ws[3][1]} ข้อ)')
    elif len(ws) > 4: wk.append(f'<b>{", ".join(c for c, _ in ws[3:])}</b> (พลาดหัวข้อละ {ws[-1][1]}{'' if ws[-1][1]==ws[3][1] else '–'+str(ws[3][1])} ข้อ)')
    wk = wk or ['—']
    dev = []
    if care: dev.append(f'ข้อที่เพื่อนส่วนใหญ่ทำได้ แต่น้องยังทำผิด: <b>{", ".join(care)}</b> → ควรเพิ่มความรอบคอบและทวนพื้นฐาน')
    nd = [it[1] for it in wrong if it[2] == 'n']
    if nd: dev.append(f'ข้อที่ยังทำไม่ได้ (ไม่ได้ตอบ): {", ".join(nd)}')
    low = [t for t in s['tests'] if t[1] is not None and t[1] < t[3]]
    if len(low) == 1: t = low[0]; dev.append(f'คะแนน{t[0]} ({t[1]}/{t[2]}) ต่ำกว่าคะแนนเฉลี่ยของเพื่อนทั้งห้อง ({t[3]:.1f} คะแนน)')
    elif low: dev.append('คะแนนทั้ง 2 ชุดต่ำกว่าคะแนนเฉลี่ยของเพื่อนทั้งห้อง (' + ', '.join(f'{t[0].replace("ทดสอบหลังติว ", "")}: {t[1]}/{t[2]} เทียบกับ {t[3]:.1f}' for t in low) + ')')
    weakc = list(dict.fromkeys(TOP2CAT[it[1]] for it in wrong))
    tips = [TIPS[c] for c in weakc if c in TIPS][:2] + ['ให้น้องอธิบายวิธีคิดให้ผู้ปกครองฟังวันละ 1 ข้อ']
    grp = next(g for g in GROUPS if s['rank'] <= g[0])
    goal = min(100, 5 * math.ceil((pct + 8) / 5))
    focus = [c for c, _ in ws[:2]]
    if pct >= 80: gl = [f'รักษาระดับให้ได้ <b>{max(goal, 85)}%</b> ขึ้นไป และลองทำโจทย์ท้าทายเพิ่ม']
    else: gl = []
    if focus: gl.append('หัวข้อที่ต้องเน้น: <b>' + ', '.join(focus) + '</b>')
    gbar = f'<div class="gb"><span>เดือนนี้</span><div class="bar"><i style="width:{pct}%"></i></div><b>{pct}%</b></div><div class="gb"><span>เป้าหมาย</span><div class="bar tg"><i style="width:{goal if pct < 80 else max(goal,85)}%"></i></div><b>{goal if pct < 80 else max(goal,85)}%</b></div>'
    cm = COMMENT.get(nm) or ('(พื้นที่สำหรับความเห็นจากครู)' if PREVIEW else '')
    ab = ABSENT.get(nm, 0)
    att = ab if isinstance(ab, str) else (f'ขาดเรียน {ab} ครั้ง' if ab else 'มาเรียนครบทุกครั้ง 👏') if (ABSENT or PREVIEW) else ''   # ข้อความเองได้
    mark = {'1': '<span class="ok">✓</span>', '0': '<span class="ng">✗</span>', 'n': '<span class="nd">–</span>'}
    def qrow(it): return f'<div class="qi {"w" if it[2] != "1" else ""}"><span class="qn">{it[0]}</span><span class="qt">{it[1]}</span>{mark[it[2]]}<span class="qp">{round(100*it[3])}%</span></div>'
    cols = ''.join(f'<div class="qc"><div class="tt"><b>{TESTS[ti][0]}</b><span>ได้ <b>{s["tests"][ti][1]}</b>/{s["tests"][ti][2]} · เฉลี่ยห้อง {s["tests"][ti][3]:.1f} · อันดับ <b>{s["tests"][ti][4]}</b>/{s["tests"][ti][5]}</span></div><div class="qh"><span>หัวข้อ</span><span>ผล</span><span>เพื่อนทำถูก</span></div>{"".join(qrow(it) for it in items if it[4] == ti)}</div>' for ti in range(len(TESTS)) if any(it[4] == ti for it in items))
    cats = sorted(s['cat'].items(), key=lambda x: (-x[1][2], -x[1][1]))
    cl = lambda p: 'hi' if p >= .7 else 'lo' if p < .5 else ''
    crow = ''.join(f'<div class="cr"><span class="cn">{c}</span><div class="bar big"><i style="width:{max(100*v[2],1.5):.0f}%" class="{cl(v[2])}"></i><u style="left:{100*v[3]:.0f}%"></u></div><span class="cv"><b>{round(100*v[2])}%</b> <small>({v[0]}/{v[1]} ข้อ)</small></span></div>' for c, v in cats)
    tcards = ''.join(f'<div class="card tcd"><div class="tn">{t[0]}</div><div class="tv"><b>{t[1]}</b>/{t[2]}</div><div class="bar"><i style="width:{100*t[1]/t[2]:.0f}%"></i><u style="left:{100*t[3]/t[2]:.0f}%"></u></div><div class="mut">เพื่อนทั้งห้องได้เฉลี่ย {t[3]:.1f} คะแนน</div></div>' if t[1] is not None else f'<div class="card tcd"><div class="tn">{t[0]}</div><div class="mut">ไม่ได้เข้าสอบ</div></div>' for t in s['tests'])
    li = lambda xs: ''.join(f'<li>{J(x)}</li>' for x in xs)
    avg_all = round(100 * sum(OVP) / len(OVP))
    cmp = ('up', '▲ สูงกว่าค่าเฉลี่ยของห้อง') if pct >= avg_all + 3 else ('dn', '▼ ต่ำกว่าค่าเฉลี่ยของห้อง') if pct <= avg_all - 3 else ('eq', '● ใกล้เคียงค่าเฉลี่ยของห้อง')
    html = f'''<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:N;font-weight:500;src:url(ff/noto-sans-thai-looped-thai-500-normal.woff2)}}@font-face{{font-family:N;font-weight:500;src:url(ff/noto-sans-thai-looped-latin-500-normal.woff2);unicode-range:U+0000-00FF}}
@font-face{{font-family:N;font-weight:700;src:url(ff/noto-sans-thai-looped-thai-700-normal.woff2)}}@font-face{{font-family:N;font-weight:700;src:url(ff/noto-sans-thai-looped-latin-700-normal.woff2);unicode-range:U+0000-00FF}}
@font-face{{font-family:F;font-weight:600;src:url(ff/fredoka-latin-600-normal.woff2)}}
*{{box-sizing:border-box;margin:0}}
body{{font-family:N;font-weight:500;color:#1f2a3d;background:#fff;width:794px;height:1123px;overflow:hidden}}
.pg{{height:1123px;display:flex;flex-direction:column;background:#f7f9fc}}
.hd{{background:linear-gradient(135deg,#16305a 0%,#1f4580 100%);color:#fff;padding:18px 40px 58px;position:relative}}
.hd .brand{{font-family:F;font-size:14px;letter-spacing:3px;color:#f5c542;text-transform:uppercase}}
.hd h1{{font-size:28px;font-weight:700;line-height:1.25;margin-top:4px}}
.hd p{{font-size:13.5px;color:#c9d6ec;line-height:1.5}}
.hd .mo{{position:absolute;right:40px;top:26px;border:1.5px solid rgba(245,197,66,.8);color:#f5c542;border-radius:20px;padding:3px 14px;font-size:13px}}
.card{{background:#fff;border-radius:16px;box-shadow:0 2px 10px rgba(22,48,90,.08)}}
.stu{{margin:-44px 40px 0;position:relative;display:grid;grid-template-columns:1.15fr .85fr 1.35fr .85fr;align-items:center;padding:14px 8px}}
.stu>div{{padding:0 16px;border-left:1px solid #e6ebf3}}.stu>div:first-child{{border:0}}
.stu .lb{{font-size:11.5px;color:#8592a8}}.stu .nm{{white-space:nowrap;font-size:28px;font-weight:700;color:#16305a;line-height:1.5}}
.stu .v{{white-space:nowrap;font-size:26px;font-weight:700;color:#16305a;line-height:1.2}}.stu .v small{{font-size:15px;color:#8592a8;font-weight:500}}
.gv{{display:inline-block;margin:3px 0 2px;padding:2px 14px;border-radius:14px;font-size:19px;font-weight:700;white-space:nowrap}}.top .gv{{background:#fdf3d6;color:#a87412}}.mid .gv{{background:#e6eefb;color:#1f4580}}.sup .gv{{background:#fde9de;color:#b5531f}}.cmp{{font-size:11.5px;font-weight:700;white-space:nowrap}}.stu .lb{{white-space:nowrap}}.cmp.up{{color:#23936a}}.cmp.dn{{color:#d0622f}}.cmp.eq{{color:#6f8cc0}}
.sec{{padding:10px 40px 0}}.sec h2{{font-size:16px;font-weight:700;color:#16305a;margin-bottom:8px;display:flex;align-items:center;gap:8px}}
.sec h2 i{{width:22px;height:22px;border-radius:7px;background:#16305a;color:#f5c542;font-style:normal;font-size:12px;display:flex;align-items:center;justify-content:center}}
.tc{{display:grid;grid-template-columns:1fr 1fr;gap:14px}}
.tcd{{padding:7px 16px;display:grid;grid-template-columns:1fr auto;align-items:center;gap:4px 10px}}
.tcd .tn{{font-weight:700;color:#16305a;font-size:14.5px;white-space:nowrap}}.tcd .tv{{font-size:13px;color:#8592a8;text-align:right}}.tcd .tv b{{font-size:22px;color:#16305a}}
.tcd .bar{{grid-column:1/3}}.tcd .mut{{grid-column:1/3;font-size:12px;color:#6b778c;white-space:nowrap}}.tcd .mut b{{color:#16305a}}
.bar{{position:relative;height:10px;background:#e8edf5;border-radius:5px}}.bar i{{position:absolute;left:0;top:0;bottom:0;background:#16305a;border-radius:5px}}
.bar u{{position:absolute;top:-4px;bottom:-4px;width:3px;margin-left:-1.5px;background:#f5b800;border-radius:2px}}
.ch{{padding:10px 18px 8px}}
.lg{{display:flex;gap:12px;font-size:11.5px;color:#4a5670;margin-bottom:6px;flex-wrap:wrap}}.lg span:before{{content:'';display:inline-block;width:12px;height:9px;border-radius:3px;margin-right:5px;background:var(--c)}}
.lg span.avg:before{{width:3px;height:13px;background:#f5b800;vertical-align:middle}}
.cr{{display:grid;grid-template-columns:200px 1fr 110px;align-items:center;gap:12px;padding:0;font-size:13.4px;line-height:1.42}}
.bar.big{{height:11px}}.bar.big i{{background:#6f8cc0}}.bar.big i.hi{{background:#23936a}}.bar.big i.lo{{background:#e07a3f}}
.cv{{text-align:right}}.cv b{{font-size:15px}}.cv small{{color:#8592a8;font-size:11.5px}}
.note{{font-size:11px;color:#8592a8;margin-top:5px;border-top:1px dashed #e1e7f0;padding-top:5px}}
.boxes{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px;padding:10px 40px 0;align-content:start}}
.bx{{padding:11px 16px 11px 18px;border-left:5px solid var(--c);border-radius:12px}}
.bx h3{{font-size:14.5px;color:var(--c);margin-bottom:4px;font-weight:700}}
.bx ul{{padding-left:16px;font-size:12.8px;line-height:1.5;color:#2c3850}}.bx li::marker{{color:var(--c)}}.bx li,.cmt{{overflow-wrap:anywhere}}
.g{{--c:#23936a}}.o{{--c:#d0622f}}.y{{--c:#b8860b}}.bl{{--c:#1f4580}}
.row3{{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:12px;padding:10px 40px 8px}}
.tc2{{--c:#7a4fb5}}.gl{{--c:#23936a}}.cmt{{font-size:13px;line-height:1.55;color:#2c3850;min-height:38px}}.att{{font-size:12.5px;color:#4a5670;margin-top:4px}}
.gb{{display:grid;grid-template-columns:52px 1fr 36px;align-items:center;gap:6px;font-size:11.5px;color:#6b778c;margin:2px 0}}.gb b{{color:#16305a;text-align:right}}.bar.tg i{{background:#23936a}}
.gl ul{{margin-top:3px}}
.ft{{display:flex;justify-content:space-between;align-items:center;margin:auto 40px 0;padding:7px 0 12px;border-top:1px solid #e1e7f0;font-size:11px;color:#8592a8}}
.ft b{{font-family:F;color:#16305a;font-size:15px;letter-spacing:.5px}}
</style><body><div class="pg">
<div class="hd"><div class="brand">Sigma Junior Class</div><h1>รายงานผลการเรียนรายบุคคล</h1>
<p>วิชาคณิตศาสตร์ · ทดสอบหลังติว (ข้อคล้ายข้อสอบ TEDET ป.6 ปี 2564)</p><span class="mo">ประจำเดือน{MONTH}</span></div>
<div class="card stu"><div><div class="lb">ชื่อนักเรียน</div><div class="nm">{nm}</div><div class="lb">ชั้น ป.5 · ทดสอบ {sum(t[1] is not None for t in s["tests"])} ชุด ({b} ข้อ)</div></div>
<div><div class="lb">ทำถูกทั้งหมด</div><div class="v">{a}<small> / {b} ข้อ</small></div></div>
<div><div class="lb">ร้อยละที่ทำถูก</div><div class="v">{pct}<small>%</small></div><div class="cmp {cmp[0]}">{cmp[1]}</div><div class="lb">เด็กในห้องทำถูกเฉลี่ย {avg_all}%</div></div>
<div class="rk {grp[2]}"><div class="lb">กลุ่มในห้อง</div><div class="gv">{grp[1]}</div><div class="lb">บน · กลาง · เสริม</div></div></div>

<div class="sec"><h2><i>1</i>คะแนนแต่ละชุด</h2><div class="tc">{tcards}</div></div>
<div class="sec"><h2><i>2</i>ผลตามหัวข้อ</h2><div class="card ch"><div class="lg"><span style="--c:#23936a">ทำได้ดี (70% ขึ้นไป)</span><span style="--c:#6f8cc0">พอใช้ (50–69%)</span><span style="--c:#e07a3f">ควรพัฒนา (ต่ำกว่า 50%)</span><span class="avg">เส้นเหลือง = เพื่อนทั้งห้องทำถูกเฉลี่ย (แถบยาวเกินเส้น = ดีกว่าค่าเฉลี่ย)</span></div>{crow}</div></div>
<div class="boxes"><div class="card bx g"><h3>✅ จุดแข็ง</h3><ul>{li(st)}</ul></div>
<div class="card bx o"><h3>⚠️ จุดอ่อน</h3><ul>{li(wk)}</ul></div>
<div class="card bx y"><h3>🎯 จุดที่ต้องพัฒนา</h3><ul>{li(dev)}</ul></div>
<div class="card bx bl"><h3>🏠 คำแนะนำสำหรับฝึกที่บ้าน</h3><ul>{li(tips)}</ul></div></div>
<div class="row3"><div class="card bx tc2"><h3>💬 ความเห็นจากครู</h3><p class="cmt">{J(cm)}</p>{f'<p class="att">📅 การเข้าเรียน: {att}</p>' if att else ''}</div>
<div class="card bx gl"><h3>🚩 เป้าหมายเดือนหน้า</h3>{gbar}<ul>{li(gl)}</ul></div></div>
<div class="ft"><span>* แบ่งกลุ่มจากร้อยละข้อที่ทำถูกรวมทั้ง 2 ชุด เทียบกับเพื่อนทั้งห้อง {N} คน (กลุ่มละประมาณ 1 ใน 3)</span><span>ครูยาสมิน · <b>Sigma Junior Class</b></span></div>
</div><script>document.fonts.ready.then(()=>{{const pg=document.querySelector('.pg');const n=document.querySelector('.stu .nm');let z=28;while(n.scrollWidth>n.clientWidth&&z>16){{z--;n.style.fontSize=z+'px'}}let f=12.8,c=13;const cm=document.querySelector('.cmt');while(pg.scrollHeight>1123&&f>10.4){{f-=.2;c=Math.max(11.8,c-.12);cm.style.fontSize=c+'px';cm.style.lineHeight='1.5';document.querySelectorAll('.bx ul').forEach(u=>{{u.style.fontSize=f+'px';u.style.lineHeight='1.4'}})}}document.body.dataset.fit=1}})</script></body>'''
    open(f'r_{j}.html', 'w', encoding='utf-8').write(html)
    return s
if __name__ == '__main__':
    for j in map(int, sys.argv[1:] or ['0']): build(j); print('ok', NAMES[j])
