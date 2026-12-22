"""Instrument made of three pairs. All trials counted, no encoded basis selection."""
import numpy as np
from scipy.linalg import expm
from math import sqrt,pi,sin,cos
from bench import same

def test(n):
    m=n**3
    I=np.eye(m)
    def swap(i,j):return I.reshape(n,n,n,m).swapaxes(i,j).reshape(m,m)
    M,T=swap(0,1),swap(1,2)
    F=T-swap(0,2)
    E=(2*I-T@M-M@T)/3
    X=F/sqrt(3)
    same(E@E,E)
    same(X@X,E)
    same(M@F,-F@M)
    same(E@F,F)
    w=2/3*(1-1/n**2)
    same(np.trace(E)/m,w)
    # The active three source factors are like, unlike, like.
    # Include the fourth partner to test arbitrary neutral inputs.
    K=np.eye(n).reshape(-1,1)/sqrt(n)
    P=K@K.T
    B=swap(0,2)@(np.kron(P,np.eye(n))+np.kron(np.eye(n),P)-I)
    same(B,B.T)
    G=np.kron(B,np.eye(n))
    u=np.kron(K,K).ravel()
    v=u.reshape((n,)*4).swapaxes(0,2).ravel()
    A=np.stack([u,(v-u/n)/sqrt(1-n**-2)],axis=1)
    same(A.T@A,np.eye(2))
    same(G@A,A/n)
    # Every normalized two-factor invariant has dimension-free trace
    # on the two-dimensional neutral space. Inspect all six pairs.
    for i in range(4):
        for j in range(i):
            if (i-j)%2:
                tmp=np.moveaxis(A.reshape((n,)*4+(2,)),(i,j),(0,1))
                proj=np.einsum('ij,ij...->...',K.reshape(n,n),tmp)
                same(np.linalg.norm(proj)**2,1)
            else:
                N=A.reshape((n,)*4+(2,)).swapaxes(i,j).reshape(-1,2)
                same(np.trace(A.T@N),0)
    # Full source eigenbasis. exp(-i tau G tensor X) is block diagonal here.
    ev,R=np.linalg.eigh(G)
    c=R.T@A
    same(np.sum(abs(c[np.abs(ev-1/n)>1e-10])**2),0)
    assert np.max(abs(ev-1/n))>0.5
    # Initial 3-pair matrix I/sqrt(m); opposite-side swap acts on right.
    samples=[]
    for tau in (0.37,pi/2,pi,3*pi):
        D=expm(-1j*tau*X/n)
        same(D,I+(cos(tau/n)-1)*E-1j*sin(tau/n)*X)
        for z in np.unique(np.round(ev[np.sum(np.abs(c)**2,axis=1)>1e-15],13)):
            same(expm(-1j*tau*z*X),D)
        miss=np.linalg.norm((D-M@D@M)/2)**2/m
        same(miss,w*sin(tau/n)**2)
        # Separate direct measurement of both signs at the end.
        settings=[(I+s*M)/2 for s in (-1,1)]
        cross=sum(np.linalg.norm(settings[i]@D@settings[1-i])**2/m for i in (0,1))
        same(cross,miss)
        # Invert the one-pulse and double-pulse readings, including a null case.
        doubled=D@D
        second=np.linalg.norm((doubled-M@doubled@M)/2)**2/m
        if miss>1e-10:
            recovered=4*miss**2/(4*miss-second)
            same(recovered,w)
            same(1-1.5*recovered,n**-2)
        else:same(second,0)
        # Control using only the apparatus, including the scale comparison.
        ref=expm(-1j*tau*X)
        ref_miss=np.linalg.norm((ref-M@ref@M)/2)**2/m
        same(ref_miss,w*sin(tau)**2)
        same(np.polynomial.chebyshev.chebval(1-2*miss/w,[0]*n+[1]),1-2*ref_miss/w)
        # Commuting generator on two like sites.
        decoy=expm(-1j*tau*M/n)
        same(M@decoy@M,decoy)
        samples.append(miss)
    first,second=[w*sum(sin(k*theta)**2 for theta in [0.2,1.1])/2 for k in [1,2]]
    assert 4*first**2/(4*first-second)<w
    print(n,round(np.trace(E)),m,*[f'{x:.8f}' for x in (w,*samples)])

def mismatch(n,m):
    # Different source and apparatus sizes. The source scalar was tested separately.
    tau=1.13
    eye=np.eye(m**3)
    def s(i,j):return eye.reshape(m,m,m,-1).swapaxes(i,j).reshape(eye.shape)
    M=s(0,1)
    X=(s(1,2)-s(0,2))/sqrt(3)
    def read(angle):
        D=expm(-1j*angle*X)
        return np.linalg.norm(D-M@D@M)**2/(4*m**3)
    a,b,c=read(tau/n),read(2*tau/n),read(tau)
    w=4*a*a/(4*a-b)
    size=1/sqrt(1-1.5*w)
    source=np.arcsin(sqrt(c/w))/np.arcsin(sqrt(a/w))
    same(size,m)
    same(source,n)
    # Two-pair pointer with a final mixed-pair test.
    seed=np.eye(m).reshape(-1,1)/sqrt(m)
    u=np.kron(seed,seed)
    v=u.reshape((m,)*4).swapaxes(0,2).reshape(-1,1)
    same(u.T@v,1/m)
    def two(angle):
        r=(cos(angle)*u-1j*sin(angle)*v).reshape(m*m,m*m)
        return 1-np.linalg.norm(seed.T@r)**2
    d,e,r=two(tau/n),two(2*tau/n),two(tau)
    w2=4*d*d/(4*d-e)
    same(w2,1-1/m**2)
    same(1/sqrt(1-w2),m)
    same(np.arcsin(sqrt(r/w2))/np.arcsin(sqrt(d/w2)),n)
    if n==2 and m==3:print(f'Unequal control a={a:.8f} b={b:.8f} c={c:.8f} source={source:.3f} pointer={size:.3f}')

if __name__=='__main__':
    print('n active all active_fraction miss_0.37 miss_pi/2 miss_pi miss_3pi')
    for n in range(2,6):test(n)
    for n in range(2,6):
        for m in range(2,6):mismatch(n,m)
    print('PASS neutral source, apparatus matrices, two- and three-pair pointers, all pair traces, two exposures, calibration, drift and commuting control')
