"""One interaction form in the two-spin and four-spin sectors."""
import sympy as s

k,h,r=s.symbols('k gamma r',positive=True)
i=s.I
S=(k-i*h)/(k+i*h)
q=s.exp(-i*k*r)+S*s.exp(i*k*r)
assert s.simplify((q.diff(r)-h*q).subs(r,0))==0
assert s.simplify(S*s.conjugate(S))==1
v=s.sin(k*r)/(k*r)-s.cos(k*r)
assert s.simplify(-v.diff(r,2)+2*v/r**2-k**2*v)==0
assert s.limit(v/r**2,r,0)==k**2/3
print("PASS Robin singlet and regular triplet solutions; asymptotic triplet is -cos(kr)")
def P(n,a,b):
    p=s.eye(2**n)
    h1,h2=1<<(n-a),1<<(n-b)
    return p[:,[j^h1^h2 if bool(j&h1)!=bool(j&h2) else j for j in range(2**n)]]
def R(n,a,b,t):
    return (t*s.eye(2**n)-i*P(n,a,b))/(t-i)
def zero(X):
    assert X.applyfunc(s.cancel)==s.zeros(*X.shape)
sw=P(2,1,2)
U=(s.eye(4)+sw)/2+S*(s.eye(4)-sw)/2
zero(U-R(2,1,2,-k/h))
p=s.cancel(U[1,2]*s.conjugate(U[1,2]))
assert s.cancel(p-h*h/(k*k+h*h))==0
x,y=s.symbols('x y',positive=True)
L=R(3,1,2,-x)*R(3,1,3,-x-y)*R(3,2,3,-y)
RHS=R(3,2,3,-y)*R(3,1,3,-x-y)*R(3,1,2,-x)
zero(L-RHS)
print("PASS signed 4x4 R and full 8x8 order equality for additive k")
print("p(3 gamma / 2) =",p.subs(k,3*h/2),"p(3 gamma) =",p.subs(k,3*h))
# Conventional massive center-of-mass momentum scales as sinh(u/2).
# rapidity increment log 4, cosh(u/2)=5/4, sinh(u/2)=3/4.
assert s.Rational(3,4)*2==s.Rational(3,2)
assert 2*s.Rational(3,2)*s.Rational(5,4)==s.Rational(15,4)
assert p.subs(k,15*h/4)==s.Rational(16,241)
print("Equal adjacent calibration 4/13, doubled rapidity: additive target 1/10, momentum substitution 16/241")
# operator matching the integer convention
M=sum((a*(s.eye(16)+P(4,b,c)) for a,b,c in [(1,1,2),(2,1,3),(2,2,3),(1,3,4)]),s.zeros(16))
sing=(s.eye(4)[:,1]-s.eye(4)[:,2])/s.sqrt(2)
ss=s.kronecker_product(sing,sing)
E=s.eye(16)[:,[8,4,2,1]]
B=E*s.Matrix([0,0,1,-1])/s.sqrt(2)
Z=E*s.Matrix([1,1,-1,-1])/2
zero(M*ss-6*ss)
for sign in [-1,1]:
    nu=2*s.sqrt(2)+sign*s.Rational(1,2)
    zero(M*(B+sign*Z)-(nu**2-s.Rational(1,4))*(B+sign*Z))
spectrum=M.eigenvals()
assert sum(spectrum.values())==16 and min(spectrum)>s.Rational(3,4)
print("PASS six terms: spectrum (value, multiplicity)",sorted(spectrum.items(),key=lambda t:float(t[0])))
# Check the adjacent-edge lower bound and the disjoint-edge spectrum.
V=P(3,1,2)+P(3,1,3)
assert set(V.eigenvals())=={-1,1,2}
assert set((2*s.eye(16)+P(4,1,2)+P(4,3,4)).eigenvals())=={0,2,4}
for n in range(9):
    l=2*n+1
    assert l*(l+1)==2+6*n+4*n*n
    assert (-1)**(l+1)==1
print("PASS first nine odd-channel weights")
