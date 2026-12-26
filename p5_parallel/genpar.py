import html,math,random
src=open('/home/user/Yasmin/.claude/skills/CreatedbookbyYasmin/gen3.py').read().split('\n')
seg='\n'.join(src[86:src.index([l for l in src if l.startswith('def sol')][0])])
ns={'html':html};exec(seg,ns)
R=random.Random(5151)
NAVY='#111';BLUE='#111';RED='#000'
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
def dist_item(d,ang,kind,nsl,two):
    # units = mm ; d in cm
    u=V(ang);n=V(ang+90);L=26;D=d*10;el=[];pts=[]
    def ln(A,B,col=NAVY,w=.4,mk=True):
        pts.extend([A,B]);m=' marker-start="url(#ah)" marker-end="url(#ah)"' if mk else ''
        el.append(f'<line x1="{A[0]:.2f}" y1="{A[1]:.2f}" x2="{B[0]:.2f}" y2="{B[1]:.2f}" stroke="{col}" stroke-width="{w}"{m}/>')
    for off in (0,D):
        c=add((0,0),n,off);A,B=add(c,u,-L),add(c,u,L)
        if kind=='seg':
            ln(A,B,mk=False);el.extend(f'<circle cx="{p[0]:.2f}" cy="{p[1]:.2f}" r=".7" fill="{NAVY}"/>' for p in (A,B))
        else: ln(A,B)
    def rm(F,uu,nn,sz=2):
        p2=add(F,uu,sz);p3=add(p2,nn,sz);p4=add(F,nn,sz)
        el.append(f'<polyline points="{p2[0]:.2f},{p2[1]:.2f} {p3[0]:.2f},{p3[1]:.2f} {p4[0]:.2f},{p4[1]:.2f}" fill="none" stroke="{NAVY}" stroke-width=".25"/>')
    tp=R.choice([-16,-12,-8]) if nsl else R.choice([-6,0,6])
    for t in ([tp,tp+7] if two else [tp]):
        F=add((0,0),u,t);T=add(F,n,D);ln(F,T,BLUE,.35,False);rm(F,u,n);rm(T,u,(-n[0],-n[1]))
    t=tp+(12 if two else 5)
    for _ in range(nsl):
        s_=R.choice([6,8,10]);A=add((0,0),u,t);B=add(add((0,0),n,D),u,t+s_);ln(A,B,BLUE,.35,False);t+=s_+3
        assert t<L
    xs=[p[0] for p in pts];ys=[p[1] for p in pts];x0,x1,y0,y1=min(xs)-2,max(xs)+2,min(ys)-2,max(ys)+2
    return f'<svg width="{x1-x0:.2f}mm" height="{y1-y0:.2f}mm" viewBox="{x0:.2f} {y0:.2f} {x1-x0:.2f} {y1-y0:.2f}">{"".join(el)}</svg>'
P1=[(2,0,'line',0,False),(1.5,0,'seg',1,False),(2.5,0,'line',1,False),(1,6,'line',0,False),(2.5,0,'line',2,True),
    (2,-6,'line',1,False),(1.5,8,'seg',1,True),(0.5,0,'line',2,False),(1,-8,'line',1,False),(2,4,'line',1,False),
    (2,0,'seg',2,True),(1.5,-5,'line',1,False),(2.5,0,'seg',1,True),(0.5,-4,'line',1,False),(1,0,'line',1,True)]
I1=[(dist_item(*p),p[0]) for p in P1]
fmt=lambda d:(str(int(d)) if d==int(d) else str(d))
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
I2=[pair_item(p) for p in flags]+[pair_item(p) for p in (True,False,True)]
# ---------------- part 3: shapes ----------------
def rot(ps,deg):
    c=math.cos(math.radians(deg));s=math.sin(math.radians(deg))
    return [(x*c-y*s,x*s+y*c) for x,y in ps]
def reg(n,r,off=90):return [(r*math.cos(math.radians(off+360*i/n)),-r*math.sin(math.radians(off+360*i/n))) for i in range(n)]
SH=[('rect',rot([(-40,-24),(40,-24),(40,24),(-40,24)],0)),('para',rot([(-42,20),(18,20),(42,-20),(-18,-20)],0)),('tri',[(0,-36),(40,30),(-40,30)]),
    ('circle',None),('trap',[(-22,-24),(22,-24),(44,24),(-44,24)]),('kite',[(0,-38),(26,-8),(0,40),(-26,-8)]),('hex',reg(6,36,0)),
    ('rtrap',[(-36,-24),(14,-24),(40,24),(-36,24)]),('sq',rot([(-28,-28),(28,-28),(28,28),(-28,28)],20)),('pent',reg(5,36)),
    ('rtri',[(-34,-30),(-34,30),(40,30)]),('quad',[(-36,-20),(30,-34),(40,22),(-20,30)]),('rhom',[(0,-40),(28,0),(0,40),(-28,0)]),
    ('oct',reg(8,36,22.5)),('semi',None),('trap2',[(-10,-24),(34,-24),(44,24),(-44,24)]),('para2',rot([(-40,18),(20,18),(40,-18),(-20,-18)],-35)),('rect2',rot([(-38,-20),(38,-20),(38,20),(-38,20)],30)),('trap3',rot([(-20,-22),(20,-22),(42,22),(-42,22)],90)),('obtri',[(-44,20),(44,20),(-20,-22)]),('para3',rot([(-36,20),(24,20),(36,-20),(-24,-20)],70)),('sq2',rot([(-26,-26),(26,-26),(26,26),(-26,26)],45)),('hex2',reg(6,36,30))]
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
def quad(names,ps,ans,marks=()):
    f=Fig();f.poly(ps);cx=sum(p[0] for p in ps)/len(ps);cy=sum(p[1] for p in ps)/len(ps)
    for t,p in zip(names,ps):
        dx,dy=p[0]-cx,p[1]-cy;r=math.hypot(dx,dy) or 1;lbl(f,(p[0]+dx/r*7,p[1]+dy/r*7+3.5),t)
    return f.svg(),ans
I4.append(quad('EFGH',rot([(-28,-28),(28,-28),(28,28),(-28,28)],25),[('s','EF','HG'),('s','EH','FG')]))
I4.append(quad('ABCD',[(-30,-14),(30,-34),(30,34),(-30,14)],[('s','AD','BC')]))
f=Fig();A,B,C=(0,-40),(-44,32),(44,32);Dp,Ep=(-22,-4),(22,-4);f.poly([A,B,C]);f.line(Dp,Ep,'seg')
lbl(f,A,'A',0,-5);lbl(f,B,'B',-6,8);lbl(f,C,'C',6,8);lbl(f,Dp,'D',-7,1);lbl(f,Ep,'E',7,1)
I4.append((f.svg(),[('s','DE','BC')]))
I4.append(quad('PQRS',[(0,-40),(26,0),(0,40),(-26,0)],[('s','PQ','SR'),('s','PS','QR')]))
f=Fig()
for x,(a,b) in zip((-30,0,30),[('A','B'),('C','D'),('E','F')]):
    f.line((x,-42),(x,42))
    for p,t in [((x,-32),a),((x,32),b)]: f.el.append(f'<circle cx="{p[0]}" cy="{p[1]}" r="1.9" fill="{NAVY}"/>');lbl(f,p,t,6,3)
f.line((-50,30),(50,-30))
I4.append((f.svg(),[('l','AB','CD'),('l','CD','EF'),('l','AB','EF')]))
I4.append(quad('ABCDE',[(-34,30),(34,30),(34,-6),(0,-38),(-34,-6)],[('s','AE','BC')]))
f=Fig();K2,L2,M2,N2=(-46,22),(14,22),(46,-22),(-14,-22);f.poly([K2,L2,M2,N2]);f.line(K2,M2,'seg',dash=True)
lbl(f,K2,'K',-6,8);lbl(f,L2,'L',4,10);lbl(f,M2,'M',6,-2);lbl(f,N2,'N',-5,-3)
I4.append((f.svg(),[('s','KL','NM'),('s','KN','LM')]))
f=Fig()
for c,(a,b) in zip(((-14,0),(14,0)),[('ป','ผ'),('ฝ','พ')]):
    u=V(60);f.line(add(c,u,-44),add(c,u,44))
    for p,t in [(add(c,u,-30),a),(add(c,u,30),b)]: f.el.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="1.9" fill="{NAVY}"/>');lbl(f,p,t,-7 if c[0]<0 else 7,3)
f.line((-50,10),(50,-6))
I4.append((f.svg(),[('l','ปผ','ฝพ')]))
# verify parallel answers using coordinates is done by construction
SYM=[('เส้นตรง AB ขนานกับเส้นตรง CD',('l','AB','CD')),('ส่วนของเส้นตรง PQ ขนานกับส่วนของเส้นตรง RS',('s','PQ','RS')),
     ('เส้นตรง MN ขนานกับเส้นตรง XY',('l','MN','XY')),('ส่วนของเส้นตรง EF ขนานกับส่วนของเส้นตรง GH',('s','EF','GH')),
     ('เส้นตรง กข ขนานกับเส้นตรง คง',('l','กข','คง')),('ส่วนของเส้นตรง TU ขนานกับส่วนของเส้นตรง VW',('s','TU','VW'))]
def nm(k,t):return f'<span class="ov{" ovl" if k=="l" else ""}"><i class="a1"></i><i class="a2"></i>{t}</span>'
def pr(x):k,a,b=x;return f'{nm(k,a)} // {nm(k,b)}'
# ---------------- examples (built after items so randomness of items is unchanged) ----------------
def mini(f):return f.svg()
EX1=dist_item(1.5,0,'line',1,False)
f=Fig();u=V(20);n=V(110);f.line(add((0,0),u,-40),add((0,0),u,40));c=add((0,0),n,22);f.line(add(c,u,-32),add(c,u,32),'seg');EX2a=mini(f)
f=Fig();f.line(V(30),add((0,0),V(30),80));f.line(V(30),add((0,0),V(30),-0.1)) if False else None
f=Fig();u=V(10);w=V(60);f.line(add((0,0),u,-40),add((0,0),u,40));f.line(add((0,0),w,-34),add((0,0),w,34),'seg');EX2b=mini(f)
f=Fig();f.poly([(-18,-18),(18,-18),(34,18),(-34,18)]);EX3a=mini(f)
f=Fig();f.poly([(0,-22),(30,20),(-30,20)]);EX3b=mini(f)
f=Fig();P_,Q_,R_,S_=(-36,-18),(36,-18),(36,18),(-36,18);f.poly([P_,Q_,R_,S_]);lbl(f,P_,'P',-5,-3);lbl(f,Q_,'Q',5,-3);lbl(f,R_,'R',5,9);lbl(f,S_,'S',-5,9);EX4=mini(f)
def exc(inner):return f'<div class="exc"><span class="et">ตัวอย่าง</span>{inner}</div>'
X1=exc('<div class="one"><div class="fg mm">'+EX1+'</div><div class="ans">ระยะห่าง =<span class="bl" style="min-width:15mm">1.5 ซม.</span></div></div>')
X2=exc('<div class="one">'+EX2a+'<div class="ans"><span class="ck">✓</span></div></div><div class="one">'+EX2b+'<div class="ans"><span class="ck">×</span></div></div>')
X3=exc('<div class="one">'+EX3a+'<div class="ans"><span class="ck">✓</span>ขนาน<span class="bl">1</span>คู่</div></div><div class="one">'+EX3b+'<div class="ans"><span class="ck">×</span>ขนาน<span class="bl">0</span>คู่</div></div>')
X4=exc('<div class="one">'+EX4+'</div><div class="one"><div class="wl">'+pr(("s","PQ","SR"))+'</div><div class="wl">'+pr(("s","PS","QR"))+'</div></div>')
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
.it .fg{{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;padding:1mm 0 0 5mm}}.it .fg svg{{width:100%;height:100%}}.it .fg.mm svg{{width:auto;height:auto;flex:none;max-width:none;max-height:none}}.it .fg.mm{{overflow:visible}}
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
.boxw{{display:flex;gap:2mm;align-items:stretch}}.boxw .box{{flex:1}}
.exc{{position:relative;flex:0 0 auto;border:1.4px dashed {RED};border-radius:2.4mm;background:#fff7f6;padding:3.6mm 2mm 1.2mm;display:flex;align-items:center;gap:2mm}}
.exc .et{{position:absolute;left:2mm;top:-2.4mm;background:{RED};color:#fff;border-radius:3mm;padding:.2mm 2.4mm;font-size:8pt;font-weight:700}}
.exc .one{{display:flex;flex-direction:column;align-items:center;gap:.6mm}}.exc svg{{height:15mm;width:auto}}.exc .fg.mm svg{{height:auto}}
.exc .ans,.exc .wl{{font-size:9.4pt}}.exc .wl{{min-height:5.2mm;margin:0;padding:0 1.4mm .3mm}}.exc .ck{{width:6mm;height:5.6mm;font-size:11pt}}.exc .bl{{min-width:9mm;height:5.4mm}}
.pg1 .box{{font-size:8.2pt;line-height:1.38;padding:1.2mm 2.6mm}}.pg1 .exc{{padding:3mm 1.6mm .8mm}}.pg1 .grid{{gap:1.3mm}}.pg1 .it{{padding:.8mm 1.4mm}}.pg1 .it .ans{{margin-top:-1mm}}
.c0{{--c:#1c3a6b;--fg:#fff}}.c1{{--c:#f5b800;--fg:#1c3a6b}}.c2{{--c:#4a86e0;--fg:#fff}}
.n{{border-radius:50%;background:var(--c);color:var(--fg);text-align:center;font-weight:700}}
'''
DEFS=f'<svg width="0" height="0" style="position:absolute"><defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{NAVY}"/></marker></defs></svg>'
def header(no,topic,right):
    return f'<div class="bar"><span></span><div class="ttl"><span class="main"><b>{no}</b>แบบฝึกหัด เรื่อง เส้นขนาน</span><span class="lev">{topic} · <b class="hdue">กำหนดส่งการบ้าน วันจันทร์ที่ 4/1/70</b></span></div><span class="pill">{right}</span></div>'
def part(p,d,s=''):return f'<div class="part"><span class="p">{p}</span><span class="d">{d}</span><span class="s">{s}</span></div>'
N1=len(I1);N2=len(I2);N3=len(I3);N4=len(I4);N5=0;TOT=N1+N2+N3+N4+N5
info=f'<div class="info"><span>ชื่อ - นามสกุล</span><span class="fill" style="flex:1"></span><span>ชั้น</span><span class="fill" style="width:16mm"></span><span>เลขที่</span><span class="fill" style="width:14mm"></span><span>คะแนน</span><span class="fill" style="width:16mm"></span><span>/ {TOT}</span></div>'
I1=I1[:14]
I4=[x for i,x in enumerate(I4) if i!=14]
N1=len(I1);N2=len(I2);N3=len(I3);N4=len(I4);TOT=N1+N2+N3+N4
info=f'<div class="info"><span>ชื่อ - นามสกุล</span><span class="fill" style="flex:1"></span><span>ชั้น</span><span class="fill" style="width:16mm"></span><span>เลขที่</span><span class="fill" style="width:14mm"></span><span>คะแนน</span><span class="fill" style="width:16mm"></span><span>/ {TOT}</span></div>'
EXT='<span class="n exn">ตัวอย่าง</span>'
DUE='<div class="due"><b>กำหนดส่งการบ้าน</b> วันจันทร์ที่ 4/1/70</div>'
FDUE='<span style="width:40mm"></span>'
def FT(n=None):return f'<div class="ft">{FDUE}<span>{n or ""}</span><span style="width:40mm"></span></div>'
def build(K):
    s1=1;s2=s1+N1;s3=s2+N2;s4=s3+N3
    box1=f'<div class="box nb"><div class="bh">ความรู้ก่อนทำ</div><div class="kp"><b class="kt">เส้นขนาน</b><span class="kd">เส้นตรงสองเส้นในระนาบเดียวกัน ที่<b>ห่างเท่ากันตลอด</b> จึงไม่ตัดกัน · ใช้สัญลักษณ์ <b>//</b> เช่น {nm("l","AB")} // {nm("l","XY")}</span></div><div class="kp"><b class="kt">ระยะห่าง</b><span class="kd">ความยาวของเส้นที่<b>ตั้งฉาก</b>กับเส้นขนานทั้งสองเส้น (มีเครื่องหมายมุมฉาก) · <u>เส้นเอียงไม่ใช่ระยะห่าง</u></span></div><div class="kp"><b class="kt">วิธีวัด</b><span class="kd">วางเลข <b>0</b> ของไม้บรรทัดที่ปลายเส้นตั้งฉากด้านหนึ่ง แล้วอ่านค่าที่ปลายอีกด้าน · ตอบเป็น <b>ซม.</b></span></div></div>'
    e1=f'<div class="it ex">{EXT}<div class="fg mm">{EX1}</div><div class="ans">ระยะห่าง =<span class="bl filled">1.5 ซม.</span></div></div>'
    g1=e1+''.join(f'<div class="it"><span class="n">{s1+i}</span><div class="fg mm">{sv}</div><div class="ans">ระยะห่าง =<span class="bl">{fmt(d)+" ซม." if K else ""}</span></div></div>' for i,(sv,d) in enumerate(I1))
    p1=f'<div class="pg pg1">{DEFS}<img class="wm" src="logo.png">{header(1,"ระยะห่างระหว่างเส้นขนาน","ตอนที่ 1")}{info}{box1}{part("ก","ใช้ไม้บรรทัดวัดระยะห่างระหว่างเส้นขนานต่อไปนี้",f"ข้อ {s1}–{s2-1} · ตอบเป็นเซนติเมตร")}<div class="grid" style="grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:repeat(5,minmax(0,1fr))">{g1}</div>{FT(1)}</div>'
    box2=f'<div class="box nb"><div class="bh">วิธีดูเส้นขนาน</div><div class="kp"><b class="kt">ขั้นที่ 1</b><span class="kd">ลองต่อเส้นให้ยาวออกไปในใจ ถ้า<b>ตัดกัน</b>หรือ<b>จะตัดกัน</b> → ไม่ขนาน ทำ <b>×</b></span></div><div class="kp"><b class="kt">ขั้นที่ 2</b><span class="kd">ถ้าเอียง<b>ไปทางเดียวกัน</b>และ<b>ห่างเท่ากันตลอด</b> → ขนาน ทำ <b>✓</b></span></div><div class="kp"><b class="kt">ข้อควรจำ</b><span class="kd">ความยาวของเส้นไม่สำคัญ เส้นสั้นกับเส้นยาวก็ขนานกันได้</span></div></div>'
    e2=f'<div class="it ex">{EXT}<div class="fg">{EX2a}</div><div class="ans"><span class="ck filled">✓</span></div></div>'
    g2=e2+''.join(f'<div class="it"><span class="n">{s2+i}</span><div class="fg">{sv}</div><div class="ans"><span class="ck">{("✓" if p else "×") if K else ""}</span></div></div>' for i,(sv,p) in enumerate(I2))
    p2=f'<div class="pg">{DEFS}<img class="wm" src="logo.png">{header(2,"เส้นขนานหรือไม่","ตอนที่ 2")}{box2}{part("ข","ทำเครื่องหมาย ✓ ถ้าเป็นเส้นขนาน และ × ถ้าไม่เป็นเส้นขนาน",f"ข้อ {s2}–{s3-1}")}<div class="grid" style="grid-template-columns:repeat(4,minmax(0,1fr));grid-template-rows:repeat(7,minmax(0,1fr))">{g2}</div>{FT(2)}</div>'
    box3=f'<div class="box nb"><div class="bh">ด้านที่ขนานกัน</div><div class="kp"><b class="kt">วิธีดู</b><span class="kd">ดูด้าน<b>ที่อยู่ตรงข้ามกัน</b> ถ้าห่างเท่ากันตลอด นับเป็นด้านที่ขนานกัน <b>1 คู่</b></span></div><div class="kp"><b class="kt">จำให้ได้</b><span class="kd"><b>2 คู่</b> สี่เหลี่ยมผืนผ้า จัตุรัส ด้านขนาน ขนมเปียกปูน · <b>1 คู่</b> คางหมู · <b>ไม่มี</b> สามเหลี่ยม วงกลม ว่าว</span></div><div class="kp"><b class="kt">ข้อควรจำ</b><span class="kd">รูปที่หมุนเอียง ด้านที่ขนานกันก็ยังขนานกันเหมือนเดิม</span></div></div>'
    e3=f'<div class="it ex">{EXT}<div class="fg">{EX3a}</div><div class="ans"><span class="ck filled">✓</span>&nbsp;ขนาน<span class="bl filled" style="min-width:9mm">1</span>คู่</div></div>'
    g3=e3+''.join(f'<div class="it"><span class="n">{s3+i}</span><div class="fg">{sv}</div><div class="ans"><span class="ck">{("✓" if c else "×") if K else ""}</span>&nbsp;ขนาน<span class="bl" style="min-width:9mm">{c if K else ""}</span>คู่</div></div>' for i,(sv,c) in enumerate(I3))
    p3=f'<div class="pg">{DEFS}<img class="wm" src="logo.png">{header(3,"ด้านที่ขนานกันในรูปเรขาคณิต","ตอนที่ 3")}{box3}{part("ค","ทำ ✓ ถ้ารูปมีด้านที่ขนานกัน ทำ × ถ้าไม่มี แล้วบอกว่ามีด้านที่ขนานกันกี่คู่",f"ข้อ {s3}–{s4-1}")}<div class="grid" style="grid-template-columns:repeat(4,minmax(0,1fr));grid-template-rows:repeat(6,minmax(0,1fr))">{g3}</div>{FT(3)}</div>'
    box4=f'<div class="box nb"><div class="bh">การเขียนชื่อเส้นขนาน</div><div class="kp"><b class="kt">เส้นตรง</b><span class="kd">เขียนลูกศรสองทางไว้ด้านบน เช่น {nm("l","AB")}</span></div><div class="kp"><b class="kt">ส่วนของเส้นตรง</b><span class="kd">เขียนขีดไว้ด้านบน เช่น {nm("s","AB")}</span></div><div class="kp"><b class="kt">การเขียนคู่</b><span class="kd">ใช้ <b>//</b> คั่น เช่น {nm("s","AB")} // {nm("s","DC")} อ่านว่า AB ขนานกับ DC · ถ้ามีหลายคู่ เขียนบรรทัดละ 1 คู่</span></div></div>'
    def l4(i,x):
        rows=x[1]; ln=''.join(f'<div class="wl">{pr(r) if K else ""}</div>' for r in rows) if K else '<div class="wl"></div>'*max(2,len(rows))
        return f'<div class="it"><span class="n">{s4+i}</span><div class="fg">{x[0]}</div>{ln}</div>'
    e4=f'<div class="it ex">{EXT}<div class="fg">{EX4}</div><div class="wl filled">{pr(("s","PQ","SR"))}</div><div class="wl filled">{pr(("s","PS","QR"))}</div></div>'
    g4=e4+''.join(l4(i,x) for i,x in enumerate(I4))
    p4=f'<div class="pg">{DEFS}<img class="wm" src="logo.png">{header(4,"การเขียนชื่อเส้นขนาน","ตอนที่ 4")}{box4}{part("ง","บอกชื่อเส้นตรงหรือส่วนของเส้นตรงที่ขนานกัน",f"ข้อ {s4}–{TOT}")}<div class="grid" style="grid-template-columns:repeat(4,minmax(0,1fr));grid-template-rows:repeat(4,minmax(0,1fr))">{g4}</div>{FT(4)}</div>'
    h=p1+p2+p3+p4
    if K: h=h.replace('"pill">ตอนที่','"pill">เฉลย ตอนที่')
    return h
BW='''
.bar .lev{white-space:nowrap;font-size:10pt!important;text-decoration:none!important;border:none!important}
.hdue{border:1.3px solid #000;border-radius:2mm;padding:0 2mm;margin-left:1mm;font-weight:700}

.box.nb{padding:1.6mm 3mm 1.6mm!important;line-height:1.35!important;font-size:8.8pt!important;display:block}
.bh{display:inline-block;background:#000!important;color:#fff!important;border-radius:3mm;padding:.3mm 3.4mm;font-size:9.2pt;font-weight:700;margin-bottom:1mm}
.kp{display:grid;grid-template-columns:25mm 1fr;align-items:center;gap:2.4mm;padding:.7mm 0;border-top:1px dotted #888}
.bh+.kp{border-top:none}
.kt{font-size:8.8pt;font-weight:700;border-right:1.4px solid #000;padding:.2mm 2mm .2mm 0;align-self:stretch;display:flex;align-items:center}
.kd{font-weight:500}.kd b{font-weight:700}.kd u{text-decoration:underline}
.due{align-self:flex-end;border:1.6px solid #000;border-radius:2.4mm;padding:.5mm 3.4mm;font-size:10pt;font-weight:600;margin-top:-.4mm}.due b{font-weight:700;margin-right:1.6mm}
.fdue{font-size:8.6pt;font-weight:700;border:1.2px solid #000;border-radius:2mm;padding:.2mm 2.4mm}

*{color:#000!important}
body,.pg{background:#fff!important}
.wm{display:block!important;filter:grayscale(1);opacity:.1!important;mix-blend-mode:multiply}
.bar{background:#fff!important;border:1.6px solid #000!important;border-bottom:1.6mm solid #000!important}
.bar .main b{background:#fff!important;border:1.4px solid #000!important;box-shadow:none!important}
.pill,.part .p{background:#fff!important;border:1.4px solid #000!important}
.info{background:transparent!important;border:1.2px solid #000!important;border-left:1.6mm solid #000!important}.info .fill{border-bottom-color:#000!important}
.box{background:transparent!important;border:1.2px solid #000!important;border-left:1.6mm solid #000!important}
.box i{color:#000!important;text-decoration:underline}
.it{background:transparent!important;border:1.2px solid #888!important;border-radius:2.4mm}
.it.ex{border:1.6px dashed #000!important;background:repeating-linear-gradient(135deg,transparent 0 6px,rgba(0,0,0,.035) 6px 7px)!important}
.n{background:#fff!important;border:1.3px solid #000!important}
.exn{width:auto!important;padding:0 1.8mm;border-radius:3mm!important;background:#000!important;color:#fff!important;font-size:7.6pt!important;white-space:nowrap}
.bl,.ck{background:#fff!important;border-color:#000!important}
.filled{font-weight:700}.it.ex .bl,.it.ex .ck{background:#eee!important}
.wl{border-bottom-color:#555!important}
.ft .brand{display:none!important}
.part .s{color:#333!important}
'''
for K,nmf in ((False,'ws'),(True,'key')):
    open(nmf+'.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css}{BW}</style>'+build(K))
print('total',TOT,'p1',[d for _,d in I1]);print('p2',[int(p) for _,p in I2]);print('p3',[(k,c) for (k,_),(_,c) in zip(SH,I3)])
