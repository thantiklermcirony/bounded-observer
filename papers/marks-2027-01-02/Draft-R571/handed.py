"""R571. Same-tuple mark, sign certificates and Pfaffian-root recursion."""
import numpy as np
from itertools import permutations
from local import ROWS, SIMPLEX, quat, marks, floating_layer
dag = lambda a:a.conj().T
g = SIMPLEX * np.sqrt([1,5,5,5])/4
G = [quat(t,1j) for t in g]
witness = [quat(row,1j)/3 for row in ROWS]
def sign(p):
    return (-1)**sum(x>y for j,x in enumerate(p) for y in p[j+1:])
terms = [(p[:4],sign(p)) for p in permutations(range(5))]
def alt(u):
    return sum(s*abs(np.trace(u[i]@dag(u[j])@u[k]@dag(u[l])))**2
               for (i,j,k,l),s in terms)/(120*len(u[0])**2)
def matrices(u,b):
    N=len(u[0])**2
    n=4*N
    p=[np.kron(z,z.conj()) for z in u]
    o=np.zeros((2*N,2*N))
    P=np.kron(np.eye(2),sum(p))
    C1=sum(np.kron(a,v) for a,v in zip(G,p))
    C2=sum(np.kron(a,dag(v)) for a,v in zip(G,p))
    B=(5+b)*np.eye(n)-np.block([[o,P],[dag(P),o]])
    C=np.block([[o,C1],[-C2,o]])
    L=np.block([[B,C],[-dag(C),B]])
    K=np.linalg.inv(L)[:n,n:]
    W=np.linalg.inv(np.eye(n)+dag(K)@K)
    proj=K@W@dag(K)-dag(K)@K@W
    m=np.trace(proj[:2*N,:2*N]).real/(2*N)
    return m,L,K,B,C

from fractions import Fraction
from local import split_primes,numerator_residues,rotation,inv_mod
other = np.array([[1,0,2,-2],[0,-1,2,-2],[0,-2,2,-1],[2,-1,0,2],[3,0,0,0]],dtype=np.int64)
def close(a,b,atol=3e-11):
    np.testing.assert_allclose(a,b,rtol=1e-10,atol=atol)
def exact_alt(rows):
    # Entries are Gaussian integers small enough to be exact in binary64.
    assert np.all((rows**2).sum(axis=1)==9)
    U=[quat(row,1j) for row in rows]
    total=0
    for (i,j,k,l),s in terms:
        z=np.trace(U[i]@dag(U[j])@U[k]@dag(U[l]))
        assert z.imag==0 and int(z.real)==z.real and abs(z.real)<=162
        total+=s*int(z.real)**2
    return Fraction(total,120*4*3**8)
def exact_opposite():
    # Same integer coefficients and bound as Local section 5, different rows.
    modulus=1
    a=[0]*49
    for p,i,r in split_primes():
        try:
            _,res=numerator_residues(p,i,r,rows=other)
        except ArithmeticError:
            continue
        v=pow(modulus,-1,p)
        a=[x+modulus*((int(y)-x)*v%p) for x,y in zip(a,res)]
        modulus*=p
        if modulus>2**801:break
    assert modulus>2**801
    a=[x if 2*x<modulus else x-modulus for x in a]
    assert max(map(abs,a))<2**800
    value=sum(c*3**j for j,c in enumerate(a))
    assert value<0
    return value
def derivative(L,N):
    n=len(L)//2
    P=np.diag([1]*(n//2)+[0]*(n//2))
    def compute(s):
        X,Y=np.eye(2*n)[:,:n],np.eye(2*n)[:,n:]
        return np.block([[L,(Y@np.diag(np.exp(-s*P.diagonal())))@Y.T],
                         [-(X@np.diag(np.exp(s*P.diagonal())))@X.T,dag(L)]])
    D=compute(0.)
    J=np.zeros_like(D)
    J[2*n:3*n,:n]=-P
    J[n:2*n,3*n:4*n]=-P
    m=np.trace(np.linalg.solve(D,J))/(2*N)
    return m,D,compute

def newton(rows):
    # Use a finite field with square roots of -1 and 5. The involution is
    # applied symbolically, before substitution. Work on omega-perp only.
    p,i,r=next(split_primes())
    inv=lambda x:pow(x,-1,p)
    us=[rotation(z)*inv(9)%p for z in rows]
    Z=np.zeros((3,3),dtype=np.int64)
    pairs=[np.block([[Z,v],[-v.T,Z]]) for v in us]
    def eye(k):return np.eye(k,dtype=np.int64)
    B=np.kron(eye(2),23*inv(4)*eye(6)-np.block([[Z,sum(us)],[sum(us).T,Z]]))%p
    G=SIMPLEX*[1,r,r,r]*inv(4)%p
    C=sum(np.kron(quat(v,i)%p,X) for v,X in zip(G,pairs))%p
    Cd=-sum(np.kron(quat(v*[1,-1,-1,-1],i)%p,X) for v,X in zip(G,pairs))%p
    L=np.block([[B,C],[-Cd,B]])
    Ld=np.block([[B,-C],[Cd,B]])
    Y=np.diag([0]*12+[1]*12)
    X=eye(24)-Y
    D=np.block([[L,Y],[-X,Ld]])%p
    P=np.tile([1]*3+[0]*3,2)
    J=np.zeros_like(D)
    J[12:24,36:]=J[24:36,:12]=-np.diag(P)
    # e_j is the j-th coefficient of the polynomial square root,
    # f_j its derivative at s=0. Include three coefficients past the degree.
    e,f,h,t=[1],[0],[0],[0]
    A=eye(48)
    for j in range(1,28):
        t.append((-1)**(j+1)*j*int(np.trace(A@J))%p)
        A=A@D%p
        h.append((-1)**(j+1)*int(np.trace(A))%p)
        e.append(sum(h[k]*e[j-k] for k in range(1,j+1))*inv(2*j)%p)
        f.append(sum(h[k]*f[j-k]+t[k]*e[j-k] for k in range(1,j+1))*inv(2*j)%p)
    assert not any(e[25:]+f[25:]) and e[24] and f[24]
    v=np.trace(inv_mod(D,p)@J)
    assert (2*f[24]-e[24]*int(v))%p==0
    return p,e[24],f[24]

def check(u,b):
    N=len(u[0])**2
    m,L,K,B,C=matrices(u,b)
    y,D,dec=derivative(L,N)
    close(m,y)
    t,tp,_,_=floating_layer(u,b)
    close(m,marks(t)[1]/(2*N)-1)
    close(m,1-marks(tp)[1]/(2*N))
    z=t[:,4*N:]
    log=lambda M:np.linalg.slogdet(M)[1]
    close(log(D),2*log(B)+log(dag(z)@z))
    for s in (-.3,.2):
        v=np.exp(s*np.repeat([1.,0.],2*N))
        close(log(dec(s)),2*log(L)+log(np.eye(4*N)+(dag(K)@(v[:,None]*K))/v))
    return m

if __name__=="__main__":
    assert exact_alt(ROWS)<0<exact_alt(other)
    print("Exact signed four-step scores",exact_alt(ROWS),exact_alt(other))
    print("Second site numerator at t=3 has sign - and bits",(-exact_opposite()).bit_length())
    for rows in (ROWS,other):
        u=[quat(z,1j)/3 for z in rows]
        m=check(u,.75)
        scores=[]
        for p in permutations(range(5)):
            a=matrices([u[i] for i in p],.75)[0]
            close(a,sign(p)*m)
            scores.append(a)
        close(np.mean(scores),0)
        print(f"m={m:+.12f}  m A={m*alt(u):+.12f}  120 label permutations passed")
        print("Newton prime, root and derivative",*newton(rows))
        pred=-4*120*np.linalg.det(g[:4])*alt(u)
        h=300.
        value=h**6*matrices(u,h-5.)[0]
        close(value/pred,1,.0006)
        print(f"h^6 m at h=300: {value:+.8f}, predicted limit: {pred:+.8f}")
    rng=np.random.default_rng(571)
    for q in (2,3,4):
        def draw():
            return np.linalg.qr(rng.normal(size=(q,q))+1j*rng.normal(size=(q,q)))[0]
        for b in (.50,.622,.75):
            u=[draw() for i in range(5)]
            m=check(u,b)
            close(m,-check(list(map(dag,u)),b))
            v=[np.diag(np.exp(1j*rng.normal(size=q))) for i in range(5)]
            close(check(v,b),0)
    print("Graph, two-layer determinant, adjoint reversal and commuting checks passed")
