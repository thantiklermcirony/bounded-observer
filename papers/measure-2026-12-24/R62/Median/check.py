"""Ricci from coordinate derivatives, with no frame assumed in the inverse."""
import sympy as s
import numpy as np
if not __debug__: raise RuntimeError("enable assertions")
x,y,z=s.symbols("x y z")
k,t,u,v=s.symbols("k t u v")
p=(x,y,z)
# w=1-k x²/2, dα=-2(t+u x+v y) w dx∧dy to first order.
w=1-k*x*x/2
b=-(2*t*x+u*x*x+2*v*x*y)
g=s.Matrix([[1,0,0],[0,w*w+b*b,b],[0,b,1]])
def d(f,i): return s.diff(f,p[i])
def at(f): return f.subs({x:0,y:0,z:0})
def L(i,j,h):
    return (d(g[i,h],j)+d(g[i,j],h)-d(g[j,h],i))/2
def G(i,j,h): return at(L(i,j,h))
def dG(i,j,h,k):
    return at(d(L(i,j,h),k))-sum(at(d(g[i,a],k))*G(a,j,h) for a in range(3))
def ric(i,j):
    return s.expand(sum(dG(r,i,j,r)-dG(r,r,i,j) +
        sum(G(r,r,a)*G(a,i,j)-G(r,j,a)*G(a,r,i) for a in range(3)) for r in range(3)))
M=s.Matrix(3,3,ric)
a=k-2*t*t
B=2*t*t
assert M==s.Matrix([[a,0,-v],[0,a,u],[-v,u,B]])
l=s.Symbol('ell')
assert s.expand(M.charpoly(l).as_expr()-(l-a)*((l-a)*(l-B)-u**2-v**2))==0
print('Arbitrary signed base curvature, twist and two gradients verified at the chart origin.')
print('Coordinate Ricci matrix and characteristic polynomial match the projected formula.')
# Two independent axes can give the same base in two charts.
c=s.Function('c')(x)
f=s.sqrt(1-c*c)
assert s.simplify(-s.diff(f,x,2)/f - (c*s.diff(c,x,2)/(1-c*c)+s.diff(c,x)**2/(1-c*c)**2))==0

# An unmarked, non-orthonormal chart and a fixed-seed noise stress test.
rng=np.random.default_rng(62)
for i in range(3000):
    K,T,U,V=rng.uniform(-3,3,4)
    if i%3==0: U=V=0.
    if i%6==0: K=4*T*T
    A=K-2*T*T
    R=np.array([[A,0,-V],[0,A,U],[-V,U,2*T*T]])
    P=np.eye(3)+rng.normal(size=(3,3))*.1
    Q=P.T@P
    C=np.linalg.inv(np.linalg.cholesky(Q))
    R=C@(P.T@R@P)@C.T
    lo,mid,hi=np.linalg.eigvalsh(R)
    assert abs(K-lo-hi)<1e-9 and abs(A-mid)<1e-9
    assert abs(hi+lo-mid-2*T*T)<1e-9
    assert abs((mid-lo)*(hi-mid)-U*U-V*V)<1e-9
    d=.001
    E=rng.normal(size=(3,3))
    E=E.T+E
    R+=d*E/np.linalg.norm(E,2)
    lo,mid,hi=np.linalg.eigvalsh(R)
    assert abs(lo+hi-K)<=2*d+1e-9
print('3000 changed measurement bases, including 500 triple eigenvalues, passed.')
print('All operator perturbations respected the 2-delta estimate.')
