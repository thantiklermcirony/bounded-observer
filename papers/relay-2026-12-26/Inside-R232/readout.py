"""Clocking model. Rational cost bounds plus floating-point alias and integral checks."""
from math import sqrt,pi,cos,sin,prod
from fractions import Fraction as F
from certificate import marks,bounds,Y,delta
coarse=(8,9,10,12)
fine=8
error=F(1,1000)
flip=F(1,100000)
def amplitude(diff,k):
    t=pi*diff/(2*2**k)
    return prod(cos(2**i*t) for i in range(k+fine+1))
def replay():
    tags=sum(k+fine+1 for k in coarse)
    assert tags==75
    print("mark, rigorous upper rounded up, K, tag count, gap/m ceiling")
    for j,k in zip(marks,coarse):
        a,d=bounds(j)
        L=d-a
        C2=1440*d*d/a
        assert L**2 <= 4*C2*(a/25)**2
        S=F(35,j)
        M4=S**4*Y(d)**2*64*C2*L**2
        assert 2**(4*k-4)<M4<2**(4*k)
        upper=1+int(float(M4)**.25)
        assert (upper-1)**4<=M4<upper**4
        gap=3*F(22,7)*2**fine*d*S*100/F(10**11)
        assert Y(d)<100**2 and gap<F(1,10000)
        print(j,upper,k,k+fine+1,f"{float(gap):.7f}")
        # Integral of normalized weight on [-1,1].
        assert F(35,16)*(1-3*F(1,3)+3*F(1,5)-F(1,7))==1
        cases=[1/32,1/16,1,2,4,8,2**k]
        cases.extend((1/32)*2**((k+5)*i/8192) for i in range(8193))
        for diff in cases:
            t=pi*diff/(2*2**k)
            value=amplitude(diff,k)
            other=sin(2**(k+fine+1)*t)/(2**(k+fine+1)*sin(t))
            assert abs(value-other)<2e-12 and value*value<=1/256+1.e-13
        assert amplitude(0,k)==1 and abs(amplitude(2,k))<1.e-10
        assert abs(amplitude(2**(k+1),k))>.99999999
    miss=(F(1,16)+(max(coarse)+fine+1)*error/2)**2+tags*flip
    reject=tags*(error**2/4+flip)
    assert miss<F(61,10000) and reject<F(8,10000)
    print("tags",tags,"ideal false pass <=",F(1,256))
    print("with bounded errors, false pass <=",miss,"false rejection <=",reject)
    print("Single pi phase at M=3 passes with certainty, full bank rejects.")
    print("Outside the bound, M=1+2^(K+1) fools the whole bank.")
    # A physical failure at beta=0. Alternative normalization, same data.
    # y=Y, trial scale 0.9, extra fluid Y/9 restores it exactly.
    assert F(9,10)*(1+F(1,9))==1
    # For the reference source alone, the flat correction changes sign.
    for x in map(F,marks):
        yp=1+x/288
        term=F(27,2)*x*x*(yp**2-4*Y(x)/288)
        assert term==F(27,2)*x*x*(1-4*Y(x)/576)
        print("x=%4d correction/beta=%s" % (x,term))
if __name__=="__main__":replay()
