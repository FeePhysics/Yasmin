# สไลด์นำกิจกรรม "การ์ดครู + การ์ดนักเรียน" · Sigma Junior Class · A4 แนวนอน (ใช้สอนใน GoodNotes / จอ)
# การ์ดครู = จดหมายถึงครู (letter_blue) · การ์ดนักเรียน = การ์ดเป้าหมายของฉัน (half_goal)
def ff(fam, file, ws):
    return ''.join(f"@font-face{{font-family:{fam};font-weight:{w};src:url(ff/{file}-{sc}-{w}-normal.woff2){';unicode-range:U+0000-00FF' if sc == 'latin' else ''}}}" for w in ws for sc in ('thai', 'latin'))
INK, SUB, BG = '#1F2A44', '#56607A', '#FBF7EE'
NV, SKY, SKYL, PU, PUL = '#22408F', '#3F95DA', '#E4F1FC', '#7A5CC9', '#EEE8FB'
GN, GNL, YL, YLL, OL = '#3E8E4F', '#E7F3E3', '#C99A12', '#FBF3D9', '#6E7D32'
CSS = ff('Mali', 'mali', (500, 600, 700)) + ff('PX', 'ibm-plex-sans-thai', (400, 600)) + f'''
@page{{size:297mm 210mm;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Mali,sans-serif;color:{INK}}}
.s{{width:297mm;height:210mm;position:relative;overflow:hidden;background:{BG};padding:16mm 20mm 14mm;display:flex;flex-direction:column;page-break-after:always}}
.s:before{{content:"";position:absolute;right:-30mm;top:-30mm;width:90mm;height:90mm;border-radius:50%;background:var(--blob,{PUL});opacity:.8}}
.s:after{{content:"";position:absolute;left:-22mm;bottom:-26mm;width:62mm;height:62mm;border-radius:50%;background:var(--blob2,{YLL});opacity:.9}}
.s>*{{position:relative;z-index:1}}
.t{{--blob:{SKYL};--blob2:{PUL}}}.g{{--blob:{GNL};--blob2:{YLL}}}
.tag{{display:inline-flex;align-items:center;gap:2.5mm;font-size:11pt;font-weight:700;color:#fff;background:{PU};border-radius:20mm;padding:1.2mm 5mm;align-self:flex-start}}
.t .tag{{background:{NV}}}.g .tag{{background:{GN}}}
h1{{font-size:34pt;font-weight:700;line-height:1.35;margin-top:4mm}}h1 em{{font-style:normal;color:{PU}}}.t h1 em{{color:{NV}}}.g h1 em{{color:{GN}}}
h2{{font-size:24pt;font-weight:700;line-height:1.4;margin-top:3mm}}.t h2 em{{font-style:normal;color:{NV}}}.g h2 em{{font-style:normal;color:{GN}}}
.lead{{font-size:15pt;font-weight:500;color:{SUB};line-height:1.6;margin-top:2mm}}
.ft{{position:absolute;left:20mm;right:20mm;bottom:7mm;display:flex;justify-content:space-between;font-family:PX;font-size:8.5pt;color:#9AA0B2;z-index:1}}
.ft b{{letter-spacing:.8mm;font-weight:600}}
.row{{display:flex;gap:10mm;flex:1;min-height:0;margin-top:5mm}}
.img{{flex:none;height:100%;display:flex;align-items:center}}.img img{{height:100%;max-height:150mm;border-radius:4mm;box-shadow:0 2mm 6mm rgba(30,40,70,.18)}}
.col{{flex:1;display:flex;flex-direction:column;gap:4mm;justify-content:center;min-width:0}}
.pt{{display:flex;gap:4mm;align-items:flex-start;background:#fff;border-radius:5mm;padding:4mm 5mm;box-shadow:0 .6mm 2mm rgba(30,40,70,.07)}}
.pt i{{flex:none;font-style:normal;width:11mm;height:11mm;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:15pt;font-weight:700;color:#fff;background:{PU}}}
.pt b{{display:block;font-size:16.5pt;line-height:1.45}}.pt span{{display:block;font-size:13pt;color:{SUB};line-height:1.55;margin-top:.5mm}}
.c1{{background:{NV} !important}}.c2{{background:{SKY} !important}}.c3{{background:{PU} !important}}.g1{{background:{GN} !important}}.g2{{background:{YL} !important}}.g3{{background:{OL} !important}}
.steps{{display:grid;grid-template-columns:repeat(3,1fr);gap:8mm;margin-top:8mm;flex:1;align-items:stretch}}
.st{{background:#fff;border-radius:6mm;padding:7mm 6mm;display:flex;flex-direction:column;align-items:center;text-align:center;box-shadow:0 .8mm 3mm rgba(30,40,70,.08);border-top:2.5mm solid var(--c)}}
.st .n{{font-size:13pt;font-weight:700;color:var(--c)}}.st .ic{{font-size:38pt;line-height:1.3;margin:2mm 0}}.st b{{font-size:18pt;line-height:1.4}}.st span{{font-size:12pt;color:{SUB};line-height:1.55;margin-top:2mm}}
.st .tm{{margin-top:auto;font-size:11pt;font-weight:700;color:var(--c);background:var(--l);border-radius:10mm;padding:1mm 4mm}}
.big{{font-size:44pt;font-weight:700;line-height:1.35;text-align:center}}.big em{{font-style:normal;color:{PU}}}
.ctr{{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.chip{{display:inline-block;font-size:17pt;font-weight:600;border-radius:4mm;padding:2.4mm 6mm;margin:2.2mm}}
.ex{{display:grid;grid-template-columns:1fr 14mm 1fr;align-items:center;gap:3mm;margin-top:3.5mm}}
.ex div{{background:#fff;border:.6mm solid {OL};border-radius:4mm;padding:3.4mm 5mm;font-size:16.5pt;line-height:1.45}}.ex div.to{{border-color:{GN};background:{GNL};font-weight:600}}
.ex .ar{{border:0;background:none;padding:0;text-align:center;font-size:20pt;color:{YL};font-weight:700}}
.hd2{{display:grid;grid-template-columns:1fr 14mm 1fr;gap:3mm;margin-top:5mm;font-size:15pt;font-weight:700}}.hd2 span:first-child{{color:{OL}}}.hd2 span:last-child{{color:{GN}}}
.stars{{display:flex;gap:4mm;justify-content:center;margin-top:6mm}}.stars div{{display:flex;flex-direction:column;align-items:center;font-size:13pt;color:{SUB};font-weight:600}}.stars svg{{width:27mm;height:27mm}}
.note{{margin-top:7mm;background:#fff;border-radius:5mm;padding:5mm 7mm;font-size:16pt;line-height:1.6;border-left:2mm solid var(--c,{YL})}}
.faces{{display:flex;gap:5mm;margin-top:3mm}}.faces svg{{width:17mm;height:17mm}}
.box{{align-self:stretch;background:#fff;border-radius:4mm;padding:2.5mm 5mm;font-size:14pt;line-height:1.55;margin-top:2mm;border:.5mm solid var(--c)}}
.box small{{display:block;font-size:11pt;font-weight:700;color:var(--c)}}
'''

def face(k):
    curve = [-9, -4, 0, 5, 10][k]; my = 33 - curve / 2
    mouth = (f'<path d="M15,{my} Q25,{my + curve} 35,{my}" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>' if curve
             else f'<line x1="16" y1="33" x2="34" y2="33" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>')
    return (f'<svg viewBox="0 0 50 50"><circle cx="25" cy="25" r="22" fill="{["#F1F1F5", SKYL, PUL, "#FBF5E6", "#FBF5E6"][k]}" stroke="{INK}" stroke-width="2.2"/>'
            f'<circle cx="17.5" cy="20" r="2.6" fill="{INK}"/><circle cx="32.5" cy="20" r="2.6" fill="{INK}"/>{mouth}</svg>')
def star(on): return (f'<svg viewBox="0 0 50 50"><polygon points="25,4 31,18 46,19 34.5,29 38,44 25,36 12,44 15.5,29 4,19 19,18" '
                      f'fill="{"#F4C430" if on else "#fff"}" stroke="{YL}" stroke-width="2.4" stroke-linejoin="round"/></svg>')
FT = lambda n: f'<div class="ft"><b>SIGMA JUNIOR CLASS</b><span>ครูยาสมิน · {n}</span></div>'

S = []
# 1 ปก
S.append(('', '<span class="tag">✨ กิจกรรมเล็ก ๆ ก่อนติว</span>'
  '<div class="ctr"><div style="font-size:15pt;color:#56607A;font-weight:600">วันนี้เราจะมาเขียนการ์ด 2 ใบ</div>'
  '<div class="big" style="margin-top:3mm">การ์ด<em style="color:#22408F">ครู</em> &amp; การ์ด<em style="color:#3E8E4F">นักเรียน</em></div>'
  '<div class="lead" style="margin-top:4mm">บอกความรู้สึกให้ครูรู้ · ตั้งเป้าหมายของตัวเอง</div>'
  '<div style="margin-top:8mm;font-size:18pt;font-weight:700">คนเจ๋ง<span style="color:#7A5CC9">คลาสซิกม่า</span> 💪</div></div>'))
# 2 วันนี้ทำอะไร
S.append(('', '<span class="tag">🗺️ วันนี้เราจะทำอะไรกันบ้าง</span><h2>3 ขั้น ใช้เวลาไม่นาน</h2><div class="steps">'
  f'<div class="st" style="--c:{PU};--l:{PUL}"><span class="n">ขั้นที่ 1</span><span class="ic">👂</span><b>ฟังเรื่องของรุ่นพี่</b><span>รุ่นพี่ก็เคยรู้สึกว่ายาก<br>แล้วเขาผ่านมาได้ยังไงนะ</span><span class="tm">ประมาณ 5 นาที</span></div>'
  f'<div class="st" style="--c:{NV};--l:{SKYL}"><span class="n">ขั้นที่ 2</span><span class="ic">💌</span><b>การ์ดครู</b><span>เขียนจดหมายบอกครู<br>ว่าตอนนี้หนูรู้สึกยังไง</span><span class="tm">ประมาณ 5 นาที</span></div>'
  f'<div class="st" style="--c:{GN};--l:{GNL}"><span class="n">ขั้นที่ 3</span><span class="ic">🎯</span><b>การ์ดนักเรียน</b><span>ตั้งเป้าหมายของตัวเอง<br>แล้วพากลับไปติดที่โต๊ะ</span><span class="tm">ประมาณ 10 นาที</span></div></div>'))
# 3 เรื่องรุ่นพี่
S.append(('', '<span class="tag">👂 ขั้นที่ 1 · ฟังเรื่องของรุ่นพี่</span><h2>รุ่นพี่ก็เคยรู้สึก<em style="color:#7A5CC9;font-style:normal">ยาก</em>เหมือนกันนะ</h2>'
  '<div class="row"><div class="col">'
  '<div class="pt"><i class="c3">?</i><div><b>ตอนแรกรุ่นพี่รู้สึกยังไง</b><span>เคยท้อ เคยอยากหยุดไหม</span></div></div>'
  '<div class="pt"><i class="c2">?</i><div><b>รุ่นพี่ทำอะไรถึงผ่านมาได้</b><span>ฝึกยังไง ใครช่วย บอกตัวเองว่าอะไร</span></div></div>'
  '<div class="pt"><i class="c1">?</i><div><b>ตอนนี้รุ่นพี่เป็นยังไง</b><span>เก่งขึ้นตรงไหน ได้อะไรจากการไม่ยอมแพ้</span></div></div>'
  '</div><div class="col" style="flex:.8"><div class="note" style="--c:#7A5CC9;margin:0;font-size:16pt"><b>ฟังแล้วลองคิดดูนะ</b><br>'
  'ถ้ารุ่นพี่ทำได้ …<br><b style="color:#7A5CC9;font-size:20pt">หนูก็ทำได้!</b></div></div></div>'))
# 4 ข้อคิด
S.append(('', '<span class="tag">💡 ก่อนเขียนการ์ด จำประโยคนี้ไว้นะ</span><div class="ctr">'
  '<div class="big">ยัง<em>ทำไม่ได้</em><br>ไม่ได้แปลว่า<em style="color:#3E8E4F">ทำไม่ได้</em></div>'
  '<div class="lead" style="margin-top:6mm;font-size:16pt">สมองเหมือนกล้ามเนื้อ 💪 ยิ่งฝึกโจทย์ยาก ยิ่งแข็งแรง<br>รู้สึกว่ายาก = สมองกำลังเติบโตอยู่</div></div>'))
# 5 การ์ดครู แนะนำ
S.append(('t', '<span class="tag">💌 ขั้นที่ 2 · การ์ดครู</span><div class="row" style="margin-top:3mm">'
  '<div class="img"><img src="img/card_teacher.png"></div><div class="col">'
  '<h2 style="margin:0">จดหมายถึง<em>ครูยาสมิน</em><br>และเพื่อน ๆ</h2>'
  '<div class="pt"><i class="c1">✓</i><div><b>ตอบตามจริงได้เลย</b><span>ไม่มีคำตอบไหนผิด ครูอยากรู้จริง ๆ</span></div></div>'
  '<div class="pt"><i class="c2">✓</i><div><b>ไม่ต้องเขียนชื่อก็ได้</b><span>เขียนสบายใจ ไม่มีใครรู้ว่าเป็นของใคร</span></div></div>'
  '<div class="pt"><i class="c3">♡</i><div><b>ครูอ่านทุกใบ</b><span>แล้วจะนำไปปรับการสอนให้หนูเรียนสนุกขึ้น</span></div></div></div></div>'))
# 6 การ์ดครู วิธีเขียน
S.append(('t', '<span class="tag">💌 การ์ดครู · เขียนยังไง</span><h2>3 ข้อ <em>ง่าย ๆ</em></h2><div class="row" style="gap:7mm">'
  f'<div class="col" style="justify-content:flex-start"><div class="pt" style="flex-direction:column"><div style="display:flex;gap:3mm;align-items:center"><i class="c1">1</i><b>วงกลม 1 หน้า</b></div>'
  f'<span>ตอนนี้หนูรู้สึกกับการเรียนยังไง</span><div class="faces">{"".join(face(k) for k in range(5))}</div></div>'
  f'<div class="pt" style="flex-direction:column"><div style="display:flex;gap:3mm;align-items:center"><i class="c2">2</i><b>ติ๊ก 1 ช่อง</b></div><span>โจทย์สำหรับหนู ง่ายไป · พอดี · ยากไป · ยากมาก จนอยากหยุด</span></div></div>'
  f'<div class="col" style="justify-content:flex-start;flex:1.15"><div class="pt" style="flex-direction:column"><div style="display:flex;gap:3mm;align-items:center"><i class="c3">3</i><b>เติมประโยคให้จบ</b></div><span>เช่น</span>'
  f'<div class="box" style="--c:{NV}"><small>สิ่งที่หนูชอบในคลาสนี้ คือ</small>ได้เล่นเกมตอบคำถามกับเพื่อน</div>'
  f'<div class="box" style="--c:{SKY}"><small>เรื่องที่หนูรู้สึกว่ายาก คือ</small>โจทย์ปัญหาที่ต้องอ่านยาว ๆ</div>'
  f'<div class="box" style="--c:{PU}"><small>อยากให้ครูช่วย หรือสอนแบบนี้</small>อธิบายช้า ๆ และวาดรูปให้ดู</div></div></div></div>'))
# 7 การ์ดครู ส่ง
S.append(('t', '<span class="tag">💌 การ์ดครู · เขียนเสร็จแล้ว</span><div class="ctr">'
  '<div style="font-size:56pt;line-height:1.2">⏰</div><div class="big" style="font-size:36pt;margin-top:2mm">เวลาเขียน <em style="color:#22408F">5 นาที</em></div>'
  '<div class="lead" style="margin-top:5mm;font-size:17pt">เขียนเสร็จ <b>พับครึ่ง</b> แล้วใส่กล่องจดหมายหน้าห้อง 📮<br>ครูจะเปิดอ่านทีหลัง ไม่อ่านต่อหน้าเพื่อนนะ</div></div>'))
# 8 การ์ดนักเรียน แนะนำ
S.append(('g', '<span class="tag">🎯 ขั้นที่ 3 · การ์ดนักเรียน</span><div class="row" style="margin-top:3mm">'
  '<div class="img"><img src="img/card_student.png"></div><div class="col">'
  '<h2 style="margin:0">การ์ด<em>เป้าหมายของฉัน</em></h2>'
  '<div class="pt"><i class="g3">1</i><div><b>ตอนนี้ ฉัน… → เปลี่ยนเป็น</b><span>เขียนว่าตอนนี้เป็นยังไง แล้วอยากเปลี่ยนเป็นแบบไหน</span></div></div>'
  '<div class="pt"><i class="g1">2</i><div><b>ภายในเทอมนี้ ฉันจะ…</b><span>เป้าหมายใหญ่ของเทอมนี้</span></div></div>'
  '<div class="pt"><i class="g2">3</i><div><b>สิ่งเล็ก ๆ ทุกสัปดาห์ + ดาว 8 ดวง</b><span>ทำได้สัปดาห์ไหน ระบายดาวสัปดาห์นั้น</span></div></div>'
  '<div style="font-size:13pt;font-weight:700;color:#3E8E4F">📌 การ์ดใบนี้พากลับบ้าน ติดไว้ที่โต๊ะทำการบ้านนะ</div></div></div>'))
# 9 ตัวอย่างเป้าหมาย
S.append(('g', '<span class="tag">🎯 การ์ดนักเรียน · ตัวอย่างเป้าหมาย</span><h2>จาก <em style="color:#6E7D32">ตอนนี้</em> → <em>เปลี่ยนเป็น</em></h2>'
  '<div class="hd2"><span>ตอนนี้ ฉัน…</span><span></span><span>ภายในเทอมนี้ ฉันจะ…</span></div>'
  + ''.join(f'<div class="ex"><div>{a}</div><div class="ar">➜</div><div class="to">{b}</div></div>' for a, b in (
      ('ยังไม่ค่อยตั้งใจเรียน', 'ตั้งใจขึ้น ฟังครูจนจบ'), ('ยังทำโจทย์ไม่ค่อยได้', 'ต้องเก่งขึ้น ทำโจทย์ได้มากขึ้น'),
      ('เจอโจทย์ยากแล้วอยากหยุด', 'ลองทำก่อน ไม่ยอมแพ้ง่าย ๆ'), ('ไม่กล้าถามครู', 'กล้าถามเมื่อไม่เข้าใจ')))
  + '<div class="note" style="margin-top:6mm">💡 เขียนด้วยคำของตัวเองได้เลย ไม่ต้องเหมือนตัวอย่าง</div>'))
# 10 สิ่งเล็ก ๆ ทุกสัปดาห์
CH = [('ฉันจะพยายามทำการบ้านด้วยตัวเองให้ได้มากที่สุด', GNL, GN), ('ฉันจะถามครูอย่างน้อย 1 คำถาม ทุกครั้งที่ไปติว', YLL, '#8A6A0C'),
      ('ทำการบ้านซิกม่าครบทุกข้อ ก่อนวันเรียน', GNL, GN), ('อ่านโจทย์ 2 รอบก่อนลงมือทำ', YLL, '#8A6A0C'),
      ('ข้อที่ทำผิด กลับไปทำใหม่ให้ถูก 1 ข้อ', GNL, GN), ('เจอโจทย์ยาก ลองเขียนอะไรสักอย่างก่อน', YLL, '#8A6A0C')]
S.append(('g', '<span class="tag">🎯 การ์ดนักเรียน · สิ่งเล็ก ๆ ทุกสัปดาห์</span><h2>เลือก <em>1 อย่าง</em> ที่ทำได้แน่ ๆ</h2>'
  '<div style="margin-top:5mm">' + ''.join(f'<span class="chip" style="background:{b};color:{c}">{t}</span>' for t, b, c in CH) + '</div>'
  '<div class="note" style="--c:#3E8E4F">✨ เลือกอย่างที่ <b>ทำได้จริงทุกสัปดาห์</b> ดีกว่าเลือกอย่างที่ยากเกินไป<br>ทำได้ครบหลายสัปดาห์แล้ว ค่อยเพิ่มความท้าทายทีหลัง</div>'))
# 11 ระบายดาว
S.append(('g', '<span class="tag">⭐ การ์ดนักเรียน · ระบายดาว</span><h2>ทำได้สัปดาห์ไหน <em>ระบายดาว</em>สัปดาห์นั้น</h2>'
  '<div class="stars">' + ''.join(f'<div>{star(i < 3)}สัปดาห์ {i + 1}</div>' for i in range(8)) + '</div>'
  '<div class="lead" style="text-align:center;margin-top:3mm">ตัวอย่าง: ทำได้ 3 สัปดาห์แรก → ระบายดาว 3 ดวง</div>'
  '<div class="note" style="text-align:center">🙋 ทุกสัปดาห์ครูจะถามว่า <b>“สัปดาห์นี้ใครได้ดาวบ้าง?”</b><br>สัปดาห์ไหนพลาดไม่เป็นไร สัปดาห์หน้าเริ่มใหม่ได้เสมอ</div>'))
# 12 ปิด
S.append(('', '<span class="tag">🤝 ก่อนกลับบ้าน</span><div class="ctr">'
  '<div style="display:flex;gap:10mm;font-size:16pt;font-weight:600;margin-bottom:8mm">'
  '<span>✍️ ลงชื่อในการ์ดนักเรียน</span><span>🏠 ติดที่โต๊ะทำการบ้าน</span><span>⭐ ระบายดาวทุกสัปดาห์</span></div>'
  '<div class="big" style="font-size:34pt">คนเจ๋ง<em>คลาสซิกม่า</em><br>ไม่ใช่คนที่ไม่เคยรู้สึกยาก<br>แต่คือคน<em style="color:#3E8E4F">ที่ไม่ยอมแพ้</em></div>'
  '<div class="lead" style="margin-top:6mm;font-size:16pt">ครูยาสมินเป็นกำลังใจให้ทุกคนนะ 💜</div></div>'))

N = len(S)
body = ''.join(f'<div class="s {c}">{h}{FT(f"{i}/{N}")}</div>' for i, (c, h) in enumerate(S, 1))
open('activity_deck.html', 'w', encoding='utf-8').write(f'<!doctype html><meta charset=utf-8><title>สไลด์กิจกรรม การ์ดครู การ์ดนักเรียน</title><style>{CSS}</style><body>{body}<script>document.fonts.ready.then(()=>document.body.dataset.done=1)</script></body>')
print('ok', N)
