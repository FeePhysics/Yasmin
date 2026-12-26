import html,math,random
src=open('/home/user/Yasmin/.claude/skills/CreatedbookbyYasmin/gen3.py').read().split('\n')
seg='\n'.join(src[86:src.index([l for l in src if l.startswith('def sol')][0])])
ns={'html':html};exec(seg,ns)
R=random.Random(5151)
NAVY='#1c3a6b';BLUE='#4a86e0';RED='#d0342c'
def V(a):return (math.cos(math.radians(a)),-math.sin(math.radians(a)))
add=lambda p,q,k=1:(p[0]+k*q[0],p[1]+k*q[1])
class Fig:
    def __init__(s):s.el=[];s.pts=[]
    def P(s,*ps):s.pts+=ps
    def line(s,a,b,kind='line',col=NAVY,w=1.6,dash=False):
        s.P(a,b);d=' stroke-dasharray="3 2.5"' if dash else ''
        m={'line':' marker-start="url(#ah)" marker-end="url(#ah)"','seg':'','ray':' marker-end="url(#ah)"'}[kind]
        s.el.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{col}" stroke-width="{w}"{d}{m}/>')
        if kind=='seg':
            for p in (a,b): s.el.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="1.9" fill="{col}"/>')
    def poly(s,ps,col=NAVY,fill='none',close=True):
        s.P(*ps);t='polygon' if close else 'polyline'
        s.el.append(f'<{t} points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in ps)}" fill="{fill}" stroke="{col}" stroke-width="1.6" stroke-linejoin="round"/>')
    def text(s,p,t,size=8.5,col=NAVY,anchor='middle',w=700):
        s.P((p[0]-len(t)*2.2,p[1]-size),(p[0]+len(t)*2.2,p[1]+2))
        s.el.append(f'<text x="{p[0]:.1f}" y="{p[1]:.1f}" font-size="{size}" fill="{col}" text-anchor="{anchor}" font-family="Mali" font-weight="{w}" stroke="#fff" stroke-width="3" paint-order="stroke">{t}</text>')
    def raw(s,x,pts):s.P(*pts);s.el.append(x)
    def svg(s,W=None,H=None,pad=6):
        xs=[p[0] for p in s.pts];ys=[p[1] for p in s.pts]
        x0,x1,y0,y1=min(xs)-pad,max(xs)+pad,min(ys)-pad,max(ys)+pad
        return f'<svg viewBox="{x0:.1f} {y0:.1f} {x1-x0:.1f} {y1-y0:.1f}" preserveAspectRatio="xMidYMid meet">{"".join(s.el)}</svg>'
def rmark(f,F,u,n,sz=5):
    p2=add(F,u,sz);p3=add(p2,n,sz);p4=add(F,n,sz)
    f.raw(f'<polyline points="{p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f} {p4[0]:.1f},{p4[1]:.1f}" fill="none" stroke="{NAVY}" stroke-width="1"/>',[])
# ---------------- part 1: distance ----------------
SC=8
def dist_item(d,ang,kind,slants=(),two=False,lab_perp=True):
    f=Fig();u=V(ang);n=V(ang+90);L=64;D=d*SC
    f.line(add((0,0),u,-L),add((0,0),u,L),kind);f.line(add(add((0,0),n,D),u,-L),add(add((0,0),n,D),u,L),kind)
    def perp(t,lab):
        F=add((0,0),u,t);T=add(F,n,D)
        f.el.append(f'<line x1="{F[0]:.1f}" y1="{F[1]:.1f}" x2="{T[0]:.1f}" y2="{T[1]:.1f}" stroke="{BLUE}" stroke-width="1.5"/>')
        rmark(f,F,u,n);rmark(f,T,u,(-n[0],-n[1]))
        if lab: f.text(add(add(add(F,n,D/2),u,-3),(0,3.5)),f'{d} ซม.',size=9.5,anchor='end')
    tp=-40 if slants else -8
    perp(tp,lab_perp)
    if two: perp(tp-18,False)
    t=tp+10
    for k in slants:
        s_=math.sqrt((d+k)**2-d**2)*SC
        A=add((0,0),u,t);B=add(add((0,0),n,D),u,t+s_)
        f.el.append(f'<line x1="{A[0]:.1f}" y1="{A[1]:.1f}" x2="{B[0]:.1f}" y2="{B[1]:.1f}" stroke="{BLUE}" stroke-width="1.5"/>')
        f.text(add(add(add(A,n,D/2),u,s_/2+3),(0,3.5)),f'{d+k} ซม.',size=9.5,anchor='start')
        t=t+s_+4
        assert t<L+4,(d,k)
    return f.svg()
P1=[(3,0,'line',(),False),(5,0,'seg',(),False),(4,20,'line',(2,),False),(6,0,'line',(3,),True),(4,-25,'line',(1,),False),
    (7,0,'line',(2,),True),(5,12,'line',(2,),False),(3,30,'seg',(2,),False),(8,0,'line',(2,),True),(6,-15,'line',(1,),False),
    (4,0,'seg',(3,),True),(7,15,'line',(1,),False),(5,-10,'line',(1,),False),(6,25,'line',(2,),True),(9,0,'line',(1,),False)]
I1=[(dist_item(d,a,k,sl,tw),d) for d,a,k,sl,tw in P1]
# ---------------- part 2: parallel or not ----------------
def pair_item(par):
    f=Fig();a=R.choice([0,0,90,30,60,-30,-60,45,-45,15,75])
    kinds=R.choice([('line','line'),('seg','seg'),('line','seg'),('seg','line')])
    typ='par' if par else R.choice(['x','conv','t','v','perp','conv2'])
    if typ=='par':
        u=V(a);n=V(a+90);D=R.choice([22,28,34,40]);L1=R.choice([40,48,56]);L2=R.choice([30,40,50,56]);sh=R.choice([-14,0,12])
        f.line(add((0,0),u,-L1),add((0,0),u,L1),kinds[0]);c=add(add((0,0),n,D),u,sh);f.line(add(c,u,-L2),add(c,u,L2),kinds[1])
    elif typ in('conv','conv2'):
        b=a+R.choice([14,-14,18,-18]);u=V(a);w=V(b);n=V(a+90);D=34
        f.line(add((0,0),u,-48),add((0,0),u,48),kinds[0]);c=add((0,0),n,D);f.line(add(c,w,-44),add(c,w,44),kinds[1])
    elif typ=='x':
        b=a+R.choice([40,60,90,120]);u=V(a);w=V(b)
        f.line(add((0,0),u,-48),add((0,0),u,48),kinds[0]);c=add((0,0),u,R.choice([-10,0,12]));f.line(add(c,w,-40),add(c,w,40),kinds[1])
    elif typ=='t':
        u=V(a);n=V(a+90);f.line(add((0,0),u,-48),add((0,0),u,48),kinds[0]);f.line((0,0),add((0,0),n,50),'seg' if kinds[1]=='seg' else 'ray')
    elif typ=='v':
        b=a+R.choice([25,35,45]);f.line((0,0),add((0,0),V(a),70),'ray' if kinds[0]=='line' else 'seg');f.line((0,0),add((0,0),V(b),70),'ray' if kinds[1]=='line' else 'seg')
    else:
        u=V(a);n=V(a+90);f.line(add((0,0),u,-48),add((0,0),u,48),kinds[0]);c=add((0,0),n,14);f.line(c,add(c,n,48),kinds[1])
    return f.svg(),typ=='par'
flags=[True]*12+[False]*12;R.shuffle(flags)
I2=[pair_item(p) for p in flags]
# ---------------- part 3: shapes ----------------
def rot(ps,deg):
    c=math.cos(math.radians(deg));s=math.sin(math.radians(deg))
    return [(x*c-y*s,x*s+y*c) for x,y in ps]
def reg(n,r,off=90):return [(r*math.cos(math.radians(off+360*i/n)),-r*math.sin(math.radians(off+360*i/n))) for i in range(n)]
SH=[('rect',rot([(-40,-24),(40,-24),(40,24),(-40,24)],0)),('para',rot([(-42,20),(18,20),(42,-20),(-18,-20)],0)),('tri',[(0,-36),(40,30),(-40,30)]),
    ('circle',None),('trap',[(-22,-24),(22,-24),(44,24),(-44,24)]),('kite',[(0,-38),(26,-8),(0,40),(-26,-8)]),('hex',reg(6,36,0)),
    ('rtrap',[(-36,-24),(14,-24),(40,24),(-36,24)]),('sq',rot([(-28,-28),(28,-28),(28,28),(-28,28)],20)),('pent',reg(5,36)),
    ('rtri',[(-34,-30),(-34,30),(40,30)]),('quad',[(-36,-20),(30,-34),(40,22),(-20,30)]),('rhom',[(0,-40),(28,0),(0,40),(-28,0)]),
    ('oct',reg(8,36,22.5)),('semi',None),('trap2',[(-10,-24),(34,-24),(44,24),(-44,24)]),('para2',rot([(-40,18),(20,18),(40,-18),(-20,-18)],-35)),('rect2',rot([(-38,-20),(38,-20),(38,20),(-38,20)],30))]
def parpairs(ps):
    n=len(ps);E=[(ps[(i+1)%n][0]-ps[i][0],ps[(i+1)%n][1]-ps[i][1]) for i in range(n)];c=0
    for i in range(n):
        for j in range(i+1,n):
            a,b=E[i],E[j]
            if abs(a[0]*b[1]-a[1]*b[0])<1e-6*math.hypot(*a)*math.hypot(*b): c+=1
    return c
I3=[]
for k,ps in SH:
    f=Fig()
    if k=='circle': f.raw(f'<circle cx="0" cy="0" r="36" fill="none" stroke="{NAVY}" stroke-width="1.6"/>',[(-36,-36),(36,36)]);c=0
    elif k=='semi': f.raw(f'<path d="M-40 14 A40 40 0 0 1 40 14 Z" fill="none" stroke="{NAVY}" stroke-width="1.6"/>',[(-40,-26),(40,14)]);c=0
    else: f.poly(ps);c=parpairs(ps)
    I3.append((f.svg(),c))
# ---------------- part 4: name parallel lines ----------------
def lbl(f,p,t,dx=0,dy=0):f.text((p[0]+dx,p[1]+dy),t,size=9.5)
I4=[]
f=Fig();A,B,C,D=(-45,-25),(45,-25),(45,25),(-45,25);f.poly([A,B,C,D]);lbl(f,A,'A',-5,-3);lbl(f,B,'B',5,-3);lbl(f,C,'C',5,10);lbl(f,D,'D',-5,10)
I4.append((f.svg(),[('s','AB','DC'),('s','AD','BC')]))
f=Fig();P,Q,Rr,S=(-50,20),(20,20),(50,-22),(-20,-22);f.poly([P,Q,Rr,S]);lbl(f,P,'P',-6,8);lbl(f,Q,'Q',4,10);lbl(f,Rr,'R',6,-2);lbl(f,S,'S',-5,-3)
I4.append((f.svg(),[('s','PQ','SR'),('s','PS','QR')]))
f=Fig();K,Lp,M,N=(-22,-22),(24,-22),(46,22),(-46,22);f.poly([K,Lp,M,N]);lbl(f,K,'K',-5,-3);lbl(f,Lp,'L',5,-3);lbl(f,M,'M',6,10);lbl(f,N,'N',-6,10)
I4.append((f.svg(),[('s','KL','NM')]))
f=Fig();f.line((-55,-18),(55,-18));f.line((-55,18),(55,18));f.line((-30,40),(30,-40))
for p,t in [((-50,-18),'A'),((50,-18),'B'),((-50,18),'C'),((50,18),'D')]: f.el.append(f'<circle cx="{p[0]}" cy="{p[1]}" r="1.9" fill="{NAVY}"/>');lbl(f,p,t,0,-5)
lbl(f,(30,-40),'F',6,2);lbl(f,(-30,40),'E',-6,4)
I4.append((f.svg(),[('l','AB','CD')]))
f=Fig();H=reg(6,40,0);f.poly(H);names='ABCDEF'
for i,p in enumerate(H): lbl(f,p,names[i],p[0]*0.2,p[1]*0.25+3)
I4.append((f.svg(),[('s','AB','DE'),('s','BC','EF'),('s','CD','FA')]))
f=Fig();W,X,Y,Z=(-40,-24),(20,-24),(42,24),(-40,24);f.poly([W,X,Y,Z]);rmark(f,Z,(1,0),(0,-1));rmark(f,W,(1,0),(0,1))
lbl(f,W,'W',-6,-3);lbl(f,X,'X',4,-3);lbl(f,Y,'Y',6,10);lbl(f,Z,'Z',-6,10)
I4.append((f.svg(),[('s','WX','ZY'),('s','WZ','?')]))
f=Fig();f.line((-25,-45),(-25,45));f.line((25,-45),(25,45));f.line((-55,-12),(55,-12));f.line((-55,22),(55,22))
for p,t,dx,dy in [((-25,-36),'M',-7,2),((-25,38),'N',-7,2),((25,-36),'O',7,2),((25,38),'P',7,2),((-48,-12),'Q',0,-4),((48,-12),'R',0,-4),((-48,22),'S',0,10),((48,22),'T',0,10)]:
    f.el.append(f'<circle cx="{p[0]}" cy="{p[1]}" r="1.9" fill="{NAVY}"/>');lbl(f,p,t,dx,dy)
I4.append((f.svg(),[('l','MN','OP'),('l','QR','ST')]))
f=Fig()
for y,(a,b) in zip((-26,0,26),[('ก','ข'),('ค','ง'),('จ','ฉ')]):
    f.line((-55,y),(55,y))
    for p,t in [((-40,y),a),((40,y),b)]: f.el.append(f'<circle cx="{p[0]}" cy="{p[1]}" r="1.9" fill="{NAVY}"/>');lbl(f,p,t,0,-4)
f.line((-30,40),(25,-42))
I4.append((f.svg(),[('l','กข','คง'),('l','คง','จฉ'),('l','กข','จฉ')]))
I4[5]=(I4[5][0],[('s','WX','ZY')])
SYM=[('เส้นตรง AB ขนานกับเส้นตรง CD',('l','AB','CD')),('ส่วนของเส้นตรง PQ ขนานกับส่วนของเส้นตรง RS',('s','PQ','RS')),
     ('เส้นตรง MN ขนานกับเส้นตรง XY',('l','MN','XY')),('ส่วนของเส้นตรง EF ขนานกับส่วนของเส้นตรง GH',('s','EF','GH')),
     ('เส้นตรง กข ขนานกับเส้นตรง คง',('l','กข','คง')),('ส่วนของเส้นตรง TU ขนานกับส่วนของเส้นตรง VW',('s','TU','VW'))]
def nm(k,t):return f'<span class="ov{" ovl" if k=="l" else ""}"><i class="a1"></i><i class="a2"></i>{t}</span>'
def pr(x):k,a,b=x;return f'{nm(k,a)} // {nm(k,b)}'
# ---------------- html ----------------
css=ns['css']+f'''
.bar .main{{font-size:16pt}}
.pg{{gap:1.6mm}}
.box{{background:#e8eefb;border-left:1.4mm solid #4a86e0;border-radius:2.4mm;padding:1.6mm 3mm;font-size:8.8pt;font-weight:600;color:#10244a;line-height:1.5}}
.box b.h{{display:block;color:#1c3a6b;font-size:9.8pt}}.box i{{font-style:normal;color:{RED};font-weight:700}}
.part{{display:flex;align-items:center;gap:2mm}}.part .p{{background:#f5b800;border-radius:6mm;padding:.6mm 3.4mm;font-weight:700;font-size:10pt;color:#1c3a6b}}
.part .d{{font-weight:700;font-size:9.8pt;color:#10244a}}.part .s{{margin-left:auto;font-size:8.4pt;color:#4a6aa8;font-weight:700}}
.grid{{flex:1;display:grid;gap:1.8mm;min-height:0}}
.it{{position:relative;border:1.2px solid #c6d4ee;border-radius:2.6mm;background:rgba(255,255,255,.75);display:flex;flex-direction:column;padding:1.2mm 1.6mm;min-height:0;min-width:0}}
.it .n{{position:absolute;left:1.2mm;top:1.2mm;width:6mm;height:6mm;line-height:6mm;font-size:8.2pt}}
.it .fg{{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;padding:1mm 0 0 5mm}}.it .fg svg{{width:100%;height:100%}}
.ans{{display:flex;align-items:center;justify-content:center;gap:1.2mm;font-family:Mali;font-weight:700;font-size:10pt;color:#1c3a6b;white-space:nowrap}}
.ans .bl{{display:inline-flex;align-items:center;justify-content:center;min-width:16mm;height:6.2mm;border:1.2px solid #7c97c8;border-radius:1.6mm;background:#eef3fc;color:{RED}}}
.ans .ck{{display:inline-flex;align-items:center;justify-content:center;width:7mm;height:6.4mm;border:1.4px solid #e08a00;border-radius:1.4mm;color:{RED};font-size:12pt}}
.wl{{border-bottom:1.1px solid #7c97c8;min-height:6.6mm;margin:0 2mm;font-family:Mali;font-weight:700;color:{RED};font-size:11pt;display:flex;align-items:flex-end;justify-content:center;padding-bottom:.3mm}}
.ov{{position:relative;display:inline-block;padding-top:.35em;line-height:1}}
.ov::before{{content:"";position:absolute;left:0;right:0;top:.12em;border-top:1.3px solid currentColor}}
.ov i{{display:none}}.ovl i{{display:block;position:absolute;top:calc(.12em - 2.6px);width:0;height:0;border-top:2.6px solid transparent;border-bottom:2.6px solid transparent}}
.ovl .a1{{left:-2px;border-right:4.5px solid currentColor}}.ovl .a2{{right:-2px;border-left:4.5px solid currentColor}}
.sy{{display:flex;align-items:center;gap:1.6mm;font-size:8.8pt!important;border:1.2px solid #c6d4ee;border-left:1.6mm solid #4a86e0;border-radius:2.4mm;background:rgba(255,255,255,.75);padding:1mm 2.4mm;font-size:9.4pt;font-weight:700;color:#10244a}}
.sy .n{{position:static;flex:0 0 6mm;width:6mm;height:6mm;line-height:6mm;font-size:8.2pt}}
.sy .wl{{flex:1;margin:0}}
.c0{{--c:#1c3a6b;--fg:#fff}}.c1{{--c:#f5b800;--fg:#1c3a6b}}.c2{{--c:#4a86e0;--fg:#fff}}
.n{{border-radius:50%;background:var(--c);color:var(--fg);text-align:center;font-weight:700}}
'''
DEFS=f'<svg width="0" height="0" style="position:absolute"><defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{NAVY}"/></marker></defs></svg>'
def header(no,topic,right):
    return f'<div class="bar"><span></span><div class="ttl"><span class="main"><b>{no}</b>แบบฝึกหัด เรื่อง เส้นขนาน</span><span class="lev">(คณิตศาสตร์ ป.5 · {topic})</span></div><span class="pill">{right}</span></div>'
def part(p,d,s=''):return f'<div class="part"><span class="p">{p}</span><span class="d">{d}</span><span class="s">{s}</span></div>'
N1=len(I1);N2=len(I2);N3=len(I3);N4=len(I4);N5=len(SYM);TOT=N1+N2+N3+N4+N5
info=f'<div class="info"><span>ชื่อ - นามสกุล</span><span class="fill" style="flex:1"></span><span>ชั้น</span><span class="fill" style="width:16mm"></span><span>เลขที่</span><span class="fill" style="width:14mm"></span><span>คะแนน</span><span class="fill" style="width:16mm"></span><span>/ {TOT}</span></div>'
def build(K):
    s1=1;s2=s1+N1;s3=s2+N2;s4=s3+N3;s5=s4+N4
    box1=f'<div class="box"><b class="h">เส้นขนาน</b>เส้นขนาน คือ เส้นตรงสองเส้นที่อยู่ในระนาบเดียวกัน และมี<b>ระยะห่างเท่ากันตลอด</b> (ต่อให้ยาวเท่าไรก็ไม่ตัดกัน) · เขียนแทนด้วยสัญลักษณ์ <i>//</i> เช่น {nm("l","AB")} // {nm("l","XY")}<br><b>ระยะห่างระหว่างเส้นขนาน</b> = ความยาวของส่วนของเส้นตรงที่<b>ตั้งฉาก</b>กับเส้นขนานทั้งสองเส้น (ดูเครื่องหมายมุมฉาก ⌐) · เส้นที่เอียงไม่ใช่ระยะห่าง</div>'
    g1=''.join(f'<div class="it"><span class="n c{i%3}">{s1+i}</span><div class="fg">{sv}</div><div class="ans">ระยะห่าง =<span class="bl">{str(d)+" ซม." if K else ""}</span></div></div>' for i,(sv,d) in enumerate(I1))
    p1=f'<div class="pg">{DEFS}<img class="wm" src="logo.png">{header(1,"ระยะห่างระหว่างเส้นขนาน","ตอนที่ 1")}{info}{box1}{part("ก","จงหาระยะห่างระหว่างเส้นขนานต่อไปนี้",f"ข้อ {s1}–{s2-1}")}<div class="grid" style="grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:repeat(5,minmax(0,1fr))">{g1}</div>{ns["footer"](1)}</div>'
    box2=f'<div class="box"><b class="h">วิธีดูว่าเป็นเส้นขนานหรือไม่</b>① ต่อเส้นให้ยาวออกไปในใจ ถ้า<b>ตัดกันหรือจะตัดกัน</b> → ไม่ขนาน &nbsp; ② ถ้าเอียง<b>ไปทางเดียวกัน</b>และ<b>ห่างเท่ากันตลอด</b> → ขนาน · ความยาวของเส้นไม่สำคัญ (สั้น-ยาว ก็ขนานกันได้)</div>'
    g2=''.join(f'<div class="it"><span class="n c{i%3}">{s2+i}</span><div class="fg">{sv}</div><div class="ans"><span class="ck">{("✓" if p else "×") if K else ""}</span></div></div>' for i,(sv,p) in enumerate(I2))
    p2=f'<div class="pg">{DEFS}<img class="wm" src="logo.png">{header(2,"เส้นขนานหรือไม่","ตอนที่ 2")}{box2}{part("ข","ทำเครื่องหมาย ✓ ถ้าเป็นเส้นขนาน และ × ถ้าไม่เป็นเส้นขนาน",f"ข้อ {s2}–{s3-1}")}<div class="grid" style="grid-template-columns:repeat(4,minmax(0,1fr));grid-template-rows:repeat(6,minmax(0,1fr))">{g2}</div>{ns["footer"](2)}</div>'
    box3=f'<div class="box"><b class="h">ด้านที่ขนานกันในรูปเรขาคณิต</b>ดูด้าน<b>ที่อยู่ตรงข้ามกัน</b> ถ้าห่างเท่ากันตลอด → ขนานกัน 1 คู่ · สี่เหลี่ยมผืนผ้า/จัตุรัส/ด้านขนาน/ขนมเปียกปูน มี <i>2 คู่</i> · คางหมู มี <i>1 คู่</i> · สามเหลี่ยม วงกลม ว่าว <i>ไม่มี</i></div>'
    g3=''.join(f'<div class="it"><span class="n c{i%3}">{s3+i}</span><div class="fg">{sv}</div><div class="ans"><span class="ck">{("✓" if c else "×") if K else ""}</span>&nbsp;ขนาน<span class="bl" style="min-width:9mm">{c if K else ""}</span>คู่</div></div>' for i,(sv,c) in enumerate(I3))
    p3=f'<div class="pg">{DEFS}<img class="wm" src="logo.png">{header(3,"ด้านที่ขนานกันในรูปเรขาคณิต","ตอนที่ 3")}{box3}{part("ค","ทำ ✓ ถ้ารูปมีด้านที่ขนานกัน ทำ × ถ้าไม่มี แล้วบอกว่ามีด้านที่ขนานกันกี่คู่",f"ข้อ {s3}–{s4-1}")}<div class="grid" style="grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:repeat(6,minmax(0,1fr))">{g3}</div>{ns["footer"](3)}</div>'
    box4=f'<div class="box"><b class="h">การเขียนชื่อเส้นที่ขนานกัน</b>เส้นตรง ใช้ {nm("l","AB")} · ส่วนของเส้นตรง ใช้ {nm("s","AB")} · เขียนคู่ที่ขนานกันด้วย // เช่น {nm("s","AB")} // {nm("s","DC")} (อ่านว่า AB ขนานกับ DC) · ถ้ามีหลายคู่ให้เขียนทุกคู่</div>'
    def l4(i,x):
        rows=x[1]; ln=''.join(f'<div class="wl">{pr(r) if K else ""}</div>' for r in rows) if K else '<div class="wl"></div>'*max(2,len(rows))
        return f'<div class="it"><span class="n c{i%3}">{s4+i}</span><div class="fg">{x[0]}</div>{ln}</div>'
    g4=''.join(l4(i,x) for i,x in enumerate(I4))
    g5=''.join(f'<div class="sy"><span class="n c{i%3}">{s5+i}</span><span>{t}</span><span style="margin-left:auto">เขียนว่า</span><div class="wl" style="max-width:36mm">{pr(a) if K else ""}</div></div>' for i,(t,a) in enumerate(SYM))
    p4=f'<div class="pg">{DEFS}<img class="wm" src="logo.png">{header(4,"การเขียนชื่อเส้นขนาน","ตอนที่ 4")}{box4}{part("ง","บอกชื่อเส้นตรงหรือส่วนของเส้นตรงที่ขนานกัน",f"ข้อ {s4}–{s5-1}")}<div class="grid" style="grid-template-columns:repeat(4,minmax(0,1fr));grid-template-rows:repeat(2,minmax(0,1fr))">{g4}</div>{part("จ","เขียนข้อความต่อไปนี้ด้วยสัญลักษณ์",f"ข้อ {s5}–{TOT}")}<div style="display:grid;grid-template-columns:1fr 1fr;gap:1.4mm 3mm">{g5}</div>{ns["footer"](4)}</div>'
    h=p1+p2+p3+p4
    if K: h=h.replace('"pill">ตอนที่','"pill">เฉลย ตอนที่')
    return h
for K,nmf in ((False,'ws'),(True,'key')):
    open(nmf+'.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css}</style>'+build(K))
print('total',TOT,'p1',[d for _,d in I1]);print('p2',[int(p) for _,p in I2]);print('p3',[(k,c) for (k,_),(_,c) in zip(SH,I3)])
