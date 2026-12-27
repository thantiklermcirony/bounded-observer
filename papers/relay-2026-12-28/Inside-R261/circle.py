"""Independent first-arrival transform and quadrature on the unit circle."""
from math import pi,sqrt
import numpy as np
from moments import record
from fractions import Fraction as Q

def branch(n):
    q=np.exp((2j*pi/n)*np.arange(n))
    c=.4
    s=sqrt(21)/5
    # Companion eigenvalues for c q^2 b^4 -q b^3 + q b - c.
    C=np.zeros((n,4,4),complex)
    C[:,0,0]=1/(c*q)
    C[:,0,2]=-1/(c*q)
    C[:,0,3]=1/(q*q)
    C[:,1,0]=C[:,2,1]=C[:,3,2]=1.
    roots=np.linalg.eigvals(C)
    assert np.all(np.sum(abs(roots)>1.5,axis=1)==1)
    b=roots[np.arange(n),np.argmax(abs(roots),axis=1)]
    for _ in range(3):
        z=q*b*b
        b-=(b-1/b-c*(z-1/z))/(1+1/b**2-2*c*(z+1/z)/b)
    z=q*b*b
    assert np.max(abs(b-1/b-c*(z-1/z)))<1e-12
    assert np.min(abs(z))>=4-1e-12
    w=z*(b-c*z)/s
    assert max(abs(w[:n//2]-w[n//2:]))<1.e-11
    return z,w

def limits():
    # d(log q)/du and its second derivative at the maximum.
    g=Q(17,25)
    d=1-2*g
    dd=-2*Q(3,5)*(1-g*g)
    A=-dd/(-d)**3
    assert A==Q(1120,81) and dd==-Q(2016,3125)
    W=Q(85,21)
    assert Q(80**2,81*21)/W/(2*A)==Q(4,119)
    return float(Q(4,119))/sqrt(pi*A),float(W)/sqrt(pi*A)

def values(z,w,L):
    # Remove 4^{-L} before quadrature to avoid underflow of the leading signal.
    Y=(4/z[:,None])**L*np.column_stack((np.ones(len(z)),w))
    G=Y.conj().T@Y/len(Y)
    return np.linalg.eigvalsh(G),Y
if __name__=='__main__':
    Qlo,Qhi=limits()
    print('Scaled limiting constants, low %.10f  high %.10f'%(Qlo,Qhi))
    z,w=branch(32768)
    print('Depth  scaled low   scaled high   ratios to predicted limits')
    for L in (1,4,8,16,32,128,512,2048,8192,32768):
        (lo,hi),Y=values(z,w,L)
        vals,_=values(z[::2],w[::2],L)
        assert np.max(abs(vals/np.array([lo,hi])-1))<1.e-7
        if L<=16:
            raw=record(L)
            M=len(raw)
            signs=np.where(((np.arange(1,M+1)-L)//2)%2==0,1.,-1.)
            y=np.fft.fft(Y,axis=0)[1:M+1]/len(Y)
            assert np.max(abs(y-signs[:,None]*4.**L*raw))<1.e-11
            check=np.linalg.eigvalsh(raw.T@raw)*16.**L
            assert np.max(abs(check-[lo,hi]))<1.e-10
        low=lo*L**1.5
        high=hi*sqrt(L)
        print('%5d   %.9f  %.9f    %.7f  %.7f'%(L,low,high,low/Qlo,high/Qhi))
    assert abs(low/Qlo-1)<.002 and abs(high/Qhi-1)<.002
    print('Two grids, signed amplitudes through depth 16, and exact rational constants passed.')