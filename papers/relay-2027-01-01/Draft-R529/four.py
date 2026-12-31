"""Synthetic stress tests for the four-site proof."""
import numpy as np
from math import sqrt
r=sqrt(3)
h=2/r
c=4-3*sqrt(1.5)
x=np.array([[0.,1.],[1.,0.]])
z=np.diag([1.,-1.])
I=np.eye(2)
trine=[z,(-z+r*x)/2,(-z-r*x)/2]
basis=[I,z,x,z@x]
rng=np.random.default_rng(5294)
kron=np.kron
norm=np.linalg.norm
def ref(n):
    q=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    w,V=np.linalg.eigh(q+q.conj().T)
    return (V*np.where(w>=0,1.,-1.))@V.conj().T
def gap(b,a):
    return 4*np.eye(len(b[0])*len(a[0]))-sum(kron(v-b[(j+1)%3],a[j]) for j,v in enumerate(b))
def check(t):
    A=[ref(2) for _ in range(3)]
    C=[ref(2) for _ in range(3)]
    a=[(kron(i,I)+kron(I,j))/2 for i,j in zip(A,C)]
    b=[]
    for m in trine:
        W=ref(2)
        U=np.cos(t)*I+1j*np.sin(t)*W
        b.append(U@m@U.conj().T)
    X=(b[1]-b[2])/r
    Z=b[0]
    lifted=[I,Z,X,Z@X]
    Gs=gap(trine,a)
    assert np.linalg.eigvalsh(Gs).min()>=c-1e-12
    H=gap(b,a)
    assert np.linalg.eigvalsh(H).min()>=-1e-12
    K=np.linalg.inv(Gs)
    coeff=[np.einsum('ij,ikjl->kl',q.conj(),K.reshape(2,4,2,4))/2 for q in basis]
    assert all(norm(d,2)<=1/c+1e-12 for d in coeff)
    assert norm(sum(kron(q,d) for q,d in zip(basis,coeff))-K)<1e-11
    G=sum(kron(q,d) for q,d in zip(lifted,coeff))
    phi=np.array([1.,0.,0.,1.])/sqrt(2)
    U=ref(4)
    w=kron(I,U)@kron(phi,[1.,0.])
    # Matching partner with rotated purification. The external operators
    # used in H are independent of those in the matched-pair test.
    y=sum(np.trace((b[i]-b[(i+1)%3])@(trine[i]-trine[(i+1)%3])).real/(2*r)
          for i in range(3))
    d=3*r-y
    assert d>=-1e-11
    delta=sqrt(2*r*max(0,d))
    assert norm((H@G-np.eye(8))@w)<=360*delta/c+1.e-6
    for i in range(3):
        for q,p in zip(basis,lifted):
            target=trine[i]@q
            lift=sum(np.vdot(o,target)*m/2 for o,m in zip(basis,lifted))
            assert norm(kron(b[i]@p-lift,np.eye(4))@w)<=15*delta+1.e-6
def examples():
    for t in np.linspace(0,1,101):
        v=[np.array([sqrt(1-t),s*sqrt(t),0]) for s in (1,-1)]
        rho=sum(np.outer(u,u) for u in v)/2
        sigma=np.diag([0.,t,1-t])
        e=.5-.25*norm(kron(np.diag([1.,0.]),rho)-kron(I/2,sigma),'nuc')
        assert abs(e-t/4)<1e-11
        M=[kron(z,np.eye(3))]
        for u,m in zip(v,trine[1:]):
            P=np.outer(u,u)
            M.append(kron(-z,P)+kron(m,np.eye(3)-P))
        for u,sign in zip(v,([1,-1,-1],[1,1,-1])):
            w=kron([1.,0.],u)
            for B in [[w@m@w for m in M],[1,-1,-1]]:
                assert abs(np.dot(sign,B-np.roll(B,-1))-4)<1e-11
        score=sum(np.trace(m@kron(q,sigma)).real for m,q in zip(M,trine))*r/2
        assert abs((3*r-score)/4-4*r*e*e)<1e-11

if __name__=='__main__':
    for t in [0,1e-5,.0001,.01,.1,.5,1.]:
        for i in range(50):
            check(t)
    examples()
    print('350 four-site checks of trine gap, approximate substitution and transfer of the inverse.')
    print('101 explicit hidden-pair examples with site error t/4, total deficit sqrt(3) t^2/4.')
