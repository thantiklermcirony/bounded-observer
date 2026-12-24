"""Derive both orders in the full three-qubit space with arbitrary dephasing."""
import sympy as s
import itertools as it

x,z,h,k = s.symbols('x z h k',real=True)
I = s.eye(8)

def swap(a,b):
    m = s.zeros(8)
    for j,bits in enumerate(it.product([0,1], repeat=3)):
        t=list(bits)
        t[a],t[b]=t[b],t[a]
        m[4*t[0]+2*t[1]+t[2],j]=1
    return m

A,B,C=swap(0,1),swap(1,2),swap(0,2)
rho=(I-A)/4
effect=(I-C)/2
D=(1+x*x)**2*(1+z*z)
def step(t,v,P,r):
    # Unnormalized. Check the mixture and the explicit sign in the commutator.
    m=t*t*r+P*r*P+s.I*v*t*(r*P-P*r)
    u=t*I-s.I*P
    expected=((1+v)*u*r*u.H+(1-v)*u.H*r*u)/2
    assert (m-expected).applyfunc(s.expand)==s.zeros(8)
    return m.applyfunc(s.expand)

def num(ops):
    r=rho
    for P in ops:
        r=step(z,k,P,r) if P==C else step(x,h,P,r)
    assert s.expand(s.trace(r)-D)==0
    assert r.H==r
    return s.expand(s.trace(effect*r)-D/4)

l=num([A,C,B])
r=num([B,C,A])
assert s.expand(4*l-3*z*(z-2*h*k*x)*(1+x*x))==0
assert s.expand(4*r-3*x*(2*h*h*x*(1-z*z)+2*h*k*z*(x*x-1)+x*(z*z+2)))==0
w=2*x*x*(1-h*h)*(1+z*z)+4*x*x*h*h*(1-k*k)+(z-2*h*k*x)**2
assert s.expand(4*(l+r)-3*w)==0
assert s.expand(w.subs({h:1,k:1,z:2*x}))==0
print('PASS 8x8 density maps, both order probabilities and the nonnegative decomposition')
print('x  z  h  k    forward    reverse    mean    mean after gain 16/81')
for a,b,c,d in [(s.Rational(3,2),3,1,1),(s.Rational(3,2),3,0,0),(1,1,1,1),
                (1,1,s.Rational(1,2),1),(1,2,1,-1),(1,2,-1,-1)]:
    sub={x:a,z:b,h:c,k:d}
    L,R=[s.Rational(1,4)+(v/D).subs(sub) for v in [l,r]]
    avg=(L+R)/2
    assert (avg==s.Rational(1,4))==(b==2*a and c==d and abs(c)==1)
    print(a,b,c,d,'  ',L,R,avg,(avg-s.Rational(1,4))*16/81+s.Rational(1,4))
# Counterexample to independent steps. One common fair sign gives h=k=0 in pair tests.
for sign in [-1,1]:
    for v in [l,r]:
        assert s.expand(v.subs({h:sign,k:sign,z:2*x}))==0
print('PASS common random sign hides the loss of isolated pair coherence')
