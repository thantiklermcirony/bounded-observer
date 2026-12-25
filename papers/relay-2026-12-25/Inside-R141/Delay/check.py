"""Parity-sector calculation of the two-time data. No sampling of the delay."""
import os
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[k]='1'
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Carrier'))
sys.dont_write_bytecode=True
import check as relay
import numpy as np
from math import pi

def matrix(w):
    return np.diag(w,1)+np.diag(w,-1)

def axes(n,profile,delta):
    h=matrix(relay.weights(n,profile))
    E,V=np.linalg.eigh(h)
    if delta is None:
        F,W=np.linalg.eigh(h[1:,1:])
        W=np.vstack([np.zeros(n),W])
    else:
        h[0,0]=delta
        F,W=np.linalg.eigh(h)
    return E,V,F,W

def decompose(d,n,t,profile,delta):
    E,V,F,W=axes(n,profile,delta)
    psi=V@(V[0]*np.exp(-1j*E*t))
    psi[:d+2]=0
    m=3*d+4
    return E,V[m:]*(V.T@psi),F,W[m:]*(W.T@psi)

def integral(A,B,X,Y,T):
    # Integral average of <A exp(-iXt), B exp(-iYt)> over 0..T.
    q=X[:,None]-Y[None,:]
    if T is None:
        z=abs(q)<1.e-12
    else:
        z=np.exp(1j*q*T/2)*np.sinc(q*T/(2*pi))
    return np.sum((A.conj().T@B)*z).real

def average(data,T):
    E,A,F,B=data
    total=(integral(A,A,E,E,T)+integral(B,B,F,F,T))/2
    diff=integral(A,B,E,F,T)
    return (total+diff)/2,(total-diff)/2

if __name__=='__main__':
    d,n=2,20
    count=0
    for profile in ('flat','spin'):
        for kind,det in [('one',None),('twin',0.),('split',.37)]:
            H,x,l,r,_,_=relay.build(d,n,1,profile,kind)
            E,V,F,W=axes(n,profile,det)
            for t in [13.5,10*pi,58.3]:
                E,A,F,B=decompose(d,n,t,profile,det)
                for u in [0,.5,18,20*pi,97.3]:
                    av=A@np.exp(-1j*E*u)
                    bv=B@np.exp(-1j*F*u)
                    g,e=relay.read(H,x,l,r,1,t,u)
                    assert abs(np.linalg.norm(av+bv)**2/4-g)<1.e-11
                    assert abs(np.linalg.norm(av-bv)**2/4-e)<1.e-11
                    count+=1
    print(count,'comparisons against direct projections on local files')
    print('d=2, n=20, shaped profile, first record inspected at 10 pi')
    print('shift   min gap   delay width    correct     wrong      blank    given both')
    for delta in [None,0.,.37,.001]:
        data=decompose(d,n,pi*n/2,'spin',delta)
        E,_,F,_=data
        gap=np.min(abs(E[:,None]-F[None,:]))
        for T in [10,100,10000,1000000,None]:
            g,b=average(data,T)
            assert min(g,b)>-1.e-10
            if T is None:
                if delta!=0.:assert abs(g-b)<1.e-10
                else:assert abs(b)<1.e-10
            if T and delta is not None:assert b<=(delta*T)**2/12+1.e-10
            print('%5s   %7.1e    %9s    %.6f   %.6f   %.6f    %.6f'%(
                'one' if delta is None else str(delta),gap,str(T or 'limit'),g,max(0,b),max(0,1-g-b),g/(g+b)))
