exec(open('data.py', encoding='utf-8').read())
N = len(NAMES)
def took(rows, j): return any(r[j] != '-' for r in rows)
def score(rows, j): return sum(r[j] == '1' for r in rows)
def comp_rank(vals, j):  # อันดับแบบแข่งขัน (คะแนนเท่ากันได้อันดับเท่ากัน)
    return 1 + sum(v > vals[j] for v in vals if v is not None)
def overall(j):
    q = [(r[j]) for _, rows, _ in TESTS for r in rows if r[j] != '-']
    return sum(c == '1' for c in q), len(q)
OV = [overall(j) for j in range(N)]
OVP = [a / b for a, b in OV]
def student(j):
    tests = []
    for name, rows, tp in TESTS:
        if not took(rows, j): tests.append((name, None, len(rows), None, None, None)); continue
        vals = [score(rows, k) if took(rows, k) else None for k in range(N)]
        tk = [v for v in vals if v is not None]
        tests.append((name, vals[j], len(rows), sum(tk) / len(tk), comp_rank(vals, j), len(tk)))
    cat = {}
    for name, rows, tp in TESTS:
        for r, t in zip(rows, tp):
            if r[j] == '-': continue
            c = TOP2CAT[t]; me = cat.setdefault(c, [0, 0, 0, 0])
            me[0] += r[j] == '1'; me[1] += 1
            cls = [x for x in r if x != '-']; me[2] += sum(x == '1' for x in cls) / len(cls); me[3] += 1
    cat = {c: (a, b, a / b, ca / cn) for c, (a, b, ca, cn) in cat.items()}
    # หัวข้อย่อย: ข้อที่ผิดแต่เพื่อนส่วนใหญ่ทำได้ / ข้อยากที่ทำได้
    miss, wins = [], []
    for name, rows, tp in TESTS:
        for r, t in zip(rows, tp):
            if r[j] == '-': continue
            cls = [x for x in r if x != '-']; p = sum(x == '1' for x in cls) / len(cls)
            if r[j] != '1' and p >= .6: miss.append((t, p, name))
            if r[j] == '1' and p <= .4: wins.append((t, p, name))
    return dict(tests=tests, cat=cat, miss=miss, wins=wins, ov=OV[j], rank=1 + sum(p > OVP[j] for p in OVP))
if __name__ == '__main__':
    j = 0; s = student(j)
    print(NAMES[j], s['ov'], 'rank', s['rank'], '/', N)
    for t in s['tests']: print(t)
    for c, v in sorted(s['cat'].items(), key=lambda x: -x[1][2]): print(c, v[0], v[1], round(v[2]*100), 'class', round(v[3]*100))
    print('miss', s['miss']); print('wins', s['wins'])
    print(sorted(((round(p*100), NAMES[k]) for k, p in enumerate(OVP)), reverse=True))
