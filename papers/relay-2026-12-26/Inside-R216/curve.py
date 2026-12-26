"""R216. Finite-charge obstruction to every quadratic clock. Fractions only."""
from fractions import Fraction as F
from math import isqrt

def bracket(x):
    k=10**22
    m=isqrt((x.numerator*k*k)//x.denominator)
    assert F(m,k)**2<=x<F(m+1,k)**2
    return F(m,k),F(m+1,k)

def parameters(z,g):
    # z = sqrt(t/(1-t)), so r, t and the stationarity relation are rational.
    t=z*z/(1+z*z)
    r=z/(1+z*z)
    C=1+3*t
    D=(1-2*t)*(1+2*g*r)
    M=2-2*r-2*g*r*r
    return t,C,M,D*C*C/(D*C+3*r*M)

def enclosure(b,g):
    if not b:return 1-g/2,1-g/2
    s=b*b
    l,h=F(49,60),F(1)
    assert parameters(l,g)[0]>=F(2,5)
    assert parameters(l,g)[3]>=s>=parameters(h,g)[3]
    for _ in range(100):
        z=(l+h)/2
        if parameters(z,g)[3]>s:l=z
        else:h=z
    t1,C1,M1,s1=parameters(l,g)
    t2,C2,M2,s2=parameters(h,g)
    assert t1<=t2<=F(1,2) and s1>=s>=s2
    # M decreases, C increases. The sign bracket gives a root by continuity.
    low,high=M2*(1-s/C1),M1*(1-s/C2)
    assert F(9,10)*(F(11,5)-s)<(4-s)*(1-s)
    assert 0<low<=high<=1 and high-low<F(1,10**23)
    return low,high

if __name__=='__main__':
    g=F(1,4)
    q=10**12
    L=1076
    err=6*F(22,7)**2/((F(1,2)-g/4)*L**2)+g*L**3/(4*q)
    assert err<F(195,10**6)
    box=[]
    for b in (F(0),F(7,20),F(7,10)):
        lo,hi=enclosure(b,g)
        free,_=enclosure(b,F(0))
        upper=(bracket(hi)[1]+err)**2
        assert upper<free
        box.append((lo,upper))
        print("absolute speed",b,"squared rate in units of 1e-8, outward",
              lo*10**8//1, -((-upper*10**8)//1))
    # 3*Q(2h)-Q(-2h)-8*Q(h)+6*Q(0) vanishes for every quadratic.
    score=3*box[2][1]-box[2][0]-8*box[1][0]+6*box[0][1]
    assert score < -F(6,1000)
    print("Four-speed score strictly below -0.006. At least one squared-rate residual > 1/3000.")
    for n in (0,1,2):
        assert 3*2**n-(-2)**n-8+6*0**n==0
