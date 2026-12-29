# การ์ดเป้าหมายขนาด 4 × 5.5 นิ้ว (101.6 × 139.7 มม.) · A4 แนวตั้ง 4 ใบ พร้อมเส้นประสำหรับตัด
# เนื้อหากระชับ: ตอนนี้ฉัน → เทอมนี้ฉันจะเปลี่ยนเป็น · สิ่งเล็ก ๆ 1 อย่างทุกสัปดาห์ + ดาว 8 สัปดาห์ · ประโยคกำลังใจ
_s = open('cards.py', encoding='utf-8').read()
exec(_s[:_s.index('letter = (')])                      # ฟอนต์ สีชมพู ฟ้า ม่วง และรูปดาว
CW, CH = 101.6, 139.7; COLS, ROWS = 2, 2
X0, Y0 = (210 - CW * COLS) / 2, (297 - CH * ROWS) / 2
assert X0 > 3 and Y0 > 8
CSS3 = ff('Mali', 'mali', (500, 600, 700)) + ff('PX', 'ibm-plex-sans-thai', (400, 600)) + f'''
@page{{size:210mm 297mm;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Mali,sans-serif;color:{INK}}}
.pg{{width:210mm;height:297mm;position:relative;overflow:hidden}}
.cl{{position:absolute;border-color:#B9A7E0;border-style:dashed;border-width:0}}.cl.v{{border-left-width:.3mm}}.cl.h{{border-top-width:.3mm}}
.sc{{position:absolute;font-size:9pt;color:#B9A7E0;line-height:1}}
.mc{{position:absolute;width:{CW}mm;height:{CH}mm;padding:6.5mm 7mm 6mm;display:flex;flex-direction:column}}
.mc .top{{display:flex;justify-content:space-between;font-family:PX;font-size:6pt;letter-spacing:.7mm;font-weight:600;color:{GR}}}
.mc h1{{font-size:17pt;font-weight:700;line-height:1.25;margin-top:1.5mm}}.mc h1 em{{font-style:normal;color:{PK}}}
.mc .nm{{font-size:8.6pt;font-weight:500;color:#5B5680;margin-top:.6mm;white-space:nowrap}}
.chg{{margin-top:3.2mm;display:flex;flex-direction:column;gap:1.6mm}}
.fb{{border-radius:3.5mm;padding:1.3mm 3mm .4mm;border:.45mm solid {BL}}}.fb small{{font-size:8.6pt;font-weight:700;color:{BL}}}.fb small span{{font-weight:500;font-size:7.2pt;color:#8A84AA}}
.fb.to{{border:.6mm solid {PK};background:{PKL}}}.fb.to small{{color:{PK}}}
.fb .l{{height:7.4mm;border-bottom:.3mm dotted #A79FC8}}
.ar{{text-align:center;font-size:8.2pt;font-weight:700;color:{PU};line-height:1.3}}
.hb{{margin-top:3.2mm;border:.45mm solid {PU};border-radius:3.5mm;padding:1.3mm 3mm 1.2mm}}.hb small{{font-size:8.6pt;font-weight:700;color:{PU}}}
.hb .l{{height:7.4mm;border-bottom:.3mm dotted #A79FC8}}
.hb .hw{{font-size:7.4pt;font-weight:500;color:#5B5680;margin-top:1.4mm}}
.st8{{display:grid;grid-template-columns:repeat(8,1fr);margin-top:.6mm}}.st8 div{{display:flex;flex-direction:column;align-items:center;font-size:6.4pt;color:#5B5680;font-weight:500}}.st8 svg{{width:8mm;height:8mm}}
.mt{{margin-top:auto;margin-bottom:0;background:{PUL};border-radius:3mm;padding:1.6mm 3mm;font-size:8pt;font-weight:600;color:#5B3FA8;line-height:1.45;text-align:center}}
.mt b{{display:block;font-size:9.6pt;color:{PU}}}
.sg{{display:flex;justify-content:space-between;font-size:7.6pt;font-weight:500;margin-top:2.4mm;color:#5B5680}}.sg i{{display:inline-block;width:19mm;border-bottom:.3mm dotted {INK}}}
'''
CARD = ('<div class="top"><span>SIGMA JUNIOR CLASS</span><span>ติดไว้ที่โต๊ะ</span></div>'
        '<h1>เป้าหมาย<em>ของฉัน</em></h1><div class="nm">ฉันชื่อ ………………………… คนเจ๋งคลาสซิกม่า</div>'
        '<div class="chg"><div class="fb"><small>ตอนนี้ ฉัน… <span>(เช่น ยังไม่ค่อยตั้งใจ ยังทำไม่ค่อยได้)</span></small><div class="l"></div></div>'
        '<div class="ar">▼ &nbsp;เปลี่ยนเป็น&nbsp; ▼</div>'
        '<div class="fb to"><small>ภายในเทอมนี้ ฉันจะ… <span>(เช่น ฉันจะต้องเก่งขึ้น ฉันจะตั้งใจขึ้น)</span></small><div class="l"></div><div class="l"></div></div></div>'
        '<div class="hb"><small>สิ่งเล็ก ๆ 1 อย่าง ที่ฉันจะทำทุกสัปดาห์</small><div class="l"></div>'
        '<div class="hw">ทำได้สัปดาห์ไหน ระบายดาวของสัปดาห์นั้น</div><div class="st8">'
        + ''.join(f'<div>{STAR}{i}</div>' for i in range(1, 9)) + '</div></div>'
        '<div class="mt"><b>ยังทำไม่ได้ ไม่ได้แปลว่าทำไม่ได้</b>ค่อย ๆ ทำทีละนิด แล้วฉันจะเก่งขึ้น</div>'
        '<div class="sg"><span>ลงชื่อฉัน <i></i></span><span>ครูยาสมิน <i></i></span></div>')
cards = ''.join(f'<div class="mc" style="left:{X0 + c * CW:.2f}mm;top:{Y0 + r * CH:.2f}mm">{CARD}</div>' for r in range(ROWS) for c in range(COLS))
cuts = ''.join(f'<div class="cl v" style="left:{X0 + c * CW:.2f}mm;top:0;height:297mm"></div>' for c in range(COLS + 1))
cuts += ''.join(f'<div class="cl h" style="top:{Y0 + r * CH:.2f}mm;left:0;width:210mm"></div>' for r in range(ROWS + 1))
cuts += f'<span class="sc" style="left:{X0 + CW - 1.6:.2f}mm;top:1.5mm">✂</span><span class="sc" style="left:1mm;top:{Y0 + CH - 2:.2f}mm">✂</span>'
open('mini_goal.html', 'w', encoding='utf-8').write(f'<!doctype html><meta charset=utf-8><style>{CSS3}</style><body><div class="pg">{cuts}{cards}</div><script>document.fonts.ready.then(()=>document.body.dataset.done=1)</script></body>')
print('ok', f'ขอบซ้าย-ขวา {X0:.1f} มม. · บน-ล่าง {Y0:.1f} มม.')
