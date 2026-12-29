"""R397. Multiple frequencies, directed interruptions and exact failure cases."""
from blocks import I, X, Y, Z, near, generators
from itertools import combinations, product
from collections import Counter
from math import sqrt, pi, sin, cos
import numpy as np


def evolve(h,q,t):
    e,u=np.linalg.eigh(h)
    s=(u*np.exp(-1j*t*e))@u.conj().T
    return s.conj().T@q@s


def dephase(q,x):
    return (x+q@x@q)/2


def signed(q,x):
    return (q@x+x@q)/2


def maximum(support):
    return max(n for a,b in product(support,repeat=2)
               for k,n in Counter(i+j for i,j in product(a,b)).items() if k!=0)


def fail(h,q,S,expected,fn):
    d=len(h)
    e,u=np.linalg.eigh(h)
    near(h,h.conj().T)
    near(q@q,np.eye(d))
    near(q,q.conj().transpose(0,2,1))
    for i,a in enumerate(q):
        v=u.conj().T@a@u
        actual=[]
        for x in (e[:,None]-e)[abs(v)>1.e-8]:
            assert abs(x-round(x))<1.e-8
            actual.append(int(round(x)))
        assert set(actual)==set(S[i])
        for b in q[:i]:
            near(a@b,b@a)
            near((h@a-a@h)@b,b@(h@a-a@h))
    # Check irreducibility as nullity of simultaneous commutator equations.
    eye=np.eye(d)
    m=np.vstack([np.kron(eye,z)-np.kron(z.T,eye) for z in [h,*q]])
    assert np.linalg.matrix_rank(m,tol=1.e-8)==d*d-1
    assert maximum(S)==3
    for t in (.1,.7,2.,pi/2,pi):
        for k,a in enumerate(q):
            near(np.trace(a@evolve(h,a,t))/d,fn[k](t))
    a=q[0]
    b=evolve(h,a,pi/2)
    c=evolve(h,a,pi)
    near(c,-a)
    k=signed(a,b)
    outer=signed(a,dephase(b,c))
    near(outer,-k@k)
    value=np.trace(outer).real/d
    near(value,expected)
    print("d=%d max=3 interrupted outer product %.8f, opposite %.8f"%
          (d,value,(1-value)/2))


def failures():
    u=np.array([[.5,-.5,1/sqrt(2)],[.5,-.5,-1/sqrt(2)],[1/sqrt(2),1/sqrt(2),0.]])
    h=np.diag([0.,2.,4.,1.,3.,-1.])
    zero=np.zeros((3,3))
    q=np.array([np.block([[zero,u],[u.T,zero]])])
    fail(h,q,[[-3,-1,1,3]],-.5,[lambda t:(7*cos(t)+5*cos(3*t))/12])
    h=-np.kron(X,I)/2+(-np.kron(I,X)+np.kron(X,Z))/sqrt(2)
    q=np.array([np.kron(Z,I),np.kron(I,Z)])
    fail(h,q,[[-3,-1,1,3],[-2,0,2]],-1.,[lambda t:cos(t)**3,lambda t:cos(t)**2])


def model(m,orientation):
    j=(np.array([[0,1],[-1,0]]) if m==2 else
       np.array([[0,1,-1],[-1,0,1],[1,-1,0]])/sqrt(3))
    j=orientation*j
    def G(t):
        return ((4*cos(t)+cos(4*t))*np.eye(m)+(4*sin(t)-sin(4*t))*j)/5
    # g(t)=Re,Im of exp(i nu t) times columns, so G(t)=Re sum exp(i nu t) B*B.
    planes=[]
    for nu,c in [(1,.8*(np.eye(m)-1j*j)),(4,.2*(np.eye(m)+1j*j))]:
        e,u=np.linalg.eigh(c)
        b=(u[:,e>1.e-9]*np.sqrt(e[e>1.e-9])).conj().T
        near(b.conj().T@b,c)
        planes.extend((nu,row) for row in b)
    r=2*len(planes)
    w=generators(r+m,1 if m==2 else 0)
    h=.5j*sum(nu*w[2*k]@w[2*k+1] for k,(nu,row) in enumerate(planes))
    def signs(t):
        z=np.array([np.exp(1j*nu*t)*row for nu,row in planes])
        g=np.stack((z.real,z.imag),axis=1).reshape(r,m)
        q=np.einsum('ri,rab->iab',g,w[:r])
        for k in range(m-1):
            q[k]=1j*q[k]@w[r+k]
        return q
    q=signs(0.)
    eye=np.eye(len(h))
    near(q@q,eye)
    for i,a in enumerate(q):
        for b in q[:i]:
            near(a@b,b@a)
            near((h@a-a@h)@b,b@(h@a-a@h))
    for t in [.1,pi/3,pi/2,1.2,pi,2.1,2.6]:
        qt=evolve(h,q,t)
        near(qt,signs(t))
        for k in range(1,m+1):
            for ss in combinations(range(m),k):
                val=np.linalg.det(G(t)[np.ix_(ss,ss)])
                for choices in product([-1,1],repeat=k):
                    p=eye
                    a=eye
                    for i,c in zip(ss,choices):
                        p=p@((eye+c*q[i])/2)
                        a=a@(c*qt[i])
                    near(p@a@p,val*p)
    return h,q,G


def direction():
    assert maximum([[-4,-1,1,4]])==2
    for m in [2,3]:
        for s in [1,-1]:
            h,q,g=model(m,s)
            t=pi/2
            kernel=(np.eye(m)-g(t))/2
            if m==2:
                near(np.linalg.det(kernel),.32)
                print("d=%d direction %+d two labels, marginal .4 joint .32"%(len(h),s))
                continue
            a=pi/3
            b=evolve(h,q,a)
            c=evolve(h,q,2*a)
            end=evolve(h,q,3*a)[0]
            effect=sum(((-1)**(u+v))*signed(q[0],dephase(b[1],x) if u else x)
                       for v in [0,1] for x in [dephase(c[2],end) if v else end]
                       for u in [0,1])
            eye=np.eye(len(h))
            near(effect,s*.125*eye)
            six=signed(q[0],signed(q[1],signed(b[0],signed(b[2],c[1]@c[2]))))
            target=-.03 if s==1 else .12
            near(six,target*eye)
            print("d=%d direction %+d three labels, cycle %+.8f six signs %+.8f"%
                  (len(h),s,np.trace(effect).real/len(h),np.trace(six).real/len(h)))


if __name__=="__main__":
    failures()
    direction()
    print("Seven delays, all subset parities and first-answer projections matched.")
