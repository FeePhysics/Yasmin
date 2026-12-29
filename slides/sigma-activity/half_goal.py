# การ์ดเป้าหมายขนาดครึ่ง A4 (A5 148.5 × 210 มม.) · A4 แนวนอน 2 ใบ พร้อมเส้นประตรงกลางสำหรับตัด · บรรทัดเขียนมากขึ้น
# เนื้อหากระชับ: ตอนนี้ฉัน → เทอมนี้ฉันจะเปลี่ยนเป็น · สิ่งเล็ก ๆ 1 อย่างทุกสัปดาห์ + ดาว 8 สัปดาห์ · ประโยคกำลังใจ
_s = open('cards.py', encoding='utf-8').read()
exec(_s[:_s.index('letter = (')])                      # ฟอนต์และฟังก์ชัน
# โทน เขียว · เหลือง · ครีม · เขียวขี้ม้า (ทับสีชมพู ฟ้า ม่วงของ cards.py)
INK, GR = '#2F3A22', '#9A9A78'
PK, PKL = '#3E8E4F', '#E7F3E3'          # เขียว: กรอบเป้าหมาย + หัวเรื่อง
BL = '#6E7D32'                          # เขียวขี้ม้า: กรอบตอนนี้
PU, PUL = '#C99A12', '#FBF3D9'          # เหลือง (เข้มพอให้อ่านได้) + ครีม
CREAM, YEL = '#FFFFFF', '#F4C430'
STAR = (f'<svg viewBox="0 0 50 50"><polygon points="25,4 31,18 46,19 34.5,29 38,44 25,36 12,44 15.5,29 4,19 19,18" fill="#fff" stroke="{PU}" stroke-width="2.4" stroke-linejoin="round"/></svg>')
CW, CH = 148.5, 210; COLS, ROWS = 2, 1
X0, Y0 = 0, 0
CSS3 = ff('Mali', 'mali', (500, 600, 700)) + ff('PX', 'ibm-plex-sans-thai', (400, 600)) + f'''
@page{{size:297mm 210mm;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Mali,sans-serif;color:{INK}}}
.pg{{width:297mm;height:210mm;position:relative;overflow:hidden}}
.cl{{position:absolute;width:0;border-style:solid;border-width:0}}.cl.v{{border-left:.5mm dashed #6E7D32;margin-left:-.25mm}}.cl.h{{border-top-width:.3mm}}
.sc{{position:absolute;font-size:13pt;color:#6E7D32;line-height:1;background:#fff;padding:.6mm 0;transform:translate(-50%,0) rotate(-90deg)}}
.mc{{position:absolute;width:{CW}mm;height:{CH}mm;padding:9mm 10mm 8mm;display:flex;flex-direction:column;background:{CREAM}}}
.mc .top{{display:flex;justify-content:space-between;font-family:PX;font-size:7.5pt;letter-spacing:1mm;font-weight:600;color:{GR}}}
.mc h1{{font-size:23pt;font-weight:700;line-height:1.25;margin-top:2mm}}.mc h1 em{{font-style:normal;color:{PK}}}
.mc .nm{{font-size:11pt;font-weight:500;color:#5C6142;margin-top:1mm;white-space:nowrap}}
.chg{{margin-top:4.5mm;display:flex;flex-direction:column;gap:2mm}}
.fb{{background:#fff;border-radius:3.5mm;padding:2mm 4mm .8mm;border:.5mm solid {BL}}}.fb small{{font-size:11pt;font-weight:700;color:{BL}}}.fb small span{{font-weight:500;font-size:9pt;color:#8F8F6E}}
.fb.to{{border:.6mm solid {PK};background:{PKL}}}.fb.to small{{color:{PK}}}
.fb .l{{height:7.8mm;border-bottom:.3mm dotted #B9B58E}}
.ar{{text-align:center;font-size:10.5pt;font-weight:700;color:{PU};line-height:1.3}}
.hb{{margin-bottom:3mm;margin-top:3.5mm;border:.5mm solid {PU};background:#fff;border-radius:3.5mm;padding:2mm 4mm 1.6mm}}.hb small{{font-size:11pt;font-weight:700;color:{PU}}}
.hb .l{{height:7.8mm;border-bottom:.3mm dotted #B9B58E}}
.hb .pr{{margin-top:2.2mm;background:{PUL};border-left:1.4mm solid {YEL};border-radius:1.5mm;padding:1.2mm 3mm;font-size:10.5pt;font-weight:700;color:#6E5A10}}
.hb .hw{{font-size:9.5pt;font-weight:500;color:#5C6142;margin-top:2mm}}
.st8{{display:grid;grid-template-columns:repeat(8,1fr);margin-top:.6mm}}.st8 div{{display:flex;flex-direction:column;align-items:center;font-size:8pt;color:#5C6142;font-weight:500}}.st8 svg{{width:10.5mm;height:10.5mm}}
.hb small .eg{{font-weight:500;font-size:9pt;color:#8F8F6E}}
.egs{{font-size:9pt;font-weight:500;color:#8F8F6E;line-height:1.45;margin-top:.4mm}}.egs span{{display:block;padding-left:3mm}}
.mt{{margin-top:auto;margin-bottom:0;background:{PUL};border-radius:4mm;padding:2.4mm 4mm;font-size:10pt;font-weight:600;color:#6E5A10;line-height:1.45;text-align:center}}
.mt b{{display:block;font-size:12.5pt;color:{PU}}}
.sg{{display:flex;justify-content:space-between;font-size:10pt;font-weight:500;margin-top:3.5mm;color:#5C6142}}.sg i{{display:inline-block;width:32mm;border-bottom:.3mm dotted {INK}}}
'''
CARD = ('<div class="top"><span>SIGMA JUNIOR CLASS</span><span>ติดไว้ที่โต๊ะทำการบ้าน</span></div>'
        '<h1>เป้าหมาย<em>ของฉัน</em></h1><div class="nm">ฉันชื่อ ………………………… คนเจ๋งคลาสซิกม่า</div>'
        '<div class="chg"><div class="fb"><small>ตอนนี้ ฉัน… <span>(เช่น ยังไม่ค่อยตั้งใจ ยังทำไม่ค่อยได้)</span></small>' + '<div class="l"></div>' * 3 + '</div>'
        '<div class="ar">▼ &nbsp;เปลี่ยนเป็น&nbsp; ▼</div>'
        '<div class="fb to"><small>ภายในเทอมนี้ ฉันจะ… <span>(เช่น ฉันจะต้องเก่งขึ้น ฉันจะตั้งใจขึ้น)</span></small>' + '<div class="l"></div>' * 3 + '</div></div>'
        '<div class="hb"><small>สิ่งเล็ก ๆ 1 อย่าง ที่ฉันจะทำทุกสัปดาห์</small><div class="egs">เช่น<span>• ฉันจะพยายามทำการบ้านด้วยตัวเองให้ได้มากที่สุด</span><span>• ฉันจะถามครูอย่างน้อย 1 คำถาม ทุกครั้งที่ฉันไปติว</span></div>' + '<div class="l"></div>' * 3 +
        '<div class="hw">ทำได้สัปดาห์ไหน ระบายดาวของสัปดาห์นั้น</div><div class="st8">'
        + ''.join(f'<div>{STAR}{i}</div>' for i in range(1, 9)) + '</div></div>'
        '<div class="mt"><b>ยังทำไม่ได้ ไม่ได้แปลว่าทำไม่ได้</b>ค่อย ๆ ทำทีละนิด แล้วฉันจะเก่งขึ้น</div>'
        '<div class="sg"><span>ลงชื่อฉัน <i></i></span><span>ครูยาสมิน <i></i></span></div>')
cards = ''.join(f'<div class="mc" style="left:{X0 + c * CW:.2f}mm;top:{Y0 + r * CH:.2f}mm">{CARD}</div>' for r in range(ROWS) for c in range(COLS))
cuts = f'<div class="cl v" style="left:{CW:.2f}mm;top:0;height:210mm"></div>' + ''.join(f'<span class="sc" style="left:{CW:.2f}mm;top:{t}mm">✂</span>' for t in (3, 100, 199))
open('half_goal.html', 'w', encoding='utf-8').write(f'<!doctype html><meta charset=utf-8><style>{CSS3}</style><body><div class="pg">{cards}{cuts}</div><script>document.fonts.ready.then(()=>document.body.dataset.done=1)</script></body>')
print('ok')
