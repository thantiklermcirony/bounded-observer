"""R68 local clock cuts. Run with Python 3, python-flint and NumPy.

The inequalities use Arb ball arithmetic. The small matrix tests are floating
point diagnostics only. No finite grid stands in for the continuum proof.
"""
from flint import arb as A, ctx
from math import comb
import numpy as np

ctx.prec = 192
one = A(1)
pi = A.pi()
n = 8192
h, k = one / 8, A(2)**39
width, window = A(2) / 25, A(29) / 100
g2, g1, dg2 = A(35) / 256, A(3) / 16, 5 * pi**2 / 4
lam, strength = pi / (2 * g2), pi / (2 * g1)
eta = A("1.32e-11")
assert 3 * (1 - (A(23) / 25).sqrt()) < A(".13")
assert A("4.37") - window > 4 and A("4.5") + window < A("4.9")
assert A(".07") * A("4.37") > window

def report(label, value):
    print(label, value.str(11))

def residual(c):
    b = 3 * pi / width
    m1, m2, m3 = (2 * window * c * (8*pi)**j for j in range(1, 4))
    d1 = b + m1
    d2 = d1**2 + m2
    d3 = d1**3 + 3*d1*m2 + m3
    return (3*d2 + 8*h*h + (d3 + 8*h*h*d1)/k)/k

print("Arb at 192 bits. Numerical constants in analytical bounds.")
report("curvature norm floor from mixed corner", lam + one/8)
report("largest support threshold used", window / A("4.37"))
report("guaranteed skew clearance in local ticks", A(".07")*A("4.37")-window)
angle = lam*(g2 - dg2*width**2/2)
assert 0 < angle < pi/2
floor = angle.sin() - 18*residual(lam+A(6)/8)
assert 0 < floor < 1 and floor**2 > A(".8079")
report("simultaneous transfer probability floor", floor**2)
report("no-gate residual per tick", residual(0))
for sites in (2, n):
    print("Translated comparison on", sites, "sites")
    d = 9*sites*residual(0)
    report("skew transfer probability ceiling", d**2)
    report("extra action floor from projected amplitude", floor - d)
    report("extra action floor from angle", floor.asin() - d)
    assert d**2 < (A("2e-12") if sites == 2 else A("3.2e-5"))
    assert floor.asin() - d > A("1.11")
    if sites == n:
        report("skew logical decision loss ceiling", (d+eta)**2)
        assert (d+eta)**2 < A("3.2e-5")
print("Spacelike plateau with instantaneous sum")
shift = A(6)/25
assert 0 < shift < one/4
offset = shift - width
u = pi*(1-2*offset)
a = (2*pi*offset).cos()
integrals = [u,u.sin()]
for j in range(2,5):
    integrals.append((u.sin()*u.cos()**(j-1)+(j-1)*integrals[j-2])/j)
correlation = sum(comb(4,j)*a**(4-j)*integrals[j] for j in range(5))/(32*pi)
assert 0 < correlation < g2
upper = (lam*correlation).sin()
report("overlap integral ceiling", correlation)
report("translated mean charge defect ceiling", upper**2)
for sites in (2,n):
    rms = upper + 9*sites*residual(lam+A(6)/8)
    report("true mean charge defect ceiling on %d sites" % sites, rms**2)
    report("correction action floor on %d sites" % sites, floor-rms)
    assert rms**2 < (A(".207") if sites == 2 else A(".242"))
    assert floor-rms > A(".407")
print("Two local contacts and a qutrit carrier")
report("contact strength", strength)
delivery = A("1.07")*(A("2.2")/A(".93")+one/4)
report("latest carrier arrival on B clock", delivery)
assert delivery < A("2.81")
eps = 18*residual(strength)
report("pair norm error ceiling", eps)
report("pair transfer or carrier reset failure ceiling", eps**2)
loss = (64*eps+eta)**2
report("logical decision loss ceiling", loss)
assert eps**2 < A("3.6e-11") and loss < A("1.46e-7")

print("Floating point diagnostics. Tolerance 1e-11.")
def expH(H,t):
    values, basis = np.linalg.eigh(H)
    return (basis * np.exp(-1j*t*values)) @ basis.conj().T

def close(x,y):
    assert np.linalg.norm(x-y) < 1e-11

def check_carrier():
    # Tensor order A, B, m. The input and target have a fixed carrier level.
    ket = np.eye(27)
    ix = lambda a,b,m: 9*a + 3*b + m
    J = np.zeros((27,27), complex)
    S = np.zeros_like(J)
    for b in range(3):
        v = ket[ix(1,b,1)]
        w = (ket[ix(0,b,2)] + ket[ix(2,b,0)]) / np.sqrt(2)
        J += 1j*(np.outer(w,v)-np.outer(v,w))
        for a in range(3):
            for m in range(3):
                S[ix(a,m,b),ix(a,b,m)] = 1
    v = ket[ix(1,1,1)]
    w = (ket[ix(0,2,1)] + ket[ix(2,0,1)]) / np.sqrt(2)
    U, W = expH(J,np.pi/2), expH(S,np.pi/2)
    close(W @ U @ v, -1j*w)
    assert np.linalg.norm(U @ W @ v + 1j*w) > 1
    for op,angles in [(J,(.17,.29,.17)),(S,(.31,.17,.17))]:
        D = np.diag([np.exp(1j*(a*angles[0]+b*angles[1]+m*angles[2]))
                     for a in range(3) for b in range(3) for m in range(3)])
        close(op @ D,D @ op)
    print("PASS carrier phase protection at each contact and required order")

def check_cuts():
    # Toy finite regulators only. Free A and B commute and [A-B,V] is nonzero.
    z, x, i = np.diag([1.,-1.]), np.array([[0,1],[1,0]]), np.eye(2)
    a, b, V = np.kron(z,i), np.kron(i,.61*z), np.kron(x,x)
    H = a+b+V
    def U(t,u):
        return expH(a-b,(t-u)/2) @ expH(H,(t+u)/2)
    def cut(t,u,v,w):
        return U(v,w) @ U(t,u).conj().T
    close(cut(1,0,1,1) @ U(1,0), expH(H,1))
    close(cut(0,1,1,1) @ U(0,1), expH(H,1))
    assert np.linalg.norm(expH(a+V/2,1) @ expH(b+V/2,1) - expH(H,1)) > .1
    print("PASS transported completion and discrepancy for constant half-split")
check_carrier()
check_cuts()
