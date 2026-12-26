"""Timing pass/fail certificate for ten links. Standard library Python."""
from fractions import Fraction as F
from math import factorial,comb,prod,cos,sin,pi,sqrt,exp
from geometry import side,r,tol
def exp_lower(x,k=40):
    return sum((x**j/F(factorial(j)) for j in range(k+1)),F(0))
def exp_upper(x,k=40):
    assert 0<x<k+1
    return exp_lower(x,k)+x**(k+1)/factorial(k+1)/(1-x/(k+2))
def amplitude(d):
    return prod(cos(2**i*pi*abs(d)/4) for i in range(21))
def prove():
    e=F(1,10**7)
    d=tol-e
    assert d==F(19,10**7)
    assert exp_upper(F(801,1000)) < F(25,11)
    assert exp_lower(F(2))>F(50,7)
    assert exp_lower(2*1024*F(11,100)**2)>10**10
    piguard=F(31,10)*d/4
    assert piguard-piguard**3/6>3*d/4
    per_tag=F(1,1000)
    lower=1-sum((F(22,7)*2**i*e/4+per_tag/2)**2 for i in range(21))
    assert lower>0 and lower>F(98,100)
    upper=1/(2**21*3*d/4)+21*per_tag/2
    assert upper**2<F(12,100)
    yes=comb(15,10)*F(12,100)**10
    no=comb(15,6)*F(2,100)**6
    assert yes<F(19,10**7) and no<F(33,10**8)
    print("21 tags per bank, 15 banks, 1024 survival flags per link")
    print("flat bank pass lower",f"{float(lower):.9f}",
          "mismatch pass upper",f"{float(upper**2):.9f}")
    print("mismatched link false pass <=",f"{float(yes):.12g}",
          "ten good links false rejection <=",f"{10*float(no):.12g}")
    assert 3*10**46*F(13,4)*F(1,10**8)**3 > 10*(1024+21*15)
    assert 10*21*15*2*F(22,7)*2**20*13/4*F(1,10**24)<F(1,10**12)
    # Lower Darboux sum on t in [1,13/4] for the reference conformal duration.
    assert F(13,4)**6<1536
    h=F(1,64)
    chi=F(0)
    for i in range(1,145):
        t=1+i*h
        a=1+t**6/576
        b=F(1+int(sqrt(float(a))*10000),10000)
        assert b*b>=a
        chi+=2*h/t**2/b
    print("floor on reference duration",int(chi*1000)/1000)
    assert chi>F(1288,1000)
    # Return word triggered at x=5. 1.30 < 5^(1/6) < 1.31
    assert F(13,10)**6<5<F(131,100)**6
    assert F(101,100)**2>1+F(5,576)
    late_min=2*(1-F(10,13))/F(101,100)
    late_max=2*(1-F(100,131))
    assert late_min>F(45,100) and chi-late_max>F(81,100)
    print("launch to x=5 exceeds 0.81, return interval exceeds 0.45")
    # Union costs. Allow 1e-4 transport, control and extra timing faults in total.
    faults=F(1,10000)
    miss=faults+yes+F(1,10**10)+F(5557,800000)
    reject=faults+10*(no+F(1,10**10))+F(1927,2000000)
    assert miss<F(71,10000) and reject<F(11,10000)
    print("combined false pass, flat false rejection ceilings",f"{float(miss):.9f}",f"{float(reject):.9f}")
    for i in range(4097):
        x=float(d)*(2/float(d))**(i/4096)
        v=amplitude(x)
        a=pi*x/4
        assert abs(v-sin(2**21*a)/(2**21*sin(a)))<1.e-10
        assert abs(v)+21*per_tag/2<=upper
    assert abs(amplitude(4))>.999999
    for k in [-1/256,0,1/256]:
        d=side(k,float(r))-side(0,float(r))
        print("K",k,"side difference",f"{d:.10f}","single-bank ideal pass",f"{amplitude(d)**2:.10f}")
    print("Repeated phase at +4, survival",f"{exp(-4):.9f}")
if __name__=="__main__":prove()
