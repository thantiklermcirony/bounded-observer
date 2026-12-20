"""Finite-density counterexample and a static susceptibility experiment.
Exact polynomial signs at the light cone. Complex linear algebra is a
separate floating-point check in rotated channel bases.
"""
import csv, math
import numpy as np
from fractions import Fraction as F
from oneport import hidden
from numpy.polynomial import Polynomial


def cutoff():
    # t=1/n=5+x. Coefficients in increasing x, using rational numbers.
    t=Polynomial(np.array([F(5),F(1)],dtype=object))
    a=F(7,50)
    b=3*F(1,50)*a*a
    N=(t+2)**2*F(4,5)+t**2*(a*a)
    K=t+(t+2)*(4*b)
    poly=(K*t*a)**2*N-((t+2)*((t+2)*N+t**2*(2*a*a))*b)**2
    assert all(isinstance(v,F) for v in poly.coef)
    signs=[1 if v>0 else -1 for v in poly.coef if v]
    print("Exact shifted coefficient signs",signs)
    assert signs[0]==1 and signs[-1]==-1 and sorted(signs,reverse=True)==signs
    lo,hi=F(125),F(160)
    def value(t):
        return sum(c*(t-5)**i for i,c in enumerate(poly.coef))
    assert value(lo)>0>value(hi)
    for _ in range(64):
        mid=(lo+hi)/2
        if value(mid)>0:lo=mid
        else:hi=mid
    print("Critical n bracket in 1e-12 units",10**12//hi,10**12//lo+1)

def point(n):
    # f=k mu^4 U^3; follow w=mu*U with fixed R,M.
    k,w,C=F(1,50),F(-7,50),F(4,5)
    m=1+2*n
    h=2*n/m
    u=w/m
    X=C+u*u
    beta=3*k*m*w*w/n
    alpha=u*h*beta
    det=h*(2*beta-1)
    T2=beta**2*(X+h*u*u)**2/(u*u*X)
    # u < 0 so trace is positive; with opposite signs right root < 1 iff 1+D>T
    cone=det<0 and 1+det>0 and (1+det)**2>T2
    assert alpha-u*h*beta==0 and k*m**4*u**3/m==k*w**3
    g=math.sqrt(float(X))
    L=np.array([[-float(alpha)/g,(1-float(beta))/g],
                [g*float(h-alpha/u),-g*float(beta/u)]])
    G=np.diag([float(h),1/float(X)])
    assert np.max(abs(G@L-L.T@G))<1e-12
    assert abs(np.linalg.det(L)-float(det))<1e-12
    assert abs(np.trace(L)**2-float(T2))<1e-8
    y=np.linalg.eigvals(L)
    assert cone==bool(min(y)<0<max(y) and max(abs(y))<1)
    return L,G,dict(n=str(n),U=float(u),beta=float(beta),F=str(k*w**3),
            left=min(y),right=max(y),opposite_subluminal=cone)


def micro(L,G,d,gen,extra=False):
    # G is in units of equilibrium enthalpy. Build a known realization
    # with two slow coordinates and d-2 fast coordinates, then rotate.
    S=np.sqrt(G)
    vals,O=np.linalg.eigh(S@L@np.linalg.inv(S))
    assert -1<vals[0]<0<vals[1]<1
    out=np.zeros((2,d),complex)
    out[:,:2]=np.linalg.solve(S,O[:,::-1])
    W=hidden(-vals[0],vals[1])
    Z=np.diag([1.,1.]+[-1.]*(d-2))
    V=np.zeros((d,d),complex)
    V[:3,:3]=W[1]-W[-1]
    if extra:
        # Give every extra mode beyond the third eigenvalue +1.
        # Redirect the tail of the first shift vector to index 3.
        # Its cross term now mixes the observed pair with a slow mode.
        Z[3:,3:]=np.eye(d-3)
        a,b=np.zeros(d),np.zeros(d)
        a[0],a[3]=math.sqrt(vals[1]),math.sqrt(1-vals[1])
        b[1],b[2]=math.sqrt(-vals[0]),math.sqrt(1+vals[0])
        V=Z@(np.outer(a,a)-np.outer(b,b))
    R=np.linalg.qr(gen.normal(size=(d,d))+1j*gen.normal(size=(d,d)))[0]
    A=out@R
    Z=R.conj().T@Z@R
    V=R.conj().T@V@R
    assert np.linalg.norm(A@Z-A)<1e-12
    covariance=A@A.conj().T
    Ghat=np.linalg.inv(covariance)
    # Same calibrated readouts as the projected response. Conditional
    # estimator of X uses h but never the generating velocity scale.
    h=G[0,0]
    X=covariance[1,1]/(h*covariance[0,0])
    assert abs(covariance[1,0])<1e-12
    assert abs(X-1/G[1,1])<1e-12
    # Cross-check the moving inversion at the test state's U, with B=1.
    u=-.14*(1-h)
    J=- (L[1,0]+u*h*L[1,1])/np.linalg.det(L)
    Xmotion=u*(L[1,0]+u*h*L[1,1])/(L[0,0]+u*h*L[0,1])
    assert abs(J*J-X)<1e-12 and abs(Xmotion-X)<1e-12
    J=A.conj().T@Ghat
    P=(Z+np.eye(d))/2
    assert np.linalg.norm(P@J-J)<1e-12
    if extra:
        assert np.linalg.norm((P-J@A)@V@J)>1e-6
    else:
        assert np.linalg.norm(P-J@A)<1e-12
    assert max(abs(np.linalg.eigvalsh(P@V@P)))<=1+1e-12
    assert np.linalg.norm(J.conj().T@J-G)<1e-12
    recovered=A@P@V@P@J
    return np.linalg.norm(recovered-L)


if __name__=="__main__":
    if not __debug__: raise RuntimeError("Enable assertions")
    cutoff()
    gen=np.random.default_rng(127)
    rows=[]
    errors=[]
    for den in [5,10,20,40,80,100,125,160,200,400,800,1000]:
        L,G,r=point(F(1,den))
        rows.append(r)
        print(r['n'],"speeds",format(r['left'],'.6f'),format(r['right'],'.6f'),
              "inside with opposite signs",r['opposite_subluminal'])
        if r["opposite_subluminal"]:
            for d in [3,5,11,23]:
                for _ in range(8):
                    errors.append(micro(L,G,d,gen))
                    if d>3:errors.append(micro(L,G,d,gen,True))
    assert rows[0]['opposite_subluminal'] and not rows[-1]['opposite_subluminal']
    assert max(errors)<1.e-11
    with open("energy.csv","w",newline="") as f:
        writer=csv.DictWriter(f,list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print("PASS ",len(errors),"rotated examples. Maximum matrix error",max(errors))
