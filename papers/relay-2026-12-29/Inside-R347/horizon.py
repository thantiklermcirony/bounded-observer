"""R347. Time horizons for an exogenous-delay test.
Exact rational contrasts on two cycles. Direct complex matrix checks and
a classical replay of all binary path coherences in small dimensions.
"""
from fractions import Fraction as F
from itertools import product
from math import pi, sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Assertions required.")
TOL = 2e-11
rng = np.random.default_rng(347107)

def check(x, y):
    assert np.max(np.abs(np.subtract(x, y))) < TOL

def star(a):
    return a.conj().T

def delta(rho, A, J, W):
    return np.trace(star(W) @ (J @ A @ rho @ star(J) - A @ rho))

def upper():
    tests = 0
    for d in range(2, 8):
        for degeneracies in (False, True):
            angles = rng.uniform(-pi, pi, d)
            if degeneracies:
                angles[-1] = angles[0]
            B = np.diag(np.exp(1j*angles))
            def random():
                return rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d))
            W = np.linalg.qr(random())[0]
            S = random()
            rho = S @ star(S)
            rho /= np.trace(rho)
            orbit = [W]
            g = len(np.unique(angles))
            m = g*(g-1)+1
            for _ in range(m):
                orbit.append(star(B) @ orbit[-1] @ B)
            # Distinct eigenangles drawn continuously. Use a conservative
            # count, permitting repeated difference frequencies.
            for j in range(1, min(d, m)):
                J = orbit[j]
                c = W@J-J@W
                check(-2*delta(rho,W,J,W).real, np.trace(c @ rho @ star(c)))
                if j == 1:
                    assert max(abs(delta(rho,W,J,q)) for q in orbit[j+1:]) > 1e-9
                tests += 1
            if m == 1:
                check(orbit[1],W)
    print(tests, "weighted commutator checks and random probes with simple and repeated clock eigenphases.")

def cycles(p):
    # Exact real representation with skew rotation on the active pair.
    q = p+1
    d = p+q
    m = p*q
    c,s = F(3,5),F(4,5)
    Z = 2+(d-2)*c
    eye = np.eye(d, dtype=int).astype(object)
    rho = np.diag([F(1,Z) if i in (0,p) else c/Z for i in range(d)])
    def gate(t):
        i,j = t%p, p+t%q
        a = eye.copy()
        a[i,i] = a[j,j] = c
        a[i,j] = s
        a[j,i] = -s
        return a
    gs = [gate(t) for t in range(m+1)]
    A = gs[0]
    check_count = 0
    for j in range(1,m):
        J = gs[j]
        x = J @ A @ rho @ J.T - A @ rho
        for k in range(j+1,m):
            assert sum((gs[k]*x).flat) == 0
            check_count += 1
        if j == p:
            assert sum((gs[m]*x).flat) == 2*s*s*(c-1)/Z
            x0 = J @ rho @ J.T - rho
            assert sum((gs[2*p]*x0).flat) == (1-c)**2*s*s/Z
    assert np.array_equal(A,gs[m])
    print("Two cycles. d",d,"span",m,"earlier zeros",check_count,
          "first last-slot index",m,"contrast at j=p",2*s*s*(c-1)/Z)

def tracial(d):
    m=d-1
    r=3/5
    s=4/5
    z=np.exp(1j*pi/(2*m))
    eye=np.eye(d,dtype=complex)
    C=np.zeros_like(eye)
    for i in range(m-1):
        C[i+1,i]=1
    C[0,m-1]=r
    C[m,m-1]=s
    C[0,m]=s*z
    C[m,m]=-r*z
    check(star(C)@C,eye)
    v=[eye[:,0]]
    for _ in range(2*m+1):
        v.append(C@v[-1])
    W=[eye-2*np.outer(w,w.conj()) for w in v]
    rho=eye/d
    for j in range(1,2*m):
        for k in range(j+1,2*m+1):
            check(delta(rho,W[0],W[j],W[k]),0.)
    exact=-16*r*r*(s*s if m==1 else s**4)/d
    check(delta(rho,W[0],W[m],W[2*m+1]),exact)
    roots=np.column_stack([v[i] for i in range(m)]+[eye[:,m]])
    tips=np.linalg.matrix_power(C,m+1)@roots
    check(star(roots)@roots,eye)
    check(star(tips)@tips,eye)
    H=star(tips)@roots
    H1=star(tips)@W[m]@roots
    check(abs(H1),abs(H))
    probs=abs(H)**2/d
    phases=np.divide(H1,H,out=np.ones_like(H),where=(abs(H)>1e-9))
    check(abs(phases),1.)
    check(probs.sum(),1.)
    # Path unitaries transformed into early and late eigenbases.
    # Check full path vectors before forming Gram matrices.
    n=2*m+1
    if d<=4:
        paths=list(product((0,1),repeat=n))
    else:
        paths=rng.integers(0,2,size=(100,n))
    quantum=[]
    classical=[]
    for x in paths:
        U=eye
        amp=np.ones_like(H)
        for t,a in enumerate(x):
            if a:
                U=W[t]@U
                if t<m:
                    amp[:,t]*=-1
                elif t==m:
                    amp*=phases
                else:
                    amp[t-m-1,:]*=-1
        check(star(tips)@U@roots,H*amp)
        quantum.append(U.reshape(-1)/sqrt(d))
        classical.append((np.sqrt(probs)*amp).reshape(-1))
    u,w=np.stack(quantum),np.stack(classical)
    check(u@star(u),w@star(w))
    if d<=4:
        print("Tracial d",d,"all",len(paths)**2,
              "path pairs through last slot",n-1,"first violation at",n)
    return len(paths)**2

if __name__=="__main__":
    upper()
    for p in (2,3,4,5,6):
        cycles(p)
    total=sum(tracial(d) for d in range(2,13))
    print(total,"quantum and classical path pair comparisons, exhaustive through d=4 and sampled through d=12.")
    print("Absolute tolerance 2e-11 for complex calculations. Two-cycle contrasts checked as fractions.")
