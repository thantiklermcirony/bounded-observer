"""Direct amplitude, history and response checks. Units divide out source gain."""
from math import pi,cos,sin,sqrt,log,exp
import numpy as np

def block(v):
    a,b=(1+v)/2,(1-v)/2
    return np.array([[b,0,0,-a],[0,.5,-.5,0],[0,v/2,-v/2,0]])
def flags(C,D):
    f,n=C.shape
    return np.block([[np.zeros((n,n)),C.T],[C,D*np.eye(f)]])
def unitary(H,t):
    e,U=np.linalg.eigh(H)
    return (U*np.exp(-1j*t*e))@U.T

def check(n,m):
    x,y=1/n,1/m
    v=2*x*y/(x*x+y*y)
    s=(1+v*v)/2
    a,b=(1+v)/2,(1-v)/2
    g=2*(x*x+y*y)
    G=np.array([[(x-y)**2,0,0,-(x+y)**2],[0,x*x+y*y,-(x*x+y*y),0],[0,2*x*y,-2*x*y,0]])
    C=block(v)
    assert np.max(abs(G-g*C))<1e-14
    rates=np.array([b*b,s/2,s/2,a*a])
    loss=np.zeros((4,4))
    for i,r in enumerate(rates):loss[i,i],loss[i,3-i]=r,-r
    weights=np.diag([a,sqrt(a*b),sqrt(a*b),b])
    assert abs(C.T@C@weights-weights@loss).max()<1e-14
    for phase in (1,-1):
        p=np.array([sqrt(a),phase*sqrt(b)])
        assert np.linalg.norm(C@np.kron(p,p))<1e-14
    for t in (.125,1.,np.pi/(2*sqrt(s)),2.5):
        U=unitary(flags(C,0),t)
        # For a recorded input basis state, flip the record iff a flag appears.
        act=np.sum(np.abs(U[4:,:4])**2,axis=0)
        assert abs(act-rates*sin(t*sqrt(s))**2/s).max()<1e-13
    return v,s,g

def chain(k,v):
    A=[]
    for j in range(k-1):
        A.append(np.kron(np.eye(2**j),np.kron(block(v),np.eye(2**(k-j-2)))))
    return np.vstack(A)

def modes(k,v):
    # Construct eigenvectors from centered interior spins at fixed endpoint parity.
    s=(1+v*v)/2
    L=chain(k,v)
    X=L.T@L
    b=(1-v)/2
    a=1-b
    bits=(np.arange(2**k)[:,None]>>np.arange(k-1,-1,-1))%2
    spins=np.cumprod(1-2*bits,axis=1)
    base=np.sqrt(np.prod(np.where(bits==1,b,a),axis=1))
    assert np.linalg.norm(L@base)<1e-13
    rates=s-v*np.cos(pi*np.arange(1,k)/k)
    spectrum=np.zeros(1)
    for r in rates:spectrum=np.r_[spectrum,spectrum+r]
    assert abs(np.linalg.eigvalsh(X)-np.sort(np.repeat(spectrum,2))).max()<1e-10
    for sign in (-1,1):
        amp=base*(spins[:,-1]==sign)
        amp/=np.linalg.norm(amp)
        mu=(amp**2)@spins[:,:-1]
        for j,r in enumerate(rates,1):
            q=pi*j/k
            assert abs(2*r-((1-v)**2+4*v*sin(q/2)**2))<1e-14
            u=amp*((spins[:,:-1]-mu)@np.sin(q*np.arange(1,k)))
            u/=np.linalg.norm(u)
            assert np.linalg.norm(X@u-r*u)<1e-11
            y=L@u/sqrt(r)
            assert abs(y@y-1)<1e-10
            for offset in (0.,.3):
                for w in ((offset+sqrt(offset**2+4*r))/2,(offset-sqrt(offset**2+4*r))/2):
                    # Block equation for the actual stacked transition map.
                    assert np.linalg.norm(L.T@(sqrt(r)*y)-w*(w-offset)*u)<1e-11
                    assert np.linalg.norm(L@((w-offset)*u)+offset*sqrt(r)*y-w*sqrt(r)*y)<1e-11
    return rates[0]

for n,m in [(2,3),(3,4),(2,4),(4,7),(10,11)]:
    v,s,g=check(n,m)
    for k in range(2,9):modes(k,v)
    print(f'{n:2d} vs {m:2d}  v={v:.7f}  s={s:.7f}  raw gain={g:.7f}  k=2..8 spectra and modes passed')
print('One-contact readout with an old-label record checked at four times per pair')
v,s,g=check(3,4)
A=chain(3,v)
Z=np.diag([1]*8+[-1]*A.shape[0])
for det in (0.,.4):
    H=flags(A,det)
    V=unitary(H,1.4)
    echo=Z@V@Z@V
    loss=np.linalg.norm(echo-np.eye(len(echo)),ord=2)
    assert (loss<1e-12 if det==0 else loss>0.1)
    assert np.max(abs((H@H)[:8,:8]-A.T@A))<1e-12
    print(f'3 vs 4, k=3, detuning={det:.1f}  echo operator error={loss:.7f}')
print('Fixed v=.96, k=12, frequencies per source gain')
for j in (1,2,6,11):
    lam=s-v*cos(pi*j/12)
    print(f'j={j:2d}  decay={lam:.7f}  omega={sqrt(lam):.7f}  flag peak time={pi/(2*sqrt(lam)):.7f}')
print('At k=n(n+1), length scaled to one, first sine mode')
print('n    k         k*normalized_E        E_physical / coupling')
for n in (2,3,4,10,50,200,1000):
    k=n*(n+1)
    v,s,g=check(n,n+1)
    E=sqrt((1-v)**2+4*v*sin(pi/(2*k))**2)
    print(f'{n:4d} {k:7d}    {k*E:.9f}          {g*E/sqrt(2):.8e}')
print(f'limit               {sqrt(.25+pi*pi):.9f}')
print('Same bulk dispersion, opposite edge localization, k=12, v=0.8')
v=.8
for l,r in ((1,v),(v,1)):
    k=12
    T=np.zeros((k,k-1))
    for j in range(k-1):
        T[j,j]=-r
        T[j+1,j]=l
    z=(r/l)**np.arange(k)
    z/=np.linalg.norm(z)
    assert np.linalg.norm(T.T@z)<1e-13
    assert np.max(abs(np.linalg.eigvalsh(T.T@T)-(1+v*v-2*v*np.cos(pi*np.arange(1,k)/k))))<1e-12
    print(f'couplings {l:.1f},{r:.1f}   left weight={z[0]**2:.6f}  right weight={z[-1]**2:.6f}')
