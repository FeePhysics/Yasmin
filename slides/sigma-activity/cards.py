# กิจกรรมปรับทัศนคติ ป.4 · Sigma Junior Class
# การ์ด 2 แบบ ขนาด A5 (พิมพ์ A4 แนวนอน ได้ 2 ใบ แล้วตัดครึ่ง)
#   1) จดหมายถึงครู — เด็กบอกความรู้สึก/ฟีดแบค (ไม่ต้องใส่ชื่อก็ได้)
#   2) การ์ดเป้าหมาย — พากลับบ้านไปติดโต๊ะทำการบ้าน มีช่องระบายดาวรายสัปดาห์
# โทนเด็ก: ชมพู ฟ้า ม่วง (สีพาสเทล ส่วนใหญ่เป็นเส้น ประหยัดหมึก)
INK, GR = '#2E2A4F', '#9C97B8'
PK, PKL, BL, BLL, PU, PUL = '#E8609E', '#FDE8F2', '#3E8EDB', '#E2EFFC', '#8660D6', '#EEE7FB'
TEAL = PU

def ff(fam, file, ws):
    return ''.join(f"@font-face{{font-family:{fam};font-weight:{w};src:url(ff/{file}-{sc}-{w}-normal.woff2){';unicode-range:U+0000-00FF' if sc == 'latin' else ''}}}" for w in ws for sc in ('thai', 'latin'))
CSS = ff('Mali', 'mali', (500, 600, 700)) + ff('PX', 'ibm-plex-sans-thai', (400, 600)) + f'''
@page{{size:297mm 210mm;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Mali,sans-serif;color:{INK}}}
.sheet{{width:297mm;height:210mm;display:flex;position:relative;page-break-after:always}}
.sheet:after{{content:"";position:absolute;left:148.5mm;top:4mm;bottom:4mm;border-left:.3mm dashed #E9D5F5}}
.cut{{position:absolute;left:146.5mm;top:1mm;font-size:8pt;color:#D8C8EE}}
.card{{width:148.5mm;height:210mm;padding:9mm 10mm 8mm;display:flex;flex-direction:column}}
.top{{display:flex;justify-content:space-between;align-items:center;font-family:PX;font-size:7.5pt;letter-spacing:1mm;font-weight:600;color:{GR}}}
h1{{font-size:21pt;font-weight:700;line-height:1.3;margin-top:2.5mm}}h1 em{{font-style:normal;color:{PK}}}
.lead{{font-size:10pt;font-weight:500;color:#5B5680;line-height:1.5;margin-top:1mm}}
.q{{margin-top:4.2mm}}.q>b{{display:flex;align-items:center;gap:2mm;font-size:11pt;font-weight:600;line-height:1.4}}
.q>b i{{flex:none;font-style:normal;width:6mm;height:6mm;border-radius:50%;background:{TEAL};color:#fff;font-size:9pt;display:flex;align-items:center;justify-content:center}}
.q>b i.pk{{background:{PK}}}.q>b i.bl{{background:{BL}}}.q>b i.pu{{background:{PU}}}
.faces{{display:flex;justify-content:space-between;margin-top:2mm;padding:0 1mm}}
.faces div{{display:flex;flex-direction:column;align-items:center;gap:.8mm;font-size:8.5pt;font-weight:500;color:#5B5680}}.faces svg{{width:15mm;height:15mm}}
.chk{{display:flex;gap:3mm;margin-top:2mm;flex-wrap:wrap}}
.chk span{{display:flex;align-items:center;gap:1.6mm;font-size:10pt;font-weight:500;border:.3mm solid {BL};background:{BLL};border-radius:4mm;padding:.8mm 3mm}}
.chk span:before{{content:"";width:3.6mm;height:3.6mm;border:.35mm solid {INK};border-radius:1mm;background:#fff}}
.ln{{border-bottom:.3mm dotted #B3AECB;height:7.6mm}}
.box{{border:.35mm solid {PU};background:#fff;border-radius:4mm;padding:2mm 3.5mm 1mm;margin-top:1.8mm}}
.box small{{font-size:9.5pt;font-weight:600;color:{TEAL}}}
.box:nth-of-type(3n+1){{border-color:{PK}}}.box:nth-of-type(3n+1) small{{color:{PK}}}.box:nth-of-type(3n+2){{border-color:{BL}}}.box:nth-of-type(3n+2) small{{color:{BL}}}.box:nth-of-type(3n){{border-color:{PU}}}
.foot{{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end;font-size:9pt;font-weight:500;color:#5B5680}}
.foot .nm{{display:flex;align-items:flex-end;gap:1.5mm}}.foot .nm i{{display:inline-block;width:34mm;border-bottom:.3mm dotted {INK}}}
.note{{font-size:8.5pt;color:{GR};font-weight:500}}
/* การ์ดเป้าหมาย */
.goal{{border:.6mm solid {TEAL};border-radius:5mm;padding:2.5mm 4mm 1.5mm;margin-top:3.5mm;position:relative}}
.goal small{{position:absolute;top:-3mm;left:4mm;background:#fff;padding:0 2mm;font-size:10pt;font-weight:700;color:{TEAL}}}
.goal .ln{{height:8.4mm}}
.goal.pk{{border-color:{PK}}}.goal.pk small{{color:{PK}}}.goal.bl{{border-color:{BL}}}.goal.bl small{{color:{BL}}}
.steps div{{display:flex;align-items:flex-end;gap:2.5mm;height:8.2mm;border-bottom:.3mm dotted #B3AECB}}
.steps em{{font-style:normal;font-size:9pt;font-weight:700;margin-bottom:1mm;flex:none}}.steps em.pk,.trk td.pk{{color:{PK}}}.steps em.bl,.trk td.bl{{color:{BL}}}.steps em.pu,.trk td.pu{{color:{PU}}}
.how{{font-size:8.6pt;font-weight:500;color:#5B5680;margin-top:1mm;line-height:1.45}}.how b{{font-weight:700;color:{PU}}}
.trk{{width:100%;border-collapse:collapse;margin-top:1.6mm;table-layout:fixed}}.trk th{{font-size:8pt;font-weight:600;color:#5B5680;padding-bottom:.6mm}}.trk th:first-child,.trk td:first-child{{width:17mm;text-align:left;font-size:8.6pt;font-weight:700}}
.trk td{{text-align:center;height:5.6mm;padding:0}}.trk td span{{display:inline-block;width:5.2mm;height:5.2mm;border:.35mm solid #B3AECB;border-radius:1.2mm}}
.trk tr.st td{{height:9mm}}.trk tr.st td:first-child{{font-size:8pt;color:{PU}}}.trk tr.st svg{{width:8.6mm;height:8.6mm;vertical-align:middle}}
.say{{display:flex;flex-wrap:wrap;gap:1.6mm;margin-top:1.8mm}}
.say span{{font-size:9pt;font-weight:600;border-radius:3mm;padding:.6mm 2.6mm}}.say span:nth-child(3n+1){{background:{PKL};color:#B83C77}}.say span:nth-child(3n+2){{background:{BLL};color:#2867A8}}.say span:nth-child(3n){{background:{PUL};color:#6544B0}}
.stars{{display:grid;grid-template-columns:repeat(8,1fr);gap:1.4mm;margin-top:2mm}}
.stars div{{display:flex;flex-direction:column;align-items:center;font-size:7.5pt;font-weight:500;color:#5B5680}}.stars svg{{width:11mm;height:11mm}}
.sig{{display:flex;justify-content:space-between;gap:3mm;font-size:9pt;font-weight:500;margin-top:3mm}}.sig span{{display:flex;align-items:flex-end;gap:1mm;white-space:nowrap}}.sig i{{display:inline-block;width:22mm;border-bottom:.3mm dotted {INK}}}
.draw{{flex:1;min-height:18mm;margin-top:3mm;border:.4mm dashed {BL};border-radius:4mm;position:relative}}
/* การ์ดเป้าหมายมี 3 กรอบบน → บีบระยะเล็กน้อย */
.g .q{{margin-top:3mm}}.g .goal{{margin-top:3.2mm}}.g .goal .ln{{height:7.2mm}}.g .steps div{{height:7mm}}.g .draw{{min-height:12mm}}
.draw small{{position:absolute;left:3.5mm;top:1.6mm;font-size:9pt;font-weight:600;color:{BL}}}
'''
def face(k):  # 0 = เศร้ามาก … 4 = สนุกมาก
    curve = [-9, -4, 0, 5, 10][k]; my = 33 - curve / 2
    mouth = f'<path d="M15,{my} Q25,{my + curve} 35,{my}" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>' if curve else f'<line x1="16" y1="33" x2="34" y2="33" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>'
    return (f'<svg viewBox="0 0 50 50"><circle cx="25" cy="25" r="22" fill="{["#F4F3F8", BLL, PUL, PKL, PKL][k]}" stroke="{INK}" stroke-width="2.2"/>'
            f'<circle cx="17.5" cy="20" r="2.6" fill="{INK}"/><circle cx="32.5" cy="20" r="2.6" fill="{INK}"/>{mouth}</svg>')
STAR = (f'<svg viewBox="0 0 50 50"><polygon points="25,4 31,18 46,19 34.5,29 38,44 25,36 12,44 15.5,29 4,19 19,18" fill="#fff" stroke="{PU}" stroke-width="2.4" stroke-linejoin="round"/></svg>')
TOP = '<div class="top"><span>SIGMA JUNIOR CLASS</span><span>{}</span></div>'
lines = lambda n: '<div class="ln"></div>' * n

letter = (TOP.format('จดหมายถึงครู') + '<h1>ถึง <em>ครูยาสมิน</em><br>และเพื่อน ๆ คลาสซิกม่า</h1>'
          '<div class="lead">ครูอยากรู้ว่าหนูรู้สึกอย่างไร ตอบตามจริงได้เลยนะ ไม่มีคำตอบไหนผิด<br>และไม่ต้องเขียนชื่อก็ได้จ้ะ</div>'
          '<div class="q"><b><i class="pk">1</i>ตอนนี้หนูรู้สึกกับการเรียนที่ซิกม่าแบบไหน (วงกลม 1 หน้า)</b><div class="faces">'
          + ''.join(f'<div>{face(k)}{t}</div>' for k, t in enumerate(['ไม่ไหวเลย', 'ยากจัง', 'เฉย ๆ', 'ชอบนะ', 'สนุกมาก'])) + '</div></div>'
          '<div class="q"><b><i class="bl">2</i>โจทย์ที่เรียน สำหรับหนู…</b><div class="chk"><span>ง่ายไป</span><span>พอดี ท้าทายดี</span><span>ยากไป</span><span>ยากมาก จนอยากหยุด</span></div></div>'
          '<div class="q"><b><i class="pu">3</i>เติมประโยคให้จบนะ</b>'
          '<div class="box"><small>สิ่งที่หนูชอบในคลาสนี้ คือ</small>' + lines(1) + '</div>'
          '<div class="box"><small>เรื่องที่หนูรู้สึกว่ายาก / ยังไม่เข้าใจ คือ</small>' + lines(1) + '</div>'
          '<div class="box"><small>อยากให้ครูช่วย หรือสอนแบบนี้</small>' + lines(1) + '</div>'
          '<div class="box"><small>อยากบอกครู / บอกเพื่อน ๆ ว่า</small>' + lines(2) + '</div></div>'
          '<div class="foot"><span class="nm">ชื่อ (ไม่ใส่ก็ได้) <i></i></span><span class="note">ครูอ่านทุกใบ ขอบคุณที่บอกครูนะ</span></div>')

goal = (TOP.format('ติดไว้ที่โต๊ะทำการบ้าน') + '<h1>เป้าหมาย<em>ของฉัน</em></h1>'
        '<div class="lead">ฉันชื่อ ……………………………… คนเจ๋งคลาสซิกม่า</div>'
        '<div class="goal pk"><small>ภายในเทอมนี้ ฉันอยาก…</small>' + lines(2) + '</div>'
        '<div class="goal bl"><small>เพราะว่า…</small>' + lines(1) + '</div>'
        '<div class="goal"><small>พลังพิเศษของฉัน: สิ่งที่ฉันทำได้ดีอยู่แล้ว</small>' + lines(1) + '</div>'
        '<div class="q"><b><i class="pk">1</i>3 สิ่งเล็ก ๆ ที่ฉันจะทำทุกสัปดาห์</b><div class="steps">' + ''.join(f'<div><em class="{c}">ข้อ {n}</em></div>' for n, c in ((1, 'pk'), (2, 'bl'), (3, 'pu'))) + '</div></div>'
        '<div class="q"><b><i class="bl">2</i>เมื่อเจอโจทย์ยาก ฉันจะบอกตัวเองว่า…</b>'
        '<div class="say"><span>ยังทำไม่ได้ ไม่ได้แปลว่าทำไม่ได้</span><span>ค่อย ๆ อ่านอีกรอบ</span><span>ผิดได้ แล้วเรียนรู้</span><span>ถามครูได้เสมอ</span></div></div>'
        '<div class="q"><b><i class="pu">3</i>ตารางติ๊กของฉัน</b><div class="how">ทำข้อไหนแล้ว ติ๊ก ✓ ในช่องของสัปดาห์นั้น · <b>ติ๊กครบ 3 ช่องในแถวตั้ง = ระบายดาว 1 ดวง</b></div>'
        '<table class="trk"><tr><th>สัปดาห์ที่</th>' + ''.join(f'<th>{i}</th>' for i in range(1, 9)) + '</tr>'
        + ''.join(f'<tr><td class="{c}">ข้อ {n}</td>' + '<td><span></span></td>' * 8 + '</tr>' for n, c in ((1, 'pk'), (2, 'bl'), (3, 'pu')))
        + '<tr class="st"><td>ครบ 3 ข้อ</td>' + f'<td>{STAR}</td>' * 8 + '</tr></table></div>'
        '<div class="draw"><small>วาดรูปตัวฉัน ตอนที่ทำเป้าหมายสำเร็จแล้ว</small></div>'
        '<div class="sig"><span>ลงชื่อฉัน <i></i></span><span>ครูยาสมิน <i></i></span><span>ผู้ปกครอง <i></i></span></div>')

def sheet(card, c=''): return f'<div class="sheet"><span class="cut">✂</span><div class="card {c}">{card}</div><div class="card {c}">{card}</div></div>'
for name, card in (('letter', letter), ('goal', goal)):
    open(f'{name}.html', 'w', encoding='utf-8').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body>{sheet(card, 'g' if name == 'goal' else '')}<script>document.fonts.ready.then(()=>document.body.dataset.done=1)</script></body>')
print('ok')
