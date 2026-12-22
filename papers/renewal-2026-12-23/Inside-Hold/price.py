"""General time-independent finite-memory bound. All sign references are external.
No prescribed spatial geometry. Extra factors are maximally mixed.
"""
import numpy as np
from fractions import Fraction as Q
from math import sqrt
from hold import check
if not __debug__:raise RuntimeError('Keep assertions enabled.')

def limit(N):
    u=min(1/(2**N-1),1-1/sqrt(2))
    return u-.5*u*u*(2**N-1)

def block(N,d,t):
    # Initial conditional rank r=2d. t wrong labels per sign
    # are mixed with one opposite, unused tag sector.
    E=(2**N-2)*d
    total=Q(d-t,1)+(2*Q(t*t,E+t) if t else 0)
    return total/(4*d)

def matrix(N,d,t):
    # Build a full energy eigenbasis. The six orthogonal sectors are
    # a,b,c,d (wrong +, wrong -, right +, right -) then e,f (unused +,-).
    e=(2**N-2)*d
    n=2**(N+1)*d
    a,b,c,r,k,l=np.split(np.arange(n),[d,2*d,3*d,4*d,4*d+e])
    U=np.eye(n,dtype=complex)
    for row in [np.r_[a[:t],k],np.r_[b[:t],l],np.r_[a[t:],b[t:]]]:
        if len(row):
            U[np.ix_(row,row)]=np.fft.fft(np.eye(len(row)),axis=0,norm='ortho')
    check(U@U.conj().T,np.eye(n))
    w=np.abs(U)**2
    def fraction(sel):return w[sel,:].sum(0)
    miss=(fraction(np.r_[a,c])@fraction(np.r_[a,r,l])+
          fraction(np.r_[b,r])@fraction(np.r_[b,c,k]))/(4*d)
    check(miss,float(block(N,d,t)))

def main():
    print('N   all-static error infimum   quadratic-chain error infimum')
    for N in (1,2,3,4,5,7,12):
        if N>2:check(limit(N),float(Q(1,2*(2**N-1))))
        print('%2d         %.9f                 %.9f'%(N,limit(N),.5/(1+N)))
    print('N=2, finite tracial ancillary dimensions. Nearest crossing of the two mixing regimes.')
    for d in (1,6,35,204):
        value,t=min((block(2,d,t),t) for t in range(d+1))
        assert float(value)+1e-12>=limit(2)
        print('%4d   t %4d   error %.11f   gap %.3g'%(d,t,value,float(value)-limit(2)))
    for N in range(1,5):
        for d in (1,3,6):
            for t in range(d+1):
                assert float(block(N,d,t))+1e-12>=limit(N)
                matrix(N,d,t)
    print('52 complete Fourier eigenbases agree with the multiplicity formula.')
if __name__=='__main__':main()
