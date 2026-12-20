"""Exact extremal examples for averaging one aligned front. No external packages."""
from fractions import Fraction as Q
def check(q,R):
    # Residual forcing is one for 0 <= i < R and zero otherwise.
    # Invert I-A from the outside in. The crossing i=0 has one self loop.
    d={}
    for i in reversed(range(R)):
        rhs=sum((d.get(q*i+j,0) for j in range(q) if q*i+j!=i),Q(0))
        d[i]=(q+rhs)/(q-int(i==0))
    for i in range(-R,R+1):
        a=sum((d.get(q*i+j,0) for j in range(q)),Q(0))/q
        assert d.get(i,0)-a==int(0<=i<R)
    p,m=1,0
    while p*q<=R:
        p*=q
        m+=1
    C=m+1+Q(R,(q-1)*p)
    assert max(d.values())==d[0]==C
    return C
if __name__=="__main__":
    if not __debug__:raise SystemExit("Enable assertions.")
    for q in range(2,9):
        for R in range(1,130):
            check(q,R)
    print("903 exact extremal profiles verified.")
    for R in (1,2,3,4,8,16,32,64):
        print("width",R,"paired groups",check(2,R),"triples",check(3,R))
