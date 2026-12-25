"""The four traces per setting reuse the same three loads. Synthetic only."""
from bridge import read_phase
from fractions import Fraction as F
from math import ceil,log
J=F(20480,1001)
settings=[(1,19,25,22),(2,24,22,25)]
def scan(params,e):
    u,a,b,c=map(F,params)
    a,b,c=a/100,b/100,c/100
    assert 0<min(a,b,c)<=max(a,b,c)<=F(1,4)
    target=[J**2*(i*j)**2/(2*u**3) for i,j in [(a,b),(a,c),(b,c)]]+[c*c/u]
    boxes=[read_phase(u,h,e,18) for h in target]
    print('u',u,'angle bounds, microradians',[(int(i*10**6),int(j*10**6)) for i,j in boxes])
    (ab,AB),(ac,AC),(bc,BC),(v,V)=boxes
    low,high=ac*bc/(AB*V**2),AC*BC/(ab*v**2)
    assert low**2<=J**2/(2*u)<=high**2
    print('ratio outward',int(low*1000)/1000,ceil(high*1000)/1000)
    return low,high

for e,margin in [(1001,30),(2001,24),(6001,3)]:
    print('two-budget envelope in millionths',e)
    (lo,hi),(l,h)=[scan(s,e) for s in settings]
    D=1+F(margin,1000)
    assert lo>h*D**10
    print('Strict separation including independent channel factors through',float(D))
    budget=(e-1)/2e6
    N=ceil(log(2*72/.05)/(2*(budget-.00001)**2))
    print('Sufficient independent trials per entry',N,'total',72*N)
# Removing the weak-reference constraint permits an exact log copy.
# At a single setting choose any k,v>0 and solve for the three gains.
for u,a,b,c in settings:
    a,b,c=F(a,100),F(b,100),F(c,100)
    k,v=F(7),F(2,3)
    ab,ac,bc,w=k*a*b,k*a*c,k*b*c,v*c
    fake_k,fake_v=F(9),F(5,6)
    fake_c2=ac*bc/(fake_k*ab)
    assert fake_c2>0
    assert ac*bc/(fake_k*fake_c2)==ab
    assert w*w/(fake_v**2*fake_c2)>0
print('PASS')
