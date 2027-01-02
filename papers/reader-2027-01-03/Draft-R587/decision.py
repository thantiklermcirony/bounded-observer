"""Sufficient trial budgets for four specified alternatives, exact arithmetic."""
from fractions import Fraction as F
from math import comb
from functools import lru_cache

@lru_cache(None)
def tails(n,p):
    out=[F(0)]
    for j in range(n,-1,-1):
        out.append(out[-1]+comb(n,j)*p**j*(1-p)**(n-j))
    assert out[-1]==1
    return out[::-1]

def best(eps):
    # Compare one odd-sized majority and two equal-sized threshold tests.
    bestn=1000
    for n in range(1,101):
        if 2*n+1>=bestn:break
        lo=tails(n,eps);hi=tails(n,F(1,2)-eps)
        for k in range(1,n+1):
            a=lo[k];b=1-hi[k]
            if max(a,b)>=F(1,100):continue
            for m in range(1,32,2):
                if m+2*n>=bestn:break
                c=tails(m,eps)[m//2+1]
                # Upper bounds on all four misclassification probabilities.
                errors=[1-(1-c)*(1-a)**2,1-(1-c)*(1-a)*(1-b),c,1-(1-c)*(1-b)]
                worst=max(errors)
                if worst<F(1,100):
                    bestn=m+2*n
                    saved=(m,n,k,errors)
                    break
    return bestn,saved
def main():
    print('error cap | total | majority m | block n | threshold k | risks A B C D')
    for eps in [F(0),F(1,100),F(1,50),F(1,20),F(1,10)]:
        total,(m,n,k,errors)=best(eps)
        assert max(errors)<F(1,100)
        print(str(eps),total,m,n,k,*('%.8f'%float(x) for x in errors))
    # Alternative adaptive rule X until +, then Z until +, then no interruption.
    for n in [11,12]:
        print('adaptive ideal budget',n,'worst',F(n,2**(n-1)))
    assert F(12,2**11)<F(1,100)<F(11,2**10)
if __name__=='__main__':main()
