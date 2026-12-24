"""R99. Finite checks of spin-flip results. Synthetic, no data fit."""
import math
from itertools import combinations
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.])
paulis = (X, Y, Z)
K = np.kron
pi = math.pi
rand = np.random.default_rng(990314)


def adj(a):
    return a.conj().T


def same(a, b):
    assert np.allclose(a, b, atol=3e-11, rtol=0), (a, b)


def act(u, a):
    return u @ a @ adj(u)


def ns(a):
    return abs(np.linalg.eigvalsh(a)).sum()


def s(a):
    d = len(a)//2
    return np.trace(a.reshape(2, d, 2, d), axis1=1, axis2=3)


def bath(a):
    d = len(a)//2
    return np.trace(a.reshape(2, d, 2, d), axis1=0, axis2=2)


def reset(a, tau):
    return K(tau, bath(a))


def ham(w, delta, g, h):
    return ((w+delta)*K(Z,I)+(w-delta)*K(I,Z)
            +g*(K(X,X)+K(Y,Y))+2*h*K(Z,Z))/2


def evolve(H, t):
    lam, u = np.linalg.eigh(H)
    return (u*np.exp(-1j*lam*t)) @ adj(u)


def rndunit(d):
    return np.linalg.qr(rand.normal(size=(d,d))+1j*rand.normal(size=(d,d)))[0]


def theta(U, b):
    return act(K(Y,b), U.conj())


def est(a, M):
    return np.trace(a@M).real


def test_inverse():
    # Read Taylor derivatives directly from the commutator generator.
    for h in [-0.25, 0.5, 0.]:
        for w, delta, g in [(0.,0.,1.), (0.34,-0.48,0.93),(-1.7,1.4,1.3)]:
            H = ham(w,delta,g,h)
            same(theta(H,X), -ham(w,delta,g,-h))
            same(H@K(Z,I)+H@K(I,Z), (K(Z,I)+K(I,Z))@H)
            omega = math.hypot(delta, g)
            a = K((I+Z+X)/2, I/2)  # Linear test operator for both responses
            m, k = [], []
            for j in range(5):
                red = s(a)
                m.append(2*red[0,1])
                k.append(int(j==0)-est(red,Z))
                a = -1j*(H@a-a@H)
            gg = k[2]/2
            ddet = (m[3]-3*m[2]*m[1]+2*m[1]**3)/(-2j*gg)
            same([gg,-k[4]/(8*gg),ddet,1j*m[1]-ddet,
                  -(m[2]-m[1]**2+gg)/4],[g*g,omega**2,delta,w,h**2])
            for t in [-2.5,0,0.77,1.3,2.1,5.6]:
                A = np.exp(-1j*w*t)*(np.cos(omega*t)-1j*delta*np.sin(omega*t)/omega)
                u = evolve(H,t)
                for z in [0., 0.31, -1.]:
                    a = K((I+0.6*Z+0.8*X)/2,(I+z*Z)/2)
                    ans = s(act(u,a))
                    same(est(ans,Z),0.6+(z-0.6)*(g*np.sin(omega*t)/omega)**2)
                    same(2*ans[0,1],0.8*A*(np.cos(2*h*t)-1j*z*np.sin(2*h*t)))
                delay = 1.13
                rho = act(evolve(H,delay),K((I+Z)/2,I/2))
                ans = s(act(u,reset(rho,(I+X)/2)))
                phi = np.angle(A)
                same(est(ans,np.sin(phi)*X+np.cos(phi)*Y),
                     abs(A)*(g*np.sin(omega*delay)/omega)**2*np.sin(2*h*t))
    print("Inverse derivatives, thermal polarization, detuned resets and signed time passed.")


def random_instrument(n):
    W = rndunit(4*n)[:,:2].reshape(n,2,2,2)
    return list(W)


def operate(a, kraus):
    env = np.eye(len(a)//2)
    return sum(act(K(M,env),a) for M in kraus)


def trial(d, r):
    env = np.eye(d)/d
    b = rndunit(d)
    # Any antiunitary on B works, even if its square is not the identity.
    rho = K((I+r*Z)/2,env)
    a = c = rho
    for _ in range(3):
        u, ca, cb = rndunit(2*d), rndunit(2), rndunit(2)
        ks = [ca*np.sqrt(.3), cb*np.sqrt(.7)]
        a = operate(act(u,a),ks)
        c = operate(act(theta(u,b),c),ks)
        same(s(a),s(c))
    # General instrument, retaining one classical label.
    tv, budget = 0., 0.
    for ms in random_instrument(3):
        E = sum(adj(M)@M for M in ms)
        F = sum(M@adj(M) for M in ms)
        v = np.linalg.norm([est(F,A)/2 for A in paulis])
        q = np.linalg.norm([est(E,A)/2 for A in paulis])
        V = rndunit(2*d)
        left = s(act(V,operate(a,ms)))
        right = s(act(theta(V,b),operate(c,ms)))
        same(np.trace(left),np.trace(right))
        tv += ns(left-right)/2
        budget += max(q,v)
    assert tv <= r*budget + 1e-10 and budget <= 1 + 1e-10
    # General one-outcome channel and the stronger dimension bound.
    ms, = random_instrument(1)
    F = sum(M@adj(M) for M in ms)-I
    V = rndunit(2*d)
    diff = s(act(V,operate(a,ms)))-s(act(theta(V,b),operate(c,ms)))
    same(diff,s(act(V,K(F,bath(a)-env))))
    assert ns(diff)/2 <= r*ns(F)/2*(2*(d//2))/d + 1e-10


def dimensions():
    print("d   binary projectors checked   optimal TV with unit polarizations")
    for d in range(1,11):
        cap = 2*(d//2)
        if d <= 7:
            allp = list(combinations(range(2*d),d))
            count = len(allp)
            assert max(sum(abs(int(i in sel)+int((i+d) in sel)-1)
                           for i in range(d)) for sel in allp)==cap
        else:
            count = "-"
        for _ in range(8):
            trial(d,rand.choice([0.,.12,.53,1.]))
        # Explicit saturating permutations. Both signs propagated independently.
        k = d//2
        take = list(range(d-k))+list(range(d,d+k))
        perm = take + [j for j in range(2*d) if j not in take]
        U = np.eye(2*d)[:,perm]
        P = act(U,K((I+Z)/2,np.eye(d)))
        D = K(Z,bath(P)-np.eye(d))
        V = np.eye(2*d)[np.argsort(-np.diag(D).real)]
        b = np.eye(d)
        for r, v in [(1.,1.),(.77,.38),(0.,.9)]:
            src = K((I+r*Z)/2,np.eye(d)/d)
            def run(u,w):
                return s(act(w,reset(act(u,src),(I+v*Z)/2)))
            diff = run(U,V)-run(theta(U,b),theta(V,b))
            same(ns(diff)/2,r*v*cap/d)
        print(f"{d:2d}  {str(count):>12}                   {cap/d:.6f}")
    print("80 random protocols passed unital blindness, selective and deterministic bounds.")
    print("30 pairs of dimension-dependent saturating circuits passed.")


def resonant():
    for sig in [1,-1]:
        H = ham(0,0,1,sig/4)
        def free(t):
            return evolve(H,t*pi/2)
        U = free(1)
        V = free(2)
        a = act(U,K((I+Z)/2,I/2))
        same(a,K(I/2,(I+Z)/2))
        same(U@U,V)
        for v in np.linspace(0,1,101):
            ans = s(act(V,reset(a,(I+v*X)/2)))
            same(ans,(I-v*sig*Y)/2)
        table = []
        for m in [1,-1]:
            branch = act(K((I+m*X)/2,I),a)
            out = s(act(V,branch))
            for f in [1,-1]:
                p = est(out,(I-f*Y)/2)
                same(p,(1+m*f*sig)/4)
                table.append(f"{abs(p):.1f}")
        print(f"sign {sig:+d}  joint (m,f) in ++,+-,-+,-- order   "+" ".join(table))
        # Input sensitivity only. Echo synthesizes a phased swap with each q.
        def echo(T):
            pulse = K(Z,I)
            u = pulse@free((T-1)/2)@pulse@free((T+1)/2)
            return u/u[0,0]
        def swap(q):
            return np.array([[1,0,0,0],[0,0,q,0],[0,q,0,0],[0,0,0,1]])
        same(echo(8),swap(-1j))
        same(echo(2),swap(sig))
        pre = act(echo(8),K((I+X)/2,I/2))
        for m in [1,-1]:
            post = reset(act(K((I+m*Z)/2,I),pre),I/2)
            out = s(act(echo(2),post))
            same(out,(I-m*sig*Y)/4)
        # Unital rotation after the same single deterministic channel.
        for _ in range(12):
            ms, = random_instrument(1)
            F = sum(M@adj(M) for M in ms)
            vals, basis = np.linalg.eigh(F)
            rot = np.array([[1,1],[-1,1]])@adj(basis)/math.sqrt(2)
            post = act(K(rot,I),operate(a,ms))
            same(s(act(V,post)),(I-sig*(vals[1]-1)*Y)/2)
    print("202 mixed resets, 24 arbitrary channels and the sensitivity-only echo passed.")
    radius = math.cos(.05*pi/2)**2*math.cos(.05*pi/2)*math.cos(.05*pi/4)
    print(f"Timing errors of at most 0.05 tick per wait give signed mean >= {math.floor(radius*1e6)/1e6:.6f}.")


def return_test():
    for h in [-1.13, -0.25, 0., 0.25, 0.64]:
        # Include an arbitrary scalar energy shift.
        U = evolve(ham(0,0,1,h)+1.41*np.eye(4),pi/2)
        a = act(U,K((I+Z)/2,I/2))
        for n in range(1,9):
            V = np.linalg.matrix_power(U,2*n)
            loop = 2**(2*n-1)*np.trace(V)/np.trace(U)**(2*n)-1
            corr = 0j
            for m in [1,-1]:
                pre = act(K((I+m*X)/2,I),a)
                out = s(act(V,pre))
                corr += m*(est(out,X)+1j*est(out,Y))
            same(loop,corr)
            same(corr,(-np.exp(2j*pi*h))**n)
    print("40 phase-independent comparisons of whole-device returns and local pairs passed.")


def sequential():
    # Odd d, two pure replacements. Construct in the first model's frame.
    for d in range(3,16,2):
        k = d//2
        J = rndunit(d)
        env = np.eye(d)/d
        pure = (I+Z)/2
        slots = list(range(k+1))+list(range(d,d+k))
        U = np.eye(2*d)[:,slots+[j for j in range(2*d) if j not in slots]]
        # In the pulled-back negative model the system is flipped by each reset.
        left = list(range(k+1))
        right = list(range(d+k,2*d))
        h = (k+2)//2
        assert 2*h <= d
        target = [offset + j//2 + (j%2)*d for offset in [0,h] for j in range(k+1)]
        def extend(first):
            return first+[j for j in range(2*d) if j not in first]
        W = np.eye(2*d)[:,extend(target)] @ np.eye(2*d)[extend(left+right)]
        V = np.eye(2*d)
        for j in range(h,2*h):
            V[[j,j+d]] = V[[j+d,j]]
        for sig in [1,-1]:
            u,w,v = (U,W,V) if sig==1 else tuple(theta(M,J) for M in (U,W,V))
            a = reset(act(u,K(pure,env)),pure)
            b = reset(act(w,a),pure)
            same(s(act(v,b)),(I+sig*Z)/2)
    print("Two pure replacements attain perfect discrimination for odd d=3,5,...,15.")


if __name__ == "__main__":
    test_inverse()
    dimensions()
    resonant()
    return_test()
    sequential()
