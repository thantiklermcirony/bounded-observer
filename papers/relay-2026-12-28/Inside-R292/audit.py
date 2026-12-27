"""R292. Bounds on the signed statistic, with all trials counted."""
from fractions import Fraction as F
from math import comb
from recover import visibility

def upper(n,k,p):
    return F(sum(comb(n,j)*p.numerator**j*(p.denominator-p.numerator)**(n-j)
                 for j in range(k,n+1)),p.denominator**n)

def arbitrary_history():
    # A small independent calculation of the largest tail over all
    # predictable probabilities in [1/3,2/3], by backward induction.
    for n in range(1,12):
        for k in range(1,n+1):
            v=[F(i>=k) for i in range(n+1)]
            for _ in range(n):
                v=[max(p*b+(1-p)*a for p in [F(1,3),F(2,3)]) for a,b in zip(v,v[1:])]
            assert v[0]==upper(n,k,F(2,3))
    print("66 adaptive single-tail optima matched the binomial bounds.")

if __name__=='__main__':
    arbitrary_history()
    for d,k in [(F(0),227),(F(1,100),230)]:
        p=(1+visibility(3))/2+d
        risk=2*upper(300,k,p)
        assert risk<F(1,1000)<2*upper(300,k-1,p)
        print("300 shots. Extra TV",d,"challenge at <=",300-k,"or >=",k,
              "two-tail bound %.10f"%float(risk))
    # Demonstrate the distinction between real grouping and fine reading then hiding.
    # Start with (e0+e1+e2)/sqrt(3) (three labels, one equal superposition);
    # measure return to it. A grouped question preserves its larger branch.
    true=F(1)
    genuine=F(2,3)*(2*F(2,3)-1)-F(1,3)*(2*F(1,3)-1)
    concealed=F(1,3)*(2*F(1,3)-1)
    assert genuine/visibility(3)==2*true-1
    assert (1+concealed/visibility(3))/2==F(1,3)
    print("Uninterrupted p=1. Genuine grouping recovers 1. Concealed fine reading gives 1/3.")
    print("Leaking the sign to the final device lets it return that sign and pass 300 of 300.")
