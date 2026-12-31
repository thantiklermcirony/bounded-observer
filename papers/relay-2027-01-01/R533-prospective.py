"""Exact fixed-horizon design check. No measurements, fitted parameters or downloads."""
from fractions import Fraction as F
from math import comb

N=1000
# A balanced two-control source, class size >=8, discard the remainder in each class.
s=sum(8*(comb(12,k)//8) for k in range(13))*F(1,2**12)
assert s==F(507,512)
print('Thirteen readings, three output bits, balanced issue probability',s)
print('Predicted score with source declines',s*F(29,36)+(1-s)*F(1,2))
def threshold(h):
    # x = twice the score. Compare the square to 100 squared.
    a=F(4,5)
    good=a/h
    bad=(1-a)/(1-h)
    def pass_at(x):
        return good.numerator**x * bad.numerator**(2*N-x) >= 10000 * good.denominator**x * bad.denominator**(2*N-x)
    low,high=0,2*N
    assert pass_at(high) and not pass_at(low)
    while high-low>1:
        m=(low+high)//2
        if pass_at(m):high=m
        else:low=m
    assert pass_at(high) and not pass_at(high-1)
    return high

def power():
    # Coefficients of (miss + decline*z + hit*z*z)**N.
    miss=s*F(7,36);hit=s*F(29,36);decline=1-s
    den=512*36
    counts=[int(x*den) for x in (miss,decline,hit)]
    assert sum(counts)==den and (F(counts[2],den)==hit)
    # Direct recurrence keeps each row exact.
    coeff=[1]
    for i in range(N):
        nxt=[0]*(len(coeff)+2)
        for j,b in enumerate(coeff):
            for k,c in enumerate(counts):nxt[j+k]+=b*c
        coeff=nxt
    assert sum(coeff)==den**N
    for bound in [F(3,4),F(19,25),F(77,100)]:
        t=threshold(bound)
        print(f'Null {bound}, total credit >= {t/2:.1f} of {N}, ideal iid power {float(F(sum(coeff[t:]),den**N)):.8f}')
if __name__=='__main__':power()
