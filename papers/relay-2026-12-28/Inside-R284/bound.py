"""Exact obstruction and repetition thresholds."""
from fractions import Fraction as F
from math import comb,cos,pi,log,ceil
from functools import lru_cache
from itertools import product

def advance(row):
    return [2*x+(row[i-1] if i else 0)+(row[i+1] if i+1<len(row) else 0)
            for i,x in enumerate(row)]

def matrix(d,n):
    def multiply(A,B):
        return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
    p=[[int(i==j) for i in range(d+1)] for j in range(d+1)]
    a=list(map(advance,p))
    while n:
        if n&1:p=multiply(p,a)
        n//=2
        if n:a=multiply(a,a)
    return p

@lru_cache(None)
def overlap(d,n):
    A=matrix(d,n)
    denom=[comb(2*n,n+j) for j in range(min(d,n)+1)]
    q=max(F(A[i][j],denom[abs(i-j)]) for i in range(d+1) for j in range(d+1)
          if abs(i-j)<=n)
    assert 0<q<=1
    assert 1-q>=reflection(d,n)
    return q

def reflection(d,n):
    return F(comb(2*n,n+d+2),comb(2*n,n))

def beta(n):
    assert n>=4 and n%2==0
    b=F(n*(n-3),(n-1)*(3*n-8))
    assert b>=F(1,3)
    return b

def adjacent(d,n):
    assert n>=4
    return 6*(1-overlap(d,n))/((n-1)*n*(n+1))

def design(d,n):
    p=beta(n)*(1-overlap(d,n))
    assert p>0
    r=ceil(log(.05)/log(1-float(p)))
    assert 20*(1-p)**r<=1<20*(1-p)**(r-1)
    return p,r

def brute(d,n):
    counts=[[0]*(d+1) for _ in range(d+1)]
    for w in product((-1,0,0,1),repeat=n):
        for a in range(d+1):
            b=a
            for x in w:
                b-=x
                if not 0<=b<=d:break
            else:counts[a][b]+=1
    assert counts==matrix(d,n)

def sine(d,n):
    # Purification overlap for a stationary sine reference and ideal twirl.
    import numpy as np
    h=np.sin(pi*np.arange(1,d+2)/(d+2))
    h/=np.linalg.norm(h)
    K=np.array(matrix(d,1),float)/4
    lam=cos(pi/(2*(d+2)))**2
    P=K*h[None,:]/(lam*h[:,None])
    assert np.max(abs(P.sum(axis=1)-1))<1e-12
    assert np.max(abs(h**2@P-h**2))<1e-12
    if n<=5:
        amp=0.
        for w in product((-1,0,0,1),repeat=n):
            for i in range(d+1):
                j=i
                for x in w:
                    j-=x
                    if not 0<=j<=d:break
                else:amp+=h[i]*h[j]*lam**(-n/2)/4**n
        assert abs(amp-lam**(n/2))<2e-12
    return lam**n

def main():
    for d in range(7):
        for n in range(1,7):
            brute(d,n)
            sine(d,n)
    print('42 path enumerations and stationary chains, 35 purification overlaps.')
    print('D   best N scanned   adjacent flag floor   matched N   one-batch floor  batches  total  necessary outputs')
    for d in [0,1,2,3,4,6,8,10,12]:
        n=2*(d+2)**2
        assert reflection(d,n)>=F(1,2)
        assert adjacent(d,n)>=F(3,8*(d+2)**6)
        horizon=max(4,(d+2)**2)
        f,j=max((adjacent(d,k),k) for k in range(4,horizon+1))
        choices=[]
        for k in range(4,n+1,2):
            if 1-overlap(d,k)<F(1,15):continue
            p,r=design(d,k)
            choices.append((r*k,k,p,r))
        total,k,p,r=min(choices)
        lower=ceil(log(1-.9**2)/log(sine(d,1)))
        print(d,j,f'{float(f):.10g}',k,f'{float(p):.8f}',r,total,lower)
    print('Sine lower bound uses error at most 5 percent in EACH direction.')
if __name__=='__main__':main()
