"""Exact checks for Lists.md. The proof for all m is in the note."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt

def determinant(M):
    if not M: return F(1)
    return sum((-1)**i*a*determinant([row[:i]+row[i+1:] for row in M[1:]])
               for i,a in enumerate(M[0]) if a)
def sub(M,ix):
    return [[M[i][j] for j in ix] for i in ix]

def replay():
    D = [[F(1) if i==j else F(4,5) for j in range(3)] for i in range(3)]
    K = [[F(i*j,5) for i in (2,1,1)] for j in (2,1,1)]
    J = [[a-b for a,b in zip(row,s)] for row,s in zip(D,K)]
    assert all(determinant(sub(M,ix))>=0 for M in (D,K,J) for n in (1,2)
               for ix in combinations(range(3),n))
    w = [-4,1,1]
    gap = sum(x*y*J[i][j] for i,x in enumerate(w) for j,y in enumerate(w))
    assert gap == -F(2,5) and determinant(J)==-F(1,125)
    p = sum(map(sum,D))/9
    r = K[0][0]
    q = sum(K[i][i] for i in range(3))/3
    print("Three labels: p=%s r=%s q=%s, rejected-list score=%s"%(p,r,q,gap))
    # Use the equivalent exact test (8-5t)^2 <= 4+5/(m-1) at t=1.
    assert (8-5)**2 > 4+F(5,2)
    for m in range(3,1001):
        # Choose a rational strictly between the two adjacent thresholds.
        unit = 10**10
        x = 4+F(5,m-1)
        z = F(1+isqrt((x.numerator*unit**2)//x.denominator),unit)
        t = (8-z)/5
        assert 1<t<F(6,5) and (8-5*t)**2==z*z
        assert 4+F(5,m-1)<z*z<4+F(5,m-2)
        assert t*t/5<F(4,5)
    print("All proper subsets pass, full set fails: 998 exact threshold checks (m=3..1000).")

if __name__ == "__main__":
    replay()
