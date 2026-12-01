import random,html,json
from fractions import Fraction as F
rnd=random.Random(777)
DEN=[2,3,4,5,6,8,10,12]
def nice(f):
    if f<=0: return False
    if f.denominator==1: return f<=6
    w=f.numerator//f.denominator
    return f.denominator in (2,3,4,5) and w<=3
def frac(unred=0.12,dens=None):
    from math import gcd
    d=rnd.choice(dens or DEN); n=rnd.randint(1,d-1)
    while gcd(n,d)>1 and not dens: n=rnd.randint(1,d-1)
    k=2 if rnd.random()<unred and d*2<=12 else 1
    return ('f',0,n*k,d*k)
def mixed():
    d=rnd.choice([2,3,4]); n=rnd.randint(1,d-1); return ('f',rnd.randint(1,2),n,d)
def integer(): return ('f',rnd.randint(2,4),0,1)
val=lambda t:F(t[1]*t[3]+t[2],t[3])
T1=['a + b − c','a + b − c','a + b − c','a + b − c','a + b × c','a × b + c','a − b × c','a × b − c','a + b × c','a × b + c']
T2=['a ÷ b − c','a + b ÷ c','a × b ÷ c','a − b ÷ c','a ÷ b × c','a ÷ b + c','a + b ÷ c','a × b ÷ c','a ÷ b − c','a − b ÷ c']
T3=['(a + b) × c','a × (b − c)','(a − b) ÷ c','a ÷ (b + c)','(a + b) ÷ c','a × (b + c)','(a − b) × c','a ÷ (b − c)','(a + b) × c','a × (b − c)']
T4=['M + b × c','(M − b) × c','M − b × c','I × a + b','I × (a + b)','a ÷ I + b','(M + b) ÷ c','I × a − b','M − b ÷ c','(I − a) × b']
def tokens(tpl,same=None):
    out=[]
    for ch in tpl.split(' '):
        pre='';post=''
        while ch.startswith('('): pre+='(';ch=ch[1:]
        while ch.endswith(')'): post+=')';ch=ch[:-1]
        out+=list(pre)
        if ch in '+−×÷': out.append(ch)
        elif ch in 'abcd': out.append(frac(dens=[same]) if same else frac())
        elif ch in 'MN': out.append(mixed())
        elif ch=='I': out.append(integer())
        out+=list(post)
    return out
def step(tk):
    # find innermost paren
    st=None;s,e=0,len(tk)
    for i,t in enumerate(tk):
        if t=='(': st=i
        elif t==')' and st is not None: s,e=st+1,i;break
    seg=tk[s:e]
    idx=next((i for i,t in enumerate(seg) if t in ('×','÷')),None)
    if idx is None: idx=next(i for i,t in enumerate(seg) if t in ('+','−'))
    a,op,b=seg[idx-1],seg[idx],seg[idx+1]
    global LAB
    LAB=('ในวงเล็บ ' if s>0 else '')+{'+':'บวก','−':'ลบ','×':'คูณ','÷':'หาร'}[op]
    A,B=(a if isinstance(a,F) else val(a)),(b if isinstance(b,F) else val(b))
    if op=='÷' and B==0: raise ValueError
    r={'+':A+B,'−':A-B,'×':A*B,'÷':A/B if B else None}[op]
    if r is None or r<=0: raise ValueError
    seg=seg[:idx-1]+[r]+seg[idx+2:]
    if len(seg)==1 and s>0 and tk[s-1]=='(' : return tk[:s-1]+seg+tk[e+1:]
    return tk[:s]+seg+tk[e:]
def solve(tk):
    steps=[];cur=tk
    while len(cur)>1:
        cur=step(cur);steps.append((cur,LAB))
    return steps,cur[0]
def ok_steps(steps):
    for s,_ in steps:
        for t in s:
            if isinstance(t,F) and (t.denominator>24 or t.numerator>40): return False
    return True
Q=[];seen=set()
for sec,TT in enumerate([T1,T2,T3,T4]):
    for j,tpl in enumerate(TT):
        for _ in range(200000):
            same=rnd.choice([4,5,6,8,10,12]) if sec==0 and j<4 else None
            if False:
                d=50;tk=[('f',0,rnd.randint(5,49),50),'+',('f',0,rnd.randint(5,49),50),'−',('f',0,rnd.randint(5,49),50)]
            else: tk=tokens(tpl,same)
            try: steps,r=solve(tk)
            except (ValueError,StopIteration): continue
            key=str(tk)
            if nice(r) and ok_steps(steps) and key not in seen and len(steps)>=2:
                # avoid trivial: no operand equal to 1 etc; answer not equal to any operand
                if any(isinstance(t,tuple) and val(t)==r for t in tk): continue
                seen.add(key);Q.append((tk,steps,r));break
        else: raise SystemExit(f'fail {sec} {j}')
def show(t):
    if t in ('(',')','+','−','×','÷'): return t
    if isinstance(t,F):
        return f'{t.numerator}' if t.denominator==1 else f'{t.numerator}/{t.denominator}'
    w,n,d=t[1:]; return (f'{w}' if w else '')+(f' {n}/{d}' if n else '')
for i,(tk,st,r) in enumerate(Q):
    w,rem=divmod(r.numerator,r.denominator)
    print(i+1,' '.join(show(t) for t in tk),' => ',r, f'({w} {rem}/{r.denominator})' if w and rem else '')
import pickle;pickle.dump(Q,open('Q.pkl','wb'))
