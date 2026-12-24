"""Exact check of reset as an isometry, and its one-pair Heisenberg effect."""
from itertools import product
from sympy import I, Matrix, Rational as Q, diag, eye, symbols, kronecker_product as kron

P = Matrix([[1,0,0,0], [0,0,1,0], [0,1,0,0], [0,0,0,1]])
E = eye(4)
v = Matrix([0,1,-1,0])  # omit sqrt(2) until taking probability
S = v*v.T/2
Z = diag(1,-1)
x,y = symbols("x y", positive=True)


def eq(a, b):
    assert (a-b).expand() == 0, (a, b)


def mat(a, b):
    assert a.shape == b.shape
    for i,j in zip(a,b):
        eq(i,j)


def raw(t):
    return I*t*E + P


# A single touch cannot remove the whole initial Z polarization.
W = raw(x).H*kron(Z,eye(2))*raw(x)
mat(W[:2,:2]-W[2:,2:], 2*x**2*eye(2))
mat(raw(x).H*raw(x), (1+x*x)*E)
mat(raw(y)*raw(x), (1-x*y)*E+I*(x+y)*P)
mat(raw(1/x)*raw(x), (1+I*x)*(1+I/x)*P)

# Physical ordering A1 A2 B1 B2, then group the two exchange rails.
arrange = kron(eye(2), P, eye(2))
initial = kron(E,v)
desired = kron(v,E)
test = kron(S,E)


def rails(a, b):
    return arrange*kron(a,b)*arrange


def effect(U):
    iso = U*initial
    return iso.H*test*iso/2


V = raw(1)/(1+I)
U = rails(V,V)**2
mat(U*initial, desired)
mat(U.H*desired, initial)
mat(U.H*U, eye(16))
print("PASS one-touch obstruction, reciprocal angles, four-column reset isometry and inverse")

# All four R82 sign rivals. Matrix equality of the effect covers arbitrary input.
even = diag(1,0,0,1)
for a,b in product((1,-1), repeat=2):
    R = (P+I*diag(a,1,1,b))/(1+I)
    mat(R.H*R, E)
    mat(R*R,P*diag(a,1,1,b))
    mat(effect(rails(R,R)**2), E if a==b else even)
print("PASS matched signs always pass, opposite signs give the even-parity projector")

# Full independent sign mixture over the four crossings.
h,k = symbols("h k", real=True)
F = 0*E
for a,b,c,d in product((1,-1),repeat=4):
    def choice(s):
        return V if s==1 else V.conjugate()
    circuit = rails(choice(c),choice(d))*rails(choice(a),choice(b))
    weight = (1+h*a)*(1+h*b)*(1+k*c)*(1+k*d)/16
    F += weight*effect(circuit)
q = (1+h*k)/2
mat(F, q*(1+q)/2*E + (1-q)**2*S)
print("PASS exact reset effect from 16 sign histories")
c,d = Q(3,8), Q(1,4)
p,pp = Q(973,3380),Q(1101,13520)
marginal = c+d*p
both = c*c+2*c*d*p+d*d*pp
eq(both-marginal**2,(pp-p*p)/16)
print("R82 random-swap meters, fresh independent random swaps for reset")
print("single reset",marginal,"joint reset",both,"product estimate",marginal**2)
print("joint minus product",both-marginal**2)
print("Ideal algebraic predictions only. No experimental data.")
