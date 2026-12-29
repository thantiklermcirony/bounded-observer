"""Quantum jump calculations. A two-copy race and a survival integral."""
import numpy as np
from scipy.linalg import solve_continuous_lyapunov as lyap
from numpy.linalg import solve,norm,eigvals
I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])
kron=np.kron
A=kron(Z,I)
B=kron(Y,I)
def tr(x):return np.trace(x).real
def vec(x):return x.reshape(-1)
def superop(fn):
    return np.column_stack([vec(fn(z.reshape(4,4))) for z in np.eye(16)])
def mul(a):return superop(lambda x:(a@x+x@a)/2)
def jump(a):return superop(lambda x:a.conj().T@x@a)
def ham(a):return superop(lambda x:1j*(a@x-x@a))
def noise(a):return jump(a)-mul(a.conj().T@a)
def setup(k1,k2,g,extra=0.,mix=0.):
    k=np.diag([k1,k2])
    M=kron(I,np.sqrt(k))
    w=M@M
    h=kron(X,k)/2+g*kron(I,X)+extra*kron(Z,Z)
    return w,ham(h)+mix*noise(kron(I,Y)),jump(M),mul(w)

def moments(w,D,J,K):
    R=K-D
    assert min(eigvals(R).real)>1e-8
    T=solve(R,J)
    unit=vec(np.eye(4))
    assert norm(T@unit-unit)<1e-11
    rho=vec(w)/tr(w)
    assert norm(rho.conj()@T-rho.conj())<1e-11
    c=[np.vdot(K@vec(A),np.linalg.matrix_power(T,m)@vec(A)).real/tr(w)
       for m in range(1,11)]
    a,b,z=c[:3]
    assert z>=a*(a-1)+b*b/a-1e-11
    # Integrate the effect of a first jump in copy 1 before any jump in copy 2.
    Id=np.eye(16)
    integral=solve(kron(R,Id)+kron(Id,R),kron(vec(w),unit))
    p=np.vdot(kron(rho,unit/4),integral).real
    # Independent method integrating square survival from a typical event.
    obs=lyap(R.conj().T,np.outer(rho,rho.conj()))
    alt=1-tr(w)/4*np.vdot(unit,obs@unit).real
    assert abs(p-alt)<1e-10 and p>=.5-1e-11
    return T,np.asarray(c),p

def examples():
    ref=np.asarray([((1+1j)/2)**j for j in range(1,11)]).real
    print('hazards, hidden mixing, offset, noise | c1 c2 c3 | repeated source')
    for args in [(2,2,.5,0,0),(1,3,.5,0,0),(0,4,.5,0,0),(0,4,.5,0,.25),
                 (1,3,.5,.25,0),(1,3,.5,1.,.4)]:
        w,D,J,K=setup(*args)
        T,c,p=moments(w,D,J,K)
        if not args[3]:
            assert norm(c-ref)<1e-10
            assert norm(T@vec(A)-vec((A+B)/2))<1e-10
            assert norm(T@vec(B)-vec((B-A)/2))<1e-10
            assert norm(T@vec(A@B)-vec(A@B))<1e-10
        else:
            assert c[2]>-.25+1e-6
        print(*args,'|',*[format(x+1e-14,'.9f') for x in c[:3]],'|',format(p,'.9f'))
    w,D,J,K=setup(1,3,.5)
    waiting=solve(K-D,vec(np.eye(4)))
    means=[np.vdot(vec(kron((I+s*X)/2,(I+X)/2)),waiting).real for s in [1,-1]]
    print('Mean time to the next event, same hidden preparation, two X eigenstates',
          *[format(x,'.9f') for x in means])
    assert abs(means[0]-means[1])>.01
    w,D,J,K=setup(0,4,0)
    assert norm((K-D)@vec(kron(I,(I+Z)/2)))<1e-12
    print('Singular hazard can pass transience with mixing. Removing it leaves a dark sector.')

def general():
    rng=np.random.default_rng(12487)
    for _ in range(96):
        def herm():
            a=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
            return (a+a.conj().T)/4
        r=herm()
        r=(r+A@r@A)/2
        j=r+1j*(r@r)
        ms=[j,j.conj().T]
        w=sum(a.conj().T@a for a in ms)
        D=ham(herm())+noise(herm())
        T,c,p=moments(w,D,sum(jump(a) for a in ms),mul(w))
        assert p>.5 and c[2]>-.25
    print('96 further quantum models passed. Two-copy resolvent agrees with survival integration.')

if __name__=='__main__':
    examples()
    general()
