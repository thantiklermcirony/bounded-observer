"""Witness.md. Python 3 and NumPy. Direct qubit matrices for k <= 7."""
from math import sqrt, cos, pi
import numpy as np

X = np.array([[0.,1.],[1.,0.]])
Y = np.array([[0.,-1j],[1j,0.]])
Z = np.diag([1.,-1.])
had = (X+Z)/sqrt(2)


def power(a,k):
    t = 1.
    for _ in range(k):
        t = np.kron(t,a)
    return t


def outer(x):
    return np.outer(x,x.conj())


def mean(rho,A):
    return (rho*A.T).sum().real


def td(a,b):
    return np.abs(np.linalg.eigvalsh(a-b)).sum()/2


def tv(a,b):
    return abs(a-b).sum()/2


def data(v,k):
    a,b = sqrt((1+v)/2), sqrt((1-v)/2)
    p,q = [power(np.array([a,s*b]),k) for s in (1,-1)]
    target = (outer(p)+outer(q))/2
    pair = np.array([b*b,0.,0.,-a*a])
    h = outer(np.array([0.,1.,-1.,0.]))/2+outer(pair)/(pair@pair)
    H = sum(np.kron(np.eye(2**i),np.kron(h,np.eye(2**(k-i-2)))) for i in range(k-1))
    levels = np.linalg.eigvalsh(H)
    gap = 1-2*v/(1+v*v)*cos(pi/k)
    assert max(abs(levels[:2]))<1.e-11 and abs(levels[2]-gap)<1.e-11
    assert max(np.linalg.norm(H@f) for f in (p,q))<1.e-11
    ops = [np.kron(o,np.eye(2**(k-1))) for o in (X,Y,Z)]
    ops += [np.kron(Y,power(Z,k-1)),power(Z,k)]
    W = power(had,k)
    def dist(rho):
        raw = np.diag(W@rho@W.T).real
        # Count positive X outcomes, the zero bits after the Hadamard.
        return np.bincount([k-bin(i).count("1") for i in range(2**k)],weights=raw)
    return p,q,target,H,gap,ops,dist


def scan(v,k):
    p,q,mix,H,gap,ops,dist = data(v,k)
    P,Q,M = [dist(r) for r in (outer(p),outer(q),mix)]
    B = dist(np.eye(2**k)/2**k)
    d,t = sqrt(1-v*v),v**k
    assert tv(P,Q)<=sqrt(k)*d+1.e-12 and tv(B,M)<=k*d*d+1.e-12
    for c in (.43-.29j,1j,1.,-1.,0.):
        f = p+c*q
        f = f/np.linalg.norm(f)
        rho = outer(f)
        x,y,z,j,r = [mean(rho,O) for O in ops]
        formula = M+x*(P-Q)/(2*d)+v*(z-v)*(B-M)/(d*d)
        assert tv(dist(rho),formula)<1.e-11
        exact = td(rho,mix)
        alt = .5*sqrt((1-t*t)*(x*x+j*j)/d**2+(r-t)**2)
        assert abs(exact-alt)<1.e-11
        assert abs(y-v**(k-1)*j)<1.e-11
        assert abs((1-t*t)*(z-v)-d*d*v**(k-1)*(r-t))<1.e-11
    # Coherent contamination by a direction orthogonal to the exact kernel.
    f = H[:,0]/np.linalg.norm(H[:,0])
    eps = 1.e-6
    rho = (outer(sqrt(1-eps)*p+sqrt(eps)*f)+outer(q))/2
    e = mean(rho,H)
    leak = sqrt(max(0,e)/gap)
    assert leak**2+1.e-13>=eps/2
    x,_,z,j,r = [mean(rho,O) for O in ops]
    Xb,Zb,Jb,Rb = [abs(val)+2*leak for val in (x,z-v,j,r-t)]
    full = leak+.5*sqrt(k*(Xb**2+Jb**2)+Rb**2)
    count = leak+sqrt(k)*Xb/2+k*v*Zb
    assert td(rho,mix)<=full and tv(dist(rho),M)<=count
    print(f"{v:5.2f}{k:3d} {gap:10.7f}  {td(rho,mix):10.7f} {full:10.7f}  {tv(dist(rho),M):10.7f} {count:10.7f}")


def counterfeit():
    k,v = 4,.8
    _,_,mix,H,_,ops,dist = data(v,k)
    cp = (1-v*v-2*(1-v)/3)*sqrt(6)/(2*sqrt(v*(1-v)))
    w = np.array([float(bin(i).count("1")==2) for i in range(16)])/sqrt(6)
    f = sqrt(1-v)*complex(cp,sqrt(1-cp*cp))*w
    f[0] = sqrt(v)
    state = outer(f)
    xx = np.kron(power(X,2),np.eye(4))
    print("\nFour sites. Identical one-site means and pair XX, different counts.")
    print("state        X        Y        Z        XX     XXXX    energy    TV")
    for name,s in (("target",mix),("other ",state)):
        vals = [mean(s,o) for o in ops[:3]+[xx,power(X,k),H]]+[tv(dist(s),dist(mix))]
        np.testing.assert_allclose(vals[:4],[0.,0.,v,1-v*v],atol=1.e-12)
        print(name+" "+" ".join(f"{0 if abs(x)<1.e-12 else x:8.5f}" for x in vals))
    assert abs(tv(dist(state),dist(mix))-.0352)<1.e-12
    assert abs(mean(state,H)-56/1025)<1.e-12


if __name__ == "__main__":
    print("Numerical spectra and coherent leakage. Full and count distances vs bounds.")
    print("    v  k    gap          trace      upper      count      upper")
    for v in (.6,.8,12/13):
        for k in (2,4,6,7):
            scan(v,k)
    counterfeit()
    print("\nEven coherent superposition, v=.8. Analytic beyond small blocks.")
    print(" k    local Z shift    parity shift   trace distance")
    for k in (4,16,64,128):
        v=.8
        print(f"{k:3d}   {(1-v*v)*v**(k-1)/(1+v**k):13.6g}   {1-v**k:12.8f}     {(1-v**k)/2:12.8f}")
    print("PASS pair kernels, gaps, reconstruction, count law, leakage bounds, counterexample.")
