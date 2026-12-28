"""R330. Three-arm comparison and finite-time binary memory. NumPy only."""
import numpy as np
from math import pi,sqrt
L=pi/2
def adj(x):return x.conj().T
def randU(d,rng):
    z=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    return np.linalg.qr(z)[0]
def hamiltonian(e,U):
    return (U*np.asarray(e))@adj(U)
def evolve(H,t,v=None):
    e,Q=np.linalg.eigh(H)
    U=(Q*np.exp(-1j*t*e))@adj(Q)
    return U if v is None else U@v
def mismatch(A,B,tol=1e-7):
    e,P=np.linalg.eigh(A)
    f,Q=np.linalg.eigh(B)
    w=abs(adj(Q)@P)**2/len(A)
    return float(np.sum(w*(abs(f[:,None]-e)>tol)))
def switch(A,B,g):
    x=np.eye(len(A))*g
    return np.block([[A,x],[x,B]])
def paths(A,B,g):
    d=len(A)
    x=np.eye(d)*(g/sqrt(2))
    z=x*0
    # Entries are the start, unchanged reference and changed source.
    D=np.block([[A,x,x],[x,A,z],[x,z,B]])
    a=np.array([0.,1.,-1.])/sqrt(2)
    P=np.kron(np.outer(a,a),np.eye(d))
    return D,P
def controlled(D,P,m=2,k=1.):
    # Memory eigenvalues 0 through k, uniform blank overlaps.
    return [D+w*P for w in np.linspace(0.,k,m)]
def blank(H,t,X):
    return sum(evolve(K,t,X) for K in H)/len(H)
def fired(H,t,X):
    return 1.-np.linalg.norm(blank(H,t,X))**2
def loss(H,t,X):
    return np.linalg.norm(evolve(H,t,X)[:len(X)//2])**2
def integrated(D,P,X,T):
    # Time-average of the probability on the antisymmetric arm.
    e,U=np.linalg.eigh(D)
    r=adj(U)@X
    a=adj(U)@P@U
    q=(e[:,None]-e)*T/2
    K=np.sinc(q/pi)*np.exp(1j*q)
    return float(np.real(np.sum((r@adj(r)).T*a*K)))
def test(A,B,T,mixed=True):
    d=len(A)
    g=L/T
    U=evolve(A,1)
    assert np.linalg.norm(U-evolve(B,1))<1e-8
    delta=mismatch(A,B)
    start=np.eye(d)/sqrt(d) if mixed else np.eye(d)[:,[0]]
    X=np.vstack([start,0*start])
    err=loss(switch(A,B,g),T,X)
    D,P=paths(A,B,g)
    X=np.vstack([X,0*start])
    area=integrated(D,P,X,T)
    k=2/(3*T)
    H=controlled(D,P,k=k)
    hits=[fired(H,t*T,X) for t in [1.,1.1,1.25,1.5]]
    if mixed:
        assert err+2e-9>=(L*delta/(8+4*L))**2
        assert area+2e-9>=delta/32
        assert min(hits)+2e-9>=(delta/192)**2
    return delta,err,area,*hits
def alias_case(d,ri,rng):
    Q=randU(d,rng)
    sub=np.eye(d,dtype=complex)
    q=min(ri,d)
    sub[:q,:q]=randU(q,rng)
    phase=rng.uniform(-pi,pi,size=d)
    phase[:q]=phase[0]
    A=hamiltonian(phase+2*pi*rng.integers(-3,4,size=d),Q)
    B=hamiltonian(phase+2*pi*rng.integers(-3,4,size=d),Q@sub)
    return A,B
def examples():
    theta=np.arange(-1,2)*2*pi/3
    F=np.exp(1j*np.outer(np.arange(3),theta))/sqrt(3)
    A=hamiltonian(theta,F)
    for label,turn in [('equal',[0,0,0]),('lower',[1,0,0]),('middle',[0,1,0]),
                       ('balanced',[1,-1,0]),('all',[1,1,1]),('large',[137,0,0])]:
        B=hamiltonian(theta+2*pi*np.array(turn),F)
        yield label,A,B
def clean(x):
    return ' '.join('%.8f'%max(0.,y) for y in x)
if __name__=='__main__':
    print('T=1. Mismatch, switch miss, dark sector average, flag at 1,1.1,1.25,1.5')
    for label,A,B in examples():
        r=test(A,B,1)
        print(label,clean(r))
        assert np.allclose(r[1:],test(A,B,1,False)[1:])
    rng=np.random.default_rng(330)
    count=0
    for d in [1,2,3,4,5,8,12]:
        for _ in range(15):
            A,B=alias_case(d,int(rng.integers(1,d+1)),rng)
            for T in (1,2,5,11):
                r=test(A,B,T)
                count+=1
    print(count,'matrix comparisons passed with both finite-time lower bounds.')
    print('Noncommuting rotation. Angle, mismatch, switch miss, flag at T=1')
    A=np.diag([0.,2*pi])
    for t in [1.,.1,.01,.001]:
        U=np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]])
        B=U@A@adj(U)
        r=test(A,B,1)
        print('%.3f'%t,clean([r[0],r[1],r[3]]))
    A=np.zeros((2,2))
    B=np.diag([0.,2*pi])
    miss=test(A,B,1,False)
    assert abs(miss[3])<1e-10 and abs(miss[1])<1e-10 and miss[0]>.49
    print('A launch in a common eigenspace misses the change exactly.')
