# จดหมายถึงครู · โทน ฟ้า น้ำเงิน ครีม ม่วง · A5 × 2 ใบ บน A4 แนวนอน + เส้นประตัดตรงกลาง
# ไม่ใช้ letter-spacing กับข้อความไทย (ทำให้วรรณยุกต์/สระลอยแยก) และเผื่อ line-height ให้สระบน-ล่าง
_s = open('cards.py', encoding='utf-8').read()
exec(_s[:_s.index('letter = (')])
INK, GR, SUB = '#1C2B57', '#8C93B3', '#4E5A86'
NV, SKY, SKYL, PU, PUL, CR, CRD = '#22408F', '#3F95DA', '#E4F1FC', '#7A5CC9', '#EEE8FB', '#FBF5E6', '#E9DDBE'
PK, PKL, BL, BLL = NV, CR, SKY, SKYL          # face() ใช้ PKL/BLL/PUL เป็นสีหน้า
CSSL = ff('Mali', 'mali', (500, 600, 700)) + ff('PX', 'ibm-plex-sans-thai', (400, 600)) + f'''
@page{{size:297mm 210mm;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Mali,sans-serif;color:{INK}}}
.sheet{{width:297mm;height:210mm;display:flex;position:relative;overflow:hidden}}
.card{{width:148.5mm;height:210mm;padding:8mm 10mm 7.5mm;display:flex;flex-direction:column}}
.cl{{position:absolute;left:148.5mm;top:0;height:210mm;border-left:.5mm dashed {SKY};margin-left:-.25mm;z-index:2}}
.sc{{position:absolute;left:148.5mm;font-size:13pt;color:{SKY};line-height:1;background:#fff;padding:.6mm 0;transform:translate(-50%,0) rotate(-90deg);z-index:3}}
.top{{display:flex;justify-content:space-between;align-items:center;font-size:8pt;font-weight:600;color:{GR}}}
.top .en{{font-family:PX;letter-spacing:.9mm;font-size:7pt}}
.hd{{margin-top:2.5mm;background:{CR};border-radius:5mm;padding:3mm 4.5mm 3.2mm;position:relative;overflow:hidden}}
.hd:after{{content:"";position:absolute;right:-7mm;top:-7mm;width:26mm;height:26mm;border-radius:50%;background:{PUL}}}
.hd svg.env{{position:absolute;right:5mm;top:4.5mm;width:15mm;height:11mm;z-index:1}}
.hd h1{{font-size:19pt;font-weight:700;line-height:1.35;position:relative;z-index:1}}.hd h1 em{{font-style:normal;color:{NV}}}.hd h1 span{{display:block;color:{PU};margin-top:2.2mm}}
.hd p{{font-size:9.4pt;font-weight:500;color:{SUB};line-height:1.6;margin-top:1mm;position:relative;z-index:1}}
.q{{margin-top:3.6mm}}.q>b{{display:flex;align-items:center;gap:2mm;font-size:10.8pt;font-weight:600;line-height:1.5}}
.q>b i{{flex:none;font-style:normal;width:6mm;height:6mm;border-radius:50%;color:#fff;font-size:9pt;line-height:1;display:flex;align-items:center;justify-content:center}}
.q>b i.a{{background:{NV}}}.q>b i.b{{background:{SKY}}}.q>b i.c{{background:{PU}}}
.q>b small{{font-size:8.6pt;font-weight:500;color:{GR}}}
.faces{{display:flex;justify-content:space-between;margin-top:1.6mm;padding:0 1.5mm}}
.faces div{{display:flex;flex-direction:column;align-items:center;gap:1mm;font-size:8.6pt;font-weight:500;color:{SUB};line-height:1.5;width:20mm}}.faces svg{{width:14mm;height:14mm}}
.chk{{display:grid;grid-template-columns:1fr 1fr;gap:1.8mm 3mm;margin-top:2mm}}
.chk span{{display:flex;align-items:center;gap:2mm;font-size:9.8pt;font-weight:500;line-height:1.5;border:.35mm solid {SKY};background:{SKYL};border-radius:3mm;padding:.9mm 3mm}}
.chk span:last-child{{border-color:{PU};background:{PUL}}}
.chk span:before{{content:"";flex:none;width:3.8mm;height:3.8mm;border:.4mm solid {INK};border-radius:1mm;background:#fff}}
.box{{border:.4mm solid {SKY};border-radius:3.5mm;padding:1.6mm 3.5mm .6mm;margin-top:2mm}}
.box small{{display:block;font-size:9.4pt;font-weight:600;line-height:1.5}}
.box.a{{border-color:{NV}}}.box.a small{{color:{NV}}}.box.b small{{color:{SKY}}}.box.c{{border-color:{PU}}}.box.c small{{color:{PU}}}
.box.d{{border-color:{CRD};background:{CR}}}.box.d small{{color:#8A6D2B}}
.ln{{border-bottom:.3mm dotted #A9B0CC;height:7.4mm}}
.foot{{margin-top:auto;padding-top:2.5mm;display:flex;justify-content:space-between;align-items:flex-end;font-size:9pt;font-weight:500;color:{SUB};line-height:1.5}}
.foot .nm{{display:flex;align-items:flex-end;gap:1.5mm}}.foot .nm i{{display:inline-block;width:32mm;border-bottom:.3mm dotted {INK};margin-bottom:1.2mm}}
.note{{color:{PU};font-weight:600}}
'''
ENV = (f'<svg class="env" viewBox="0 0 60 44"><rect x="2" y="2" width="56" height="40" rx="5" fill="#fff" stroke="{NV}" stroke-width="2.6"/>'
       f'<path d="M4,6 L30,26 L56,6" fill="none" stroke="{NV}" stroke-width="2.6" stroke-linejoin="round"/>'
       f'<path d="M30,34 c-6,-4 -9,-7 -9,-10 a4.5,4.5 0 0 1 9,-1 a4.5,4.5 0 0 1 9,1 c0,3 -3,6 -9,10z" fill="{PU}"/></svg>')
lines = lambda n: '<div class="ln"></div>' * n
letter = ('<div class="top"><span class="en">SIGMA JUNIOR CLASS</span><span>จดหมายถึงครู</span></div>'
          f'<div class="hd">{ENV}<h1>ถึง <em>ครูยาสมิน</em><span>และเพื่อน ๆ คลาสซิกม่า</span></h1>'
          '<p>ครูอยากรู้ว่าหนูรู้สึกอย่างไร ตอบตามจริงได้เลยนะ<br>ไม่มีคำตอบไหนผิด และไม่ต้องเขียนชื่อก็ได้จ้ะ</p></div>'
          '<div class="q"><b><i class="a">1</i>ตอนนี้หนูรู้สึกกับการเรียนที่ซิกม่าแบบไหน <small>(วงกลม 1 หน้า)</small></b><div class="faces">'
          + ''.join(f'<div>{face(k)}{t}</div>' for k, t in enumerate(['ไม่ไหวเลย', 'ยากจัง', 'เฉย ๆ', 'ชอบนะ', 'สนุกมาก'])) + '</div></div>'
          '<div class="q"><b><i class="b">2</i>โจทย์ที่เรียน สำหรับหนู… <small>(ติ๊ก 1 ช่อง)</small></b><div class="chk"><span>ง่ายไป</span><span>พอดี ท้าทายดี</span><span>ยากไป</span><span>ยากมาก จนอยากหยุด</span></div></div>'
          '<div class="q"><b><i class="c">3</i>เติมประโยคให้จบนะ</b>'
          '<div class="box a"><small>สิ่งที่หนูชอบในคลาสนี้ คือ</small>' + lines(1) + '</div>'
          '<div class="box b"><small>เรื่องที่หนูรู้สึกว่ายาก / ยังไม่เข้าใจ คือ</small>' + lines(1) + '</div>'
          '<div class="box c"><small>อยากให้ครูช่วย หรือสอนแบบนี้</small>' + lines(1) + '</div>'
          '<div class="box d"><small>อยากบอกครู / บอกเพื่อน ๆ ว่า</small>' + lines(2) + '</div></div>'
          '<div class="foot"><span class="nm">ชื่อ (ไม่ใส่ก็ได้) <i></i></span><span class="note">ครูอ่านทุกใบ ขอบคุณที่บอกครูนะ ♡</span></div>')
cuts = '<div class="cl"></div>' + ''.join(f'<span class="sc" style="top:{t}mm">✂</span>' for t in (3, 100, 199))
open('letter_blue.html', 'w', encoding='utf-8').write(f'<!doctype html><meta charset=utf-8><style>{CSSL}</style><body><div class="sheet"><div class="card">{letter}</div><div class="card">{letter}</div>{cuts}</div><script>document.fonts.ready.then(()=>document.body.dataset.done=1)</script></body>')
print('ok')
