"""Synthetic checks for R164. Python 3.12 and NumPy. No data input."""
from itertools import product
import numpy as np
from math import sqrt,pi,cos,sin,acos
rng=np.random.default_rng(164)
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
sigma=[X,Y,Z]
def tau(A):return np.trace(A)/len(A)
def norm(A):return np.linalg.norm(A)/sqrt(len(A))
def near(a,b):
    assert np.max(abs(np.asarray(a)-b))<2e-10,(a,b)
def comm(A,B):return A@B-B@A
def double(A,B):return comm(A,comm(A,B))
def unitary(H,t):
    e,v=np.linalg.eigh(H)
    return (v*np.exp(1j*t*e))@v.conj().T
def pulses(x,y,z):
    return (unitary(x,pi/2),unitary(y,pi/4),unitary((z-x)/sqrt(2),pi/2))
def result(a,b,c):
    return abs(tau(a@b@c))**2,abs(tau(c@b@a))**2
def hc(n):
    a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return (a+a.conj().T)/sqrt(2*n)
def check_mass():
    cases=noisy=0
    for n in range(1,10):
        for k in range(n+1):
            x,y,z=[np.kron(np.diag([1]*k+[-1]*(n-k)),p) for p in sigma]
            a,b,c=pulses(x,y,z)
            p,q=result(a,b,c)
            near((p,q),np.array([(k/n)**2,(1-k/n)**2]))
            j=-1j*x@y@z
            near(p-q,tau(j))
            m=np.zeros((n,n))
            for r in range(min(k,n-k)):m[r,r+k]=m[r+k,r]=r+1
            m=np.kron(m,I)
            near(1-np.linalg.matrix_rank(m)/(2*n),abs(p-q))
            near(norm(m@j+j@m),0)
            cases+=1
            for scale in (0,.01,.1,1):
                H=m+scale*hc(2*n)
                E=sum(norm(H@s+s@H) for s in (x,y,z))
                assert norm(H@j+j@H)<=E+1e-10
                for threshold in (.01,.1,.5):
                    f=np.mean(abs(np.linalg.eigvalsh(H))<threshold)
                    assert abs(p-q)<=f+E/(2*threshold)+1e-10
                    noisy+=1
    print(cases,'orientations and saturating mass examples.',noisy,'finite-resolution bounds.')
def check_reversal():
    changed=[unitary(Z+h,pi) for h in (X,Y,-X)]
    p,q=result(*changed)
    assert abs(p-.163829625)<1e-8 and abs(q-.742644107)<1e-8
    print('Counterexample with drift commuting only with the finished gates.')
    a,b,c=pulses(X,Y,Z)
    x,y,z=a,b,c
    for n in range(1,7):
        near(result(x,y,z),np.array([1,0]))
        x,y,z=[np.kron(t,s) for t,s in zip((x,y,z),(a,b,c))]
    for n in (2,3,4,5):
        for _ in range(80):
            a,b,c,u=[unitary(hc(n),1) for _ in range(4)]
            p,q=result(a,b,c)
            dist=lambda x:acos(min(1,sqrt(x)))
            e=[abs(tau(v@u@v@u.conj().T))**2 for v in (a,b,c)]
            assert abs(dist(p)-dist(q))<=sum(map(dist,e))+1e-10
    print('Full contrast on 1 to 6 aligned copies. 320 reversal inequalities.')
def test_pool(basis,t,k):
    d=len(basis)
    pairs=[(a,b) for i,a in enumerate(basis) for j,b in enumerate(basis) if i!=j]
    for i,a in enumerate(basis):
        for j,b in enumerate(basis[:i]):
            for y in [(a-b)/sqrt(2)]+[v for r,v in enumerate(basis) if r not in (i,j)]:
                pairs.append(((a+b)/sqrt(2),y))
    assert len(pairs)==(d-1)*d*(d+1)//2
    for i,a in enumerate(basis):
        for j,b in enumerate(basis):near(tau(a@b),int(i==j))
    def correlate(a,b,t):
        u=unitary(a,t)
        return tau(b@u@b@u.conj().T).real
    u,v=[np.mean([correlate(a,b,s) for a,b in pairs]) for s in (t,2*t)]
    if k is not None:
        assert all(t*np.ptp(np.linalg.eigvalsh(a))<=pi/2 for a,b in pairs)
        score=(1+v)/2-2*cos(t*sqrt(k))*u+cos(t*sqrt(k))**2
        err=np.mean([norm(double(a,b)-k*b)**2 for a,b in pairs])
        assert err <= (pi/t**2)**2*score+1e-8
    return (1+v)/2-u*u
def measures():
    g1,g2,g3,w=[np.kron(a,b) for a,b in ((X,I),(Y,I),(Z,X),(Z,Y))]
    L=-1j*g1@g2@g3
    for alpha in np.linspace(0,pi/3,17):
        c,s=cos(alpha),sin(alpha)
        x,y,z=[(c*np.eye(4)+s*L)@a for a in (g1,g2,g3)]
        f=tau(z@comm(x,y))/(2j)
        near(f,s*(3-2*s*s))
        assert abs(f)**2 <= 2*8*c*s/3+1e-10
        test_pool([x,y,z,w],.25,4)
        for theta in np.linspace(0,2*pi,33):
            u,v=cos(theta),sin(theta)
            h,r=u*x+v*w,-v*x+u*w
            err=[double(h,a)-4*a for a in (y,z,r)]
            for j,g in enumerate((g2,g3)):
                near(err[j],4*s*((2*c*c*u*u-v*v)*L@g+2*c*s*u*u*g-3*c*u*v*L@w@g1@g))
            near(err[2],4*s*(-u*s*w+v*L@g1))
            val=16*s*s*(4*c*c*u**4+5*c*c*u*u*v*v+v**4)
            near(np.array([[tau(a@b) for b in err] for a in err]),
                 np.diag([val,val,16*s*s*(u*u*s*s+v*v)]))
            if abs(alpha-pi/4)<1e-9:
                e=[double(h,a)-14*a/3 for a in (y,z,r)]
                val=100/9-4*u*u*(1-u*u)
                near(np.array([[tau(a@b) for b in e] for a in e]),np.diag([val,val,100/9-4*u*u]))
    print('561 four-direction frames. Mixed residuals and 17 pooled error bounds.')
    near(test_pool(sigma,.25,4),0)
    collective=[(np.kron(I,a)+np.kron(a,I))/sqrt(2) for a in sigma]
    near(test_pool(collective,.25,2),0)
    d=np.diag([(sqrt(3)+1)/2,(sqrt(3)-1)/2])
    impostor=[np.kron(d,a) for a in sigma]
    for t in [pi/sqrt(3),pi]:
        near(test_pool(impostor,t,None),0)
    assert test_pool(impostor,.25,4)>.001
    print('Single and collective rates recovered. Two aliased times pass, third rejects.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    check_mass()
    check_reversal()
    measures()
    print('PASS. Constructed finite matrices only.')
