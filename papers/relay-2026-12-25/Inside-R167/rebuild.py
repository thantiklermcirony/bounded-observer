"""Rebuild product inputs using independent runs. All examples are constructed."""
from fractions import Fraction as F
from functools import reduce
from itertools import product
import numpy as np

I = np.eye(2)
X = np.array([[0.,1.],[1.,0.]])
Y = np.array([[0.,-1j],[1j,0.]])
Z = np.diag([1.,-1.])
N = (I-Z)/2
def tensor(*args):return reduce(np.kron,args)
def adj(A):return A.conj().T
def op(A,k,n):
    return tensor(*(A if j==k else I for j in range(n)))
def fmat(H,f):
    x,v = np.linalg.eigh(H)
    return (v*f(x))@adj(v)
def log(H):
    assert np.linalg.eigvalsh(H).min()>0
    return fmat(H,np.log)
def move(K,t):
    return fmat(K,lambda x:np.exp(-1j*t*x))
def relative(A,B):
    return np.trace(A@(log(A)-log(B))).real
def hs(A):return np.linalg.norm(A)
def near(a,b,tol=3e-10):
    np.testing.assert_allclose(a,b,rtol=0,atol=tol)
def marg(A,n,j):
    B = np.moveaxis(A.reshape([2]*2*n),(j,n+j),(0,1))
    return np.trace(B.reshape(2,2,2**(n-1),2**(n-1)),axis1=2,axis2=3)
def rebuild(A,n):
    return tensor(*(marg(A,n,j) for j in range(n)))
def cell(p,x=0.):
    return np.array([[1-p,x],[np.conj(x),p]])
def weights(A,n):
    return [marg(A,n,j)[1,1].real for j in range(n)]
def pencil(n,q,units):
    B = np.array([op(t,j,n) for j in range(n) for t in [X,Y,Z]])/np.sqrt(2**n)
    M = np.zeros((len(B),len(B)))
    for w,u in units:
        diffs = (u@B@adj(u)-B).reshape(len(B),-1)
        M += w*(diffs@adj(diffs)).real
    vals,v = np.linalg.eigh(M)
    zero = vals < 1e-10
    assert np.sum(zero)==q
    basis = np.einsum('ka,kij->aij',v[:,zero],B)
    return [*basis,np.eye(2**n)/np.sqrt(2**n)],vals[q] if q<len(B) else 1.

def orbit(n,P,target,q,units,steps,name):
    basis,gap = pencil(n,q,units)
    d0 = relative(P,target)
    k = np.sqrt(max(0.,d0))
    def residual(A):
        return hs(A-sum(np.trace(B@A).real*B for B in basis))
    near(residual(log(target)),0)
    for A in basis:near(np.trace(A@(target-P)),0)
    x = P
    print(name,"nullity",q,"gap %.6f"%gap,"initial deficit %.7f"%d0)
    saved = []
    for t in range(1,steps+1):
        branch = [(w,u@x@adj(u)) for w,u in units]
        mix = (t*sum(w*z for w,z in branch)+P)/(t+1)
        y = rebuild(mix,n)
        y = (y+adj(y))/(2*y.trace().real)
        if t<=10 or t in (50,100,500,1000,steps):
            prev,new = relative(x,target),relative(y,target)
            G = sum(w*relative(z,y) for w,z in branch)
            e = d0-relative(P,y)
            near((t+1)*new,t*(prev-G)+e,2e-8)
            for A in basis:near(np.trace(A@(y-P)),0)
            r = residual(log(y))
            assert 4*new <= r*r + 1e-9
            assert e <= k*r + 1e-9
            least = np.linalg.eigvalsh(y).min()
            beta = gap*least*units[0][0]/2
            assert G+1e-10 >= beta*r*r
            if t in (1,100,1000,steps):saved.append('%d: %.8g'%(t,new))
        x = y
    print("  Relative entropy at",", ".join(saved))
    near(x,target,.003)
    # Independent linear-response prediction, obtained before using the final iterate.
    def J(H):
        return sum(tensor(*(marg(H,n,k) if k==j else marg(target,n,k)
                            for k in range(n))) for j in range(n))
    def remove_conserved(H):
        # Orthogonal projection back to the conserved-mean tangent space
        # removes accumulated numerical roundoff along neutral directions.
        return H-sum(np.trace(B@H).real*B for B in basis)
    def response(H):
        return remove_conserved(J(sum(w*u@H@adj(u) for w,u in units)+P-target))
    h = J(P-target)
    for i in range(4000):
        h1 = response(h)
        h1 = (h1+adj(h1))/2
        if hs(h1-h)<1e-12:break
        h = h1
    near(response(h),h,1e-10)
    ev,U = np.linalg.eigh(target)
    v = adj(U)@h@U
    a,b = ev[:,None],ev[None,:]
    kernel = np.divide(np.log(a)-np.log(b),a-b,out=2/(a+b),where=np.abs(a-b)>1e-12)
    limit = np.sum(abs(v)**2*kernel)/2
    observed = (steps+1)**2*relative(x,target)
    print("  Scaled deficit %.6f, Hessian prediction %.6f"%(observed,limit))
    assert limit>0 and abs(observed/limit-1)<.01
    return x

def bridge(n,start,u,v):
    local = np.zeros((2**len(u),)*2)
    a,b = int(u,2),int(v,2)
    local[a,b] = local[b,a] = 1
    return tensor(np.eye(2**start),local,np.eye(2**(n-start-len(u))))

def pair():
    h = [1,1,2,3]
    A,B,_,D = [op(N,i,4) for i in range(4)]
    H = sum(t*op(N,i,4) for i,t in enumerate(h))
    H += .3*bridge(4,0,'10','01')+.22*bridge(4,0,'110','001')+.32*bridge(4,1,'110','001')
    return H, H+.3*np.sqrt(3)*(A-B)@(np.eye(16)-D)

def demo():
    h = [1,1,2,3]
    seed = [F(4,10),F(3,10),F(2,10),F(1,10)]
    pred = [F(1,2**t+1) for t in h]
    assert sum(a*b for a,b in zip(h,seed)) == sum(a*b for a,b in zip(h,pred)) == F(7,5)
    P = tensor(*(cell(float(p),z) for p,z in zip(seed,[.15,.08j,-.12,.14j])))
    target = tensor(*(cell(float(p)) for p in pred))
    Q = sum(t*op(N,i,4) for i,t in enumerate(h))
    V = .3*bridge(4,0,'10','01')+.22*bridge(4,0,'110','001')+.32*bridge(4,1,'110','001')
    print("Four binary sites with charge vector",h,"with total 7/5. Predicted occupancies",*[str(p) for p in pred])
    H0,H1 = pair()
    near(H0,Q+V)
    for H,label in [(H0,'Aligned'),(H1,'Detuned')]:
        U = move(H,.7)
        near(H@Q,Q@H)
        near(U@target@adj(U),target)
        assert hs(H@P-P@H)>.01
        # The same additive invariant need not be the actual generator.
        near(move(Q,.7)@Q,Q@move(Q,.7))
        assert abs(U[8,4])>.1 and abs(move(Q,.7)[8,4])<1e-12
        result = orbit(4,P,target,1,[(.25,np.eye(16)),(.75,U)],2000,label)
        print("  Final occupations",*['%.6f'%a for a in weights(result,4)])
        x=P
        for _ in range(1000):
            y=rebuild(.25*x+.75*U@x@adj(U),4)
            x=(y+adj(y))/(2*y.trace().real)
        print("  Without reseeding, Frobenius error after 1000 steps below 1e-7.")
        near(hs(x-target),0.,1e-7)
    for bitstring in product([0,1],repeat=4):
        cost = sum(a*b for a,b in zip(bitstring,h))
        mass = np.prod([p if t else 1-p for t,p in zip(bitstring,pred)])
        assert mass == F(1,2**cost)*np.prod([1-p for p in pred])
    print("16 exact sector weights verified.")
    SW = np.eye(4)[[0,2,1,3]]
    A,B = cell(.8,.05j),cell(.4,.18)
    assert hs(A@B-B@A) > 1e-2
    orbit(2,tensor(A,B),tensor((A+B)/2,(A+B)/2),3,[(.5,np.eye(4)),(.5,SW)],1000,'Swap')
    u = [(.25,np.eye(2)),(.25,X),(.25,Y),(.25,Z)]
    orbit(1,cell(.8,.1),I/2,0,u,1000,'Uniform')
    U = np.eye(4)[[0,1,3,2]]
    trap = tensor(cell(0.),cell(.9))
    near(U@trap@adj(U),trap)
    assert abs(weights(trap,2)[1]-.5)>.39
    print("PASS. Matrix examples only, with exact scalar and support checks.")

if __name__=='__main__':demo()
