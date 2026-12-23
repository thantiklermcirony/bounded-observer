"""R61. Symbolic geometry, equal launch energy, recovery and false calibration."""
import sympy as s
from fractions import Fraction as Q
if not __debug__: raise RuntimeError("enable assertions")
C,K=s.symbols("C K",real=True)
u=(C,K)
w=s.Function('w',positive=True)(C,K)
g=s.diag(w**2,1)
def D(f,i): return s.diff(f,u[i])
def G(i,j,k):
    return s.simplify(sum(g.inv()[i,l]*(D(g[l,j],k)+D(g[l,k],j)-D(g[j,k],l))/2 for l in range(2)))
def R(i,j,k,l):
    return s.simplify(D(G(i,l,j),k)-D(G(i,k,j),l)+
         sum(G(i,k,m)*G(m,l,j)-G(i,l,m)*G(m,k,j) for m in range(2)))
Gauss=R(0,1,0,1)
assert s.simplify(Gauss+D(D(w,1),1)/w)==0
E=s.diag(1/w,1)
J=s.Matrix([[0,-1],[1,0]])
for i in range(2):
    Gamma=s.Matrix(2,2,lambda a,b:G(a,i,b))
    A=E.inv()*(D(E,i)+Gamma*E)
    assert (A+(D(w,1) if i==0 else 0)*J).applyfunc(s.simplify)==s.zeros(2)
print("Coordinate frame checked. Kappa = -w_KK/w and A = w_K dC.")
M=s.diag(-1,1,1)
Y=s.Matrix([s.cosh(K)*s.cosh(C),s.cosh(K)*s.sinh(C),s.sinh(K)])
assert s.trigsimp((Y.T*M*Y)[0])==-1
assert (Y.jacobian(u).T*M*Y.jacobian(u)).applyfunc(s.trigsimp)==s.diag(s.cosh(K)**2,1)
print("Hyperboloid pullback checked.")
t=s.Symbol("t",real=True)
for sign in (1,-1):
    F=s.Matrix([s.cos(t),sign*s.sin(t)])
    assert s.trigsimp(F.diff(t).dot(F.diff(t)))==1
radius=s.Symbol('r',positive=True)
assert s.diff(radius**3/18,radius,2).subs(radius,3)==1
print("Reference launch energy and spherical mean normalization agree.")
b,kap,z=s.symbols('b kap z',nonzero=True)
p=z*(1+kap*b)**2
n=z*(1-kap*b)**2
def residual(p,n,z): return (p+n)/(2*z)-1-((p-n)/(4*z))**2
assert s.simplify((p-n)/(4*b*z)-kap)==0 and s.simplify(residual(p,n,z))==0
beta=Q(5810348813,10**10)
for f,k in [(s.cosh(K),-1),(s.S.One,0),(s.cos(K),1)]:
    assert s.simplify(Gauss.subs(w,f).doit()-k)==0
    for scale in (Q(1),Q(1,10**40),Q(5823,117)):
        P,N=scale*(1+k*beta)**2,scale*(1-k*beta)**2
        assert (P-N)/(4*beta*scale)==k and residual(P,N,scale)==0
    print("kappa %+d  P/Z %.9f  N/Z %.9f"%(k,P/scale,N/scale))
# A common additive offset is not a multiplicative calibration.
offset=Q(1,100)
r=residual((1-beta)**2+offset,(1+beta)**2+offset,1+offset)
assert r>0
print("Unit hyperbolic model with a common +0.01 offset: residual %.8f, rejected"%r)
print("Symbolic and rational consequences of the limiting law, not empirical data.")
