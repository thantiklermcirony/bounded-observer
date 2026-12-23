"""Exact dust metric check. Python 3 standard library only.

Signature -+++, Lambda = 0, 8 pi G = 1. Coordinates t,x,y,z.
Assume f is C^2, t > 0 and t+f > 0. Laurent polynomials in
u=t^(1/3), v=t+f, w=f'(x), k=f''(x) suffice for every component.
Terms are combined over the rational numbers, without sampling f.
"""
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


class Poly(dict):
    """Sparse Laurent polynomial. Keys are the four integer exponents."""
    def __add__(self, other):
        ans = Poly(self)
        for ex, c in other.items():
            ans[ex] = ans.get(ex, 0) + c
            if not ans[ex]:
                del ans[ex]
        return ans

    def __neg__(self):
        return Poly((ex, -c) for ex, c in self.items())

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        ans = Poly()
        for e, c in self.items():
            for p, d in other.items():
                ex = tuple(a+b for a, b in zip(e, p))
                ans = ans + Poly({ex: c*d})
        return ans

    def diff(self, i):
        ans = Poly()
        for (a,b,c,d), r in self.items():
            if i == 0:  # u_t = 1/(3u^2), v_t = 1
                ans = ans + mon(r*Q(a,3),a-3,b,c,d) + mon(r*b,a,b-1,c,d)
            if i == 1:  # v_x = w, w_x = k
                assert not d, "A third derivative of f would be needed"
                ans = ans + mon(r*b,a,b-1,c+1,d) + mon(r*c,a,b,c-1,d+1)
            # Every component is independent of y and z.
        return ans


def mon(r=1, a=0, b=0, c=0, d=0):
    return Poly({(a,b,c,d): Q(r)}) if r else Poly()


def total(terms):
    return sum(terms, Poly())


I, J = range(4), range(1,4)
zero, one, half, third = Poly(), mon(), mon(Q(1,2)), mon(Q(1,3))
t, v = mon(1,3), mon(1,0,1)
f = v-t
assert f.diff(0) == zero and f.diff(1) == mon(1,0,0,1)
assert f.diff(1).diff(1) == mon(1,0,0,0,1)
assert v.diff(1).diff(0) == v.diff(0).diff(1) == zero

# t^(4/3) (1+f/t)^2 = v^2/u^2. Inverse and volume use v>0.
diag = [-one, mon(1,-2,2), mon(1,4), mon(1,4)]
inv = [-one, mon(1,2,-2), mon(1,-4), mon(1,-4)]
vol = t*v
assert all(diag[i]*inv[i] == one for i in I)
assert vol*vol == -diag[0]*diag[1]*diag[2]*diag[3]


def metric(i,j):
    return diag[i] if i == j else zero


# Levi-Civita connection Gamma^i_jk. No assumed pattern of zero entries.
C = {(i,j,k): half*inv[i]*(metric(i,k).diff(j)+metric(i,j).diff(k)
                            -metric(j,k).diff(i)) for i,j,k in product(I,repeat=3)}
for i,j,k in product(I,repeat=3):
    assert C[i,j,k] == C[i,k,j]
    assert metric(j,k).diff(i) == diag[k]*C[k,i,j]+diag[j]*C[j,i,k]


def curvature(i,j,k,l,indices):
    """R^i_jkl, with derivative order +k then -l."""
    return (C[i,l,j].diff(k)-C[i,k,j].diff(l)
            + total(C[i,k,m]*C[m,l,j]-C[i,l,m]*C[m,k,j] for m in indices))


R = {(i,j,k,l): curvature(i,j,k,l,I) for i,j,k,l in product(I,repeat=4)}
ric = {(i,j): total(R[k,i,k,j] for k in I) for i,j in product(I,repeat=2)}
scalar = total(inv[i]*ric[i,i] for i in I)
G = {(i,j): ric[i,j]-half*metric(i,j)*scalar for i,j in product(I,repeat=2)}
rho = mon(Q(4,3),-3,-1)
assert scalar == rho
for i,j in product(I,repeat=2):
    assert G[i,j] == (rho if i == j == 0 else zero), (i,j,G[i,j])
# The spatial connection on each constant-t slice is the spatial part of C.
assert all(not curvature(i,j,k,l,J) for i,j,k,l in product(J,repeat=4))
print("PASS: all 256 Riemann components computed, all 16 Einstein entries checked.")
print("G_tt = Ricci scalar = 4/[3 t (t+f)]. All other G_ij = 0.")
print("All 81 intrinsic spatial Riemann components vanish.")

# Comoving dust u^i = delta^i_t. Check the four components of div G^{ij}.
upper = {(i,j): inv[i]*inv[j]*G[i,j] for i,j in product(I,repeat=2)}
for j in I:
    divergence = total(upper[i,j].diff(i) for i in I)
    divergence = divergence + total(C[i,i,k]*upper[k,j]+C[j,i,k]*upper[i,k]
                                    for i,k in product(I,repeat=2))
    assert divergence == zero
    assert C[j,0,0] == zero  # geodesic dust
assert rho*vol == mon(Q(4,3))
print("Conserved geodesic dust: div G = 0, rho sqrt(det spatial metric) = 4/3.")

# Spatial expansion tensor B^i_j = nabla_j u^i. H = theta/3.
expansion = {(i,j): C[i,j,0] for i,j in product(J,repeat=2)}
theta = total(expansion[i,i] for i in J)
H = third*theta
assert vol.diff(0) == theta*vol
assert rho.diff(0) + rho*theta == zero
s = f*mon(1,-3,-1)
assert H == third*(mon(2,-3)-s)
shear = {(i,j): expansion[i,j]-(H if i == j else zero) for i,j in product(J,repeat=2)}
for i,j in product(J,repeat=2):
    assert shear[i,j] == (third*s*mon(-2 if i == 1 else 1) if i == j else zero)
norm2 = total(shear[i,j]*shear[j,i] for i,j in product(J,repeat=2))
assert norm2 == mon(Q(2,3))*s*s
assert mon(3)*H*H == rho+half*norm2
assert theta.diff(0)+third*theta*theta+norm2+half*rho == zero
print("theta/3 = 2/(3t) - f/[3t(t+f)].")
print("Mixed shear = diag(-2,1,1) f/[3t(t+f)].")
print("sigma_ij sigma^ij = 2 f^2/[3 t^2 (t+f)^2]. Shear scalar is half this.")
print("Hamiltonian and Raychaudhuri equations pass for arbitrary C^2 f(x).")
