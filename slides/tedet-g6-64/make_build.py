# สร้าง build_g5b.py จาก build10.py ของสกิล (deck_blue) — ข้อมูล LPMC ป.5 ครั้งที่ 26 โทนเขียวขี้ม้า-เหลือง-ขาว-ครีม
import re
s = open('build10.py').read()
def rep(a, b, count=1):
    global s
    assert s.count(a) >= 1, a
    s = s.replace(a, b) if count == 0 else s.replace(a, b, count)
rep('import data10', 'import data_t6 as data10')
rep('"ข้อจริง · ข้อสอบ สวช."', '"ข้อจริง · TEDET 2564"')
cv = re.search(r"^cv1 = .*$", s, re.M).group(0)
s = s.replace(cv, """cv1 = '<section class="sl cvr2"><h1 style="position:absolute;left:-9999px">หน้าปก</h1><div class="cvline"></div><div class="cvline2"></div><div class="cvc"><div class="cvl"><img src="assets/logo.png"></div><div class="cvchip">สไลด์ติวสอบแข่งขัน · ระดับชั้นประถมศึกษาปีที่ 6</div><div class="cvt">การประเมินและพัฒนาสู่ความเป็นเลิศทางคณิตศาสตร์<br>และวิทยาศาสตร์ (TEDET) ประจำปี 2564</div><div class="cvs">วิชา<b>คณิตศาสตร์</b> · วิชาคณิตศาสตร์ · ประถมศึกษาปีที่ 6</div><div class="cvm">ข้อจริง 30 ข้อ · Mock Test 60 ข้อ · เฉลยด้วยภาพทุกข้อ</div></div><div class="cvf"><span class="brand">Math by T’Yasmin</span></div></section>'""")
cov = re.search(r"^cover = .*$", s, re.M).group(0)
new = (cov.replace('<div class="chip">สารบัญ</div>', '<div class="chip">สารบัญ · สไลด์ติวสอบแข่งขัน</div>')
          .replace('ข้อสอบ สวช. <b>คณิตศาสตร์</b> พ.ศ. 2567 · รหัสชุด 201010', 'TEDET ประจำปี 2564<br><b>คณิตศาสตร์</b> ป.6')
          .replace('ข้อจริง 30 ข้อ · Mock Test 60 ข้อ (ข้อละ 2 ข้อ) · เฉลยทุกข้อ', 'ทั้งหมด 30 ข้อ · ข้อจริง → เฉลย → Mock Test 1 → เฉลย → Mock Test 2 → เฉลย'))
assert new != cov
s = s.replace(cov, new)
rep("STAIR={1,2,3,4,5,6,7,8,9,12,13,14,15,16,17,18,19,20,21,22,23,24,25}", "STAIR=set(range(1,31))")
rep("if it['aimg'] and no in (24,25,28,30): inl=f'<div class=\"inl{\" wide\" if no in (24,25,28,30) else \"\"}\">{it[\"aimg\"]}</div>'; it=dict(it,aimg='')",
    "if it['aimg'] and no in range(1,31): inl=f'<div class=\"inl wide\">{it[\"aimg\"]}</div>'; it=dict(it,aimg='')")
rep("BELOW=set()", "BELOW={6,18,25,27,30}")
rep("<title>สไลด์ข้อสอบ สวช. 201010 (30 ข้อ)</title>", "<title>สไลด์ติว TEDET ป.6 2564 (30 ข้อ)</title>")
rep("open('deck10.html','w')", "open('deck_t6.html','w')")
# โทนเขียวขี้ม้า-เหลือง-ขาว-ครีม: ข้อจริง = เขียวขี้ม้าบนพื้นครีม · Mock Test = เหลืองมัสตาร์ดบนพื้นขาวอมเหลือง
COLORS = {
  # ข้อจริง (ฟ้า-ม่วง)
  '#1C3A6B': '#3B3F9E', '#2F5FA8': '#4F8FE0', '#4A86D8': '#7FB2F0', '#10244A': '#2A2D6E', '#5B7FB5': '#6C7FD8',
  '#8FB1E0': '#AFC8F5', '#C9D6EA': '#DCE6FA', '#D4DDEB': '#DAE2F5', '#9DB6DA': '#AFC8F5', '#6C9BDC': '#7FB2F0',
  '#CFE0F6': '#E2EBFC', '#E3ECF8': '#EAF0FD', '#EAF0F8': '#EEF3FE', '#E9EEF6': '#EEF3FE', '#DCE5F2': '#E4EAFA', '#4A5C78': '#4B4F8A',
  # ครีม + ชมพู
  '#F8F3E4': '#FBF5EA', '#E8C877': '#F7A8C8', '#F3E7C9': '#FCE3EE', '#F7EEDA': '#FDEFF5', '#F0DFB0': '#FAD1E3', '#D9B866': '#E98AB2',
  '#C9B26A': '#E98AB2', '#B8923C': '#C9608E', '#EFD793': '#F8BBD5', '#F6EAC8': '#FDE9F1', '#4A3A10': '#5A2A44',
  # Mock Test (ม่วง-ชมพู)
  '#3E566E': '#6B3FA0', '#6B7F99': '#9A6AD0', '#97A8BF': '#C3A3E8', '#B7C4D6': '#DCC8F2', '#DCE4F0': '#F1E9FB', '#C7D3E4': '#E6D9F7',
  '#D5DFEE': '#EEE4FA', '#8AA0BC': '#B58FE0', '#E5ECF6': '#F5EFFC', '#7C93B0': '#A47CD8', '#2B3E55': '#4E2C78', '#F3F5F9': '#FCF8FE', '#E6EBF3': '#F1E9FB',
}
s = s.replace('rgba(217,112,26,.25)', 'rgba(59,63,158,.22)').replace('rgba(47,138,78,.25)', 'rgba(107,63,160,.25)')
s = re.sub('|'.join(re.escape(k) for k in COLORS), lambda m: COLORS[m.group(0).upper()], s, flags=re.I)
s = s.replace('.cvr{padding:0;background:#F4F7FC}', '.cvr{padding:0;background:#F4F7FC}')
s = s.replace('.steps .inl.wide{min-height:34mm}', '.cvr2 .cvline{position:absolute !important;left:0;right:0;top:0;height:3.2mm;background:#F7A8C8}.cvr2 .cvline2{position:absolute !important;left:0;right:0;bottom:0;height:3.2mm;background:#C3A3E8}\n.dg{display:inline-block;min-width:1.35em;text-align:center;border:.5mm solid currentColor;border-radius:1mm;margin-right:1.2mm;line-height:1.3;background:#fff}.pimg .crop,.aimg .crop{background:#fff}img.img{object-fit:contain}.below .pimg img.crop{max-height:54mm;height:auto;max-width:94%}.steps .inl.wide:has(img){min-height:40mm}.steps .inl.wide img{max-height:44mm !important}.ntri{margin:2mm auto 0;font-size:.9em;text-align:center}.ntr{display:flex;justify-content:center;gap:3mm;position:relative}.ntr span{min-width:2em}.ntr em{position:absolute;right:2mm;font-style:normal;font-size:.8em;color:#6B3FA0}\n.steps .inl.wide{min-height:34mm}')
s = s.replace('.sl.mock{background:url(assets/bg_mock.jpg)', '.sl.mock{background:url(assets/bg_mock.jpg)')
s = s.replace('.steps .inl.wide{min-height:34mm}', '.prob ul{list-style:none;margin:1.5mm 0 0 2mm}.prob ul.opts{display:flex;flex-wrap:wrap;gap:1.2mm 6mm;margin-left:0}.prob ul.opts li{background:#F3EEFB;border-radius:3mm;padding:0 3mm;margin:0}.below .pimg .img{height:46mm}.steps .tb2{font-size:.62em;margin-top:1.5mm}.steps .tb2 th,.steps .tb2 td{padding:.6mm 2.6mm}\n.steps .inl.wide{min-height:34mm}')
s = s.replace('.cover .big{font-size:34pt', '.cover .big{font-size:31pt')
s = s.replace('.steps .inl.wide{min-height:34mm}', '.opt5{display:grid;grid-template-columns:repeat(5,1fr);gap:2mm;width:100%}.opt5 div{text-align:center}.opt5 b{font-size:16pt;color:#6B3FA0}.opt5 svg.img{height:44mm !important;width:100% !important}.isym{width:1.2em;height:1.2em;vertical-align:-.25em}.vstack{display:flex;flex-direction:column;gap:2mm;align-items:center;width:100%}.vstack svg{max-height:40mm;width:auto;max-width:100%}.chips{display:flex;flex-direction:column;gap:1.5mm;font-size:14pt}.chg b{display:block;color:#6B3FA0;margin-bottom:.5mm}.chp{display:inline-block;background:#FCE3EE;border:1px solid #E98AB2;border-radius:2mm;padding:0 2mm;margin:0 1mm 1mm 0;font-weight:700}table.mt{border-collapse:separate;border-spacing:1.5mm;margin:1mm auto;font-size:1.05em}table.mt td{width:1.5em;height:1.5em;text-align:center;font-weight:700}table.mt td.fill{border:.6mm solid #3B3F9E;border-radius:1mm;background:#fff}.steps table.mt td.fill{background:#F7A8C8}.steps .inl.wide svg,.steps .inl.wide img{max-height:64mm !important}.steps .inl.wide{min-height:44mm}.prob .pimg{max-width:52%}.prob .pimg .img,.prob .pimg img.crop{height:80mm !important;max-height:80mm !important;width:auto;max-width:100%}.prob.below .pimg{max-width:100% !important}.prob.below .pimg img.crop,.prob.below .pimg svg.img{height:62mm !important;max-height:62mm !important}.prob .pimg .md img.crop,.prob.below .pimg .md img.crop{height:44mm !important;max-height:44mm !important}\n.steps .inl.wide{min-height:34mm}')
open('build_t6.py', 'w').write(s)
print('ok')
