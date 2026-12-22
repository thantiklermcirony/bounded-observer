"""Exact integer spectra and success bounds for the common-phase family.
Only the dense small-size cross-check and the displayed decimals use floats.
"""
from math import comb,log
from bisect import bisect_left
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import numpy as np

if not __debug__:raise RuntimeError('Keep assertions enabled.')

@lru_cache(None)
def shell(n):
    if not n:return (1,)
    a=(0,0)+shell(n-1)+(0,0)
    return tuple(sum(a[j:j+3]) for j in range(2*n+1))

class Row(list):
    def index_sums(self):
        self.count=[0]; self.mass=[0]
        for x,m in self:
            self.count.append(self.count[-1]+m)
            self.mass.append(self.mass[-1]+m*x)
        return self

def sectors(N,a,b):
    """One side K=N+h accounts for both signs of h. Integers in a common unit."""
    assert N>=1 and 0<=a<=b and b>0
    C=[[comb(i,j) for j in range(i+1)] for i in range(N+1)]
    @lru_cache(None)
    def sym(m,n):
        return sum(C[m][h]*C[n][h]*a**(2*h)*b**(2*(m-h)) for h in range(m+1))
    den=3**N*b**(2*(N//2))
    assert sum(shell(N))==3**N
    rows=[Row() for _ in range(N+1)]
    total={}
    for t in range(N+1):
        for k in range(t//2+1):
            h=t-2*k
            for j in range(k+1):
                val=(b*b-a*a)**j*sym(k-j,t-k-j)*b**(2*(N//2-k))
                mult=C[N][t]*(C[t][j]-(C[t][j-1] if j else 0))
                rows[h].append((val,mult))
                total[val]=total.get(val,0)+mult*(2 if h else 1)
    for h,row in enumerate(rows):
        row.sort(reverse=True)
        row.index_sums()
        dim=shell(N)[N+h]
        assert sum(m for x,m in row)==dim
        assert sum(x*m for x,m in row)==dim*(den//3**N)
    assert sum(x*m for x,m in total.items())==den
    return den,rows,Row(sorted(total.items(),reverse=True)).index_sums()

def dense():
    count=0
    for N in range(1,7):
        for a,b in [(0,1),(4,5),(1,1)]:
            den,rows,_=sectors(N,a,b)
            R=np.array([[1,0,a/b],[0,1,0],[a/b,0,1]])/3
            mat=np.ones((1,1))
            for _ in range(N):mat=np.kron(mat,R)
            charge=np.array([sum(z) for z in product(range(3),repeat=N)])
            for k in range(2*N+1):
                where=np.where(charge==k)[0]
                vals=np.linalg.eigvalsh(mat[np.ix_(where,where)])
                expect=np.repeat([x/den for x,m in rows[abs(N-k)]],[m for x,m in rows[abs(N-k)]])
                np.testing.assert_allclose(vals,expect[::-1],atol=1e-14,rtol=1e-12)
                count+=1
    return count

def take(row,room):
    if not room:return 0
    j=bisect_left(row.count,room)-1
    return row.mass[j]+(room-row.count[j])*row[j][0]

def finite(N,m,L,source):
    assert N>=3 and L>7*m
    den,rows,total=source
    # The pulled-back effect has trace 3**N / 2**m under the uniform reference.
    ceiling=take(total,Q(3**N,2**m))/den
    # Fixed-spectrum optimum for populating our particular launch spaces.
    good=sum(take(rows[h],shell(N-3)[N-3+h]//(L*2**m))*(2 if h else 1)
             for h in range(N-2))
    # Uniform at every time in [L/4,L/3], conservative leakage bound.
    early=8*Q(7*m,L)**2
    leak=2*Q(5,6)**min(L,512) # always round the loss up
    floor=max(Q(0),1-early-leak)*Q(good,den)
    assert 0<=floor<=Q(good,den)<=ceiling<=1
    return floor,Q(good,den),ceiling

def best(N,m,source):
    lengths=sorted({(7*m+1)*2**i for i in range(12)}|{(N+1)**2+7*m})
    return max((finite(N,m,L,source),L) for L in lengths)

def main():
    print('Dense vs grouped charge blocks for c = 0, 4/5, 1, N = 1..6:',dense())
    c=.8
    J=((1+c)*log(1+c)+(1-c)*log(1-c))/2
    print('c = 4/5. Potential %.10f nats. Limit %.10f answer bits/site.'%(J,2*J/(3*log(2))))
    print('Common phase. Source-specific launch. Exact rational bounds rounded to nearest.')
    print('Every time in [L/4,L/3]. The same L serves all phases and device signs in each row.')
    print('  N    M       L     lower     launch     ceiling    independent')
    for n,counts in [(24,[1]),(48,[1,4]),(96,[1,4,8,16,32,48]),(192,[1,8,16,32,48,64,80,96])]:
        spec=sectors(n,4,5)
        for m in counts:
            (f,g,u),L=best(n,m,spec)
            print('%3d  %3d %7d   %.7f   %.7f   %.7f   %.3e'%(n,m,L,f,g,u,2.**-m))
        if n==192:
            assert best(n,16,spec)[0][0]>Q(99,100)
            assert best(n,96,spec)[0][2]<Q(3,20)
    for n in (5,9,13,40):
        spec=sectors(n,0,1)
        for m in [1,2,5]:
            assert best(n,m,spec)[0][2]==Q(1,2**m)
    print('Independent phase gives exactly 2^(-M) for a complete word.')
if __name__=='__main__':main()
