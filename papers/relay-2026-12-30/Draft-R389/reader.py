"""Exchange rings with independent clock stops. Python 3.11, NumPy."""
from collections import defaultdict
from itertools import product
from fractions import Fraction
import numpy as np

eye = np.eye(3)
words = ["0", "00", "01", "000", "001", "0000", "0001", "0011",
         "0101", "001011", "110100"]


def cross(x):
    a,b,c = x
    return np.array([[0,-c,b],[c,0,-a],[-b,a,0]])


def averaged(a,b):
    M = np.eye(9)-np.kron(cross(a),eye)+np.kron(eye,cross(b).T)
    return np.linalg.solve(M,eye.ravel()).reshape(3,3)


def trword(Q,w):
    M = np.eye(3,dtype=Q.dtype)
    for j in w:
        M = M @ (Q if j=="0" else Q.T)
    return M.trace()


def coefficients(factors):
    """Expand tr of a product of symmetric S and skew K parts."""
    count = defaultdict(Fraction)
    def necklace(w):
        choices = [w[i:]+w[:i] for i in range(len(w))]
        choices += [flip(s[::-1]) for s in choices]
        return min(choices)
    for w in product("01",repeat=len(factors)):
        n = sum(x=="1" and y=="K" for x,y in zip(w,factors))
        count[necklace("".join(w))] += Fraction((-1)**n,2**len(w))
    return {s:q for s,q in count.items() if q}


def flip(w):
    return "".join("1" if c=="0" else "0" for c in w)


def solve_fields(Q):
    axes = [cross(x) for x in eye]
    L = np.array([A@Q for A in axes]+[-Q@A for A in axes]).reshape(6,9).T
    f,_,rank,_ = np.linalg.lstsq(L,(Q-eye).ravel(),rcond=None)
    assert rank==6
    return f[:3],f[3:]


def reconstruct(Q):
    def tr(f):
        return sum(float(k)*trword(Q,w) for w,k in coefficients(f).items())
    p,q,r = [tr("S"*j) for j in [1,2,3]]
    ev = np.sort(np.roots([1,-p,(p*p-q)/2,-(p**3-3*p*q+2*r)/6]).real)
    norm = -tr("KK")/2
    moments = [norm,tr("KKS")+p*norm,tr("KKSS")+q*norm]
    v2 = np.linalg.solve(np.array([ev**k for k in range(3)]),moments)
    assert min(v2)>-1.e-8
    v = np.sqrt(np.maximum(0,v2))
    if tr("KSKSSK")>0:v[0]*=-1
    return np.diag(ev)+cross(v)


def algebra():
    for n in range(1,6):
        for w in product("01",repeat=n):
            assert w[::-1] in [w[i:]+w[:i] for i in range(n)]
    c = coefficients("KSKSSK")
    assert c=={"001011":Fraction(1,16),"001101":Fraction(-1,16)}
    print("All 62 shorter words reverse cyclically. Sixth-order coefficients:",sorted(c.items()))
    # A=Z/2, B=X. Relative angular velocities in units of the stopping rate.
    a,b = [0,0,1],[2,0,0]
    T = np.array([[5,1,-2],[5,3,4],[0,-4,2]],int)
    assert np.array_equal(T-cross(a)@T+T@cross(b),10*np.eye(3,dtype=int))
    u,v = [Fraction(int(trword(M,"001011")),10**6) for M in (T,T.T)]
    assert (u,v)==(Fraction(209456,10**6),Fraction(204320,10**6))
    print("Word 001011, two assignments:",u,v,"parity mean gap",(u-v)/4**6)
    print("One-ring total variation:",(u-v)/(2*4**6))
    for M,target in [(T,[1,0,4]),(T.T,[4,0,1])]:
        f,g=solve_fields(reconstruct(M/10))
        assert np.allclose([f@f,f@g,g@g],target)
    rng=np.random.default_rng(389)
    for j in range(100):
        a,b=rng.normal(size=(2,3))
        Q=averaged(a,b)
        assert np.allclose(averaged(b,a),Q.T)
        R=reconstruct(Q)
        assert np.allclose([trword(Q,w) for w in words],[trword(R,w) for w in words])
        f,g=solve_fields(R)
        assert np.allclose([f@f,f@g,g@g],[a@a,a@b,b@b],atol=2.e-6,rtol=2.e-6)
    print("Reconstructed 100 nonparallel field pairs up to a common rotation.")
    a=np.array([0.,0.,1.])
    assert np.allclose(averaged(a,3*a),averaged(2*a,4*a))


def cycle(w):
    # Direct density matrices for all outcomes, with no use of the score identity.
    r=len(w)
    D=4**r
    E=np.eye(D)
    pairs=[(2*i+int(b),2*i+1-int(b)) for i,b in enumerate(w)]
    def swap(i,j):
        return E.reshape((2,)*(2*r)+(D,)).swapaxes(i,j).reshape(D,D)
    edges=[(pairs[i-1][1],pairs[i][0]) for i in range(r)]
    first=[swap(i,j) for i,j in edges]
    X,Z=np.eye(2)[::-1],np.diag([.5,-.5])
    H=np.kron(Z,np.eye(2))+np.kron(np.eye(2),X)
    e,V=np.linalg.eigh(H)
    F=np.eye(4).reshape(2,2,4).swapaxes(0,1).reshape(4,4)
    # Each final sign is integrated independently at an exponential stop.
    G=V@((V.T@F@V)/(1-1j*(e[:,None]-e[None,:])))@V.T
    W=trword(averaged([0,0,1],[2,0,0]),w)
    total=0.
    for signs in product([-1,1],repeat=2*r):
        rho=E/D
        for s,f in zip(signs,first):rho=(rho+s*f@rho)/2
        effect=1
        for s in signs[r:]:effect=np.kron(effect,(np.eye(4)+s*G)/2)
        val=np.vdot(rho,effect)
        u=np.array(signs)
        expect=(np.prod(2+u)+np.prod(u)*W)/4**(2*r)
        assert abs(val-expect)<1.e-12
        total+=val.real
    assert abs(total-1)<1.e-12


def counts():
    # Count intervals 1,n,1. Compare direct quantum instruments with the
    # reduced three-dimensional matrix prediction for the order contrast.
    X,Z=np.eye(2)[::-1],np.diag([1.,-1.])
    E=np.eye(8)
    def swap(i,j):
        return E.reshape(2,2,2,8).swapaxes(i,j).reshape(8,8)
    F,T=swap(1,2),swap(0,2)
    def direct(A,B,n):
        H=np.kron(A,np.eye(4))+np.kron(np.eye(2),np.kron(A,np.eye(2)))+np.kron(np.eye(4),B)
        e,U=np.linalg.eigh(H)
        D=1+1j*(e[:,None]-e[None,:])
        p=U.T@(E-F)@U/16
        for j,P in zip((1,n,1),(T,F,-T)):
            k=U.T@(E+P)@U/2
            p=k@(p/D**j)@k
        return p.trace().real
    def common(x,Q,n):
        M=np.eye(9)-np.kron(cross(x),eye)+np.kron(eye,cross(x).T)
        return np.linalg.solve(np.linalg.matrix_power(M,n),Q.ravel()).reshape(3,3)
    # Include exact overlaps of the two frequency lists.
    for a,b,c in [(1,2,0),(3,1.5,.3),(4,1,-.8),(1,1,.1),(1,2,1)]:
        t=np.sqrt(1-c*c)
        x,y=np.array([0.,0.,a]),np.array([b*t,0.,b*c])
        A,B=a*Z/2,b*(t*X+c*Z)/2
        Q,L=averaged(x,y),averaged(-x,-y)
        m=Q[0,0]-Q[1,1]+1j*(Q[0,1]+Q[1,0])
        z=1-1j*a
        assert np.allclose(m,t*t*b*b/(z*(z*z+b*b)))
        contrast=[]
        for n in range(9):
            gap=direct(A,B,n)-direct(B,A,n)
            val=np.vdot(L,common(x,Q.T,n)-common(y,Q.T,n))/64
            assert abs(gap-val)<2.e-12
            contrast.append(gap)
        assert abs(contrast[0])<2.e-12
        assert (max(map(abs,contrast))>1.e-8)==(a!=b and t>0)
        if a==1 and b==2 and c==0:
            print("1,n,1 count gaps for n=1..8:",[round(float(s),8) for s in contrast[1:]])
    print("45 count contrasts checked against three-carrier matrix evolution.")


if __name__=="__main__":
    algebra()
    for w in ["0","00","01","001","101"]:cycle(w)
    print("Five rings: all 164 outcome probabilities checked by matrix evolution.")
    counts()
