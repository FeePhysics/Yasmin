# สรุปผลทั้งห้อง (หน้า 1 วิเคราะห์ภาพรวม · หน้า 2 เรียงลำดับคะแนน) · ข้อมูลอยู่ใน data.py (ไม่ขึ้น git)
# python3 -B overview.py  →  overview.html
exec(open('data.py', encoding='utf-8').read())
N, Q = len(NAMES), len(TOPIC)
assert all(len(r) == N for r in T) and len(T) == Q and all(len(r) == len(T64N) for r in T64)
R = [sum(T[q][j] == '1' for q in range(Q)) for j in range(N)]
B = [sum(T[q][j] == '-' for q in range(Q)) for j in range(N)]
assert R == SHEET_RIGHT, (R, SHEET_RIGHT)
assert B == SHEET_BLANK, (B, SHEET_BLANK)
QP = [sum(c == '1' for c in T[q]) / N for q in range(Q)]
def p64(q):
    r = T64[MAP64[q] - 1]; d = [c for c in r if c != '-']; return sum(c == '1' for c in d) / len(r)
QP64 = [p64(q) for q in range(Q)]
S64 = {n: sum(T64[MAP64[q] - 1][j] == '1' for q in range(Q)) for j, n in enumerate(T64N) if any(T64[k][j] != '-' for k in range(15))}
PASS = 0.5
avg = sum(R) / N
srt = sorted(R); med = (srt[N // 2] if N % 2 else (srt[N // 2 - 1] + srt[N // 2]) / 2)
npass = sum(r / Q >= PASS for r in R)
rank = [1 + sum(x > R[j] for x in R) for j in range(N)]
GRP = {'เศษส่วนและทศนิยม': [1, 3, 4, 6, 8, 9], 'เรขาคณิต': [5, 7, 10, 11], 'สถิติ': [2, 12], 'โจทย์ปัญหาประยุกต์': [13, 14]}
assert sorted(sum(GRP.values(), [])) == list(range(1, 15))
GP = {g: sum(QP[q - 1] for q in v) / len(v) for g, v in GRP.items()}
GP64 = {g: sum(QP64[q - 1] for q in v) / len(v) for g, v in GRP.items()}
zero = [NAMES[j] for j in range(N) if R[j] == 0]
allwrong = [NAMES[j] for j in range(N) if R[j] == 0 and B[j] == 0]
BANDS = [('0', lambda r: r == 0), ('1–3', lambda r: 1 <= r <= 3), ('4–6', lambda r: 4 <= r <= 6), ('7–9', lambda r: 7 <= r <= 9), ('10–14', lambda r: r >= 10)]
BC = [sum(f(r) for r in R) for _, f in BANDS]; assert sum(BC) == N
print('R', R, 'avg', round(avg, 2), 'med', med, 'pass', npass, 'rank', rank, 'GP', {k: round(v * 100) for k, v in GP.items()})

def ff(fam, file, ws):
    return ''.join(f"@font-face{{font-family:{fam};font-weight:{w};src:url(../report/ff/{file}-{sc}-{w}-normal.woff2){';unicode-range:U+0000-00FF' if sc == 'latin' else ''}}}" for w in ws for sc in ('thai', 'latin'))
INK, SUB, LINE, NV, GD, MD, LO, TRK, YEL = '#1F2A44', '#5D6680', '#E3E7EF', '#1F3C78', '#2E8B57', '#6B8BC3', '#E07B39', '#E9ECF3', '#E8A317'
col = lambda p: GD if p >= .7 else MD if p >= .5 else LO
pc = lambda p: f'{round(p * 100)}%'
CSS = ff('PX', 'ibm-plex-sans-thai', (400, 600)) + f'''
@page{{size:A4;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}body{{font-family:PX,sans-serif;color:{INK};font-size:9.5pt}}
.pg{{width:210mm;height:297mm;padding:0 0 9mm;position:relative;overflow:hidden;page-break-after:always;background:#F6F8FB;display:flex;flex-direction:column}}
.hd{{background:{NV};color:#fff;padding:5.5mm 12mm 4.5mm}}.hd .k{{font-size:8.5pt;font-weight:600;color:#F3C969}}
.hd h1{{font-size:19pt;font-weight:600;line-height:1.35;margin-top:1mm}}.hd p{{font-size:9.5pt;opacity:.85;margin-top:.5mm}}
.bd{{padding:5mm 12mm 0;display:flex;flex-direction:column;gap:3mm;flex:1;min-height:0}}
.kp{{display:grid;grid-template-columns:repeat(5,1fr);gap:3mm}}.kp div{{background:#fff;border-radius:3mm;padding:2mm 4mm;border:.3mm solid {LINE}}}
.kp small{{display:block;white-space:nowrap;font-size:8.5pt;color:{SUB}}}.kp b{{font-size:16pt;font-weight:600;line-height:1.3}}.kp span{{font-size:9pt;color:{SUB}}}
.cd{{background:#fff;border-radius:3mm;padding:3mm 5mm;border:.3mm solid {LINE}}}
h2{{font-size:11.5pt;font-weight:600;margin-bottom:2mm;display:flex;align-items:center;gap:2mm}}h2 i{{font-style:normal;background:{NV};color:#fff;border-radius:1.2mm;width:5.5mm;height:5.5mm;display:inline-flex;align-items:center;justify-content:center;font-size:9pt}}
.lg{{display:flex;gap:4mm;font-size:8pt;color:{SUB};margin-bottom:1.5mm;align-items:center;flex-wrap:wrap}}.lg em{{display:inline-block;width:3mm;height:3mm;border-radius:.8mm;vertical-align:-.4mm;margin-right:1mm}}
.qr{{display:grid;grid-template-columns:6mm 82mm 1fr 11mm;align-items:center;gap:2mm;height:4.85mm}}
.qr .n{{font-weight:600;color:{SUB};text-align:right}}.qr .t{{font-size:8.6pt;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}.qr .v{{font-weight:600;text-align:right}}
.tr{{position:relative;height:3mm;background:{TRK};border-radius:1.5mm}}.tr .f{{position:absolute;left:0;top:0;bottom:0;border-radius:1.5mm}}
.tr .m{{position:absolute;top:-1mm;bottom:-1mm;width:.7mm;margin-left:-.35mm;background:{INK};border-radius:.3mm}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:4mm}}
.gr{{display:grid;grid-template-columns:30mm 1fr 10mm;gap:2mm;align-items:center;height:5.4mm;font-size:8.8pt}}.gr .v{{font-weight:600;text-align:right}}
.hist{{display:flex;align-items:flex-end;gap:3mm;height:21mm;padding-top:3mm}}.hist div{{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%}}
.hist b{{font-size:9pt;font-weight:600}}.hist i{{display:block;width:100%;border-radius:1.5mm 1.5mm 0 0;background:{MD}}}.hist span{{font-size:8pt;color:{SUB};margin-top:1mm}}
ul{{padding-left:4.5mm;line-height:1.5;font-size:9pt}}li{{margin:.3mm 0}}li b{{font-weight:600}}
.av{{background:#EAF4EE;border:.3mm solid #BFDCCB;border-radius:3mm;padding:2mm 4mm;font-size:9pt;line-height:1.5}}.av b{{color:#1F6B42}}
.nt{{background:#FFF7E6;border:.3mm solid #F1D9A6;border-radius:3mm;padding:2.5mm 4mm;font-size:8.8pt;line-height:1.55}}
.ft{{position:absolute;left:12mm;right:12mm;bottom:4mm;display:flex;justify-content:space-between;font-size:7.8pt;color:#9AA2B5}}
table{{width:100%;border-collapse:collapse;background:#fff;border-radius:3mm;overflow:hidden}}
th{{white-space:nowrap;font-size:8.3pt;font-weight:600;color:{SUB};text-align:left;padding:2mm 1.8mm;line-height:1.35;background:#EEF1F7}}td{{white-space:nowrap;padding:0 1.8mm;height:12.6mm;border-top:.3mm solid {LINE};font-size:10pt}}
tr.al td{{height:7mm;background:#EAF4EE;color:#1F6B42;font-weight:600;font-size:8.8pt;text-align:center;border-top:.5mm dashed #2E8B57}}
td.c,th.c{{text-align:center}}.rk{{display:inline-flex;width:8mm;height:8mm;border-radius:50%;align-items:center;justify-content:center;font-weight:600;background:#EEF1F7}}
.r1{{background:#F6C445}}.r2{{background:#D5DAE3}}.r3{{background:#E6B48A}}.nm{{font-weight:600;font-size:10.5pt}}
.sc b{{font-size:12pt;font-weight:600}}.sc span{{color:{SUB};font-size:9pt}}
.st{{display:inline-block;white-space:nowrap;font-size:8.3pt;font-weight:600;border-radius:5mm;padding:.6mm 2.6mm}}.ok{{background:#E3F2EA;color:{GD}}}.no{{background:#FCEBDD;color:#B65A1E}}
.sm{{font-size:8.8pt;color:{SUB}}}
'''
FT = lambda n: f'<div class="ft"><span>* เกณฑ์ผ่าน = ถูกตั้งแต่ 50% ขึ้นไป (7 ข้อจาก 14) · ข้อมูลจากชีต P.4 Piraya – STD Performance Overview</span><span>ครูยาสมิน · Sigma Junior Class · {n}/2</span></div>'
HEAD = lambda t: (f'<div class="hd"><div class="k">SIGMA JUNIOR CLASS · ป.4 {SCHOOL}</div><h1>{t}</h1>'
                  f'<p>ทดสอบหลังติว ชุดที่ 1 · 14 ข้อ (ข้อสอบคล้าย TEDET ป.5 ปี 2564) · ผู้สอบ {N} คน</p></div>')

# ---------- หน้า 1 วิเคราะห์ภาพรวม ----------
above = sorted((j for j in range(N) if R[j] > avg), key=lambda j: (-R[j], NAMES[j])); nabove = len(above)
above_txt = ' · '.join(f'<span style="white-space:nowrap">{NAMES[j]} ({R[j]})</span>' for j in above)
assert nabove == 6 and sum(R) == 50 and all(R[j] >= 4 for j in above)
best = max(R); bestn = '、'.join(NAMES[j] for j in range(N) if R[j] == best).replace('、', ', ')
kp = (f'<div class="kp"><div><small>คะแนนเฉลี่ยห้อง</small><b>{avg:.1f}</b> <span>/ 14 ({pc(avg / Q)})</span></div>'
      f'<div><small>มัธยฐาน</small><b>{med:g}</b> <span>/ 14</span></div>'
      f'<div><small>คะแนนสูงสุด</small><b>{best}</b> <span>/ 14</span></div>'
      f'<div><small>สูงกว่าค่าเฉลี่ยห้อง</small><b>{nabove}</b> <span>จาก {N} คน</span></div>'
      f'<div><small>ผ่านเกณฑ์ 50%</small><b>{npass}</b> <span>จาก {N} คน</span></div></div>'
      f'<div class="av">⭐ <b>คะแนนสูงกว่าค่าเฉลี่ยห้อง ({avg:.1f} คะแนน):</b> {above_txt}</div>')
qrows = ''.join(f'<div class="qr"><span class="n">{q + 1}</span><span class="t">{TOPIC[q]}</span>'
                f'<div class="tr"><div class="f" style="width:{QP[q] * 100:.1f}%;background:{col(QP[q])}"></div><div class="m" style="left:{QP64[q] * 100:.1f}%"></div></div>'
                f'<span class="v">{pc(QP[q])}</span></div>' for q in range(Q))
grows = ''.join(f'<div class="gr"><span>{g}</span><div class="tr"><div class="f" style="width:{p * 100:.1f}%;background:{col(p)}"></div><div class="m" style="left:{GP64[g] * 100:.1f}%"></div></div><span class="v">{pc(p)}</span></div>' for g, p in GP.items())
mx = max(BC)
hist = '<div class="hist">' + ''.join(f'<div><b>{c}</b><i style="height:{c / mx * 100 * .72:.1f}%"></i><span>{lbl} ข้อ</span></div>' for (lbl, _), c in zip(BANDS, BC)) + '</div>'
lo = sorted(sorted(range(Q), key=lambda q: QP[q])[:4])
hi = sorted(range(Q), key=lambda q: -QP[q])[:2]
up = [q for q in range(Q) if QP[q] - QP64[q] >= .2]
assert up == [4], up
find = (f'<ul><li><b>ทำได้ดีที่สุด:</b> ข้อ {hi[0] + 1} พื้นที่บนกระดาษกราฟ ({pc(QP[hi[0]])}) ข้อ {hi[1] + 1} กราฟเส้น และข้อ 12 แผนภูมิแท่ง ({pc(QP[hi[1]])})</li>'
        f'<li><b>พัฒนาขึ้นชัด:</b> ข้อ 5 พื้นที่บนกระดาษกราฟ จาก {pc(QP64[4])} ตอนทำ TEDET 64 เป็น {pc(QP[4])}</li>'
        f'<li><b>ยังยากมาก:</b> ข้อ {", ".join(str(q + 1) for q in lo)} ถูกไม่เกิน {pc(max(QP[q] for q in lo))} (ข้อ 6, 10 ไม่มีใครถูก)</li>'
        f'<li><b>คะแนนห่างกันมาก:</b> สูงสุด {best} ข้อ แต่ {len(zero)} คนได้ 0 ข้อ และเกือบทุกข้อต่ำกว่าตอนทำ TEDET 64</li></ul>')
plan = ('<ul><li>ทบทวน <b>เศษส่วน</b> ก่อนเรื่องใหม่: ลบเศษส่วนคละ (ข้อ 6), เศษส่วนของจำนวน (ข้อ 8)</li>'
        '<li>ฝึก <b>วาดรูปแล้วแยกส่วน</b> สำหรับพื้นที่/ความยาวรอบรูป (ข้อ 7, 10, 11)</li>'
        '<li>ฝึก <b>อ่านโจทย์ยาว แล้วเขียนสิ่งที่โจทย์ให้</b> (ข้อ 13, 14) และทศนิยม (ข้อ 1, 4)</li>'
        '<li>คนที่ได้ต่ำกว่า 3 ข้อ เริ่มจากโจทย์ระดับ ป.4 ก่อน แล้วค่อยขยับขึ้น</li></ul>')
note = (f'<div class="nt">⚠️ <b>ฝากครูตรวจ:</b> {", ".join(allwrong)} ได้ 0/14 และในชีตบันทึกเป็น "ผิด" ทุกข้อ (ไม่มี "ทำไม่ได้" เลย) '
        f'ถ้าน้องไม่ได้สอบ หรือส่งกระดาษเปล่า ควรแก้ในชีต เพราะค่าเฉลี่ยของห้องจะเปลี่ยน</div>')
p1 = (f'<div class="pg">{HEAD("วิเคราะห์ภาพรวมคะแนนทั้งห้อง")}<div class="bd">{kp}'
      f'<div class="cd"><h2><i>1</i>ร้อยละที่ถูกรายข้อ</h2><div class="lg"><span><em style="background:{GD}"></em>70% ขึ้นไป</span>'
      f'<span><em style="background:{MD}"></em>50–69%</span><span><em style="background:{LO}"></em>ต่ำกว่า 50%</span>'
      f'<span><em style="background:{INK};width:.8mm"></em>ห้องทำข้อคู่กันใน TEDET 64</span></div>{qrows}</div>'
      f'<div class="two"><div class="cd"><h2><i>2</i>ผลตามหมวด</h2>{grows}<div class="sm" style="margin-top:1.5mm">เส้นดำ = ผลหมวดเดียวกันตอนทำ TEDET 64</div></div>'
      f'<div class="cd"><h2><i>3</i>จำนวนนักเรียนตามคะแนน</h2>{hist}</div></div>'
      f'<div class="two"><div class="cd"><h2><i>4</i>สิ่งที่เห็นจากผลสอบ</h2>{find}</div><div class="cd"><h2><i>5</i>แผนการสอนต่อ</h2>{plan}</div></div>'
      f'{note}</div>{FT(1)}</div>')

# ---------- หน้า 2 เรียงลำดับ ----------
order = sorted(range(N), key=lambda j: (-R[j], NAMES[j]))
rows = ''; avgline = False
for j in order:
    r, p = R[j], R[j] / Q; rk = rank[j]
    if r < avg and not avgline:
        avgline = True; rows += f'<tr class="al"><td colspan="9">— เส้นค่าเฉลี่ยห้อง {avg:.1f} คะแนน · เหนือเส้นนี้ {nabove} คน —</td></tr>'
    t64 = S64.get(NAMES[j]); t64s = f'{t64}/14' if t64 is not None else '–'
    rows += (f'<tr><td class="c"><span class="rk {"r" + str(rk) if rk <= 3 else ""}">{rk}</span></td><td class="nm">{NAMES[j]}</td>'
             f'<td class="sc"><b>{r}</b> <span>/ 14</span></td><td style="width:26mm"><div class="tr" style="height:3.4mm"><div class="f" style="width:{p * 100:.1f}%;background:{col(p)}"></div></div></td>'
             f'<td class="c" style="font-weight:600">{pc(p)}</td><td class="c sm">{Q - r - B[j]} / {B[j]}</td>'
             f'<td class="c"><span class="st {"ok" if r > avg else "no"}">{"▲ สูงกว่า" if r > avg else "▼ ต่ำกว่า"}</span></td>'
             f'<td class="c"><span class="st {"ok" if p >= PASS else "no"}">{"ผ่าน" if p >= PASS else "ต้องติวเพิ่ม"}</span></td><td class="c sm">{t64s}</td></tr>')
p2 = (f'<div class="pg">{HEAD("เรียงลำดับคะแนน")}<div class="bd">'
      f'<table><tr><th class="c">อันดับ</th><th>ชื่อ</th><th>คะแนน</th><th></th><th class="c">ร้อยละ</th><th class="c">ผิด /<br>ทำไม่ได้</th><th class="c">เทียบ<br>ค่าเฉลี่ยห้อง</th><th class="c">สถานะ</th><th class="c">TEDET 64<br>ข้อคู่กัน</th></tr>{rows}</table>'
      f'<div class="sm" style="line-height:1.6">• คะแนนเท่ากันได้อันดับเดียวกัน · ช่อง "TEDET 64 ข้อคู่กัน" คือคะแนน 14 ข้อเดียวกันตอนทำ TEDET 64 (ไว้ดูการเปลี่ยนแปลง) · "–" = ไม่มีข้อมูล TEDET 64<br>'
      f'• ค่าเฉลี่ยห้อง = {avg:.2f} คะแนน (รวม {sum(R)} คะแนน ÷ {N} คน) จึงต้องได้ 4 ข้อขึ้นไปถึงจะสูงกว่าค่าเฉลี่ย<br>• หน้านี้สำหรับครู ไม่แนะนำให้แจกนักเรียนหรือผู้ปกครอง</div></div>{FT(2)}</div>')
open('overview.html', 'w', encoding='utf-8').write(f'<!doctype html><meta charset=utf-8><title>สรุปผล ป.4 พีระยา</title><style>{CSS}</style><body>{p1}{p2}<script>document.fonts.ready.then(()=>document.body.dataset.done=1)</script></body>')
