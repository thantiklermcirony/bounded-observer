"""Axial matching, angular principal tests and rank limits."""
import sympy as s
import numpy as np
t,x,y,w,a,T,eta=s.symbols('t x y w a T eta',positive=True)
H=a+T
# determinant of material plus one occupied signal, other signal in vacuum
lag=-a*(2-t*x/H)/2-s.sqrt(T*((1-t*x/H)*(T-t*y)-eta*t*t*w*w/H))
d=s.diff(lag,t).subs(t,0)
dd=s.diff(lag,t,2).subs(t,0)/2
assert s.simplify(d-(x+y)/2)==0
assert s.simplify(s.diff(dd,x,y)+1/(4*H))==0
assert s.simplify(s.diff(dd,w,2)-eta/H)==0
# Direct vertex. Factor s/2 removed from each opposite-chirality contraction.
# Momentum legs (right in, left in, right out, left out).
from itertools import permutations
def contraction(i,j):
    return 0 if i%2==j%2 else (1 if (i<2)==(j<2) else -1)
def vertex(labels):
    v=0
    for i,j,k,l in permutations(range(4)):
        if ''.join(labels[m] for m in (i,j,k,l))=='rrss':
            v+=(-contraction(i,j)*contraction(k,l)+
                2*eta*contraction(i,k)*contraction(j,l))/(16*H)
    return s.factor(v)
assert s.simplify(vertex("rsrs")/2-eta/(4*H))==0
assert s.simplify(vertex("rssr")/2-(eta-1)/(8*H))==0
print("Mixed Taylor coefficients and ordered forward and exchange vertices agree.")
rng=np.random.default_rng(24101)
lor=np.diag([1.,-1.,-1.,-1.])
def principal(D,S,M0,k,z):
    # ordered spacetime components are time, two transverse directions, axis
    W=S@S.T
    K=M0-W*(D@lor@D.T)
    if np.linalg.eigvalsh(K).min()<.05:return None
    Z=D@lor@k
    B=z[:,None]*S
    Dstar=Z[:,None]*S
    N=np.linalg.solve(K,-B@Dstar.T-Dstar@B.T)
    l=k@lor@k
    return l*np.trace(np.linalg.solve(K,B@B.T))+.5*np.trace(N@N)-.25*np.trace(N)**2
def sign_tests():
    N=0
    for n in [2,3,4,7,10]:
        for _ in range(120):
            D=rng.normal(size=(n,4))*.21
            angles=rng.uniform(0,np.pi,n)
            S=np.stack([np.sin(angles),np.cos(angles)],axis=1)
            k=rng.normal(size=4)
            k[0]=np.linalg.norm(k[1:])
            z=rng.normal(size=n)
            for extra in [0.,.4]:
                q=principal(D,S,np.eye(n),k+np.array([extra,0,0,0]),z)
                if q is None:continue
                assert q>=-1.e-9
                if extra:assert q>0
                N+=1
    return N
print(sign_tests(),"tilted null and timelike principal forms in two internal directions passed.")
D=np.zeros((3,4))
D[:,0]=.25
bad=principal(D,np.eye(3),np.eye(3),np.array([1.,1.,0.,0.]),np.full(3,-15/8))
assert abs(bad+.75)<1e-12
print("Three orthogonal internal directions. Exact failure reproduced at",bad)
M0=np.diag([0.,0.,1.,1.])
for _ in range(250):
    E,Z=rng.uniform(.02,.94),rng.uniform(.01,4.)
    L=rng.uniform(.3,2,2)
    D=np.diag([L[0],L[1],np.sqrt(E),np.sqrt(Z)])[:,[2,0,1,3]]
    z=rng.normal(size=4)
    k=rng.normal(size=4)
    k[0]=0.
    def run(h):
        S=np.array([[1.,0.],[1.,0.],[np.sqrt(h),np.sqrt(1-h)],[np.sqrt(h),np.sqrt(1-h)]])
        return principal(D,S,M0,k,z)
    h=rng.random()
    q0,q1,qh=run(0.),run(1.),run(h)
    expected=-k[3]**2/(1+Z)*(np.sum((z[:2]/L)**2)+z[2]**2/(1-E)+z[3]**2/(1+Z))
    assert abs(q1-expected)<1e-8
    assert abs(qh-(1-h)*q0-h*q1)<1e-8 and qh<0
print("250 aligned spatial tests and partial projection identities passed.")
