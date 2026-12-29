# ทำฉบับขาวดำจาก html สี: แปลงทุกสี hex เป็นเทาตามความสว่าง
# สีพื้นอ่อน (สว่าง > 0.85) คงความอ่อนไว้ · สีเส้น/ตัวอักษรถูกทำให้เข้มขึ้น อ่านชัดเมื่อพิมพ์ขาวดำ
import re, sys
def gray(m):
    h = m.group(1)
    if len(h) == 3: h = ''.join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    L = 0.299 * r + 0.587 * g + 0.114 * b
    v = L if L > 0.85 else L * 0.55
    return '#' + f'{round(v * 255):02X}' * 3
for src in sys.argv[1:]:
    s = open(src, encoding='utf-8').read()
    out = re.sub(r'#([0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})\b', gray, s)
    open(src.replace('.html', '_bw.html'), 'w', encoding='utf-8').write(out)
    print(src, '→', src.replace('.html', '_bw.html'))
