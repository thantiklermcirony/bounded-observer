"""R46 coherent three-call test and finite record-only comparison. NumPy."""
import numpy as np
from fractions import Fraction as F
from math import comb,pi,sqrt
from functools import reduce
rng=np.random.default_rng(46)
I=np.eye(2); Z=np.diag([1.,-1.]); X=I[::-1]
B=np.array([[1.,1.],[1.,-1.]])/sqrt(2)

def kron(*xs):
    return reduce(np.kron,xs)
def block(rows):
    n=sum(len(a) for a in rows)
    u=np.zeros((n,n),complex);start=0
    for a in rows:
        k=len(a);u[start:start+k,start:start+k]=a
        start+=k
    return u
def evolve(H,t):
    e,u=np.linalg.eigh(H)
    return (u*np.exp(2j*pi*t*e))@u.conj().T
def random_pair():
    angles=rng.uniform(-1,1,size=3)
    s=block([Z]*3+[np.diag([1.,1.])])
    t=block([x*Z+sqrt(1-x*x)*X for x in angles]+[Z])
    def rand():
        return rng.normal(size=s.shape)+1j*rng.normal(size=s.shape)
    u=np.linalg.qr(rand())[0]
    r=rand()
    return u@s@u.conj().T,u@t@u.conj().T,r/np.linalg.norm(r)
def case(s,t,r,scale,vis):
    # r is a coherent state of the hidden system and an inaccessible reference.
    i=np.eye(len(s));a=(s+t)/2;d=(s-t)/2
    j=(s@t-t@s)/2
    h=(kron(Z,I,a)+kron(I,Z,d))/2
    drive=h+(kron(X,I,i)-kron(I,X,i))/(2*sqrt(3))
    u=evolve(h,scale/2)
    z1=kron(X,I,i)
    pre=kron(B[:,0],B[:,0])[:,None]
    out=kron(B[:,1],B[:,1])[:,None]
    inp=kron(pre,r)
    last=kron(out.T,i)
    actual=np.linalg.norm(last@evolve(drive,scale*sqrt(3)/2)@inp)**2
    click=np.sin(pi*scale/2)**2
    analytic=click**3*np.linalg.norm(j@r)**2
    # Tag no flip and first-only flip by |0>, second-only by |v>.
    rr=kron(B,B,i)
    mid=(rr.T@u@inp).reshape(4,len(s),len(s))
    tags=np.array([[1,0],[vis,sqrt(1-vis*vis)],[1,0],[1,0]])
    joint=0
    for tag in tags.T:
        y=rr@(mid*tag[:,None,None]).reshape(-1,len(s))
        across=last@u@z1@y
        # Append independent fresh visible data, retaining the hidden memory.
        third=(rr.T@u@kron(pre,across)).reshape(4,len(s),len(s))
        joint+=np.linalg.norm(third[1:3])**2
    return max(abs(actual-analytic),abs(joint-actual*(1+vis)/2))

def check_bias():
    examples=0
    for n in range(1,15):
        for a,b in [(F(1,3),F(2,7)),(F(1,2),F(1,2)),(F(1,5),F(1,8)),(F(0),F(0))]:
            r=a+b
            exp=F(0)
            for k in range(n+1):
                for l in range(n+1-k):
                    prob=comb(n,k)*comb(n-k,l)*a**k*b**l*(1-r)**(n-k-l)
                    g=F(4*k*l*(k+l),n**3)
                    assert 0<=g<=1
                    exp+=prob*g
            expected=4*a*b*(n-1)*((n-2)*r+2)/n**2
            assert exp==expected
            assert abs(exp-4*a*b*r)<=F(1,n)
            examples+=1
    print(examples,'exact multinomial bias checks passed')
    for n in range(1,201):
        assert (1+F(1,n))**n < 3
        assert (1-F(1,15))**2>3*F(1,15)*(4+F(1,15))
if __name__=='__main__':
    if not __debug__:raise SystemExit('enable assertions')
    check_bias()
    worst=0
    for _ in range(24):
        s,t,r=random_pair()
        for scale in [0,.18,.5,1,1.9,2,rng.uniform(0,5)]:
            for vis in [-1.,0.,.3,1.]:
                worst=max(worst,case(s,t,r,scale,vis))
    print('672 retained-reference comparisons, maximum discrepancy %.5g'%worst)
    assert worst<1e-11
