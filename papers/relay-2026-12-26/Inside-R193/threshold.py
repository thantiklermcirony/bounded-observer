"""R193. Finite contact thresholds. Synthetic tests with an exact rational example."""
from fractions import Fraction as F
from math import isqrt, sqrt
import numpy as np


def bracket(x):
    n = 10**14
    k = isqrt((x*n*n)//1)
    lo,hi = F(k,n),F(k+1,n)
    assert lo*lo<=x<hi*hi
    return lo,hi


def click():
    C = F(4,3)
    L = F(17,18)
    gap = F(1,200)
    v = F(4,5)
    assert gap*bracket(1-v*v/C)[0] > F(36,10000)
    sA,sB = 2*v/(1+v*v),2*v/(1+v*v/C)
    p,r = F(80,9),F(90,13)
    EA,EB = F(82,9),F(111,13)
    assert EA**2==4+p*p and EB**2==9+C*r*r
    assert p/EA==sA and C*r/EB==sB
    q = (sB-sA)/L
    saving = (sB-sA)**2/(2*L)
    assert saving>F(588,100000)>gap
    surplus = EA+EB-bracket(4+(p+q)**2)[1]-bracket((3+gap)**2+C*(r-q)**2)[1]
    assert surplus>F(984,100000)
    t = F(19,20)
    extra = t*(p+r)+5*bracket(1-t*t)[0]+3*bracket(1-t*t/C)[0]-EA-EB
    assert extra>F(63,100)
    # The exact lower estimate pi > 3.14 suffices.
    phase = 4*F(314,100)*bracket(2*F(98,10000)/L)[0]/(L*(EA+EB)**2*(9+4*(EA+EB)**2)**2)
    assert phase>F(39,10**10)
    print("One command forbids the bit by >0.0036. Two allow it.")
    print(f"Trial saving bound {float(saving):.9f}, clicked surplus {float(surplus):.9f} (rounded).")
    print(f"Additional mediator excluded by {float(extra):.9f} or more (rounded).")
    print("Tree phase integral lower estimate exceeds 3.9e-9 times g^4.")


def limit(u,e1,e2):
    delta=(1+u*u)*(e1+e2)/u
    eta=e1*(2*u+e1)
    assert u*u>sqrt(6)*eta
    return sqrt(6)*(delta+eta)/(u*u-sqrt(6)*eta)


def cyclic_limit(u,e1,e2):
    c=sqrt(1-u*u)
    s=sqrt(3)*e1
    assert u>s
    d=(e2+sqrt(2*(1+c*c))*e1)/(u-sqrt(2)*e1)
    assert d<c
    f=sqrt(1+(1+c)**2)*d/(1-d)
    off=(1+c-d)*d/((c-d)*(1-d))
    return (f*(2*c+f)+2*off+s*(2*u+s))/(u-s)**2


def main():
    rng=np.random.default_rng(19312)
    I=np.eye(3)
    phi=(1+sqrt(5))/2
    N=np.array([np.roll([0.,1.,s*phi],j) for s in [1,-1] for j in range(3)])
    N/=np.linalg.norm(N,axis=1)[:,None]
    assert np.linalg.norm(N.T@N-2*I)<1e-12
    assert np.linalg.norm((N@N.T)**2-.2-.8*np.eye(6))<1e-12
    for _ in range(400):
        # Curvature bound with independent anisotropic dispersions.
        X,Y=rng.normal(size=(2,3,3))
        G,H=X.T@X+.1*I,Y.T@Y+.1*I
        p,r=rng.normal(size=(2,3))
        def energy(p,M,m):
            return sqrt(m*m+p@M@p)
        EA,EB=energy(p,G,2),energy(r,H,3)
        z=G@p/EA-H@r/EB
        M=G/2+H/3
        q=-np.linalg.solve(M,z)
        released=EA+EB-energy(p+q,G,2)-energy(r-q,H,3)
        assert released>=-q@z/2-1e-12
        # Reconstruct from six quadratic readings.
        D=X+X.T
        y=np.diag(N@D@N.T)
        reconstructed=(5*N.T@np.diag(y)@N-I*sum(y))/4
        assert np.linalg.norm(D-reconstructed)<1e-12
        assert np.linalg.norm(D,2)<=sqrt(6)*max(abs(y))+1e-12
        # Separate, perturbed velocities and anisotropic inverse forms.
        u=.8
        V=u*N
        W=V+.001*rng.normal(size=V.shape)
        K=I+.01*D
        b=np.diag(W@K@W.T)
        assert min(np.linalg.eigvalsh(K))>0 and max(b)<1
        e1=max(np.linalg.norm(V-W,axis=1))
        e2=max(np.linalg.norm(2*V/(1+u*u)-2*W/(1+b[:,None]),axis=1))
        assert np.linalg.norm(K-I,2)<=limit(u,e1,e2)
        # Independent check using the six-preparation cyclic protocol.
        W=u*I+.001*rng.normal(size=(3,3))
        e1=max(np.linalg.norm(W-u*I,axis=0))
        e2=0
        for j in range(3):
            i=(j-1)%3
            w,v=W[:,j],W[:,i]
            gamma=1/sqrt(1-w@K@w)
            x=w@K@v
            result=(v+(gamma+gamma**2*x/(1+gamma))*w)/(gamma*(1+x))
            e2=max(e2,np.linalg.norm(result-u*(sqrt(1-u**2)*I[:,i]+I[:,j])))
        assert np.linalg.norm(K-I,2)<=cyclic_limit(u,e1,e2)
    print("400 anisotropic trial bounds, reconstructions and perturbed command panels passed.")
    for allowance in [1e-4,1e-6,1e-8]:
        e=sqrt(2*17/18*allowance)
        print(f"Energy allowance {allowance:g}, velocity {e:.9f}, inverse form {limit(.8,e,e):.9f}.")
        print(f"Six-preparation cyclic bound {cyclic_limit(.8,e,e):.9f}.")
    assert 12*(1-.001)**10000<.00055
    click()


if __name__=='__main__':
    main()
