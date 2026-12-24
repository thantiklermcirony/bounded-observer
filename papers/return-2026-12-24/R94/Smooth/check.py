"""Two analytic polynomial form factors with identical one-photon and total marginals."""
import sympy as s
import numpy as np
x,y,u=s.symbols('x y u')
t=2*(x+y-u)
v=4*x*y-t
H=t**4*v**4
P=s.diff(H,x,y)
D=s.expand(s.diff(P,x,2)-2*s.diff(P,x,y)+s.diff(P,y,2))
A=s.cancel(D/t**2)
assert s.denom(A)==1 and s.expand(A.xreplace({x:y,y:x})-A)==0
assert s.expand(D-t**2*A)==0
R=s.diff(H,x,2)-2*s.diff(H,x,y)+s.diff(H,y,2)
for g in [s.diff(R,x),s.diff(R,y),s.diff(P,x)-s.diff(P,y)]:
    assert s.denom(s.cancel(g/(v*t)))==1
g=s.diff(x*x*y*y,x,y)
assert s.diff(g,x,2)-2*s.diff(g,x,y)+s.diff(g,y,2)==-8
# compact equivalent form in invariants t, v. Use x+y and xy as symmetric generators.
a,b=s.symbols('a b')
Q,L,reps=s.symmetrize(A,x,y,formal=True)
assert L==0
B=s.factor(Q.subs({reps[0][0]:u+a/2,reps[1][0]:(b+a)/4}))
assert s.expand(B.subs({a:t,b:v})-A)==0
print('Reduced polynomial in a=t, b=v and u, total degree',s.Poly(B,a,b,u).total_degree())
print(B)
poly=s.lambdify((a,b,u),B,modules='numpy')
def weights(z):
    X,W=np.polynomial.legendre.leggauss(z)
    return (X+1)/2,W/2
def evaluate(m,z):
    U=(1-m*m)/2
    X,W=weights(z)
    E=U*X[:,None]
    width=2*E*(U-E)/(1-2*E)
    F=U-E+width*X
    T=2*(E+F-U)
    V=4*E*F-T
    ff=poly(T,V,U)
    J=U*W[:,None]*W*width
    N=np.sum(T**2*J)
    eps=np.sqrt(N/np.sum(T**2*ff**2*J))
    L=T**2*(1+eps*ff)**2
    R=T**2*(1-eps*ff)**2
    den=2*N
    marginal=(L-R)@W*width[:,0]
    assert U*np.max(np.abs(marginal))<2.e-8*den
    # Check 1D projection along E+F as independent strips.
    S=U+X[:,None]*(1-m-U)
    T2=2*(S-U)
    spread=np.sqrt(S*S-T2)
    r=(S-spread)/2+X*spread
    g=poly(T2,4*r*(S-r)-T2,U)
    assert (1-m-U)*np.max(abs((4*eps*T2**2*g)@W*spread[:,0]))<2.e-8*den
    assert max(abs((J*M).sum()/den-1) for M in (L,R))<2.e-10
    diff=(J*(L-R)*E**2*F**2).sum()/den
    pred=-32*eps*(J*T**4*V**4).sum()/den
    assert abs(diff-pred)<2.e-12 and diff<0
    # signed statistic, no absolute value quadrature needed
    hmax=np.max(abs(ff))
    rms=1/eps
    return (eps,diff,((J*L*E**2*F**2).sum()/den),rms/hmax)
for m in (.25,.40,.65,.8):
    lo=evaluate(m,72); hi=evaluate(m,112)
    assert np.allclose(lo[:3],hi[:3],rtol=1e-7,atol=1e-12)
    print('m/M=%.2f, eps %.7g, change <E^2 F^2> %+.7g, relative to plus moment %+.6f%%'%(m,hi[0],hi[1],100*hi[1]/hi[2]))
print('PASS polynomial identities and 736 pairs of numerical projections on 4 mass fractions.')
