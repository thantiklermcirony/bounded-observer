"""The signed square. Direct propagation and comparison with the plotted markers."""
import csv
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from math import pi,sqrt,cos,sin
if not __debug__: raise RuntimeError("Assertions required.")

def matrix(delta):
    # Site order L,T,R,B. The edge from B to L is negative.
    h=np.zeros((16,16))
    for s in range(16):
        for a,b,sign in ((0,1,1),(1,2,1),(2,3,1),(3,0,-1)):
            if ((s>>a)^(s>>b))&1:h[s^(1<<a)^(1<<b),s]=sign
            if (s>>a)&(s>>b)&1:h[s,s]+=delta
    assert np.all(h==h.T)
    return h

def predicted(t,delta):
    w=sqrt(4+delta**2/4)
    return cos(sqrt(2)*t)**2,0.,1-4*sin(w*t)**2/w**2
def check(t,delta):
    h=matrix(delta)
    s,u=np.linalg.eigh(h)
    v=(u*np.exp(-1j*s*t))@u.T
    assert np.max(abs(v.conj().T@v-np.eye(16)))<1e-11
    values=abs(v[1,1])**2,abs(v[4,1])**2,abs(v[5,5])**2
    assert max(abs(x-y) for x,y in zip(values,predicted(t,delta)))<2e-11
    return values
for j in range(-12,13):
    for i in range(37):check(i/7,j/2)
print("Full 16-state Hamiltonian. 925 signed-square comparisons passed.")
o,n=1,1
for j in range(5):
    assert 2*n*n-o*o==1 and o%2==1
    t=o*pi/(2*sqrt(2))
    for delta in (4/o,-4/o):
        v=check(t,delta)
        assert max(v[0],v[1],1-v[2])<1e-11
    print("Perfect family o=%d n=%d |Delta|=4/%d T=%.8f"%(o,n,o,t))
    o,n=3*o+4*n,2*o+3*n
for o in (1,3,5):
    n=1
    while 2*n*n<o*o:n+=1
    assert 16*(2*n*n-o*o)>o*o

with Path(__file__).with_name("marks.csv").open(encoding="ascii") as f:
    rows=[r for r in csv.DictReader(f) if r['flux']=='pi']
assert len(rows)==141
# Two swap times occupy 14.2982 drawing units, 300 ns occupies 100.0284.
tau=14.2982*150/100.0284
print("Swap time used from the axes %.6f ns."%tau)
for delta in (0,4,4/7):
    predictions=[predicted(float(row["t_ns"])*pi/(2*tau),delta) for row in rows]
    errors=[tuple(abs(float(row[x])-a) for x,a in zip(("L","R","LR"),pred)) for row,pred in zip(rows,predictions)]
    print("Delta %.6f. LR at sample 19 %.6f."%(delta,predictions[19][2]))
    for end in (21,141):
        means=[sum(x[i] for x in errors[:end])/end for i in range(3)]
        print("First",end,"mean absolute errors L R LR","%.6f %.6f %.6f"%tuple(means))
    print("Largest LR miss %.6f at sample %d."%max((x[2],i) for i,x in enumerate(errors)))
y=F(rows[14]['LR'])
assert y==min(F(x['LR']) for x in rows) and y+F('.02')<F(1,17)
assert F(1,2)-y>F('.46338')
print("Sample 14 alone forces a miss above 0.46338 for |Delta|=4.")
print("Model check. No inference of a physical interaction strength.")

# Q is parity on the left and right sites, one bipartite class.
Q=np.array([(-1)**((x&5).bit_count()) for x in range(16)])
def unitary(delta,t):
    s,u=np.linalg.eigh(matrix(delta))
    return (u*np.exp(-1j*s*t))@u.T
count=0
for delta in (-4.,-1.2,-4/7,0.,4/7,1.2,4.):
    assert np.array_equal(matrix(-delta),-matrix(delta)*np.outer(Q,Q))
    for t in (.03,.23,.65,.91,1.147,2.,7.8):
        plus=unitary(delta,t)
        minus=unitary(-delta,t)
        assert np.max(abs(minus-np.outer(Q,Q)*plus.conj()))<2.e-13
        assert np.max(abs(abs(minus)**2-abs(plus)**2))<2.e-13
        # LR is label 5, LT label 3 in occupation code.
        a,c=plus[5,5],plus[5,3]
        y=abs(a)**2
        contrast=(abs(a+c)**2-abs(a-c)**2)/2
        assert 1-y>1e-7
        assert abs(-4*contrast/(1-y)-delta)<1.e-8
        assert abs((1+3*y-4*abs(a+c)**2)/(1-y)-delta)<1.e-8
        count+=1
print(count,"opposite-sign comparisons over all 256 transitions each.")
print("Signed coupling recovered in every test with independently phased pair preparations.")

o,n=1,1
for j in range(5):
    t=o*pi/(2*sqrt(2))
    for delta in (4/o,-4/o):
        u=unitary(delta,t)
        # LT=3, RB=12. Two disjoint configurations, relative phase i.
        p=abs(u[3,3]+1j*u[3,12])**2/2
        assert abs(p-(1+(-1)**n*sin(delta*t/2))/2)<1.e-11
        if j==0:print("Optimal time, independent phase, Delta %g, LT %.8f"%(delta,p))
    o,n=3*o+4*n,2*o+3*n
print("One extra preparation checked at 49 off-revival settings and a different one at ten optimal revivals.")
