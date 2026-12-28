"""Conservative exact binomial design. No observations supplied."""
from math import comb
from fractions import Fraction as F


def tails(n,p):
    a,b=p.numerator,p.denominator
    rows=[comb(n,i)*a**i*(b-a)**(n-i) for i in range(n+1)]
    assert sum(rows)==b**n
    c=0
    lower=[F(0)]
    for w in rows:
        c+=w
        lower.append(F(c,b**n))
    return lower


def cutoff(n,pa,pb):
    lower=tails(n,pa)
    higher=tails(n,pb)
    return min((max(1-lower[k],higher[k]),k,1-lower[k],higher[k])
               for k in range(n+2))


if __name__=='__main__':
    # Shortest cut among fixed-size deterministic count thresholds.
    assert F(433,250)**2<3
    for tol in (F(0),F(1,50),F(1,25)):
        for n in range(1,501):
            e,k,left,right=cutoff(n,F(3,4)+tol,F(933,1000)-tol)
            if e<=F(1,100):
                print('tolerance',tol,'n',n,'high from',k,
                      'wrong if low %.8f high %.8f'%(left,right))
                break
        else:raise ValueError
    n=200
    tol=F(1,50)
    e,k,l,r=cutoff(n,F(3,4)+tol,F(933,1000)-tol)
    print('fixed n',n,'cut',k,'low error %.8f high error %.8f'%(l,r))
    for p in (F(73,100),F(77,100),F(913,1000),F(954,1000)):
        A=tails(n,p)
        print(str(p),'rejected below',max(i for i in range(n+1) if A[i]<=F(1,200)),
              'above',min(i for i in range(n+1) if 1-A[i+1]<=F(1,200)))
