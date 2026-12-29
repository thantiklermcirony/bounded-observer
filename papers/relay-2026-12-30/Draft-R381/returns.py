"""Illustrations of the return and resolution bounds. Requires NumPy."""
import numpy as np
from fractions import Fraction as Q
from math import sin,pi,ceil,log,log1p

if __name__=='__main__':
    assert __debug__
    for N in (1,2,5,8,16,32):
        for r in (.25,.6,.95):
            s=np.sqrt(1-r*r)
            U=np.zeros((N+1,N+1))
            U[:2,0]=[r,s]
            U[:2,N]=[s,-r]
            for j in range(1,N):U[j+1,j]=1
            assert np.max(abs(U.T@U-np.eye(N+1)))<1e-13
            v=np.eye(N+1)[0]
            G=[]
            for j in range(N+1):
                G.append(v)
                v=U@v
            assert abs(v[0]-r**(N+1)-s*s)<1e-12
            t=np.arange(N+1)
            M=r**abs(t[:,None]-t)
            assert abs(np.array(G)@np.array(G).T-M).max()<1e-13
            assert abs(np.linalg.slogdet(M)[1]-N*np.log1p(-r*r))<1e-11
            assert np.linalg.eigvalsh(M)[0]+1e-12>=(1-r)/(1+r)
    print("18 unitary returns, first unforced ticks, Gram and spectral checks passed.")
    r=Q(7,8)
    def g(n):return r**n+n*(1-r)*r**(n-1)
    assert g(1)==1 and 1-g(2)==(1-r)**2
    print("For r=7/8 fast return first two lags",g(1),g(2),"necessary error >=", (1-r)**2/5)
    assert Q(33,100)<Q(1,3)<Q(34,100)
    print("At most one half left per stride, lag error 0.01, certified dimension >=34.")
    x=(4*sin(pi/64)**2)**2/256
    n=ceil(-log(2)/log1p(-x))
    assert n==1913214 and n.bit_length()==21
    print("Side 64 exact slow amplitude: ticks",n,"dimensions",n+1,"qubits",n.bit_length())
    print("These are mathematical resource counts, not experimental readings.")
