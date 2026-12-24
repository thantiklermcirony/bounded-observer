"""Invariant tomography after both records are isolated."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Baseline'))
from bridge import keys,operators,I,X,Y,Z,dag,close,pi,sqrt,np,product
from functools import reduce
from math import cos
if not __debug__:
    raise RuntimeError('Enable assertions')

def kron(*A):
    return reduce(np.kron,A)
def tr(M):
    assert abs(np.trace(M).imag)<1.e-11
    return np.trace(M).real
def ket(i,n):
    return np.eye(n)[:,i]
def dyad(x):
    return np.outer(x,x.conj())
def put(A,i,j):
    perm=np.argsort([i,j,3-i-j])
    return kron(A,I).reshape((2,)*6).transpose(perm.tolist()+(3+perm).tolist()).reshape(8,8)

N=np.diag([i.bit_count() for i in range(8)])
N2=np.diag([0,1,1,2])
rev=kron(X,X,X)
sigs=(0,2)
T=np.array([[0.,0],[1.,0]])
def tags(i):
    w=kron(T.T,T)
    return [put(kron(-Z,I),i,1),put(-1j*(w-dag(w)),i,1),put(w+dag(w),i,1)]
def score(r):
    s,v=r
    return (s,s*v,v)

def apparatus():
    q=sqrt(3/32)
    first=operators(pi/6,q)
    second=operators(pi/4,q)
    joint={}
    for a,b in product(keys,repeat=2):
        K=put(second[b],2,1)@put(first[a],0,1)
        joint[a,b]=dag(K)@K
    return joint

def random_meter(rng):
    tab={p:np.zeros((8,8),complex) for p in product(keys,repeat=2)}
    for i in range(4):
        b=np.flatnonzero(np.diag(N)==i)
        d=len(b)
        U=rng.normal(size=(16*d,d))+1j*rng.normal(size=(16*d,d))
        for k,V in zip(tab,np.linalg.qr(U)[0].reshape(16,d,d)):
            tab[k][np.ix_(b,b)]=dag(V)@V
    return tab

rot=np.eye(4)
rot[1:3,1:3]=np.array([[1.,-1.],[1.,1.]])/sqrt(2)
close(rot@N2,N2@rot)
close(dag(rot)@rot,np.eye(4))
psi=kron(*(rot@ket(1,4) for _ in range(3))).reshape((2,)*6).transpose(0,2,4,1,3,5).reshape(8,8)
close(psi@dag(psi),np.eye(8)/8)
close(N@psi+psi@N,3*psi)

def reconstruct(S):
    def prob(v):
        P=dyad(v)
        close(P@N,N@P)
        return tr(P@S)
    D=np.diag([prob(v) for v in np.eye(8)]).astype(complex)
    tests=8
    for i,j in product(range(8),repeat=2):
        if i>=j or N[i,i]!=N[j,j]:
            continue
        def c(z):
            v,w=ket(i,8),ket(j,8)
            return (prob((v+z*w)/sqrt(2))-prob((v-z*w)/sqrt(2)))/2
        D[i,j]=c(1)-1j*c(1j)
        D[j,i]=D[i,j].conjugate()
        tests+=2
    assert tests==20
    return 8*rev@D.T@rev

def read(tab,optimal=False):
    sig={y:psi.T@E.T@psi.conj() for y,E in tab.items()}
    close(sum(sig.values()),np.eye(8)/8)
    fitted={}
    for y,E in tab.items():
        close(E@N,N@E)
        assert np.linalg.eigvalsh(E).min()>-1.e-12
        fitted[y]=reconstruct(sig[y])
        close(fitted[y],E)
    plus=(I+X)/2
    probes=[(I+t*A)/2 for A in [Z,Y,X] for t in [-1,1]]
    for a,b in product(probes,repeat=2):
        rho=kron(a,plus,b)
        p=[tr(E@rho) for E in tab.values()]
        close([tr(E@rho) for E in fitted.values()],p)
        close(sum(p),1)
    scores=[]
    for j,i in enumerate(sigs):
        for k,(L,A) in enumerate(zip(tags(i),(Z,Y,X))):
            close(L@N,N@L)
            for t in [-1,1]:
                P=(np.eye(8)+t*L)/2
                assert np.linalg.eigvalsh(P)[0]>-1.e-12
                rho=[I/2,plus,I/2]
                rho[i]=(I+t*A)/2
                close([tr(P@S) for S in sig.values()],[tr(kron(*rho)@E)/2 for E in tab.values()])
            scores.append(sum(score(y[j])[k]*tr(L@S) for y,S in sig.items()))
    H=sum(y[1][0]*tr(tags(0)[0]@S) for y,S in sig.items())
    if optimal:
        close(scores,np.full(6,sqrt(3/32)))
        close(H,sqrt(3/32)/4)
        print('Six readings',' '.join('%.10f'%s for s in scores))
        print('First energy to second sign %.10f'%H)

def mixed(D,rng):
    # Independent test of the reduction for one retained signal partner and an arbitrary RB.
    E=np.repeat(np.arange(2),D)+np.tile(np.arange(D),2)
    A=rng.normal(size=(2*D,2*D))+1j*rng.normal(size=(2*D,2*D))
    omega=(A@dag(A))*(E[:,None]==E)
    omega/=tr(omega)
    gain=rng.random(D-1)*np.exp(2j*pi*rng.random(D-1))
    U=np.diag(gain,-1)
    c=np.trace(U@omega[D:,:D])
    p=tr(omega[:D,:D])
    rho=np.array([[p,c.conjugate()],[c,1-p]])
    assert np.linalg.eigvalsh(rho).min()>-1.e-12
    psi=(ket(1,4)+ket(2,4))/sqrt(2)
    pair=kron(dyad(psi),omega).reshape(2,2,2,D,2,2,2,D).transpose(0,2,1,3,4,6,5,7).reshape(4,2*D,4,2*D)
    for axis,L in [(Z,kron(-Z,np.eye(D))),(X,kron(T.T,U)+kron(T,dag(U))),
                   (Y,-1j*kron(T.T,U)+1j*kron(T,dag(U)))]:
        assert np.linalg.norm(L,ord=2)<1+1.e-12
        for f in [-1,1]:
            W=np.einsum('iajb,ba->ij',pair,(np.eye(2*D)+f*L)/2)
            close(W,kron((I+f*axis)/4,rho)*(np.diag(N2)[:,None]==np.diag(N2)))
    # Attaining source for the separable bound
    a=np.sin(pi*np.arange(1,D+1)/(D+1))*sqrt(2/(D+1))
    w=dyad(kron(np.ones(2)/sqrt(2),a))*(E[:,None]==E)
    close(np.trace(np.diag(np.ones(D-1),-1)@w[D:,:D]),cos(pi/(D+1))/2)

if __name__=='__main__':
    rng=np.random.default_rng(8041)
    read(apparatus(),True)
    for _ in range(24):
        read(random_meter(rng))
    print('25 invariant devices. All 16 effects reconstructed. All 36 joint laws and all six binary tag laws matched.')
    for D in range(2,20):
        for _ in range(12):
            mixed(D,rng)
    print('216 mixed reference pairs reduced to one effective state. Separable sine examples passed.')
    for D in (2,13,14,15):
        print('Separable D = %2d, maximum common reading %.12f'%(D,sqrt(3/32)*cos(pi/(D+1))))
