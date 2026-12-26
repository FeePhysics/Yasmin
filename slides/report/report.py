# รายงานผลการเรียนรายบุคคล (รูปภาพ) · Sigma Junior Class
import sys
exec(open('data.py', encoding='utf-8').read())
TESTS = TESTS[:2]  # ใช้เฉพาะชีต TEST (ทดสอบหลังติว ชุดที่ 1–2)
_a = open('analyze.py', encoding='utf-8').read().split("if __name__")[0]
exec(_a[_a.index('\n') + 1:])
MONTH = 'ธันวาคม 2569'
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
    wcat = OrderedDict()
    for it in wrong:
        if it[3] < .6: wcat.setdefault(TOP2CAT[it[1]], 0); wcat[TOP2CAT[it[1]]] += 1
    wk = [f'<b>{c}</b> (พลาด {k} ข้อ)' for c, k in sorted(wcat.items(), key=lambda x: -x[1])] or ['—']
    dev = []
    if care: dev.append(f'ข้อที่เพื่อนส่วนใหญ่ทำได้ แต่น้องยังทำผิด: <b>{", ".join(care)}</b> → ควรเพิ่มความรอบคอบและทวนพื้นฐาน')
    nd = [it[1] for it in wrong if it[2] == 'n']
    if nd: dev.append(f'ข้อที่ยังทำไม่ได้ (ไม่ได้ตอบ): {", ".join(nd)}')
    for t in s['tests']:
        if t[1] is not None and t[1] < t[3]: dev.append(f'คะแนน{t[0]} ({t[1]}/{t[2]}) ต่ำกว่าคะแนนเฉลี่ยของเพื่อนทั้งห้อง ({t[3]:.1f} คะแนน)')
    weakc = list(dict.fromkeys(TOP2CAT[it[1]] for it in wrong))
    tips = [TIPS[c] for c in weakc if c in TIPS][:2] + ['ให้น้องอธิบายวิธีคิดให้ผู้ปกครองฟังวันละ 1 ข้อ']
    rk_note = f'(เท่ากับเพื่อนอีก {tied} คน)' if tied else ''
    mark = {'1': '<span class="ok">✓</span>', '0': '<span class="ng">✗</span>', 'n': '<span class="nd">–</span>'}
    def qrow(it): return f'<div class="qi {"w" if it[2] != "1" else ""}"><span class="qn">{it[0]}</span><span class="qt">{it[1]}</span>{mark[it[2]]}<span class="qp">{round(100*it[3])}%</span></div>'
    cols = ''.join(f'<div class="qc"><div class="tt"><b>{TESTS[ti][0]}</b><span>ได้ <b>{s["tests"][ti][1]}</b>/{s["tests"][ti][2]} · เฉลี่ยห้อง {s["tests"][ti][3]:.1f} · อันดับ <b>{s["tests"][ti][4]}</b>/{s["tests"][ti][5]}</span></div><div class="qh"><span>หัวข้อ</span><span>ผล</span><span>เพื่อนทำถูก</span></div>{"".join(qrow(it) for it in items if it[4] == ti)}</div>' for ti in range(len(TESTS)) if any(it[4] == ti for it in items))
    cats = sorted(s['cat'].items(), key=lambda x: (-x[1][2], -x[1][1]))
    cl = lambda p: 'hi' if p >= .7 else 'lo' if p < .5 else ''
    crow = ''.join(f'<div class="cr"><span class="cn">{c}</span><div class="bar big"><i style="width:{max(100*v[2],1.5):.0f}%" class="{cl(v[2])}"></i><u style="left:{100*v[3]:.0f}%"></u></div><span class="cv"><b>{round(100*v[2])}%</b> <small>({v[0]}/{v[1]} ข้อ)</small></span></div>' for c, v in cats)
    tcards = ''.join(f'<div class="tcd"><div class="tn">{t[0]}</div><div class="tv"><b>{t[1]}</b>/{t[2]}</div><div class="bar"><i style="width:{100*t[1]/t[2]:.0f}%"></i><u style="left:{100*t[3]/t[2]:.0f}%"></u></div><div class="mut">เพื่อนทั้งห้องได้เฉลี่ย {t[3]:.1f} คะแนน · อันดับ <b>{t[4]}</b>/{t[5]}</div></div>' if t[1] is not None else f'<div class="tcd"><div class="tn">{t[0]}</div><div class="mut">ไม่ได้เข้าสอบ</div></div>' for t in s['tests'])
    li = lambda xs: ''.join(f'<li>{x}</li>' for x in xs)
    html = f'''<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:N;font-weight:500;src:url(ff/noto-sans-thai-looped-thai-500-normal.woff2)}}@font-face{{font-family:N;font-weight:500;src:url(ff/noto-sans-thai-looped-latin-500-normal.woff2);unicode-range:U+0000-00FF}}
@font-face{{font-family:N;font-weight:700;src:url(ff/noto-sans-thai-looped-thai-700-normal.woff2)}}@font-face{{font-family:N;font-weight:700;src:url(ff/noto-sans-thai-looped-latin-700-normal.woff2);unicode-range:U+0000-00FF}}
@font-face{{font-family:F;font-weight:600;src:url(ff/fredoka-latin-600-normal.woff2)}}
*{{box-sizing:border-box;margin:0}}body{{font-family:N;font-weight:500;color:#1d2433;background:#fff;width:794px;height:1123px;overflow:hidden}}
.wrap{{height:1123px;display:flex;flex-direction:column;background:#fff}}
.hd{{background:#1c3a6b;border-bottom:6px solid #f5b800;color:#fff;padding:16px 30px;display:flex;align-items:center;gap:18px}}
.hd img{{width:62px;height:62px;border-radius:50%;background:#fff;object-fit:contain;padding:4px}}
.hd h1{{font-size:26px;font-weight:700;line-height:1.3}}.hd p{{color:#ffe9a8;font-size:15px}}
.hd .br{{margin-left:auto;white-space:nowrap;font-family:F;font-size:19px;color:#f5b800;text-align:right;line-height:1.2}}
.sec{{padding:9px 30px 0}}.sec h2{{font-size:18px;font-weight:700;color:#1c3a6b;margin-bottom:10px;display:flex;align-items:center;gap:8px}}
.sec h2:before{{content:'';width:6px;height:22px;background:#f5b800;border-radius:3px}}
.who{{display:flex;align-items:center;gap:16px;padding:10px 30px 0}}.who .nm{{font-size:28px;font-weight:700;color:#1c3a6b}}.who .cl{{color:#6b7a95;font-size:17px}}
.tiles{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;padding:8px 30px 2px}}
.tile{{background:#f4f7fc;border-radius:14px;padding:5px 12px;text-align:center;border:1.5px solid #dbe3f0}}
.tile .v{{font-size:26px;font-weight:700;color:#1c3a6b;line-height:1.2}}.tile .v small{{font-size:20px;color:#6b7a95}}.tile .l{{font-size:14px;color:#4a5670}}.tile.y{{background:#fff8e0;border-color:#f5d36a}}
table{{width:100%;border-collapse:collapse;font-size:15.5px}}td{{padding:5px 6px;border-bottom:1px solid #e6ebf3;vertical-align:middle}}
th{{font-size:14px;color:#6b7a95;text-align:left;padding:0 6px 4px;font-weight:500}}
.sc{{white-space:nowrap;width:90px}}.sc b{{font-size:22px;color:#1c3a6b}}.rk{{text-align:center;font-size:22px;font-weight:700;color:#1c3a6b;width:80px}}.rk small{{font-size:14px;color:#6b7a95}}
.mut{{color:#6b7a95;font-size:14px}}
.bar{{position:relative;height:12px;background:#e9eef6;border-radius:6px;width:300px;margin-bottom:3px}}.bar i{{position:absolute;left:0;top:0;bottom:0;background:#1c3a6b;border-radius:6px}}
.bar u{{position:absolute;top:-4px;bottom:-4px;width:3px;margin-left:-1.5px;background:#f5b800;border-radius:2px}}
.cr{{display:grid;grid-template-columns:225px 1fr 118px;align-items:center;gap:12px;padding:1px 0;font-size:14.5px}}
.bar.big{{width:auto;height:12px;border-radius:8px}}.bar.big i{{border-radius:8px;background:#5b7bb0}}.bar.big i.hi{{background:#1f8a5b}}.bar.big i.lo{{background:#d0622f}}
.cv{{text-align:right}}.cv b{{font-size:16px}}.cv small{{color:#6b7a95}}
.lg{{display:flex;gap:16px;font-size:12.5px;color:#4a5670;margin:2px 0 4px}}.lg span:before{{content:'';display:inline-block;width:14px;height:10px;border-radius:3px;margin-right:6px;background:var(--c)}}
.boxes{{display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:12px 30px 4px;flex:1;align-content:start}}
.bx{{border-radius:14px;padding:9px 13px;border:2px solid var(--c);background:var(--b)}}.bx h3{{font-size:16.5px;color:var(--c);margin-bottom:6px}}
.bx ul{{padding-left:18px;font-size:13.5px;line-height:1.42}}
.g{{--c:#1f8a5b;--b:#effaf4}}.o{{--c:#c4541f;--b:#fff4ec}}.bl{{--c:#1c3a6b;--b:#f2f6fc}}
.qs{{display:grid;grid-template-columns:1fr 1fr;gap:16px;align-items:start}}.qc{{border:1.5px solid #dbe3f0;border-radius:12px;overflow:hidden}}
.qh,.qi{{display:grid;grid-template-columns:22px 1fr 26px 62px;align-items:center;gap:6px;padding:1px 10px;font-size:13.2px;line-height:1.32}}
.qh{{background:#e9eef6;color:#1c3a6b;font-size:12px;padding:2px 10px}}.tt{{background:#1c3a6b;color:#fff;padding:6px 10px;font-size:13px;line-height:1.35}}.tt b{{color:#f5b800}}.tt>b{{display:block;color:#fff;font-size:15px}}.qh span:first-child{{grid-column:1/3}}.qh span:last-child{{text-align:right}}
.qi:nth-child(odd){{background:#f6f8fc}}.qi.w .qt{{color:#b04a1c}}.qn{{color:#6b7a95;text-align:right}}.qp{{text-align:right;color:#6b7a95;font-size:12.5px}}
.ok{{color:#1f8a5b;font-weight:700;font-size:16px;text-align:center}}.ng{{color:#d0622f;font-weight:700;font-size:16px;text-align:center}}.nd{{color:#999;text-align:center}}
.tc{{display:grid;grid-template-columns:1fr 1fr;gap:12px}}.tcd{{border:1.5px solid #dbe3f0;border-radius:12px;padding:4px 14px 5px;display:grid;grid-template-columns:1fr auto;align-items:center;gap:2px 10px}}
.tcd .tn{{font-weight:700;color:#1c3a6b;font-size:15px}}.tcd .tv{{font-size:14px;color:#6b7a95;text-align:right}}.tcd .tv b{{font-size:24px;color:#1c3a6b}}.tcd .tn{{white-space:nowrap}}.tcd .bar{{width:auto;grid-column:1/3}}.tcd .mut{{grid-column:1/3;font-size:12.5px;white-space:nowrap}}.tcd .mut b{{color:#1c3a6b}}
.lg span.avg:before{{width:3px;height:14px;background:#f5b800;vertical-align:middle}}
.note{{font-size:12px;color:#6b7a95;margin-top:3px}}
.ft{{display:flex;justify-content:space-between;align-items:flex-end;padding:6px 30px 10px;font-size:13px;color:#6b7a95}}.ft b{{font-family:F;color:#1c3a6b;font-size:19px}}
</style><body><div class="wrap">
<div class="hd"><img src="logo.png"><div><h1>รายงานผลการเรียนรายบุคคล</h1><p>วิชาคณิตศาสตร์ · ทดสอบหลังติว (ข้อคล้ายข้อสอบ TEDET ป.6 ปี 2564)<br>ประจำเดือน{MONTH}</p></div><div class="br">Sigma Junior<br>Class</div></div>
<div class="who"><div style="display:flex;align-items:baseline;gap:14px"><div class="nm">{nm}</div><div class="cl">ชั้น ป.5 · ทดสอบหลังติว {sum(t[1] is not None for t in s["tests"])} ชุด ({b} ข้อ)</div></div></div>
<div class="tiles"><div class="tile"><div class="v">{a}<small> / {b}</small></div><div class="l">ข้อที่ทำถูกทั้งหมด</div></div>
<div class="tile"><div class="v">{pct}<small>%</small></div><div class="l">ร้อยละที่ทำถูก<br>(เพื่อนทั้งห้องทำถูกเฉลี่ย {round(100*sum(OVP)/len(OVP))}%)</div></div>
<div class="tile y"><div class="v">{s["rank"]}<small> / {N}</small></div><div class="l">อันดับในห้องเดือนนี้ {rk_note}</div></div></div>
<div class="sec"><h2>คะแนนแต่ละชุด</h2><div class="tc">{tcards}</div></div>
<div class="sec"><h2>ผลตามหัวข้อ</h2><div class="lg"><span style="--c:#1f8a5b">ทำได้ดี (70% ขึ้นไป)</span><span style="--c:#5b7bb0">พอใช้ (50–69%)</span><span style="--c:#d0622f">ควรพัฒนา (ต่ำกว่า 50%)</span><span class="avg">เฉลี่ยของเพื่อนทั้งห้อง</span></div>{crow}<div class="note">เส้นสีเหลือง = เพื่อนทั้งห้องทำถูกเฉลี่ยกี่เปอร์เซ็นต์ในหัวข้อนั้น · ถ้าแถบยาวเกินเส้นเหลือง แปลว่าน้องทำได้ดีกว่าค่าเฉลี่ยของห้อง</div></div>
<div class="boxes"><div class="bx g"><h3>✅ จุดแข็ง</h3><ul>{li(st)}</ul></div>
<div class="bx o"><h3>⚠️ จุดอ่อน</h3><ul>{li(wk)}</ul></div>
<div class="bx o" style="--c:#a8741a;--b:#fffaeb"><h3>🎯 จุดที่ต้องพัฒนา</h3><ul>{li(dev)}</ul></div>
<div class="bx bl"><h3>🏠 คำแนะนำสำหรับฝึกที่บ้าน</h3><ul>{li(tips)}</ul></div></div>
<div class="ft"><span>* อันดับเรียงจากร้อยละข้อที่ทำถูกรวมทั้ง 2 ชุด เทียบกับเพื่อนทั้งห้อง {N} คน</span><span>ครูยาสมิน · <b>Sigma Junior Class</b></span></div>
</div></body>'''
    open(f'r_{j}.html', 'w', encoding='utf-8').write(html)
    return s
if __name__ == '__main__':
    for j in map(int, sys.argv[1:] or ['0']): build(j); print('ok', NAMES[j])
