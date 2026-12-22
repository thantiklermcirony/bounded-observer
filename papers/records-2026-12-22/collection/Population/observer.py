"""Finite arithmetic behind Observer.md. The topological theorem is external."""
from math import comb,isqrt
from fractions import Fraction as F
L=47433-2+1
def prime(n):
    return n>=2 and all(n%j for j in range(2,isqrt(n)+1))
def prime_power(n):
    if prime(n):return True
    for i in range(2,isqrt(n)+1):
        if n%i:continue
        while n%i==0:n//=i
        return n==1
    return False
def count(d):
    r=max(t for t in range(2,(L-1)//(d+1)+2) if prime_power(t))
    assert (r-1)*(d+1)+1<=L
    return r
def demo():
    # Match initial spectral moments. Different quadratic density spectra by top degree.
    p,q=({i+2:F(comb(5,i),16) for i in range(off,6,2)} for off in [0,1])
    def moment(p,j):
        return sum(t*(n*(n+2))**j for n,t in p.items())
    assert not(set(p)&set(q))
    assert all(moment(p,j)==moment(q,j) for j in range(3))
    assert moment(p,3)!=moment(q,3)
    assert sum(abs(p.get(i,0)-q.get(i,0)) for i in range(2,8))==2
    print('Two spectra on disjoint supports. Equal low moments:',*(moment(p,i) for i in range(3)))
    print('Next moment:',moment(p,3),moment(q,3))
    print('Largest active early output degree:',2*max(p),2*max(q))
if __name__=='__main__':
    assert prime(739) and count(63)==739
    assert 738*64+1==47233 and L-47233==199
    assert (2**L-2).bit_length()==47432
    print('Continuous summary count, guaranteed disjoint alternatives, mean TV floor')
    for d in [2,21,63,100,500,1000,5000,10000,20000,L-2]:
        r=count(d)
        print('%6d %6d %.7f'%(d,r,1-1/r))
    demo()
