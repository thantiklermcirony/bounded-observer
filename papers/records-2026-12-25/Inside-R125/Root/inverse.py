"""Exact phase derivatives. Requires SymPy. No parameter estimation from data."""
from sympy import symbols, sqrt, diff, simplify, exp, log, Rational as R
u,x,y,z,a,b,c,d,e=symbols("u x y z a b c d e",positive=True)
g,h,k=symbols('g h k',positive=True)
F=[sqrt(u),log(u),exp(u),c*sqrt(a*u+b)+d+e*u]
for f in F:
    s=f.subs(u,u+g*x+h*y+k*z)
    # Per-unit plateau duration I_1=I_2=I_3=I_4=1.
    def D(*args):
        return diff(s,*args).subs({x:0,y:0,z:0})
    first=simplify(D(x)*D(x,y,z)/(D(x,y)*D(x,z)))
    mixed=simplify(D(x,y)*D(x,x,y,y)/(D(x,x,y)*D(x,y,y)))
    print(f,first,mixed)
    assert simplify(first-diff(f,u)*diff(f,u,3)/diff(f,u,2)**2)==0
    assert simplify(mixed-diff(f,u,2)*diff(f,u,4)/diff(f,u,3)**2)==0
    if f==F[0]:assert (first,mixed)==(3,R(5,3))
    if f==F[-1]:assert mixed==R(5,3) and first!=3
from sympy import Function
s=Function('s',positive=True)(u)
Y=s**(-R(2,3))
assert simplify(diff(Y,u,2)+R(2,3)*Y*(diff(s,u)/s)**2*(s*diff(s,u,2)/diff(s,u)**2-R(5,3)))==0
spoof=(u-1)**5*(u-2)**5*(u-3)**5
assert all(diff(spoof,u,j).subs(u,i)==0 for i in (1,2,3) for j in range(5))
assert spoof.subs(u,R(3,2))!=0
print("Curvature identity and a three-setting impostor through fourth order passed.")
