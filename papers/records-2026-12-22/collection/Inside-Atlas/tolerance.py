"""Checks for finite-precision support recovery from normalized Pauli traces."""
from math import asin, ceil, cos, log, log1p, pi, sin, sqrt
import numpy as np

if not __debug__:
    raise RuntimeError('Assertions must be enabled.')

TOL=4e-11
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],dtype=complex)
Y=np.array([[0,-1j],[1j,0]],dtype=complex)
Z=np.diag([1.,-1.]).astype(complex)

def kron(*terms):
    a=terms[0]
    for b in terms[1:]:
        a=np.kron(a,b)
    return a

def controls(n):
    return [[kron(*(p if i==t else I for i in range(n))) for p in (X,Y,Z)]
            for t in range(n)]

def hs(A):
    return np.linalg.norm(A,'fro')/sqrt(len(A))

def probabilities(W,source,receiver):
    """Word probabilities from traces, compared with squared commutators."""
    probs=np.zeros((3,3))
    for a,A in enumerate(source):
        for b,P in enumerate(receiver):
            R=W.conj().T@P@W
            word=(R@A)@(R@A)
            z=(1.-np.trace(word).real/len(W))/2.
            assert abs(4*z-hs(R@A-A@R)**2)<TOL
            probs[a,b]=z
    return probs

def echo(W,source,receiver):
    probs=probabilities(W,source,receiver)
    return max(0.,probs.sum()/4),max(0.,probs[::2,::2].sum())

def project(O,keep,C):
    for j,row in enumerate(C):
        if j not in keep:
            O=(O+sum(P@O@P for P in row))/4
    return O

def rotate(P,t):
    return cos(t)*np.eye(len(P))-1j*sin(t)*P

def multiplier(diff):
    return sqrt(len(diff))*np.linalg.norm(diff,'fro')/2

def measured(O,diff):
    return abs(np.trace(O@diff).real)/2

def weak():
    # Two initially correlated qubits with identical receiver marginal.
    C=controls(2)
    D=kron(Z,Y)/2
    assert abs(multiplier(D)-1)<TOL
    assert hs(project(D,{1},C))<TOL and hs(C[0][0]@D@C[0][0]+D)<TOL
    R=(X+Y+Z)/sqrt(3)
    P=(X-Y)/sqrt(2)
    T=1j*R@P
    Da=kron(R,T)/2
    Pa=kron(I,P)
    assert abs(multiplier(Da)-1)<TOL and hs(project(Da,{1},C))<TOL
    assert hs(kron(P,I)@Da@kron(P,I)+Da)<TOL
    print('Perfect contrast. Total random Pauli trials at 5% worst-case miss probability.')
    print('   k      edge weight     contrast      trials')
    for k in (1,2,4,8,16,32,128,1024):
        W=rotate(kron(Z,X),pi/(4*k))
        cost=sin(pi/(2*k))**2
        pair=echo(W,C[0],C[1])
        assert max(abs(c-cost) for c in pair)<TOL
        O=C[1][2]
        for t in range(1,k+1):
            O=W.conj().T@O@W
            exact=sin(t*pi/(2*k))
            assert abs(measured(O,D)-exact)<TOL
            assert abs(hs(O-project(O,{1},C))-exact)<TOL
        balanced=rotate(kron(R,R),pi/(4*k))
        pf=probabilities(balanced,*C)
        assert np.max(abs(pf-4*cost/9))<TOL
        assert abs(probabilities(W,*C).mean()-pf.mean())<TOL
        U=np.linalg.matrix_power(balanced,k)
        assert abs(measured(U.conj().T@Pa@U,Da)-1)<TOL
        miss=log1p(-4*cost/9)
        n=ceil(log(.05)/miss)
        assert n*miss<=log(.05)<(n-1)*miss
        print('%4d   %14.10f   %10.7f   %9d'%(k,cost,measured(O,D),n))
    print('All intermediate contrasts met the sine bound at equality.')
    print('All nine balanced probe probabilities agreed at every setting.')

def selective():
    # Spectators first, then Alice and Bob.
    CX=np.eye(4,dtype=complex)[[0,1,3,2]]
    print('Restricted channel. m spectator qubits select one active sector.')
    print(' m      K_AB     multiplier   contrast')
    for m in range(5):
        h=2**m
        flag=np.zeros((h,h))
        flag[-1,-1]=1
        C=controls(m+2)
        W=np.eye(4*h)+kron(flag,CX-np.eye(4))
        D=kron(flag,Z,Z)/2
        P=C[-1][2]
        O=W.conj().T@P@W
        K=echo(W,C[-2],C[-1])
        c=multiplier(D)
        assert max(abs(a-1/h) for a in K)<TOL
        assert abs(c-sqrt(h))<TOL
        assert abs(measured(O,D)-1)<TOL
        keep=set(range(m+2))-{m}
        assert hs(project(D,keep,C))<TOL
        assert abs(hs(O-project(O,keep,C))**2-1/h)<TOL
        assert abs(c*sqrt(K[0])-measured(O,D))<TOL
        if m:
            # Each available source/receiver control preserves flag sectors.
            # If only the first sector is visited, the gate there is identity.
            assert np.max(abs(W[:4,:4]-np.eye(4)))<TOL
            assert echo(W[:4,:4],*controls(2))==(0.,0.)
        print('%2d   %8.5f   %10.6f   %8.5f'%(m,K[0],c,measured(O,D)))

def random_unitary(rng):
    T=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
    return np.linalg.qr(T)[0]

def cut():
    rng=np.random.default_rng(224321)
    C=controls(4)
    versions=checks=useful=0
    for n in range(48):
        # Arbitrary dynamics within sites {0,1} and {2,3} around a weak
        # cross-cut rotation, followed by repeated application of the same W.
        interaction=rotate(C[1][2]@C[2][0],10**rng.uniform(-3,-.15))
        W=kron(random_unitary(rng),random_unitary(rng))@interaction
        W=W@kron(random_unitary(rng),random_unitary(rng))
        assert hs(W.conj().T@W-np.eye(16))<TOL
        L=np.zeros((4,4))
        for i in range(4):
            for j in range(4):
                if i!=j:
                    L[i,j]=min(echo(W,C[i],C[j]))
        # Input difference realized by (I +/- 8D)/16. Alice X flips it.
        D=C[0][2]@C[1][n%3]@C[2][(n+1)%3]@C[3][(n+2)%3]/8
        assert abs(multiplier(D)-1)<TOL
        assert hs(project(D,{2,3},C))<TOL
        P=O=C[3][2]
        S={3}
        total=0.
        single=asin(sqrt(min(1.,sum(L[:,3]))))
        for t in range(1,13):
            T={2,3}
            mass=sum(L[i,j] for i in range(4) if i not in T for j in S)
            term=sqrt(min(1.,mass))
            total+=term
            O=W.conj().T@O@W
            V=W.conj().T@P@W
            P=project(V,T,C)
            assert hs(V-P)<=term+TOL
            assert hs(O-P)<=total+TOL
            assert measured(O,D)<=total+TOL
            assert hs(O-project(O,{3},C))<=sin(min(pi/2,t*single))+TOL
            if total<1: useful+=1
            checks+=1
            S=T
        versions+=1
    assert useful>150
    print('%d four-qubit devices, %d tick checks, %d cut bounds strictly below one.'%
          (versions,checks,useful))

if __name__=='__main__':
    weak()
    selective()
    cut()
