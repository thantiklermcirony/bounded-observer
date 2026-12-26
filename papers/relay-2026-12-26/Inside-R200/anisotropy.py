"""R200. Hyperbolic records, elastic incidence and a preferred null direction."""
import numpy as np
from math import exp, log, cosh, sinh, tanh, sqrt

rng = np.random.default_rng(20260200)
N = np.array([1., 0., 0., 1.])
n = N[1:]
ex, ey, ez = np.eye(3)
J = np.diag([1., -1., -1., -1.])
def dot(u, v):
    return u @ J @ v

def point(r, e):
    return np.r_[cosh(r), sinh(r)*e]

def unit():
    a = rng.normal(size=3)
    return a/np.linalg.norm(a)

def shell(U, b):
    # c0 = 1. Additive constant chosen for a linear law when b != 1.
    q = dot(N,U)
    if b == 1:
        return q*U - log(q)*N
    return q**b*(U + b/(1-b)*N/q)

def mapped(U, scale, d):
    # Lorentz matrix in null coordinates, acting on a general four-vector.
    x, w, y = dot(N,U), U[1:3], U[0]+U[-1]
    X = scale*x
    W = w+x*d
    Y = (y+2*d@w+x*(d@d))/scale
    return np.r_[(Y+X)/2,W,(Y-X)/2]

def compare(A, B, tol=2.e-9):
    assert np.allclose(A, B, rtol=tol, atol=tol), (A,B)

def test_derivative(U,b):
    v = U[1:]/U[0]
    q = dot(N,U)
    a = U - N/q
    # Tangent orthonormal frame from a pure boost of rest.
    X = np.vstack([U[1:],np.eye(3)+np.outer(U[1:],U[1:])/(1+U[0])])
    compare(-X.T@J@X,np.eye(3))
    D = q**b*(X+b*np.outer(a, -a@J@X))
    h = 2.e-5
    fd = np.array([(shell(cosh(h)*U+sinh(h)*x,b)-shell(cosh(h)*U-sinh(h)*x,b))/(2*h)
                   for x in X.T]).T
    compare(fd,D,5.e-8)
    compare(D[0], v@D[1:])
    compare(np.linalg.eigvalsh(-X.T@J@D), sorted(q**b*np.array([1,1,1+b])))
    dv = (X[1:]-np.outer(v,X[0]))/U[0]
    Hess = dv@np.linalg.inv(D[1:])
    compare(Hess,Hess.T)
    assert np.linalg.eigvalsh(Hess).min()>0
    if b<1:
        P = shell(U,b)
        compare(dot(P,P),(1+b)/(1-b)*dot(N,P)**(2*b/(1+b)))

def pair(r,e,b):
    return shell(point(r,e),b)+shell(point(-r,e),b)

def step_asymmetry(e, b, l=.25, r=1.1):
    def p(t):
        return shell(point(t,e),b)[1:] @ e
    plus = p(r)-p(l)
    minus = p(-l)-p(-r)
    assert min(plus,minus)>0
    return (plus-minus)/(plus+minus)

bs = [-.79,-.36,-.04,0.,.05,.45,.91,1.]
for b in bs:
    for _ in range(80):
        U,V = (point(rng.uniform(0,1.6),unit()) for _ in range(2))
        test_derivative(U,b)
        # Choose a null scaling and shear taking U to exactly V.
        x = dot(N,U)
        scale = dot(N,V)/x
        d = (V[1:3]-U[1:3])/x
        L = np.array([mapped(E,scale,d) for E in np.eye(4)]).T
        compare(L.T@J@L,J)
        compare(L@U,V)
        W = point(rng.uniform(.1,1.5),unit())
        compare(dot(U,W),dot(V,L@W))
        shift = -log(scale)*N if b==1 else 0.
        compare(shell(L@W,b),scale**b*(L@shell(W,b))+shift)
        # Three tilted measurements of longitudinal momentum asymmetry.
        axes = np.linalg.qr(rng.normal(size=(3,3)))[0]
        asym = np.array([step_asymmetry(e,b) for e in axes])
        assert max(abs(asym))+1e-11 >= abs(b)*tanh(.25)/sqrt(3)
        assert np.all(asym*b*(axes@n) < 1.e-11)
        r = rng.uniform(.25,1.2)
        # Exact noncollinear collision, then its transitive image.
        a,c,h,k = (point(r,e) for e in (ex,-ex,ey,-ey))
        P = [shell(L@x,b) for x in (a,c,h,k)]
        compare(P[0]+P[1],P[2]+P[3])
        # Incidence fails on rotating a transverse pair into the preferred axis.
        gap = pair(r,ez,b)-pair(r,ex,b)
        compare(dot(N,gap),2*(cosh((1+b)*r)-cosh(r)**(1+b)))
        if b!=0:
            assert dot(N,gap)*b>0
        else:
            compare(gap,0.)
        lo,mid,hi = [pair(r,e,b) for e in axes]
        defect = max(np.linalg.norm(lo-mid),np.linalg.norm(mid-hi))
        if b==0:
            assert defect < 1.e-10
        else:
            assert defect > 1.e-8

print("640 transitive frame maps, record inner products and exact collision images passed.")
print("640 shell derivatives, gradient identities and positive Hessians checked.")
print("640 two-event tests on rotated axes and 1920 directed step tests passed.")
print("b       axial null-sum defect at rapidity 0.8    axial step asymmetry")
for b in bs:
    defect = dot(N,pair(.8,ez,b)-pair(.8,ex,b))
    print(f"{b:5.2f}   {defect:+.8f}                             {step_asymmetry(ez,b):+.8f}")
