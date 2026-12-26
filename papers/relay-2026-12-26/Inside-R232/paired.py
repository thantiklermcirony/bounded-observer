"""Two paired averages. Exact conservative coefficients and Simpson convergence tests."""
from fractions import Fraction as F
from certificate import Y,D
from math import sqrt
def proof(a,b):
    # Monotonicity of Y, bound |(3/16) x^2 (4Y/D-1)/Y| conservatively.
    l=F(a)
    r=F(b)
    if 4*Y(r)<D:
        e=1-4*Y(r)/D
    else:
        assert 4*Y(l)>D
        e=4*Y(l)/D-1
    return F(3,16)*l*l*e/Y(r)

def smooth(a,b,N,mode):
    sums=[0.0]*5
    for i in range(N+1):
        u=i/N
        x=a+(b-a)*u
        W=u**3*(1-u)**3
        ddW=6*u*(1-u)*(1-5*u+5*u*u)/(b-a)**2
        c=Y(x)
        z0=c**.75
        if mode=="ref":
            z=z0
            zpp=3/16*c**(-1.25)*(4*c/D-1)
        else:
            z=z0+0.002*x*x
            zpp=3/16*c**(-1.25)*(4*c/D-1)+.004
        t=(z0/z)**(2/3)
        wt=W*x**-2*c**(-.25)
        w=1 if i in (0,N) else 4 if i%2 else 2
        for j,val in enumerate([wt,wt*t,ddW*z,W*zpp,wt*sqrt(t)*(1-t*t)]):
            sums[j]+=w*val
    s,m,parts,direct,q=sums
    assert abs(parts-direct)/s<1.e-7
    assert q<=2*(s-m)+1.e-9*s
    return m/s,direct/s,parts/s,q/s
for a,b in [(1,2),(500,1000)]:
    margin=proof(a,b)
    assert margin>F(9,100)
    print("window",a,b,"|A0| >=",margin)
    for mode in ("ref","changed"):
        est=smooth(a,b,8192,mode)
        test=smooth(a,b,16384,mode)
        assert max(abs(x-y) for x,y in zip(est,test))<2.e-7
        if mode=="ref":
            assert abs(test[0]-1)<1.e-14 and abs(test[1])>=margin
        print(mode,"M, direct A, integrated A, weighted g",*(f"{x:.7f}" for x in test))
