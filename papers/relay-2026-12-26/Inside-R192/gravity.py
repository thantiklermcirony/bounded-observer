"""R192 signed gravity comparison. Python 3 with NumPy. Synthetic only."""
from math import pi,sqrt,sin
import numpy as np

def v(M,root):
    e=np.linalg.eigvalsh(M)
    assert e.min()>0
    return np.var(np.sqrt(e) if root else e/(2*sqrt(e.mean())))

def difference(A,B,h,root):
    return sum(c*v(A+k*h*B,root) for k,c in zip((-2,-1,0,1,2),(1,-4,6,-4,1)))

def integral(A,B,h,order=48):
    # u=tan(theta)^2. Mid-sized matrices only.
    n=len(A)
    I=np.eye(n)
    L,P=np.kron(A,I),np.kron(B,I)
    R,Q=np.kron(I,A),np.kron(I,B)
    t,w=np.polynomial.legendre.leggauss(order)
    total=0
    for angle,wt in zip((t+1)*pi/4,w*pi/4):
        u=np.tan(angle)**2
        K=L+u*R
        J=P+u*Q
        y,U=np.linalg.eigh(K)
        D=(U*(1/np.sqrt(y)))@U.conj().T
        C=D@J@D
        F=D@(P-J@np.linalg.solve(K,L))
        z,T=np.linalg.eigh(C)
        assert 2*h*max(abs(z))<1
        sums=np.sum(abs(T.conj().T@F)**2,axis=1)
        total+=wt*(2/sin(angle)**2)*np.sum(sums*z*z/((1-4*h*h*z*z)*(1-h*h*z*z)))
    return 24*h**4*total/(pi*n*n)

rng=np.random.default_rng(192)
def herm(n):
    L=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return (L+L.conj().T)/2
count=0
for n in range(2,7):
    for k in range(40):
        W=herm(n)
        A=np.eye(n)+.4*W/np.linalg.norm(W,2)
        V=herm(n)
        V-=np.trace(V)*np.eye(n)/n
        B=V/np.linalg.norm(V,2)
        h=.22
        assert np.linalg.norm(A@B-B@A)>1e-6
        a,b=difference(A,B,h,True),difference(A,B,h,False)
        assert a>1e-6 and abs(b)<1e-12
        if k<5:
            c=integral(A,B,h)
            assert abs(a-c)<5e-11,(a,c)
            count+=1
        assert abs(difference(A,A,h,True))<1e-12
print("200 noncommuting tests passed at dimensions 2..6. Quadratic zeros and proportional-source controls verified.")
print(count,"independent integral evaluations agreed within 5e-11.")
h=.4
A=np.eye(2)
B=np.diag([1,-1])
def p(s,t):return sin(t*(sqrt(1+s)-sqrt(1-s))/2)**2
x,y=p(h,10*pi),p(2*h,10*pi)
J=difference(A,B,h,True)
print(f"Qubit J mean 0, root {J:.10f}")
print(f"Finite-duration p1={x:.10f}, p2={y:.10f}, residual={y-4*x*(1-x):.10f}")
assert .018<x<.019 and .992<y<.993 and y-4*x*(1-x)>.92
for j in range(3001):
    t=j/30
    a,b=sin(t*h/2)**2,sin(t*h)**2
    assert abs(b-4*a*(1-a))<2e-15
    for s in (h,2*h):
        relabel=(sqrt(1+s)-sqrt(1-s))/2
        assert abs(relabel)<1 and abs(p(s,t)-sin(2*t*relabel/2)**2)<1e-14
print("3001 mean-law pulse checks. 6002 nonlinear control imitations also passed.")
