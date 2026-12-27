"""R243. Response of the geometry to an axial collision.
Run python -B exchange.py. All comparisons use rational polynomials or
rational matrices. This is a test of the weak-gravity coefficient only.
"""
from itertools import product
import sympy as sp
from sympy import Matrix, Poly, Rational as Q, symbols

u, x, y = symbols("u x y")
# Taylor-expand directly in W (u,v columns), holding the area and
# traceless shear arbitrary. J and M use the inverse null metric.
n = 0
for i, j, l in product(range(1, 6), range(1, 4), range(1, 4)):
    A, D = Q(i, 3), Q(j, 2)
    a, c = Q(i+2, j+1), Q(l-2, i+1)
    E = Matrix([[a, c], [c, (1+c*c)/a]])
    assert E.det() == 1
    inv = Matrix([[0, 2/D], [2/D, 0]])
    W = Matrix([[i-2, -l], [j, l-1]])
    N = A*E
    P = Matrix([x, y])
    J = W*inv*P
    C = (P.T*inv*P)[0]
    R = W*inv*W.T
    m, t = (N*R).trace(), (N*R).det()
    # sqrt(det(I-e^2*N*R)) at e^2 and e^4
    b2, b4 = -m/2, (4*t-m*m)/8
    j2, j4 = (J.T*N*J)[0], (J.T*N*R*N*J)[0]
    Y2 = D*(C*b2+j2)/2
    Y4 = D*(C*b4+b2*j2+j4)/2
    U, V = [(W[:, k].T*E*W[:, k])[0] for k in (0, 1)]
    assert sp.expand(Y2-2*A*(U*y**2+V*x**2)/D) == 0
    assert -D*b4 == 2*A**2*U*V/D
    assert sp.expand(Y4).coeff(x, 1).coeff(y, 1) == 4*A**2*U*V/D**2
    n += 1
print(n, "area, lapse and shape checks of the quadratic and quartic rod terms.")

def poly(expr):
    return Poly(expr, u, domain=sp.QQ)

def integral(f):
    p = f.integrate()
    return p.eval(1)-p.eval(-1)

def primitive(f):
    p = f.integrate()
    return p-p.eval(-1)

# Exact pulse integrals on the null square [-1,1]^2. The two
# independent coordinates use the same polynomial symbol for quadrature.
# Integrals factor. The common factor 1/2 for dt dz is restored at the end.
even = poly((1-u**2)**6)
odd = poly(u*(1-u**2)**6)
rod = even
wave = rod.diff()**2
trial = [even, odd, even+odd*2, even*3-odd]
n = 0
for i, j, f, g in product([1, 2], [1, 3], trial, trial):
    U = (rod+odd*(i-1)).diff()**2
    V = (rod-odd*(j-1)).diff()**2
    # Area data per unit kappa. Keep arbitrary affine pieces.
    aU = -primitive(primitive(U))+poly(2+3*i*u)
    aV = -primitive(primitive(V))+poly(1-5*j*u)
    assert aU.diff().diff() == -U and aV.diff().diff() == -V
    u0, v0 = integral(U*f), integral(V*g)
    u1, v1 = integral(U*f.diff()), integral(V*g.diff())
    # Frozen matter exchange K_mix G K_mix after applying a retarded
    # double integral to the right-hand test. Coefficient of d^2.
    flat = -4*integral(U*f.diff())*integral(g.diff().diff()*primitive(V))
    assert flat == 4*u1*v1
    # Opposite calculation with the unrescaled field. The area evolution
    # gives a4_uv = kappa*t*UV. This line strips off b*kappa*t.
    direct = 2*integral(f.diff()*primitive(U))*integral(g.diff()*primitive(V))
    assert direct == 2*u0*v0
    # Signal exchange, with the two orderings of K_area and K_mix.
    # Coefficients of b*kappa*d include the minus sign of -K G K.
    first = 2*integral(U*f)*integral(g.diff().diff()*(aV-aV.eval(-1)))
    last = 2*integral(aU.diff()*f.diff())*integral(g.diff()*primitive(V))
    # Direct differentiation of the canonically rescaled mixed term.
    canonical = 2*(integral(U*f)*integral(g*aV.diff().diff())+
                   integral(f*aU.diff().diff())*integral(V*g))
    assert first == last == -2*u0*v0
    assert first+last == canonical
    n += 1
print(n, "exact packet comparisons of raw and canonically rescaled responses.")

# Independent control pulses. The values multiply the corresponding
# coefficient in the paper, in the dt dz measure.
for name, w in (("even", even), ("odd", odd)):
    I0, I1 = integral(wave*w)**2/2, integral(wave*w.diff())**2/2
    assert (I0 == 0) == (name == "odd")
    assert (I1 == 0) == (name == "even")
    print(name, "I0 =", I0, "I1 =", I1)

# Strip the common Fourier product UV. Differentiate the two effective
# signal kernels acting on exp(-i*p*u) and exp(-i*q*v). The intermediate
# line has inverse kinetic symbol -1/s. No inverse at a null momentum.
n = 0
for A, a, T, lam, p, q in product([Q(1), Q(3), Q(7)],
        [Q(1), Q(3, 2)], [Q(1), Q(2)], [Q(1, 2), Q(1, 3), Q(4, 5)],
        [Q(1, 5), Q(2), Q(7, 2)], [Q(9, 4), Q(1), Q(2, 9)]):
    H, B, s = a+T, 1-lam+lam*A, 4*p*q
    v = lam*A/B
    b, d, e, t = v/A, (1-v)/H, (1-v)/H**2, T/H**2
    # K_mix, K_area at each end. The two area insertions use aU/U=1/p^2,
    # aV/V=1/q^2 from the null constraints, per unit kappa.
    L0, R0 = 4*d*q*q, 4*d*p*p
    L1, R1 = -2*b*p*q/p**2, -2*b*p*q/q**2
    M0 = -e*s + L0*R0/s
    M1 = 2*b*t + (L1*R0+L0*R1)/s
    assert M0 == -s*v*(1-v)/H**2
    assert M1 == 2*b*(t-2*d)
    assert M1/M0 == 2*H/(A*s)*(2-T/(H*(1-v)))
    assert (M1 == 0) == (v == (1+a/H)/2)
    n += 1
print(n, "resolved frequency comparisons including the cancellation condition.")
for A in [Q(1), Q(3), Q(7)]:
    v = A/(1+A)
    correction = 2*v/A*(Q(1, 4)-(1-v))
    print("a = T = 1, lambda = 1/2, area", A, "speed squared", v,
          "coefficient per kappa", correction)
