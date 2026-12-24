"""R104. Exact symbolic identities and independent numerical initial sheet."""
import sympy as s
import numpy as np
c,y,t = s.symbols('c y t')
B = 1/(1-c)
f = y*(1-y)*(1-c*y)**2
beta = f.diff(y)
# t = sin^2(theta/2), t'^2=t(1-t), t''=(1-2t)/2
Y = B*t/(1+(B-1)*t)
Y2 = Y.diff(t,2)*t*(1-t)+Y.diff(t)*(1-2*t)/2
assert s.cancel(Y.diff(t)**2*t*(1-t)-B*f.subs(y,Y))==0
assert s.cancel(2*Y2/B-beta.subs(y,Y))==0
assert s.factor(1-beta.subs(y,1)) == s.expand(1+(1-c)**2)
assert s.expand(beta.subs(c,-s.Rational(1,2))) == 1-s.Rational(9,4)*y**2-y**3
print("Symbol derivatives, beta at peak, cancellation at c=-1/2: exact")
b,V,pv,Pi = s.symbols("b V pV Pi",positive=True)
M = s.Function("M")
H = V*(-3*b*pv**2/8+M(Pi/V))
assert H.diff(pv)/(3*V)==-b*pv/4
z = s.symbols("z")
assert s.simplify(-H.diff(V)+H/V-(Pi/V)*M(z).diff(z).subs(z,Pi/V))==0
print("Cell Hamilton equations: exact")
b0 = rho_c = 1.
eps = 0.01
x = np.arange(4096)*2*np.pi/4096
print("Smooth torus, b=rho_c=1, epsilon=0.01")
for q in (-s.Rational(1,3),s.Integer(0),s.Rational(1,3)):
    C = 4*q/(1+q)**2
    A = 1-beta.subs({c:C,y:1})
    assert A>1
    k = np.sqrt(6*(1-float(C)))
    L = np.pi/k
    def W(l):
        t = np.sin(k*l/2)**2
        return t/(1-float(C)*(1-t))
    ell = L+eps*np.sin(x)
    P = np.array([L+0*x,L+3*eps*np.sin(x),L+0*x])
    tf = ((P-ell)**2).sum(axis=0)
    np.testing.assert_allclose(tf,6*eps**2*np.sin(x)**2,atol=1e-15)
    p = np.sqrt(2*(W(ell)-tf))
    assert np.min(p)>1.4 and np.max(abs(tf-W(ell)+p*p/2))<1e-14
    # Unintegrated metric variation with N=1, M=2+sin(x)
    # gives A11 * M'' with A11=2(P11-ell)+2W'/3.
    dx=5e-5
    wp=(8*(W(ell+dx)-W(ell-dx))-(W(ell+2*dx)-W(ell-2*dx)))/(12*dx)
    j0 = np.mean(-(2*(L-ell)+2*wp/3)*np.sin(x))
    beta_values = s.lambdify(y,beta.subs(c,C),'numpy')(W(ell))
    j1 = 2*eps*np.mean((1-beta_values)*np.cos(x)**2)
    assert np.max(beta_values)<0 and j1>eps and abs(j0-j1)<2e-10
    print(f"q={str(q):>4s}  peak relative residual={str(A):>5s}  bracket/volume={j1:.8f} > {eps}")
print("PASS")
