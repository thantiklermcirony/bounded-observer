"""R329 finite trial certificate. Integer and rational arithmetic only."""
from fractions import Fraction as F
from math import isqrt, comb
def root_lo(x):
    d=10**7
    return F(isqrt(int(x*d*d)),d)
def root_hi(x):
    return root_lo(x)+F(1,10**7)
def tail(q):
    n=150
    return F(sum(comb(n,i)*q.numerator**i*(q.denominator-q.numerator)**(n-i)
                 for i in range(58,n+1)),q.denominator**n)
def check(j):
    q=F(j,200)
    Q=F(j+1,200)
    r=root_hi((1-q)/2)
    k1=abs(F(885,10000)-r/2)+F(1,5000)
    k2=F(19,10000)
    s=root_hi(Q)/2
    M2=(s+k2)**2+(s+k1)**2+(k1+k2)**2
    E=max(0,F(66,100)-r)**2/M2
    assert 0<=E<=3
    screen=(1-E/3)**300
    return screen*tail(Q)
if __name__=='__main__':
    # Rigorous outward bounds on the few energy coefficients.
    lp,hp=F(31415926,10**7),F(31415927,10**7)
    ls,hs=F(17320508,10**7),F(17320509,10**7)
    assert ls**2<3<hs**2
    def atan(x,n):
        return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(n))
    # Machin identity follows from tan(4 atan(1/5)-atan(1/239))=1
    # and the combination lies in (0,pi/2).
    assert lp<16*atan(F(1,5),8)-4*atan(F(1,239),9)
    assert hp>16*atan(F(1,5),9)-4*atan(F(1,239),8)
    vl,vh=8*lp**2/27,8*hp**2/27
    al,ah=(8*lp/(3*hs)-vh)/3,(8*hp/(3*ls)-vl)/3
    il,ih=-vh-ah,-vl-al
    bl,bh=8+4*(il+4*al),8+4*(ih+4*ah)
    ml=F(4,3)-2*(ih+4*ah)-32*ah+4*bl
    assert bl>0 and bl+3*ml>0 and ml<0
    assert vl<vh<3 and il<ih<0<al<ah
    assert F(2,3)-(3-vl)/(3*bl)>F(66,100)
    assert F(884,10000)<F(7,18)+il/(3*bl)<F(7,18)+ih/(3*bh)<F(886,10000)
    assert -F(19,10000)<-F(1,18)+al/(3*bh)<-F(1,18)+ah/(3*bl)<0
    risk,j=max((check(j),j) for j in range(200))
    assert risk<F(1,25)
    assert risk<F(31957,1000000)<F(32,1000)
    assert tail(F(45,100))>F(95,100)
    print("200 rational envelopes passed. 450 fixed trials. Variance <= 3.")
    print("Largest risk bound %.9f at bin %d/200 to %d/200."%(risk,j,j+1))
    print("Alternative with q=.45 and certain integer letters: %.9f."%tail(F(45,100)))
