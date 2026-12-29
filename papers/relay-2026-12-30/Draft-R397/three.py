"""Time independent three-level meter for both endpoints, no sampled source."""
from itertools import product
from math import pi, sqrt, cos
import numpy as np
from scipy.linalg import expm

I = np.eye(2)
X = np.array([[0.,1],[1,0]])
Z = np.diag([1.,-1.])
V = np.kron(Z,I)+np.kron(I,Z)
generators = [np.kron(X,I)+np.kron(Z,X)]
generators.extend(np.kron(X+u*Z,I)+np.kron(I,X+v*Z)
                  for u,v in product([1,-1], repeat=2))
b = sqrt(2)*pi
a = -cos(b)/(1-cos(b))
d = np.array([-b, 0., b])
weights = np.array([(1-a)/2,a,(1-a)/2])
meter = np.sqrt(weights)
blank = np.outer(meter,meter)


def defect(h, linked, T, shift=0., check=False):
    # Compress the full final effect onto the initial register state.
    t = T+shift
    stay = sum(w*expm(-1j*(t*h+z*(t/T)*V)) for w,z in zip(weights,d))
    even = stay.conj().T@stay
    miss = even if linked else np.eye(4)-even
    if check:
        joint = np.kron(h,np.eye(3)) + np.kron(V,np.diag(d))/T
        u = expm(-1j*t*joint)
        inject = np.kron(np.eye(4),meter[:,None])
        e = np.kron(np.eye(4),blank)
        direct = inject.conj().T @ u.conj().T @ e @ u @ inject
        assert np.linalg.norm(direct-even)<1.e-8
    return float(np.linalg.eigvalsh(miss)[-1])


def main():
    for x in [-1.,1.,0.,sqrt(2),-sqrt(2)]:
        phi = np.dot(weights,np.exp(-1j*d*x))
        assert abs(phi-int(abs(x)!=1))<1.e-12
    print("Qutrit weight on middle level %.10f. Norm of D %.10f"%(a,b))
    print("Worst input error. Separate columns ++ +- -+ --. Full 12D cross-check.")
    print("periods    T       link       ++         +-         -+         --         uniform bound")
    for k in [1,3,10,30,100,300,1000,3000,10000]:
        T = k*pi/sqrt(2)
        row = [defect(h,i==0,T,check=True) for i,h in enumerate(generators)]
        upper = min(1.,((2+sqrt(2))*b*b/T)**2)
        assert max(row)<upper+1.e-10
        print("%6d %9.3f  "%(k,T)+" ".join("%.4e"%v for v in row+[upper]))
    k = 1000
    T = k*pi/sqrt(2)
    window = .001*T
    grid = np.linspace(-window,window,51)
    rows = np.array([[defect(h,i==0,T,x) for x in grid]
                     for i,h in enumerate(generators)])
    # Bound amplitudes between grid points by the interaction norm.
    upper = (sqrt(rows.max())+2*b*window/50/T)**2
    proof = ((2+sqrt(2))*b*b/T+2*b*.001)**2
    assert upper<=proof
    print("1000 periods, relative read tolerance 0.001. Grid + interpolation %.8g"%upper)
    print("State-independent analytic window bound %.8g"%proof)
    print("Norm of interaction 2b/T %.7g"%(2*b/T))
    print("Clock drift on relative duration changes the mean phase, even for weak coupling.")
    fixed = max(defect(h,i==0,T,T*.25) for i,h in enumerate(generators))
    print("Late by 25 percent. Worst input error %.7f"%fixed)
    assert fixed>.2


if __name__=="__main__":
    main()
