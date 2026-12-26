"""Trace and shear reserve, three-window normalization, exact arithmetic."""
from fractions import Fraction as F
from itertools import combinations
from math import factorial
def material():
    eps=F(1,1000)
    tau=F(1,10000)
    assert F(31,32)**2 > (192*(eps+tau))**3
    assert 1-tau-F(8,9)*(eps+tau)*13>0
    # opposite pairs of null rays with projector (ei +/- ej)(ei +/- ej)^T / 2
    pairs=list(combinations(range(3),2))
    directions=[]
    for i,j in pairs:
        for sign in [1,-1]:
            w=[0,0,0]
            w[i],w[j]=1,sign
            directions.append([F(w[p]*w[q],2) for p,q in [(0,0),(1,1),(2,2)]+pairs])
    assert [sum(row) for row in zip(*directions)]==[2,2,2,0,0,0]
    def weights(s):
        out=[]
        for h,(i,j) in enumerate(pairs):
            t=s[i]+s[j]-s[3-i-j]
            out.extend([t/2+s[3+h],t/2-s[3+h]])
        return out
    for mode in range(6):
        for sign in [-1,1]:
            s=[F(sign*int(i==mode),1) for i in range(6)]
            v=weights(s)
            assert sum(v)==sum(s[:3])
            assert all(sum(a*b for a,b in zip(row,v))==z for row,z in zip(zip(*directions),s))
            assert all(1+q/2>=F(1,2) for q in v)
    print("12 null beams + resting dust. Six independent pressure substitutions, both signs.")
    for t in [F(1),F(2),F(4),F(11)]:
        x=t**3
        carrier=x*(1-tau)+x*x/576-(eps+tau)*t**4
        pressure=x*x/576-(eps+tau)*t**4/3
        assert carrier+tau*x+(tau+eps)*t**4==x+x*x/576
        assert pressure+(eps+tau)*t**4/3==x*x/576
    print("Calibrated total density and pressure unchanged.")
def calibrate():
    z=lambda x:x*x
    y=lambda x:x**3*(1+x**3/576)
    box=[(z(t),z(t+F(1,100)),y(t),y(t+F(1,100))) for t in map(F,[1,2,4])]
    a,b,c=box
    A=(b[3]-a[2])/(b[0]-a[1])
    B=(c[2]-b[3])/(c[1]-b[0])
    assert A<F(5,2) and B>5
    assert (b[3]+a[3])/(b[0]-a[1]) < F(16,5)
    assert (c[3]+b[3])/(c[0]-b[1]) < F(34,5)
    assert 5*a[3]+14*a[1]<20
    print("Low secant at most",f"{float(A):.8f}","high at least",f"{float(B):.8f}")
    d=s=F(1,10000)
    assert 2/(1-d)**3 < F(201,100)
    E=(F(201,100)*d+s)/(1-4*s)
    assert 4*E<F(121,100000)
    print("|alpha-1|, |K|, |Lambda| upper limits",*(f"{float(i*E):.9f}" for i in [4,14,20]))
    # Poisson latch. Taylor bounds for exp(-1) and exact Hoeffding check
    p=F(367879441,10**9)
    u=sum(F((-1)**i,factorial(i)) for i in range(17))
    assert p-F(1,10**9)<u-F(1,factorial(17))<u<p+F(1,10**9)
    assert (p-F(1,10**9))*(1-d)>F(36,100)
    assert F(18,100)*d-F(1,10**9)>F(17,100)*d
    N=2**35
    t=2*N*(F(17,100)*d)**2
    assert sum(t**j/factorial(j) for j in range(50))>3*10**8
    print("Three banks",3*N,"flags. Exact target or separated timing error below 2e-8.")
if __name__=="__main__":
    material()
    calibrate()
