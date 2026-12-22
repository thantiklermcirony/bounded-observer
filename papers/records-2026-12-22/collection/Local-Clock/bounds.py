"""Rational inequalities for the local experiment. No physical data."""
from fractions import Fraction as F
from math import comb,factorial
def rat(x):
    return str(x.numerator)+"/"+str(x.denominator)
def low(x):
    return str(10**6*x.numerator//x.denominator)
def high(x):
    return str(-((-10**6*x.numerator)//x.denominator))
def sincubic(x): return x-x**3/6
def cosine(x): return 1-x*x/2
def bound(width):
    # width is the maximum total spatial plus temporal misalignment
    e=F(1,1000)
    x=F(71,10)*width
    a,b=F(9,4),F(71,100)
    assert a*a>5 and b*b>F(1,2) and F(71,10)**2>50
    mismatch=2*(x+2*e)
    # A'=translated f at receiver, B=g there, C=2A'
    local=2*e*(a+b+e)
    distant=local+2*x*b
    assert 1+distant<F(3,2) and 1>distant
    c=1-mismatch**2/2
    r1=1-(mismatch+b+e)**2/2
    r2=1-(b+e)**2/2
    assert min(r1,r2)>0
    w=(3-2*c-2*r1*sincubic(1-local)-2*r2*sincubic(1-distant))/18
    # relay: f multiplied by pi, g divided by 2
    contrast=(1-(b+e)**2/8)*cosine(F(11,7)*distant)
    assert contrast>0
    print("width",rat(width),"max PT witness x1e6",high(w),
          "min relay contrast x1e6",low(contrast),"min record probability x1e6",low(F(1,2)-contrast*w/4))
    return w,contrast
if __name__=="__main__":
    pi=F(22,7)
    def weight(r):
        return sum(comb(10,5+j)**2*(4*j)**(2*r) for j in range(1,6))
    assert weight(3)<100*weight(2)
    assert F(10)*pi/2<16
    print("derivative ratio squared",rat(F(weight(3),weight(2))))
    # u0 error, n>=1 coefficient bound summed in the one particle norm
    T=12
    mu=F(1,4000000)
    g=mu*T*T/2
    err0=g*9/(1-g)
    err1=mu*T/(1-mu*T)
    assert 145<2*9**2 and 2<3
    assert 4*(err0+err1)<F(1,1000)
    print("uniform smearing error below 0.001")
    for i in range(4):
        w,r=bound(F(i,100))
        if i==2:
            assert w<-F(4,100) and r>F(87,100)
            assert -r*w/4>F(9,1000)
    # 1-sided Hoeffding with margin 0.0045
    n=135000
    t=2*n*F(45,10000)**2
    assert sum(t**j/factorial(j) for j in range(25))>200
    print("one-sided error below 0.005 for",n,"independent runs at threshold 0.5045")
