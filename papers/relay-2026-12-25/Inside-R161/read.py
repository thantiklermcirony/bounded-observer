"""R161. Exact coefficient checks with nonuniform weights. Python standard library."""
from fractions import Fraction as F
from itertools import product,combinations
from math import sqrt,cos,fsum
from collections import defaultdict

def experiment(atoms):
    # At the fixed delay, phase factors for intercepts are +1 or -1.
    # Slopes in integer units. Average over generic steps in setting phase.
    a=defaultdict(int)
    for v,s,w in atoms:a[v]+=s*w
    gaps=defaultdict(int)
    for x in a:
        for y in a:gaps[x-y]+=a[x]*a[y]
    b=gaps[0]
    K=sum(x*x for x in gaps.values())
    return b,K,(1-b)**2/2-(K-b*b)

def main():
    n=0
    for length in range(2,6):
        for labels in combinations([(i,s) for i in [-1,0,1,2] for s in [-1,1]],length):
            for raw in product([1,2],repeat=length):
                atoms=[(v,s,F(u,sum(raw))) for (v,s),u in zip(labels,raw)]
                b,K,d=experiment(atoms)
                assert d>=0
                assert (b<1 and d==0)==(length==2 and labels[0][0]!=labels[1][0])
                n+=1
    print(n,"rational spectra checked with both intercept phases and repeated gaps.")
    # Same two slopes, unknown imbalance
    for a in [F(1,2),F(1,8),F(1,1000)]:
        b,K,d=experiment([(1,1,a),(-1,1,1-a)])
        assert d==0 and b==1-2*a*(1-a)
        print("weight %s, b = %s, variance = %s"%(a,b,K-b*b))
    # Exact early-moment detector. cos(theta)=3/5 with angles 0,theta,2theta
    # and 2theta < pi. The support points are the two positive Y values and zero.
    tests=0
    for i in range(13):
        for j in range(13-i):
            p,q,r=F(i,12),F(j,12),F(12-i-j,12)
            w=[p,q,r]
            Y=[0,F(2,5),F(32,25)]
            m1,m2,m3=[sum(w[u]*w[v]*Y[abs(u-v)]**k for u,v in product(range(3),repeat=2)) for k in [1,2,3]]
            assert m1*m3>=m2*m2
            assert (m1>0 and m1*m3==m2*m2)==(w.count(0)==1)
            tests+=1
    print(tests,"exact early-moment tests.")
    # Offset inference with a fixed common uncalibrated setting time.
    print("Offset      squared half gap in time units (target 2)")
    for h in [1,.5,.25,.125,.0625]:
        T=sqrt(2)
        a=F(1,8)
        b=float(1-2*a*(1-a))
        S=lambda r:b+(1-b)*cos(T*(2*r+.38))
        size=32768
        avg=fsum((S(r+h)-S(r))**2 for r in range(size))/size
        v=avg/(2*h*h*(1-b)**2)
        expected=(1-cos(2*h*T))/(2*h*h)
        assert abs(v-expected)<.0003
        print("%7.4f   %10.7f"%(h,v))
    assert abs(v-2)<.006
    print("PASS. Synthetic settings. No laboratory data.")
if __name__=='__main__':main()
