"""R225. Exact rectangle and error checks, two-pulse work and a noise control."""
from itertools import product
from fractions import Fraction as Q
from math import sqrt, exp
import numpy as np

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def matrix(x,z,p,q):
    return (dot(p,x),dot(p,z),dot(q,x),dot(q,z))

def rectangle():
    # Drop positive normalizations throughout this enumeration.
    p,q,x,z=(1,1,1,4),(1,4,1,1),(1,1,1,-3),(-3,1,1,1)
    assert matrix(x,z,p,q)==(-9,3,3,3)
    print("Product four readings before scale:",*matrix(x,z,p,q))
    # Independent perturbations for one pairing, even allowing inconsistent
    # reconstructions of the same component in two different pairings.
    for r in (Q(3,20),Q(9,50)):
        limits=[]
        for a,b in product((p,q),(x,z)):
            values=[sum(ai*bi*(1+r*si)*(1+r*ti)
                        for ai,bi,si,ti in zip(a,b,U,W))
                        for U in product((-1,1), repeat=4)
                        for W in product((-1,1), repeat=4)]
            limits.append(min(values) if dot(a,b)>0 else -max(values))
        print(f"At {float(r):.2f} error smallest certified margin {float(min(limits)):.6f}")
        assert (min(limits)>0)==(r==Q(3,20))
    print(f"Supremum of the guaranteed sign radius {(sqrt(2)-1)/(sqrt(2)+1):.9f}")
    # The 2D caution, using tangents to three unoriented lines and their normals.
    xs=[(1,0),(0,1),(1,1)]
    ps=[(-b,a) for a,b in xs]
    for x,z,p,q in product(xs,xs,ps,ps):
        a,b,c,d=matrix(x,z,p,q)
        assert a*b*c*d>=0
    assert np.prod([dot(p,x) for p in ps for x in xs if dot(p,x)])<0
    print("Three-line example passes every rectangle, fails the signed six-cycle.")

def work():
    # Standard Gaussian quadrature in log y_4 after conditioning the other coordinates.
    s=.5
    t=.5
    a=.25
    def c(n):
        u,w=np.polynomial.hermite.hermgauss(n)
        z=s*sqrt(1.5)*u
        integrand=(np.exp(-z/3+s*s/3)-np.exp(z))*np.cos(t*np.exp(z))
        return 3*a*np.dot(w,integrand)/sqrt(np.pi)
    lead=3*a*t*t/2*(exp(27*s*s/8)-exp(11*s*s/8))
    remainder=3*a*t**4/24*(exp(75*s*s/8)+exp(43*s*s/8))
    assert lead>remainder
    coeff=c(160)
    assert abs(coeff-c(96))<2.e-11 and abs(coeff-lead)<remainder
    print(f"Pulse off-diagonal {coeff:.9f}, analytic interval [{lead-remainder:.9f}, {lead+remainder:.9f}]")
    print(f"Plus and minus drive coefficients {2*coeff:.9f} and {-2*coeff:.9f}")
    assert 3*a**4<=1/25
    # Independent 3D log coordinates. Read c from two real response values.
    step=.05
    eta=.001
    u,w=np.polynomial.hermite.hermgauss(44)
    g=np.stack(np.meshgrid(u,u,u,indexing="ij"),axis=-1).reshape(-1,3)
    W=np.einsum("i,j,k->ijk",w,w,w).ravel()/np.pi**1.5
    axes=np.array([[1.,1.,1.],[1.,-1.,-1.],[-1.,1.,-1.],[-1.,-1.,1.]])
    y=np.exp(s*np.sqrt(.5)*g@axes.T)
    assert np.max(abs(np.prod(y,axis=1)-1))<2.e-12
    slope=a*(y[:,0]+y[:,1]+y[:,2]-3*y[:,3])
    def imag_response(offset):
        return 2*W@np.sin(t*y[:,3]+offset*slope)
    fd=(imag_response(step)-imag_response(-step))/(4*step)
    third=2*(6*a)**3*exp(27*s*s/8)
    err=eta/(2*step)+third*step**2/12
    assert abs(fd-coeff)<third*step**2/12 and 2*err<lead-remainder
    print(f"Response difference estimate {fd:.9f}, entry error budget {err:.9f}")
    # A massless relativistic control and a faster receiver.
    fast=(1,3,0)
    off=(1,0,3)
    p,q=(1,-1,0),(1,1,0)
    assert matrix(fast,off,p,q)==(-2,1,4,1)
    print("Mixed cones, relative speed 3:",*matrix(fast,off,p,q))
    for v in (Q(1,3),Q(1)):
        assert min(matrix((1,v,0),(1,0,v),p,q))>=0

if __name__=='__main__':
    rectangle()
    work()
