# รายงานผลการเรียนรายบุคคล (รูปภาพ) · Math by T'Yasmin
import sys
exec(open('analyze.py', encoding='utf-8').read().split("if __name__")[0])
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
    cats = sorted(s['cat'].items(), key=lambda x: -x[1][2])
    strong = [c for c, v in cats if v[2] >= .7]
    weak = [c for c, v in cats if v[2] < .5 or v[2] < v[3] - .1]
    # แถวผลสอบ
    trs = ''
    for name, sc, tot, avg, rk, n in s['tests']:
        if sc is None:
            trs += f'<tr><td>{name}</td><td colspan="3" class="mut">ไม่ได้เข้าสอบ</td></tr>'; continue
        w, aw = 100 * sc / tot, 100 * avg / tot
        trs += (f'<tr><td>{name}</td><td class="sc"><b>{sc}</b> / {tot}</td>'
                f'<td><div class="bar"><i style="width:{w:.0f}%"></i><u style="left:{aw:.0f}%"></u></div><span class="mut">เฉลี่ยห้อง {avg:.1f}</span></td>'
                f'<td class="rk">{rk}<small>/{n}</small></td></tr>')
    crow = ''.join(f'<div class="cr"><span class="cn">{c}</span><div class="bar big"><i style="width:{100*v[2]:.0f}%" class="{"lo" if c in weak else "hi" if c in strong else ""}"></i><u style="left:{100*v[3]:.0f}%"></u></div><span class="cv"><b>{round(100*v[2])}%</b> <small>({v[0]}/{v[1]})</small></span></div>' for c, v in cats)
    wins = sorted({t for t, p, _ in s['wins']})
    miss = sorted({t for t, p, _ in s['miss']})
    li = lambda xs: ''.join(f'<li>{x}</li>' for x in xs)
    st = [f'<b>{c}</b> ทำได้ {round(100*s["cat"][c][2])}% (ห้องเฉลี่ย {round(100*s["cat"][c][3])}%)' for c in strong]
    if wins: st.append('ทำข้อยากที่เพื่อนส่วนใหญ่ทำไม่ได้ เช่น ' + ', '.join(wins[:4]))
    wk = [f'<b>{c}</b> ทำได้ {round(100*s["cat"][c][2])}% (ห้องเฉลี่ย {round(100*s["cat"][c][3])}%)' for c in weak]
    dev = []
    if miss: dev.append('ข้อที่เพื่อนส่วนใหญ่ทำได้ แต่น้องยังพลาด: ' + ', '.join(miss) + ' → ควรเพิ่มความรอบคอบและทวนพื้นฐาน')
    lowt = [t for t in s['tests'] if t[1] is not None and t[1] < t[3]]
    for t in lowt: dev.append(f'คะแนน{t[0]} ({t[1]}/{t[2]}) ต่ำกว่าค่าเฉลี่ยห้อง ({t[3]:.1f}) ควรทบทวนชุดนี้อีกครั้ง')
    tips = [TIPS[c] for c in weak if c in TIPS][:3] + ['ทำการบ้านสม่ำเสมอ และให้น้องอธิบายวิธีคิดให้ผู้ปกครองฟังสัก 1 ข้อต่อวัน']
    rk_note = f'(คะแนนเท่ากับเพื่อนอีก {tied} คน)' if tied else ''
    html = f'''<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:N;font-weight:500;src:url(ff/noto-sans-thai-looped-thai-500-normal.woff2)}}@font-face{{font-family:N;font-weight:500;src:url(ff/noto-sans-thai-looped-latin-500-normal.woff2);unicode-range:U+0000-00FF}}
@font-face{{font-family:N;font-weight:700;src:url(ff/noto-sans-thai-looped-thai-700-normal.woff2)}}@font-face{{font-family:N;font-weight:700;src:url(ff/noto-sans-thai-looped-latin-700-normal.woff2);unicode-range:U+0000-00FF}}
@font-face{{font-family:F;font-weight:600;src:url(ff/fredoka-latin-600-normal.woff2)}}
*{{box-sizing:border-box;margin:0}}body{{font-family:N;font-weight:500;color:#1d2433;background:#eef2f8;width:948px}}
.wrap{{margin:24px;background:#fff;border-radius:22px;overflow:hidden;box-shadow:0 2px 10px rgba(28,58,107,.12)}}
.hd{{background:#1c3a6b;border-bottom:7px solid #f5b800;color:#fff;padding:22px 30px;display:flex;align-items:center;gap:18px}}
.hd img{{width:74px;height:74px;border-radius:50%;background:#fff;object-fit:contain;padding:4px}}
.hd h1{{font-size:30px;font-weight:700;line-height:1.3}}.hd p{{color:#ffe9a8;font-size:17px}}
.hd .br{{margin-left:auto;font-family:F;font-size:20px;color:#f5b800;text-align:right;line-height:1.2}}
.sec{{padding:20px 30px 6px}}.sec h2{{font-size:20px;font-weight:700;color:#1c3a6b;margin-bottom:10px;display:flex;align-items:center;gap:8px}}
.sec h2:before{{content:'';width:6px;height:22px;background:#f5b800;border-radius:3px}}
.who{{display:flex;align-items:center;gap:16px;padding:20px 30px 4px}}.who .nm{{font-size:32px;font-weight:700;color:#1c3a6b}}.who .cl{{color:#6b7a95;font-size:17px}}
.tiles{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;padding:10px 30px 4px}}
.tile{{background:#f4f7fc;border-radius:16px;padding:14px 16px;text-align:center;border:1.5px solid #dbe3f0}}
.tile .v{{font-size:38px;font-weight:700;color:#1c3a6b;line-height:1.2}}.tile .v small{{font-size:20px;color:#6b7a95}}.tile .l{{font-size:16px;color:#4a5670}}.tile.y{{background:#fff8e0;border-color:#f5d36a}}
table{{width:100%;border-collapse:collapse;font-size:17px}}td{{padding:8px 6px;border-bottom:1px solid #e6ebf3;vertical-align:middle}}
th{{font-size:14px;color:#6b7a95;text-align:left;padding:0 6px 4px;font-weight:500}}
.sc{{white-space:nowrap;width:90px}}.sc b{{font-size:22px;color:#1c3a6b}}.rk{{text-align:center;font-size:22px;font-weight:700;color:#1c3a6b;width:80px}}.rk small{{font-size:14px;color:#6b7a95}}
.mut{{color:#6b7a95;font-size:14px}}
.bar{{position:relative;height:12px;background:#e9eef6;border-radius:6px;width:260px;margin-bottom:3px}}.bar i{{position:absolute;left:0;top:0;bottom:0;background:#1c3a6b;border-radius:6px}}
.bar u{{position:absolute;top:-4px;bottom:-4px;width:3px;margin-left:-1.5px;background:#f5b800;border-radius:2px}}
.cr{{display:grid;grid-template-columns:260px 1fr 110px;align-items:center;gap:12px;padding:5px 0;font-size:16.5px}}
.bar.big{{width:auto;height:16px;border-radius:8px}}.bar.big i{{border-radius:8px;background:#5b7bb0}}.bar.big i.hi{{background:#1f8a5b}}.bar.big i.lo{{background:#d0622f}}
.cv{{text-align:right}}.cv b{{font-size:19px}}.cv small{{color:#6b7a95}}
.lg{{display:flex;gap:18px;font-size:14px;color:#4a5670;margin:2px 0 4px}}.lg span:before{{content:'';display:inline-block;width:14px;height:10px;border-radius:3px;margin-right:6px;background:var(--c)}}
.boxes{{display:grid;gap:14px;padding:16px 30px 6px}}
.bx{{border-radius:16px;padding:14px 18px;border:2px solid var(--c);background:var(--b)}}.bx h3{{font-size:19px;color:var(--c);margin-bottom:6px}}
.bx ul{{padding-left:22px;font-size:16.5px;line-height:1.65}}
.g{{--c:#1f8a5b;--b:#effaf4}}.o{{--c:#c4541f;--b:#fff4ec}}.bl{{--c:#1c3a6b;--b:#f2f6fc}}
.ft{{display:flex;justify-content:space-between;align-items:flex-end;padding:16px 30px 24px;font-size:15px;color:#6b7a95}}.ft b{{font-family:F;color:#1c3a6b;font-size:19px}}
</style><body><div class="wrap">
<div class="hd"><img src="logo.png"><div><h1>รายงานผลการเรียนรายบุคคล</h1><p>วิชาคณิตศาสตร์ (เตรียมสอบแข่งขัน) · ประจำเดือน{MONTH}</p></div><div class="br">Math by<br>T'Yasmin</div></div>
<div class="who"><div><div class="nm">{nm}</div><div class="cl">ชั้น ป.5 · ผลรวมจากการสอบ {sum(t[1] is not None for t in s["tests"])} ชุด ({b} ข้อ)</div></div></div>
<div class="tiles"><div class="tile"><div class="v">{a}<small> / {b}</small></div><div class="l">ข้อที่ทำถูกทั้งหมด</div></div>
<div class="tile"><div class="v">{pct}<small>%</small></div><div class="l">ร้อยละที่ทำถูก (ห้องเฉลี่ย {round(100*sum(OVP)/len(OVP))}%)</div></div>
<div class="tile y"><div class="v">{s["rank"]}<small> / {N}</small></div><div class="l">อันดับในห้องเดือนนี้ {rk_note}</div></div></div>
<div class="sec"><h2>คะแนนแต่ละชุด</h2><div class="lg"><span style="--c:#1c3a6b">คะแนนของน้อง</span><span style="--c:#f5b800">ค่าเฉลี่ยห้อง</span></div>
<table><tr><th>ชุดทดสอบ</th><th>คะแนน</th><th>เทียบกับห้อง</th><th style="text-align:center">อันดับ</th></tr>{trs}</table></div>
<div class="sec"><h2>ผลตามหัวข้อ</h2><div class="lg"><span style="--c:#1f8a5b">จุดแข็ง (70% ขึ้นไป)</span><span style="--c:#5b7bb0">พอใช้</span><span style="--c:#d0622f">ควรพัฒนา</span><span style="--c:#f5b800">ค่าเฉลี่ยห้อง</span></div>{crow}</div>
<div class="boxes"><div class="bx g"><h3>✅ จุดแข็ง</h3><ul>{li(st)}</ul></div>
<div class="bx o"><h3>⚠️ จุดอ่อน</h3><ul>{li(wk) or '<li>ไม่มีหัวข้อที่ต่ำกว่าเกณฑ์</li>'}</ul></div>
<div class="bx o" style="--c:#a8741a;--b:#fffaeb"><h3>🎯 จุดที่ต้องพัฒนา</h3><ul>{li(dev)}</ul></div>
<div class="bx bl"><h3>🏠 คำแนะนำสำหรับฝึกที่บ้าน</h3><ul>{li(tips)}</ul></div></div>
<div class="ft"><span>* อันดับคิดจากร้อยละข้อที่ทำถูกรวมทุกชุดที่เข้าสอบ</span><span>ครูยาสมิน · <b>Math by T'Yasmin</b></span></div>
</div></body>'''
    open(f'r_{j}.html', 'w', encoding='utf-8').write(html)
    return s
if __name__ == '__main__':
    for j in map(int, sys.argv[1:] or ['0']): build(j); print('ok', NAMES[j])
