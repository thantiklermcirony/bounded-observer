"""Closed 4-mode breaking tests. Slots 0,1 rods, 2,3 signals.
Entries of L are slopes in x=s/(4H) with S=I+i x L+... .
"""
import numpy as np
from itertools import permutations,product

def cross(L):
    return L.reshape(*L.shape[:-2],4,4,4,4).swapaxes(-1,-3).reshape(L.shape)
def partial(t,eta,nu=0.):
    out=np.zeros((16,16))
    for a,b in product(range(4),repeat=2):
        i=4*a+b
        out[i,i]=t if max(a,b)<2 else (1/t if min(a,b)>=2 else eta)
    e=np.array([[0.,1.],[-1.,0.]])
    for i,j,a,b in product(range(2),repeat=4):
        v=(-(1-eta)*(i==j)*(a==b)-nu*e[i,j]*e[a,b])/2
        for k,l in [(4*i+j,4*(2+a)+2+b),(4*i+2+b,4*(2+a)+j)]:
            out[k,l]=out[l,k]=v
    return out
def gram(x):
    return np.outer(x,x)

def lift(t,eta):
    # Positive completion before crossing. Each same-sector block is a
    # congruence by sqrt(t) or 1/sqrt(t).
    R=np.eye(4)[:2]
    S=np.eye(4)[2:]
    rr=sum(np.kron(x,x) for x in R)
    ss=sum(np.kron(x,x) for x in S)
    z=1-eta
    P=np.diag([t if max(i,j)<2 else (1/t if min(i,j)>=2 else eta)
               for i,j in product(range(4),repeat=2)])
    K=t*gram(rr)+gram(ss)/t
    P+=z*(K-cross(K)-np.outer(rr,ss)-np.outer(ss,rr))
    return P
def vertices(t,eta,nu):
    # Direct fourth derivative for H=1, s=1 via ordered incoming momenta.
    # Each monomial is the coefficient of (u.v)(w.z).
    C={}
    def add(a,b,c,d,coeff):
        C[(a,b,c,d)]=C.get((a,b,c,d),0.)+coeff
    for base,q in [(0,t),(2,1/t)]:
        i,j=base,base+1
        for a,b in product([i,j],repeat=2):add(a,a,b,b,q/8)
        add(i,i,j,j,-q/2)
        add(i,j,i,j,q/2)
    for i,a in product(range(2),[2,3]):
        add(i,i,a,a,-.25)
        add(i,a,i,a,eta/2)
    add(0,2,1,3,nu)
    add(0,3,1,2,-nu)
    def dot(i,j):return 0. if i%2==j%2 else (.5 if (i<2)==(j<2) else -.5)
    W=np.zeros((4,4,4,4))
    for index,value in C.items():
        for p in permutations(range(4)):
            legs=[0]*4
            for i in range(4):legs[p[i]]=index[i]
            W[tuple(legs)]+=2*value*dot(p[0],p[1])*dot(p[2],p[3])
    return W.reshape(16,16)
if __name__=="__main__":
    for t,eta,nu in product([.1,.5,.75],[0.,.02,.25,1/3,.6,.99,1.],[0.,.21,-.36]):
        L=partial(t,eta,nu)
        assert np.max(abs(L-cross(L)))<1e-12
        assert np.max(abs(vertices(t,eta,nu)-L))<1e-12
        Q=L@L
        assert abs(Q[0,5]-(1-eta)**2/2)<1.e-13
        assert abs(cross(Q)[0,5]+nu**2/2)<1.e-13
        if not nu:
            P=lift(t,eta)
            assert np.min(np.linalg.eigvalsh(P))>=t*eta-1.e-10
            assert np.max(abs(.5*(P+cross(P))-L))<1e-12
            assert (np.linalg.eigvalsh(L)[0]<-1.e-10)==(eta<1/3)
    print("63 independent four-point tensors, 16128 ordered entries, two-cut coefficients and 21 positive lifts passed.")
    rng=np.random.default_rng(242)
    for _ in range(100):
        K=rng.normal(size=(3,2,2))
        K=(K+K.swapaxes(-1,-2))/2
        A,B,C=K
        h=rng.uniform(-1,1)*np.array([[0.,1.],[-1.,0.]])
        J=np.stack([A+C,B+h,B-h,A-C])/2
        D=J.reshape(4,4)@J.reshape(4,4).T
        assert abs(4*(D[0,3]-D[1,2])-np.sum(A*A-C*C-B*B+h*h))<1.e-11
    print("100 anisotropic tensor identities passed.")
    print("eta     min L    min P   analytic logarithmic coefficient at nu=0")
    for eta in [0,.05,.2,1/3,.5,.8,1]:
        L=partial(.5,eta)
        P=lift(.5,eta)
        print("%6.3f %8.4f %8.4f %10.7f"%(eta,np.linalg.eigvalsh(L)[0]+0.,max(0.,np.linalg.eigvalsh(P)[0]),(1-eta)**2/(4*np.pi)))
