# กิจกรรมปรับทัศนคติ ป.4 · Sigma Junior Class
# การ์ด 2 แบบ ขนาด A5 (พิมพ์ A4 แนวนอน ได้ 2 ใบ แล้วตัดครึ่ง)
#   1) จดหมายถึงครู — เด็กบอกความรู้สึก/ฟีดแบค (ไม่ต้องใส่ชื่อก็ได้)
#   2) การ์ดเป้าหมาย — พากลับบ้านไปติดโต๊ะทำการบ้าน มีช่องระบายดาวรายสัปดาห์
INK, TEAL, TL, TL2, GR = '#1E2B3C', '#0F766E', '#E6F2F0', '#CDE7E3', '#94A3B8'

def ff(fam, file, ws):
    return ''.join(f"@font-face{{font-family:{fam};font-weight:{w};src:url(ff/{file}-{sc}-{w}-normal.woff2){';unicode-range:U+0000-00FF' if sc == 'latin' else ''}}}" for w in ws for sc in ('thai', 'latin'))
CSS = ff('Mali', 'mali', (500, 600, 700)) + ff('PX', 'ibm-plex-sans-thai', (400, 600)) + f'''
@page{{size:297mm 210mm;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Mali,sans-serif;color:{INK}}}
.sheet{{width:297mm;height:210mm;display:flex;position:relative;page-break-after:always}}
.sheet:after{{content:"";position:absolute;left:148.5mm;top:4mm;bottom:4mm;border-left:.3mm dashed #CBD5E1}}
.cut{{position:absolute;left:146.5mm;top:1mm;font-size:8pt;color:#CBD5E1}}
.card{{width:148.5mm;height:210mm;padding:9mm 10mm 8mm;display:flex;flex-direction:column}}
.top{{display:flex;justify-content:space-between;align-items:center;font-family:PX;font-size:7.5pt;letter-spacing:1mm;font-weight:600;color:{GR}}}
h1{{font-size:21pt;font-weight:700;line-height:1.3;margin-top:2.5mm}}h1 em{{font-style:normal;color:{TEAL}}}
.lead{{font-size:10pt;font-weight:500;color:#475569;line-height:1.5;margin-top:1mm}}
.q{{margin-top:4.2mm}}.q>b{{display:flex;align-items:center;gap:2mm;font-size:11pt;font-weight:600;line-height:1.4}}
.q>b i{{flex:none;font-style:normal;width:6mm;height:6mm;border-radius:50%;background:{TEAL};color:#fff;font-size:9pt;display:flex;align-items:center;justify-content:center}}
.faces{{display:flex;justify-content:space-between;margin-top:2mm;padding:0 1mm}}
.faces div{{display:flex;flex-direction:column;align-items:center;gap:.8mm;font-size:8.5pt;font-weight:500;color:#475569}}.faces svg{{width:15mm;height:15mm}}
.chk{{display:flex;gap:3mm;margin-top:2mm;flex-wrap:wrap}}
.chk span{{display:flex;align-items:center;gap:1.6mm;font-size:10pt;font-weight:500;border:.3mm solid #CBD5E1;border-radius:4mm;padding:.8mm 3mm}}
.chk span:before{{content:"";width:3.6mm;height:3.6mm;border:.35mm solid {INK};border-radius:1mm}}
.ln{{border-bottom:.3mm dotted #94A3B8;height:7.6mm}}
.box{{border:.35mm solid {TL2};background:#fff;border-radius:4mm;padding:2mm 3.5mm 1mm;margin-top:1.8mm}}
.box small{{font-size:9.5pt;font-weight:600;color:{TEAL}}}
.foot{{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end;font-size:9pt;font-weight:500;color:#475569}}
.foot .nm{{display:flex;align-items:flex-end;gap:1.5mm}}.foot .nm i{{display:inline-block;width:34mm;border-bottom:.3mm dotted {INK}}}
.note{{font-size:8.5pt;color:{GR};font-weight:500}}
/* การ์ดเป้าหมาย */
.goal{{border:.6mm solid {TEAL};border-radius:5mm;padding:2.5mm 4mm 1.5mm;margin-top:3.5mm;position:relative}}
.goal small{{position:absolute;top:-3mm;left:4mm;background:#fff;padding:0 2mm;font-size:10pt;font-weight:700;color:{TEAL}}}
.goal .ln{{height:8.4mm}}
.steps div{{display:flex;align-items:flex-end;gap:2.5mm;height:8.2mm;border-bottom:.3mm dotted #94A3B8}}
.steps div:before{{content:"";flex:none;width:4mm;height:4mm;border:.4mm solid {INK};border-radius:1mm;margin-bottom:1.4mm}}
.say{{display:flex;flex-wrap:wrap;gap:1.6mm;margin-top:1.8mm}}
.say span{{font-size:9pt;font-weight:600;background:{TL};color:{TEAL};border-radius:3mm;padding:.6mm 2.6mm}}
.stars{{display:grid;grid-template-columns:repeat(8,1fr);gap:1.4mm;margin-top:2mm}}
.stars div{{display:flex;flex-direction:column;align-items:center;font-size:7.5pt;font-weight:500;color:#64748B}}.stars svg{{width:11mm;height:11mm}}
.sig{{display:flex;justify-content:space-between;gap:3mm;font-size:9pt;font-weight:500;margin-top:3mm}}.sig span{{display:flex;align-items:flex-end;gap:1mm;white-space:nowrap}}.sig i{{display:inline-block;width:22mm;border-bottom:.3mm dotted {INK}}}
.draw{{flex:1;min-height:20mm;margin-top:3mm;border:.35mm dashed {TL2};border-radius:4mm;position:relative}}
.draw small{{position:absolute;left:3.5mm;top:1.6mm;font-size:9pt;font-weight:600;color:{TEAL}}}
'''
def face(k):  # 0 = เศร้ามาก … 4 = สนุกมาก
    curve = [-9, -4, 0, 5, 10][k]; my = 33 - curve / 2
    mouth = f'<path d="M15,{my} Q25,{my + curve} 35,{my}" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>' if curve else f'<line x1="16" y1="33" x2="34" y2="33" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>'
    return (f'<svg viewBox="0 0 50 50"><circle cx="25" cy="25" r="22" fill="{TL if k >= 3 else "#F8FAFC"}" stroke="{INK}" stroke-width="2.2"/>'
            f'<circle cx="17.5" cy="20" r="2.6" fill="{INK}"/><circle cx="32.5" cy="20" r="2.6" fill="{INK}"/>{mouth}</svg>')
STAR = (f'<svg viewBox="0 0 50 50"><polygon points="25,4 31,18 46,19 34.5,29 38,44 25,36 12,44 15.5,29 4,19 19,18" fill="#fff" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/></svg>')
TOP = '<div class="top"><span>SIGMA JUNIOR CLASS</span><span>{}</span></div>'
lines = lambda n: '<div class="ln"></div>' * n

letter = (TOP.format('จดหมายถึงครู') + '<h1>ถึง <em>ครูยาสมิน</em><br>และเพื่อน ๆ คลาสซิกม่า</h1>'
          '<div class="lead">ครูอยากรู้ว่าหนูรู้สึกอย่างไร ตอบตามจริงได้เลยนะ ไม่มีคำตอบไหนผิด<br>และไม่ต้องเขียนชื่อก็ได้จ้ะ</div>'
          '<div class="q"><b><i>1</i>ตอนนี้หนูรู้สึกกับการเรียนที่ซิกม่าแบบไหน (วงกลม 1 หน้า)</b><div class="faces">'
          + ''.join(f'<div>{face(k)}{t}</div>' for k, t in enumerate(['ไม่ไหวเลย', 'ยากจัง', 'เฉย ๆ', 'ชอบนะ', 'สนุกมาก'])) + '</div></div>'
          '<div class="q"><b><i>2</i>โจทย์ที่เรียน สำหรับหนู…</b><div class="chk"><span>ง่ายไป</span><span>พอดี ท้าทายดี</span><span>ยากไป</span><span>ยากมาก จนอยากหยุด</span></div></div>'
          '<div class="q"><b><i>3</i>เติมประโยคให้จบนะ</b>'
          '<div class="box"><small>สิ่งที่หนูชอบในคลาสนี้ คือ</small>' + lines(1) + '</div>'
          '<div class="box"><small>เรื่องที่หนูรู้สึกว่ายาก / ยังไม่เข้าใจ คือ</small>' + lines(1) + '</div>'
          '<div class="box"><small>อยากให้ครูช่วย หรือสอนแบบนี้</small>' + lines(1) + '</div>'
          '<div class="box"><small>อยากบอกครู / บอกเพื่อน ๆ ว่า</small>' + lines(2) + '</div></div>'
          '<div class="foot"><span class="nm">ชื่อ (ไม่ใส่ก็ได้) <i></i></span><span class="note">ครูอ่านทุกใบ ขอบคุณที่บอกครูนะ</span></div>')

goal = (TOP.format('ติดไว้ที่โต๊ะทำการบ้าน') + '<h1>เป้าหมาย<em>ของฉัน</em></h1>'
        '<div class="lead">ฉันชื่อ ……………………………… นักคณิตศาสตร์คลาสซิกม่า</div>'
        '<div class="goal"><small>ภายในเทอมนี้ ฉันอยาก…</small>' + lines(2) + '</div>'
        '<div class="goal"><small>เพราะว่า…</small>' + lines(1) + '</div>'
        '<div class="q"><b><i>1</i>3 สิ่งเล็ก ๆ ที่ฉันจะทำทุกสัปดาห์</b><div class="steps"><div></div><div></div><div></div></div></div>'
        '<div class="q"><b><i>2</i>เมื่อเจอโจทย์ยาก ฉันจะบอกตัวเองว่า…</b>'
        '<div class="say"><span>ยังทำไม่ได้ ไม่ได้แปลว่าทำไม่ได้</span><span>ค่อย ๆ อ่านอีกรอบ</span><span>ผิดได้ แล้วเรียนรู้</span><span>ถามครูได้เสมอ</span></div>' + lines(1) + '</div>'
        '<div class="q"><b><i>3</i>ระบายดาว เมื่อทำตาม 3 สิ่งได้ครบในสัปดาห์นั้น</b><div class="stars">'
        + ''.join(f'<div>{STAR}สัปดาห์ {i}</div>' for i in range(1, 9)) + '</div></div>'
        '<div class="draw"><small>วาดรูปตัวฉัน ตอนที่ทำเป้าหมายสำเร็จแล้ว</small></div>'
        '<div class="sig"><span>ลงชื่อฉัน <i></i></span><span>ครูยาสมิน <i></i></span><span>ผู้ปกครอง <i></i></span></div>')

def sheet(card): return f'<div class="sheet"><span class="cut">✂</span><div class="card">{card}</div><div class="card">{card}</div></div>'
for name, card in (('letter', letter), ('goal', goal)):
    open(f'{name}.html', 'w', encoding='utf-8').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body>{sheet(card)}<script>document.fonts.ready.then(()=>document.body.dataset.done=1)</script></body>')
print('ok')
