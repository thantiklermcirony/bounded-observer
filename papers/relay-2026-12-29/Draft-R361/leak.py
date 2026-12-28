"""Synthetic check of projected Schmidt weights and the win bound. NumPy."""
from math import atan,asin,acos,sin,cos,sqrt,pi
import numpy as np

def fair(e):
    return .5+.25*sqrt(1+4*e*(1-e))

def cap(alpha,D,beta):
    p=1-D
    e=min(.5,sin(min(alpha,pi/4))**2/p)
    return cos(max(0,acos(sqrt(fair(e)))-asin(sqrt(D))-beta))**2

def add(alpha,D,beta):
    return fair(sin(min(alpha,pi/4))**2)+sqrt(D*(2-D))+beta

def least(fun,D,beta):
    target=(1+1/sqrt(2))/2
    lo,hi=0.,pi/4
    if fun(lo,D,beta)>=target:
        return lo
    for _ in range(65):
        t=(lo+hi)/2
        if fun(t,D,beta)<target:
            lo=t
        else:
            hi=t
    return lo

print("D, residual allowance, projection lower, additive lower (radians)")
for D,beta in [(0,0),(.0001,0),(.0001,.002),(.001,0),(.001,.01),(.01,0)]:
    print("%.5f %.5f %.7f %.7f"%(D,beta,least(cap,D,beta),least(add,D,beta)))
rng=np.random.default_rng(3612)
sv=lambda x:np.linalg.svd(x,compute_uv=False)[0]
norm=np.linalg.norm
def sample(n,m):
    x=rng.standard_normal((n,m))+1j*rng.standard_normal((n,m))
    return x/norm(x)

def involution(n):
    u=np.linalg.qr(sample(n,n))[0]
    return (u*rng.choice([1,-1],n))@u.conj().T

# Orthogonal setting labels ordered (plus, minus) in block coordinates.
H=np.array([[1,1],[1,-1]])/sqrt(2)
for n in [2,3,4]:
    for _ in range(120):
        t=rng.uniform(0,.75)
        u,v=sample(n,1),sample(1,n)
        leading=np.outer(u,v)
        orth=sample(n,n)
        orth-=leading*np.vdot(leading,orth)
        residual=sample(2*n,2*n)*rng.uniform(0,.18)
        residual[:n,:n]=cos(t)*leading+sin(t)*orth/norm(orth)
        M=residual/norm(residual)
        D=norm(M[n:,:])**2+norm(M[:,n:])**2
        P=M[:n,:n]
        assert norm(P)**2>=1-D-1e-12
        assert norm(P)**2-sv(P)**2<=1-sv(M)**2+1e-12
        alpha=acos(min(1.,sv(M)))
        J=np.kron(H,np.eye(n))
        T=J@M@J.T
        A,B=[involution(n) for _ in range(2)],[involution(n) for _ in range(2)]
        score=0
        for i in range(2):
            for j in range(2):
                block=T[n*i:n*(i+1),n*j:n*(j+1)]
                score+=(-1)**(i*j)*np.vdot(block,A[i]@block@B[j].T).real
        assert (1+score)/2<=cap(alpha,D,0)+1e-11
print("360 direct coherent matrix tests passed")
