"""R201: synthetic checks of the neutral threshold calculation, with no input files."""
import math
from itertools import product
import numpy as np
from numpy.polynomial.legendre import leggauss

rng = np.random.default_rng(201)
r = 0.65
C, S = math.cosh(r), math.sinh(r)
lower = 2 * (r**3 / (6*S))**3
# (C - A)(A - I)^2 applied to a scalar function
coef = [C, -2*C-1, C+2, -1]
def phi(b):
    return math.sinh((1+b)*r)/((1+b)*S)
def factor(b):
    if b == 1:
        return (2*r*math.cosh(2*r)-math.sinh(2*r))/(4*S) * (C-1)**2
    return (C-phi(b)) * (phi(b)-1)**2 / (1-b)
def h(q,b):
    return q*(1-np.log(q)) if b == 1 else q**b/(1-b)
def bracket(u,v):
    return u[...,0]*v[0]-u[...,1:]@v[1:]
def unit():
    z = rng.normal(size=3)
    return z / np.linalg.norm(z)
def future():
    u = rng.normal(size=3) * .45
    return np.r_[np.sqrt(1+u@u),u]
def P(U,b,n,c,shift):
    N = np.r_[1.,n]
    q = bracket(U,N)
    if b == 1:
        return shift + c*(q*U - math.log(q)*N)
    return shift + c*q**b*(U + b*N/((1-b)*q))

x,w = leggauss(24)
w = w/2
# Independent radial integrations at successively re-centered spheres
multipliers, weights = [np.ones(1)], [np.ones(1)]
for j in range(3):
    multipliers.append(np.outer(multipliers[-1], C-S*x).ravel())
    weights.append(np.outer(weights[-1], w).ravel())

params = [-.97, -.7, -.35, -.06, 0., .12, .35, .7, .91, 1.]
for b in np.linspace(-.999,1.,2001):
    assert factor(b) >= lower*b*b - 1e-14
for b in params:
    # Quadrature, including the logarithmic endpoint.
    for q in [.3, 1., 2.1]:
        raw = [np.sum(wj*h(q*m,b)) for wj,m in zip(weights,multipliers)]
        assert abs(np.dot(coef, raw)-factor(b)*q**b) < 1e-11
print("One radius %.2f, uniform lower coefficient %.8f, 2001 exponent checks."%(r,lower))

# Three-dimensional spherical average in a boosted tangent frame
theta = np.tile(np.arange(64)*(2*np.pi/64), len(x))
z = np.repeat(x,64)
d = np.sqrt(1-z*z)
directions = np.stack([d*np.cos(theta),d*np.sin(theta),z],axis=1)
sw = np.repeat(w,64)/64
k = 0
for b,t in product(params, repeat=2):
    U = future()
    u = U[1:]
    tangents = np.column_stack([directions@u, directions+np.outer(directions@u,u)/(U[0]+1)])
    points = C*U + S*tangents
    assert np.max(abs(bracket(points,U)-C)) < 1e-12
    raw = np.zeros(4)
    expected = bound = 0.
    total = np.zeros(4)
    components = []
    angular = np.zeros(len(points))
    for exponent in (b,t):
        n, c, shift = unit(), rng.uniform(.4,1.6), rng.normal(size=4)
        N = np.r_[1.,n]
        q = bracket(U,N)
        parts = P(U,exponent,n,c,shift)
        components.append((exponent,n,c,shift))
        total += parts
        expected += c*q**exponent*factor(exponent)
        bound += c*q**exponent*exponent**2
        for j,(wj,m) in enumerate(zip(weights,multipliers)):
            raw[j] += c*np.sum(wj*h(q*m,exponent)) + C**j*bracket(U,shift)
        angular += c*h(bracket(points,N),exponent)+bracket(points,shift)
    assert abs(raw[0]-bracket(U,total))<1e-11
    assert abs(np.dot(angular,sw)-raw[1])<1e-11
    assert abs(np.dot(raw,coef)-expected)<1e-10
    assert expected >= lower*bound-1e-14
    assert (expected==0 or abs(expected)<1e-14)==(b==t==0)
    # Vary the normals to construct two different physical momentum partitions.
    # The supporting inequality also permits any amount of unobserved radiation.
    for _ in range(10):
        trial = [P(future(),*pars) for pars in components]
        photon = rng.random()*np.r_[1.,unit()]
        assert bracket(U,trial[0]+trial[1]+photon-total) >= -1e-11
        k += 1
print("100 mixed pairs with unequal directions and offsets, %d supporting inequalities."%k)
print("Mixed b=+0.35 and -0.35, unit weights at rest, residual %.8f."%(factor(.35)+factor(-.35)))
print("Both b=0, arbitrary total offset, residual zero to 1e-10.")

# Cancellation outside the R200 family, preserving strict convexity and the cone
s = 1/40
def cost(v,sign):
    return np.sqrt(1-v@v) + sign*s*(1-v@v)*v[0]**3
def packet(v,sign):
    x, e = v[0],np.array([1.,0.,0.])
    p = v/np.sqrt(1-v@v)-sign*s*((1-v@v)*3*x*x*e-2*v*x**3)
    return np.r_[cost(v,sign)+p@v,p]
for _ in range(500):
    U,V = future(),future()
    v,z = U[1:]/U[0],V[1:]/V[0]
    total = np.zeros(4)
    for sign in (-1,1):
        A = packet(v,sign)
        total += A
        assert A[0] >= np.linalg.norm(A[1:])
        assert A[0]-A[1:]@z >= cost(z,sign)-1e-12
    assert np.max(abs(total-2*U)) < 1e-12
print("500 opposite smooth deformations outside R200 hide perfectly at the pair edge.")
print("Kinematic examples only. No spectral gap or physical locality was inferred.")
