"""Dimension thresholds, coherent filter and a weakly coupled cyclic example.
Python 3.11 and NumPy, no hardware or downloaded data. Run with assertions.
"""
from fractions import Fraction as Q
from math import ceil, log
import numpy as np

def expansion(n, r, cheb):
    """T_n((z+1-r)/r) in T_j(z), or T_n(2x/r-1) in x^j."""
    a = [Q(1)] + [Q(0)] * n
    b = [Q(0)] * (n+1)
    b[0], b[1] = ((1-r)/r, 1/r) if cheb else (Q(-1), 2/r)
    for k in range(1, n):
        c = [2*((1-r)/r if cheb else -1)*y-x for x,y in zip(a,b)]
        for j in range(k+1):
            if cheb:
                c[j+1] += b[j]/r
                c[abs(j-1)] += b[j]/r
            else:
                c[j+1] += 4*b[j]/r
        a,b = b,c
    return [v/sum(b) for v in b],1/sum(b)

def t(n,z):
    a,b = Q(1),z
    for _ in range(n):
        a,b = b,2*z*b-a
    return a

def exact():
    tests = 0
    for r in (Q(1,4), Q(2,3), Q(7,8), Q(99,100), Q(999,1000)):
        for n in range(1,25):
            c,eta = expansion(n,r,True)
            d,z = expansion(n,r,False)
            assert z == eta == 1/t(n,2/r-1) and min(c) >= 0
            for x in (Q(0), Q(1,7), r/2, r, Q(1)):
                s = t(n,2*x/r-1)*eta
                assert s == sum(y*t(i,2*x-1) for i,y in enumerate(c))
                assert s == sum(y*x**i for i,y in enumerate(d))
                tests += 1
    print("Exact rational polynomial identities",tests)
    mu2 = [(Q(1,2),Q(1)),(Q(1,2),Q(1,3))]
    mu3 = [(Q(1,3),Q(1)),(Q(1,2),Q(2,3)),(Q(1,6),Q(0))]
    def moments(mu):
        return [sum(w*x**j for w,x in mu) for j in range(4)]
    assert moments(mu2)[:3] == moments(mu3)[:3]
    assert moments(mu2)[3] != moments(mu3)[3]
    assert t(2,2/Q(2,3)-1) == 7
    print("Moment relaxation alias at degree 2, r=2/3")
    for mu in (mu2,mu3):
        print(*map(str,moments(mu)))
    r = Q(99,100)
    for n in (13,14,20):
        c,eta = expansion(n,r,True)
        d,_ = expansion(n,r,False)
        print("r=.99 order %d eta %.8f m>=3 ceiling %.8f m=2 floor %.8f power norm %.3e"
              %(n,eta,(1+2*eta)/3,(1-eta)/2,sum(map(abs,d))))
    assert (1+2*eta)/3 < Q(36,100) and (1-eta)/2>Q(48,100)
    assert r**138 < Q(1,4) <= r**137
    print("Plain survival separates at 138 lazy steps")
    print("Shots per statistic at 0.05 and four tests, family failure <=1%:",
          ceil(2*log(8/0.01)/0.05**2))
    return c,eta

X = np.array([[0,1],[1,0]],complex)
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1.,-1.])
pauli = [X,Y,Z]
def dagger(a):
    return a.conj().T
def near(a,b):
    np.testing.assert_allclose(a,b,rtol=0,atol=3e-11)
def ustep(k,t):
    s,b=np.linalg.eigh(k)
    return (b*np.exp(1j*t*s)) @ dagger(b)
def orientation(U):
    a,b,c = [(v-dagger(v))/(2j) for v in U]
    def B(a,b):
        return (a@b-b@a)/(2j)
    return B(b,c)@B(c,a)@B(a,b)

def readout():
    rng = np.random.default_rng(577)
    for i in range(128):
        axes = rng.normal(size=(3,3))
        if i%2:
            axes[-1] = axes[0]+2*axes[1]
        scales = rng.normal(size=3)
        t0 = rng.uniform(0,3,size=3)
        v = [ustep(s*np.eye(2)+sum(a*p for a,p in zip(row,pauli)),dt)
             for row,s,dt in zip(axes,scales,t0)]
        h = orientation(v)
        lg = np.linalg.norm(axes,axis=1)
        u = axes*((np.cos(scales*t0)*np.sin(lg*t0)/lg)[:,None])
        near((h-dagger(h))/(2j), np.linalg.det(u)**2*np.eye(2))
    print("128 scalar-offset orientation tests including 64 planar triples")

def dilation(c,r):
    # Three inverse pairs and a biased scramble, tested on an arbitrary pilot.
    probs = np.repeat([.39,.18,.43],2)/2
    pairs = []
    for dt,p in zip((.56,.79,1.36),pauli):
        u = ustep(p,dt)
        pairs.extend([u,dagger(u)])
    g = np.array([1,2j])/np.sqrt(5)
    vec = np.kron(g,g.conj())
    J = np.kron(np.sqrt(probs)[:,None],np.eye(4))
    F = np.zeros((24,24),complex)
    for i,u in enumerate(pairs):
        j = i^1
        F[4*j:4*(j+1),4*i:4*(i+1)] = np.kron(u,u.conj())
    near(F,dagger(F))
    near(F@F,np.eye(24))
    S = dagger(J)@F@J
    W = (2*J@dagger(J)-np.eye(24))@F
    near(W@dagger(W),np.eye(24))
    T = (np.eye(4)+S)/2
    x,B = np.linalg.eigh(T)
    assert 0 <= x[0] and x[-2]<r
    w = abs(dagger(B)@vec)**2
    near(w[-1],.5)
    d,a,b = 0.,np.eye(4),S
    wi = np.eye(24)
    for j,q in enumerate(c):
        near(dagger(J)@wi@J,a)
        d += float(q)*np.vdot(J@vec,wi@J@vec)
        wi = W@wi
        a,b = b,2*S@b-a
    n = len(c)-1
    filt = np.polynomial.chebyshev.chebval(2*x/r-1,[0]*n+[1])
    d2 = np.dot(filt,w)/np.cosh(n*np.arccosh(2/r-1))
    near(d,d2)
    print("Doubled walk checked at all lengths 0 through %d, score %.8f"%(n,d.real))

def generators(b):
    # row zero and three vector rows, each carrying two spin components
    a = np.sqrt(1-b*b)
    for i,p in enumerate(pauli):
        J = np.zeros((3,3),complex)
        j,k = (i+1)%3,(i+2)%3
        J[j,k],J[k,j] = -1j,1j
        K = np.zeros((8,8),complex)
        K[:2,:2] = a*p
        K[2:,2:] = -a*np.kron(np.eye(3),p)+.25*np.kron(J,np.eye(2))
        K[2*i+2:2*i+4,:2] = b*np.eye(2)
        K[:2,2*i+2:2*i+4] = b*np.eye(2)
        yield K

def counter(c,eta):
    rng = np.random.default_rng(40)
    P = np.eye(8)[:,:2]
    g = P[:,0]
    vec = np.kron(g,g.conj())
    r,n = .99,len(c)-1
    print("Moving dimension 8, record doubles to 16")
    print("b  scramble_gap  agreement_h  score  slow_weight  lower_bound")
    for b in (.20,.05,.01,.001):
        a = np.sqrt(1-b*b)
        K = list(generators(b))
        for j in range(50):
            u = rng.normal(size=3)
            u /= np.linalg.norm(u)
            A = sum(x*h for x,h in zip(u,K))
            near(A@A@P,P)
            near(np.min(abs(np.linalg.eigvalsh(A))),a-.25)
            near(np.trace(dagger(P)@A@P),0.)
        U = [ustep(k,np.pi/2) for k in K]
        h = np.vdot(g,orientation(U)@g).imag
        S = sum(np.kron(u,u.conj()) for u in U)/3
        T = (2*np.eye(64)+S+dagger(S))/4
        # Split the exactly known constant vector before resolving the tiny gap.
        const = np.eye(8).ravel()/np.sqrt(8)
        near(T@const,const)
        v0 = const-vec
        H = (np.eye(64)-2*np.outer(v0,v0)/(v0@v0))[:,1:]
        lam,R = np.linalg.eigh(dagger(H)@T@H)
        vals,ev = np.r_[lam,1], np.column_stack((H@R,const))
        assert vals[-2] < 1-1e-10
        near(vals[-1],1)
        w = abs(dagger(ev)@vec)**2
        near(w[-1],1/8)
        score = np.dot(w,np.polynomial.chebyshev.chebval(2*vals/r-1,[0]*n+[1]))*float(eta)
        v = vec-np.eye(8).ravel()/8
        B = ev[:,vals>r]
        L = (B@dagger(B)@v).reshape(8,8)
        near(L,dagger(L))
        near(np.trace(L),0)
        mass = np.vdot(L,L).real
        near(mass,np.vdot(g,L@g))
        near(mass,np.sum(w[vals>r])-1/8)
        low = (score-1/8-(1-1/8)*float(eta))/(1-float(eta))
        assert mass>=low-1e-9
        assert sum(np.linalg.norm(u@L-L@u)**2 for u in U)/3<=4*(1-r)*mass+1e-9
        for j in (1,50,100,1000):
            assert np.dot(w,vals**j)>=1/8+mass*r**j-1e-9
        l,V = np.linalg.eigh(L)
        l,V = l[::-1],V[:,::-1]
        if mass>.01:
            gaps = [l[j]-l[j+1] if l[j]>=mass/2 and l[j+1]<=.75*mass else 0 for j in range(7)]
            cut = np.argmax(gaps)+1
            assert max(gaps)>=mass**2/16
            Q0 = V[:,:cut]@dagger(V[:,:cut])
            s = np.sqrt(mass)
            assert np.vdot(g,Q0@g).real >= s/(4-3*s)-1e-10
            assert cut<=4/mass
            assert sum(np.linalg.norm(u@Q0-Q0@u)**2 for u in U)/3<=1024*(1-r)/mass**3
        print("%.3f %.9f %.8f %.8f %.8f %.8f"%(b,1-vals[-2],h,score,mass,low))
    print("200 oblique pilot and gap checks, four memory and projection checks")

if __name__ == "__main__":
    assert __debug__
    c,eta = exact()
    readout()
    dilation(c,.99)
    counter(c,eta)
