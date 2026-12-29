"""R392. Four echo schedules and a free-energy stability test.
Exact binomial sums. All physics examples are synthetic.
"""
from fractions import Fraction as F
from itertools import product
from math import pi, sqrt, tanh, atanh, comb, cos, sin, log
import numpy as np

I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Z=np.diag([1.,-1.]).astype(complex)
Y=1j*X@Z
k=np.kron
P,Q=k(X,I),k(Z,I)
R,S=k(I,X),k(I,Z)
Y1,Y2=k(Y,I),k(I,Y)
U=np.eye(4)


def theory(g1,g2,beta):
    J=atanh(tanh(beta*g1)*tanh(beta*g2))/beta
    H=-g1*Y1-g2*Y2+J*(Y1@Y2)
    val,vec=np.linalg.eigh(H)
    w=np.exp(-beta*val)
    T=(vec*(4*w/sum(w)))@vec.conj().T
    lam=np.array([np.trace(T@j).real/4 for j in (Y1,Y2)])
    assert np.allclose(T,U+lam[0]*Y1+lam[1]*Y2,rtol=0,atol=2e-11)
    return J,H,lam,log(w.mean())


def phase(H,t):
    d,u=np.linalg.eigh(H)
    return (u*np.exp(1j*d*t))@u.conj().T


def drop(A,V):
    return (V+A@V@A)/2


def scores(H,a,b,first=P,other=Q,second=R):
    left=phase(H,-a)
    right=phase(H,b)
    L=left@first@left.conj().T
    B=right@first@right.conj().T
    m=np.array([[np.trace(L@drop(A,drop(second,B) if present else B)).real/4
                 for present in (False,True)] for A in (first,other)])
    return m,m[0,0]-m[0,1]-m[1,0]+m[1,1]


def branches(H,a,b):
    # Sum all joint branches using projectors rather than the echo identity.
    L=phase(H,-a)
    B=phase(H,-b)
    m=np.zeros((2,2))
    for i,A in enumerate((P,Q)):
        for j in range(2):
            total=0.
            for sign in product([-1,1],repeat=3+j):
                state=(U+sign[0]*P)/4
                state=L@state
                state=(U+sign[1]*A)@state/2
                if j:
                    state=(U+sign[2]*R)@state/2
                state=(U+sign[-1]*P)@B@state/2
                proba=np.linalg.norm(state)**2
                total+=proba
                m[i,j]+=sign[0]*sign[-1]*proba
            assert abs(total-1)<1e-11
    return m


def constants(beta,t,lam):
    width=sum(abs(lam))
    u=abs(t)/beta
    return sqrt((800*u*u+1024*u)/(1-width)),2*(1+width)*(3/lam[0]**2+1/lam[1]**2)


def gap(A,B,e):
    return (2*e/(sqrt(A*A+4*B*e)+A))**2


def tail(p):
    return sum(F(comb(1000,j)*p**j*(1000-p)**(1000-j),1000**1000)
               for j in range(560,1001))


def several():
    # Three-clock local rates, then independent matrix verification of
    # finite-time filtering for the third-order Hamiltonian coefficient.
    x=k(P,I)
    z=k(Q,I)
    x2=k(R,I)
    x3=k(U,X)
    y=k(Y1,I)
    y2=k(Y2,I)
    y3=k(U,Y)
    T=np.eye(8)+.21*y-.32*y2+.18*y3
    d,V=np.linalg.eigh(T)
    G=(V*(-np.log(d)))@V.conj().T
    labels=np.array(list(product([-1,1],repeat=2)))
    rates=np.arctanh(.21/(1-.32*labels[:,0]+.18*labels[:,1]))
    for t in (.003,.02,.17,1.):
        L=phase(G,-t)
        B=phase(G,t)
        A=L@x@L.conj().T
        M=B@x@B.conj().T
        def read(k):
            return (np.trace(A@(drop(x,k)-drop(z,k)))/8).real
        retained=M-drop(x2,M)
        f=np.exp(2j*t*rates)
        pair=abs(np.mean(f*labels[:,0]))**2
        triple=abs(np.mean(f*labels.prod(axis=1)))**2
        assert abs(read(retained)-pair-triple)<1e-12
        assert abs(read(drop(x3,retained))-pair)<1e-12
        assert abs(read(retained-drop(x3,retained))-triple)<1e-12
        coupling=abs(np.trace(G@y@y2@y3)/8)
        assert abs(sqrt(triple)/(2*t)-coupling)<=t*np.mean(rates*rates)+1e-12
    print("Three-site filters match at four delays. Third-order coefficient magnitude %.8f."%coupling)


def main():
    beta,g1,g2=1.,.7,-.9
    J,H,lam,C=theory(g1,g2,beta)
    t=pi/(4*abs(J))
    independent=-g1*Y1-g2*Y2
    A,B=constants(beta,t,lam)
    C0=log(np.cosh(beta*g1)*np.cosh(beta*g2))
    assert gap(A,B,1.)<C0-C
    print("g1=0.7 g2=-0.9 beta=1. J=%.9f t=%.8f" % (J,t))
    for label,G in (("optimum",H),("independent",independent)):
        m,W=scores(G,t,t)
        assert np.allclose(branches(G,t,t),m)
        print(label,"scores"," ".join("%+.7f"%x for x in m.ravel()),"W=%.6f"%abs(W))
    print("True independent excess %.8f. Bound for W=0 %.8g."%(C0-C,gap(A,B,1.)))
    # Local settings in both groups are identical after classical static
    # averaging of independent sign-shifted fields. The echo removes it.
    for a in (0.,.4,1.5,t):
        for op in ((P,P),(P,Q),(Q,P),(Q,Q),(R,R),(R,S),(S,R),(S,S)):
            def K(G):
                V=phase(G,a)
                return np.trace(op[0]@V@op[1]@V.conj().T).real/4
            mean=np.mean([K(independent+J*(s*Y1+r*Y2))
                          for s,r in product([-1,1],repeat=2)])
            assert abs(mean-K(H))<1e-12
    print("32 single-group correlations agree with a static mixture of local fields.")
    rng=np.random.default_rng(392)
    for _ in range(80):
        p,q,h=rng.uniform(-1.,1.,size=3)
        a,b=rng.uniform(0.,4.,size=2)
        G=-p*Y1-q*Y2+h*(Y1@Y2)
        m,W=scores(G,a,b)
        assert np.allclose(m,branches(G,a,b))
        assert abs(W-cos(2*p*(a-b))*sin(2*h*a)*sin(2*h*b))<1e-12
        assert np.allclose(scores(-G.conj(),a,b)[0],m)
        assert abs(scores(G-h*(Y1@Y2),a,b)[1])<1e-12
    print("80 unequal-delay branch sums, signs, and independent controls agree.")
    # Nonorthogonal probes, nuisance fields, and actual slopes held fixed.
    for eps in (1e-5,.01,.2):
        for _ in range(30):
            x,z=eps*rng.uniform(-1.,1.,size=2)
            q,s=cos(x)*Q+sin(x)*P,cos(z)*S+sin(z)*R
            G=H-g1*(1/cos(x)-1)*Y1-g2*(1/cos(z)-1)*Y2
            G+=eps*(rng.normal()*P+rng.normal()*(P@S))
            for j,g in ((.5j*(P@q-q@P),g1),(.5j*(R@s-s@R),g2)):
                assert abs(-np.trace(G@j).real/4-g)<1e-12
            _,W=scores(G,t,t,P,q,R)
            d=log(np.exp(-beta*np.linalg.eigvalsh(G)).mean())-C
            assert d+1e-12>=gap(A,B,abs(W-1))
    print("90 slope-preserving perturbations satisfy the stability inequality.")
    assert F(98,100)**2*F(995,1000)/8+F(49,100)>F(609,1000)
    x,y=tail(510),1-tail(609)
    assert x<F(86,100000) and y<F(72,100000)
    print("N=1000, trigger at 560. Exact tails displayed as %.10f %.10f."%(x,y))


if __name__=="__main__":
    main()
    several()
