"""Geometrical readout and a physically distinct pair of sources."""
from flint import arb as A, ctx
from fractions import Fraction as F
import numpy as np
from scipy.integrate import solve_ivp
ctx.prec=160
I=np.eye(3,dtype=int)
R=np.array([[1,2,2],[2,1,-2],[-2,2,-1]])
assert np.array_equal(R@R.T,9*I)
assert np.array_equal(R.T@R,9*I)
assert max(abs(R.ravel()))==2
for M,d in [(I,1),(R,3)]:
    stress=sum(np.outer(row,row) for row in M)
    assert np.array_equal(stress,d*d*I)
    smallest=[]
    for row in M:
        for i in range(1,4):
            if np.all(i*row%d==0):
                smallest.append(i)
                break
    assert smallest==[d]*3
print("Identical projector sums. First periods per direction 1,1,1 versus 3,3,3.")
e0=A(2).sqrt()+A(5).sqrt()
def reach(u):
    f,g=(1+u**4).sqrt(),(4+u**4).sqrt()
    return 2*A(3).sqrt()*(1/f+1/g)*(e0/(f+g)).sqrt()/A(20).sqrt()
# The positive integrand decreases on [0,1].
n=512
lower=sum(reach(A(i)/n) for i in range(1,n+1))/n
upper=lower+(reach(A(0))-reach(A(1)))/n
assert A('1.18')<lower<upper<A('1.19')
assert A(2).sqrt()-A('1.2')>A('0.2')
print("delta=20. Relative reach in periods enclosed by",lower.str(10),upper.str(10))
print("Miss distance to every nonzero lattice winding exceeds L/5 in rotated case.")
# Exact reconstruction on a skew basis.
p,q,r=np.array([[2,-1,3],[0,1,2],[1,0,0]],dtype=object)*F(1)
def cross(a,b):
    return np.array([a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3)])
w=cross(q,r)/p.dot(cross(q,r))
u=cross(r,p)/q.dot(cross(r,p))
v=cross(p,q)/r.dot(cross(p,q))
assert np.array_equal(np.array([p,q,r])@np.array([w,u,v]).T,I)
def tf(d,p):
    return np.outer(d,p)-p.dot(d)*F(1,3)*I
rng=np.random.default_rng(6802)
for _ in range(120):
    d,e=rng.integers(-30,30,(2,3)).astype(object)*F(1,7)
    T=tf(d,p)
    assert np.array_equal(T@w+(p@(T@w))*F(1,2)*w,d)
    T+=tf(e,q)
    tracepart=-r@(T@v)
    assert np.array_equal(T@w+tracepart*w,d)
    assert np.array_equal(T@u+tracepart*u,e)
    assert np.array_equal(tf(w,p)+tf(u,q)+tf(v,r),0*I)
print("120 rational one- and two-source reconstructions and full-rank null tests.")
# Independent non-diagonal Einstein integration. Two species of pairs.
ps=np.array([[.4,.5,-.2],[.2,-.25,.7]])
ns=np.array([.003,.002])
ms=np.array([[1.,1.7],[.8,2.]])
def parts(g):
    V=np.sqrt(np.linalg.det(g))
    raised=np.linalg.solve(g,ps.T).T
    energies=np.sqrt(ms**2+(raised*ps).sum(axis=1)[:,None])
    vel=raised*(1/energies).sum(axis=1)[:,None]
    stress=(vel.T*ns)@ps/V
    return V,ns@energies.sum(axis=1)/V,vel,stress
g0=np.array([[1.,.2,.1],[.2,1.2,-.15],[.1,-.15,1.1]])
K0=np.sqrt(parts(g0)[1]/3)*I
def rhs(t,y):
    g,K=y[:18].reshape(2,3,3)
    V,rho,vel,stress=parts(g)
    dK=stress+(rho-np.trace(stress))/2*I-np.trace(K)*K
    return np.r_[(2*g@K).ravel(),dK.ravel(),vel.ravel()]
o=solve_ivp(rhs,(0,13),np.r_[g0.ravel(),K0.ravel(),np.zeros(6)],method="DOP853",
            rtol=1e-12,atol=1e-14,t_eval=np.linspace(0,13,81))
assert o.success
dual=np.linalg.inv(np.vstack((ps,np.cross(*ps))))
for y in o.y.T:
    g,K=y[:18].reshape(2,3,3)
    V,rho,vel,stress=parts(g)
    assert np.linalg.norm(g-g.T)<1e-11
    assert abs(np.trace(K)**2-np.trace(K@K)-2*rho)<1e-12
    M=V*(K-np.trace(K)/3*I)
    scalar=-np.cross(*ps)@(M@dual[:,2])
    recovered=((M+scalar*I)@dual[:,:2]/ns).T
    assert np.linalg.norm(recovered-y[18:].reshape(2,3))<1e-9
print("81 non-diagonal metric slices. Recovered both relative displacement vectors within 1e-9.")
