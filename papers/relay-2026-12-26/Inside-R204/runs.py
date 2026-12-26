"""Fixed-menu analysis. Optional --original checks the authors' ten CSVs."""
import csv,hashlib,sys
from fractions import Fraction as F
from itertools import combinations
from math import sqrt,log
from pathlib import Path
from statistics import mean
root=Path(__file__).resolve().parent
with (root/'runs.csv').open(encoding='utf8') as f:
    reader=csv.reader(f)
    head=next(reader)
    raw=list(reader)
assert [int(row[0]) for row in raw]==list(range(1,11))
pick=[(int(i),int(j)) for i,j in (s.split('_') for s in head[2:-1])]
assert pick==[(i,j) for i in (79,62,26,17) for j in (0,46,48)]
tables=[]
for line in raw:
    num,g,*data=map(int,line[:-1])
    assert g==(1998 if num==6 else 1999)
    v=[F(x,g) for x in data]
    tables.append([v[i:i+3] for i in range(0,12,3)])
    if '--original' in sys.argv:
        folder=Path(sys.argv[sys.argv.index('--original')+1])
        p=folder/f'zzzGPTrun{num}.csv'
        assert hashlib.sha256(p.read_bytes()).hexdigest()==line[-1]
        with p.open(encoding='utf8') as f:
            m=[[float(x) for x in row] for row in csv.reader(f)]
        assert len(m)==100 and all(len(row)==100 for row in m)
        assert max(abs(x*g-round(x*g)) for row in m for x in row)<1e-9
        assert all(abs(m[i][j]-float(x))<1e-13 for (i,j),x in zip(pick,v))
        if num==1:
            chosen=[max(range(len(m)),key=lambda i:sum(m[i][j]*s for j,s in zip([0,46,48],signs)))
                    for signs in [(-1,-1,1),(-1,1,-1),(1,-1,-1),(1,1,1)]]
            assert chosen==[79,62,26,17]

def settings(f):
    pairs=[tuple((x-y)/2 for x,y in zip(a,b)) for a,b in combinations(f,2)]
    mix=tuple((a+b-c-d)/4 for a,b,c,d in zip(*f))
    return pairs+[mix]
def choose(d,start):
    j=max(range(start,3),key=lambda k: abs(d[k]))
    return j, 1 if d[j]>=0 else -1
def score(d,rule):
    j,sign=rule
    return F(1,2)+sign*d[j]
def report(nums):
    return ' '.join('%.6f'%x for x in nums)

values=[settings(f) for f in tables]
locks=[[choose(d,i) for d in values[0]] for i in (0,1)]
assert locks[0][:6]==locks[1][:6]
print('Run 1 fixed rules, settings 0,1,2 mean columns 0,46,48')
print(locks)
print('Run  changed pairs   maximum gain   mixed full/smaller/gain  fixed full/smaller')
allruns=[]
for n,trial in enumerate(values,1):
    optimized=[[score(d,choose(d,i)) for d in trial] for i in (0,1)]
    fixed=[[score(d,rule) for d,rule in zip(trial,locks[i])] for i in (0,1)]
    pair=[x-y for x,y in zip(optimized[0][:6],optimized[1][:6])]
    u,v=[m[-1] for m in optimized]
    a,b=[m[-1] for m in fixed]
    print('%2d   %d               '%(n,sum(z>0 for z in pair))+report([max(pair),u,v,u-v,a,b]))
    allruns.append((sum(z>0 for z in pair),u,v,u-v,a,b,a-b,mean(fixed[0][:6]),mean(fixed[1][:6])))
rows=allruns[2:]
print('Runs 3-10. Improved pairs',sum(x[0] for x in rows),'of',len(rows)*6)
print('Runs 3-10. Improved mixtures',sum(x[3]>0 for x in rows),'of',len(rows))
print('Min gain %.6f'%min(x[3] for x in rows))
for name,scope in [('3-10',rows),('2-10',allruns[1:])]:
    print(name,'averages optimum mix full/small/gain, fixed mix full/small/gain, fixed pair full/small')
    print(report([mean(c) for c in list(zip(*scope))[1:]]))
# Fixed signed contrasts on equally weighted pooled frequencies, levels set per family.
pooled=[[mean(t[p][j] for t in values[2:]) for j in range(3)] for p in range(7)]
margins=[score(d,rule)-F(1,2)-abs(d[0]) for d,rule in zip(pooled[:6],locks[1])]
mixed=score(pooled[6],locks[0][6])-F(1,2)-max(map(abs,pooled[6][1:]))
print('Pooled fixed kept pair over both signs of omitted setting',report(margins))
print('Pooled fixed omitted over both signs of kept mixture settings',report([mixed]))
q=sqrt(log(40)/(2*8*1998))
print('Independent shot conditional joint lower margins',report([min(margins)-q,mixed-q/sqrt(2)]))
a=sqrt(log(2*96/.05)/(2*1998))
print('Weaker per-cell simultaneous envelope and minimum mixture gain after allowance',
      report([a,min(x[3] for x in rows)-2*a]))
