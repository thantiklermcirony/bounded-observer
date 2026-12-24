"""Conditional long-delay witness. Exact replay."""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt,factorial,exp,sqrt
from itertools import product
import runpy
if not __debug__: raise RuntimeError('Enable assertions')
hw=runpy.run_path(str(Path(__file__).resolve().parents[1]/'Earlier/R98/Hardware/check.py'))
rec=hw['load']()
fid=hw['F']
times=sorted(rec)
raw={}
for line in hw['DATA'].read_text().splitlines()[1:]:
    word,*v=line.split()
    if '(Iz)' not in word: continue
    i,j=map(fid.index,word.split('(Iz)'))
    for k,t in enumerate(times):
        a,b,c,d=map(int,v[6*k+2:6*k+6])
        assert a+b+c+d==1024 and a+c==rec[t][fid[i]+'Iz'+fid[j]]
        raw[t,i,0,j]=a,a+b
        raw[t,i,1,j]=c,c+d
assert len(raw)==39*6*6*2
def upperroot(q):
    scale=10**14
    r=F(isqrt(int(q*scale**2))+1,scale)
    assert r*r>q
    return r
def exp_l(x): return sum(x**i/factorial(i) for i in range(112))
def avg(x): return sum(x)/len(x)
rho=F(22,100)
def calibrate(t):
    a=[[F(rec[t][x+'Gi'+y],1024) for y in fid] for x in fid]
    d=[[x-y for x,y in zip(a[i],a[i+3])] for i in range(3)]
    diag=[F(94,100),F(-94,100),F(-94,100)]
    Terr=sum(((d[i][j]-d[i][j+3])/2-(diag[i] if i==j else 0))**2
             for i,j in product(range(3),repeat=2))
    s2=sum(sum(x)**2 for x in d)/12
    assert Terr<F(94,1000)**2 and s2<F(48,1000)**2
    return [avg(col) for col in zip(*a)]
anchor={t:calibrate(t) for t in times}
assert F(846,1000)**2>F(70,4096)
assert (F(846,1000)*rho-F(48,1000))**2>(1+rho**2)*F(70,4096)
assert 39*F(70,12)**6/exp_l(F(29)) < F(4,10**7)
print('All 39 calibrations verified, simultaneous risk < 4e-7.')
def point(t,i,b):
    vals=[raw[t,i,b,j] for j in range(6)]
    k=min(n for _,n in vals)
    assert k>0
    y=[F(a,n) for a,n in vals]
    w=[q-c for q,c in zip(y,anchor[t])]
    gap=avg(w)
    penalty=rho*upperroot(sum((w[j]-w[j+3])**2 for j in range(3))/12)
    var=(1+rho*rho)*(F(1,k)+F(1,6144))/24
    return gap,penalty,var,avg(y),sum(n for _,n in vals)
pts={(i,b):[point(t,i,b) for t in times] for i,b in product(range(6),range(2))}
K=2*12*780
assert K/exp_l(F(17))<F(8,10000)
def window(data):
    gap,pen,var,y,n=zip(*data)
    delta=abs(avg(gap))-avg(pen)
    se2=sum(var)/len(data)**2
    sig=max(F(0),delta)**2/(2*se2)
    bound=delta-upperroot(34*se2)
    return avg(y),sum(n),avg(gap),avg(pen),se2,sig,bound
print('Long delays 1020 through 2020. Prefix, intermediate bit, total shots,')
print('mean rate, gap, correction cap, scale, exponent, certified positive lower gap')
for key,data in pts.items():
    y,n,g,p,s,x,b=window(data[13:])
    print(*key,n,*(f'{float(f):.7f}' for f in [y,g,p,sqrt(s),x,max(0,b)]))
print('Detailed rare branch. No prefix pulse and reported bit one.')
print('Start  trials  mean rate  gap   penalty  exponent    tail including 18720 comparisons  floor')
for j in (0,4,10,13,20,25,28):
    y,n,g,p,s,x,b=window(pts[0,1][j:])
    risk=K*exp(-float(x))
    print(times[j],n,*(f'{float(f):.7f}' for f in (y,g,p,x)),f'{risk:.3g}',f'{float(b):.7f}')
    if j==13:
        assert n==4179 and x>F(2565,100)
        assert K/exp_l(F(2565,100))<F(14,10**8)
        assert b>F(123,10000)
    if j==25:
        assert b>F(28,10000)
print('Positive floors address a mean signed residual after projection, not the frequency of leakage.')
print('t    6 conditional count pairs, final zero / bit one    mean      Gi mean')
for t,(d,p,s,y,n) in zip(times,pts[0,1]):
    print(t,*[f'{a}/{k}' for a,k in [raw[t,0,1,j] for j in range(6)]],
          f'{float(y):.6f}',f'{float(y-d):.6f}')
