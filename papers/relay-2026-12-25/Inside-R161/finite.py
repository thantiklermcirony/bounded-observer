"""A finite, preselected contrast between two named 17-level models."""
from fractions import Fraction as F
from math import comb

def tail(n,k,p):
    return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))

def arc_bounds(q):
    # arctan(1/q) between two consecutive alternating sums.
    s=sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(12))
    return s,s+F(1,25*q**25)

def main():
    a,b=arc_bounds(5)
    c,d=arc_bounds(239)
    lo,hi=16*a-4*d,16*b-4*c
    assert F('3.14159')<lo<hi<F('3.14160')
    # The cosine is evaluated at pi*(5*sqrt(3/2)-6), in (0,pi/8).
    assert 6**2<F(75,2)<F(49,8)**2
    lower=1-(hi/8)**2/2
    assert lower>F(92,100)
    A=lambda x:-F(7,8)+(1+2*x)/24
    assert A(1)==-F(3,4)
    p=A(lower)**2
    assert p<F(573,1000)
    print("Attached model at preset time, certified 0.5625 <= p < 0.573")
    # Total conditional error in the probability, including preparation and time.
    err=F(1,50)
    print("After allowance. Reference >= 0.98, attached < 0.593.")
    f=tail(20,4,err)
    g=tail(20,17,F(593,1000))
    print("20 trials. Select attachment on at least 4 failures.")
    print("Reference selected as attachment, upper %.6f"%(float(f)+1e-6))
    print("Attachment selected as reference, upper %.6f"%(float(g)+1e-6))
    assert f<F(1,1000) and g<F(2,100)
    print("PASS. Two specified alternatives only, independent runs with stated error budget.")
if __name__=="__main__":main()
