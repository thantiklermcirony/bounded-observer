"""Finite unitary tests of phase recovery and clock displacement."""
import numpy as np
rng=np.random.default_rng(831241)
def fourier(n):
    return np.exp(-2j*np.pi*np.outer(np.arange(n),np.arange(n))/n)/np.sqrt(n)
def S(P):
    return np.linalg.norm(np.sqrt(P).mean(axis=0))**2
def direct(P):
    n,m=P.shape
    F=fourier(n)
    correct=[]
    for phase in F.conj():
        amp=F@(phase[:,None]*np.sqrt(P))
        assert abs(np.linalg.norm(amp)-1)<1e-12
        correct.append((abs(amp)**2).sum(axis=1))
    assert np.max(abs(np.diag(correct)-S(P)))<1e-12
for n in range(2,9):
    for k in range(30):
        m=7
        P=rng.random((n,m))**3
        P/=P.sum(axis=1,keepdims=True)
        direct(P)
        a=rng.normal(size=(n*m*2,n))+1j*rng.normal(size=(n*m*2,n))
        V=np.linalg.qr(a,mode='reduced')[0]
        Q=(abs(V.reshape(n,m,2,n))**2).sum(axis=(0,2)).T
        out=(abs((V@fourier(n).conj().T).reshape(n,m,2,n))**2).sum(axis=(1,2))
        assert np.trace(out)/n<=S(Q)+1e-12
        costs=rng.random((n,m))
        assert np.sum(Q*costs)/n+np.sqrt(1-S(Q))>=costs.mean(axis=0).min()-1e-12
print('210 coherent optimizers, 210 unrestricted isometries and imperfect bounds passed')

# Paired shifts for a reader at an unknown initial origin, tested directly.
for d in range(1,12):
    N=2*d+1
    F=fourier(N)
    H=F.conj().T@np.diag(np.arange(N))@F
    for p in [.5,.6,.9,1.]:
        k=d//2
        rules=[(p,1-p,k),(1-p,p,d-k)]
        U=np.zeros((2,N,2,2,N))
        for i,(r,s,j) in enumerate(rules):
            U[0,:,i,0,:]=np.sqrt(r)*np.roll(np.eye(N),j,axis=0)
            U[1,:,i,1,:]=np.sqrt(s)*np.roll(np.eye(N),j-d,axis=0)
        B=U.reshape(4*N,2*N)
        assert np.linalg.norm(B.T@B-np.eye(2*N))<1e-12
        assert np.linalg.norm(B@np.kron(np.eye(2),H)-np.kron(np.kron(np.eye(2),H),np.eye(2))@B)<1e-10
        for m in range(N):
            for sig in (-1,1):
                psi=(U[:,:,:,0,m]+sig*U[:,:,:,1,(m+d)%N])/np.sqrt(2)
                y=np.linalg.norm(psi[0]+sig*psi[1])**2/2
                assert abs(y-.5-np.sqrt(p*(1-p)))<1e-12
print('Unknown origins, both signs and energy conservation passed on 11 cyclic clocks')
for d in range(1,14):
    v=np.abs(d-2*np.arange(d+1))
    for z in np.linspace(-20.,d*d,100):
        x=v[np.argmin(abs(v*v-z))]
        b=(z-d*d)/4
        t=np.sqrt((x*x-z)**2+4*d*d*(d*d-z))/4
        if t<1e-9:continue
        p=(1+2*d*x/(2*d*d+x*x-z))/2
        C=2*np.sqrt(max(0,p*(1-p)))
        R=p*((d-x)/2)**2+(1-p)*((d+x)/2)**2
        assert abs(R-b-t*C)<1e-8
        assert np.min((v*v-z)**2+4*d*d*(d*d-z)-16*t*t)>-1e-9
print('Sharp supporting-line and attaining-pair tests passed for separations 1 to 13')
for C in [.98,.99,1.]:
    r=np.sqrt(1-C*C)
    print('d=5   contrast %.2f  continuous shift squared %.9f   integer %.9f'%(C,25*C*C/4,(25*C*C+(1-5*r)**2)/4))
