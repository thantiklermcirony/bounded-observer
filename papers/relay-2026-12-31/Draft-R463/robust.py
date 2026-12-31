"""R463. Synthetic checks of two-inspection rigidity, scaled units tau=1.
Python 3.11 and NumPy. Exact matrix inputs up to floating point, no shots.
"""
import os
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key] = "1"

from math import comb, pi, sqrt
import numpy as np

I = np.eye(2)
X = np.array([[0.,1.],[1.,0.]])
Z = np.diag([1.,-1.])
r = .5
test = .5
angle = pi
tol = 2e-9
rng = np.random.default_rng(463)
nodes, weights = np.polynomial.legendre.leggauss(72)
nodes, weights = (nodes+1)/2, weights/2


def adj(A):
    return A.conj().T


def unitary(H):
    d,V = np.linalg.eigh(H)
    return (V*np.exp(-1j*d)) @ adj(V)


def hermitian(n):
    Z = rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    H = Z+adj(Z)
    return H/np.linalg.norm(H,2)


def frequency_constants(s):
    # Entrywise bounds for the last s extrapolation rows.
    W = np.array([[comb(k,j)*comb(k-j-1,s-j-1) for j in range(s)]
                  for k in range(s,2*s)],float)
    return sqrt(1+np.linalg.norm(W,2)**2), sqrt(2*s-1)*np.linalg.norm(W[-1])


def polynomial_bound(B,C):
    # Shifted Legendre P_l(3) from the binomial formula.
    w,coef,best = 0.,sqrt(2.),(float("inf"),0)
    for l in range(1,33):
        prev = sum(comb(l-1,j)**2*2**j for j in range(l))
        curr = sum(comb(l,j)**2*2**j for j in range(l+1))
        w += (2*l-1)*prev**2
        coef *= B/(2*(2*l-1))
        q = (3+sqrt(8))*B/(2*(2*l+1))
        if q<1:
            best = min(best,(sqrt(w*C)+coef*curr/(1-q),l))
    return best


def entangled(x,y):
    # x and y include the apparatus. Rows index it, columns the qubit and
    # an untouched two-level reference whose label distinguishes the inputs.
    M = np.stack((x,y),axis=1).reshape(-1,4)/sqrt(2.)
    return M.T @ M.conj()


def distance(A,B):
    return abs(np.linalg.eigvalsh(A-B)).sum()/2


def inspect(K,J,R,v,w):
    # This routine permits any effect R for one tested rank-one direction.
    D = len(K)
    one = np.eye(D)
    u,z = J @ v,J @ w
    low,high = np.linalg.eigvalsh(R)[[0,-1]]
    assert low >= -tol and high <= 1+tol
    T = np.kron(np.eye(D//2),np.outer(w,v.conj()))
    def output(t,x):
        U = unitary(t*(K+x*R))
        return entangled(U @ u,U @ z)

    def ideal(x):
        return entangled(np.exp(-1j*x)*v,w)

    def defect(t):
        U = unitary(t*K)
        y,b = U @ u,U @ z
        return (np.vdot(y,(one-R) @ y)+np.vdot(b,R @ b)).real

    C = max(0.,weights @ [defect(t) for t in nodes])
    total = max(0.,2*weights @ [defect(2*t) for t in nodes])
    endpoint = max(0.,defect(2))
    err = max(distance(output(1,x),ideal(x)) for x in (0.,test))
    assert C <= 60*err+tol
    assert (1-test)*C <= 4*err/test+2*sqrt(2*err*C)+tol

    U0,U1 = unitary(K),unitary(K+test*R)
    a,b = np.exp(1j*test)*U1 @ u,U1 @ z
    diff = np.vdot(b,T @ a)-np.vdot(U0 @ z,T @ (U0 @ u))
    assert abs(diff-1j*test*C) <= test**2*C+2*test*sqrt(2*err*C)+tol

    B = np.ptp(np.linalg.eigvalsh(K))/2
    eta,_ = polynomial_bound(B,C)
    assert endpoint <= eta**2+tol and total <= C+eta**2+tol
    # Counting all eigenvalues with multiplicity is always permitted.
    A,E = frequency_constants(D)
    assert total <= A*A*(C+tol) and endpoint <= E*E*(C+tol)

    free = ideal(2*angle)
    target = (1-r)*ideal(angle)+r*free
    err2 = max(distance(output(2,angle),target),distance(output(2,0),ideal(0)))
    assert (1-r) <= 2*err2+angle*sqrt(total)+tol
    return err,C,endpoint,total,distance(output(2,angle),target)


def full_axes(K,J,P):
    # The three directions are 0, 1 and plus, in this order.
    pairs = [(I[0],I[1]),(I[1],I[0]),((I[0]+I[1])/sqrt(2),(I[0]-I[1])/sqrt(2))]
    tests = [inspect(K,J,np.kron(P,np.outer(v,v)),v,w) for v,w in pairs]
    err,C,e,total,_ = np.max(tests,axis=0)
    result = tests[1][-1]
    lower = (1-r)-(sqrt(5*e)+angle*sqrt(total))**2
    assert result+tol >= lower
    return err,C,lower,result


def matching_axis():
    # Four-state dephasing construction from Static. The first inspection
    # is exact along the known axis and the second has error (1-r)/2.
    K = np.zeros((8,8),complex)
    for offset,sign in [(0,1),(2,-1)]:
        for j in (0,1):
            a = j*sign*np.arccos(r)/2
            S = np.array([[0,np.exp(1j*a)],[np.exp(-1j*a),0]])
            slots = [2*offset+j,2*(offset+1)+j]
            K[np.ix_(slots,slots)] = pi/2*(I-S)-a*I
    psi = np.array([1.,0.,1.,0.])/sqrt(2.)
    J = np.kron(psi[:,None],I)
    R = np.kron(np.eye(4),np.diag([0.,1.]))
    e,C,_,_,loss = inspect(K,J,R,I[1],I[0])
    assert max(e,C,abs(loss-(1-r)/2)) < tol
    return loss


def recurrence():
    # Verify extrapolation for vector exponential sums with large frequencies.
    for s in range(1,10):
        A,E = frequency_constants(s)
        freq = 50*rng.normal(size=s)
        vec = rng.normal(size=(s,4))+1j*rng.normal(size=(s,4))
        roots = np.exp(1j*freq/s)
        series = roots[None,:]**np.arange(2*s)[:,None] @ vec
        assert np.linalg.norm(series) <= A*np.linalg.norm(series[:s])+tol
        assert np.linalg.norm(series[-1]) <= E*np.linalg.norm(series[:s])+tol
        Q = np.poly(roots)
        inv = np.array([1.])
        for z in roots:
            inv = np.convolve(inv,z**np.arange(2*s))[:2*s]
        for k in range(s,2*s):
            for j in range(s):
                actual = sum(Q[l]*inv[k-j-l] for l in range(s-j))
                cap = comb(k,j)*comb(k-j-1,s-j-1)
                assert abs(actual) <= cap+tol


def delayed(s):
    # A binomial packet with exactly s distinct frequencies. The monitored
    # defect is sin(omega*t/2)^(2s-2), so it can grow strongly after time one.
    omega = pi/2
    sites = np.arange(s)
    psi = np.sqrt([comb(s-1,int(j))/2**(s-1) for j in sites])
    blocked = psi*(-1)**sites
    J = np.kron(psi[:,None],I)
    K = np.kron(np.diag(omega*sites),I)
    R = np.kron(np.eye(s)-np.outer(blocked,blocked),np.diag([0.,1.]))
    _,C,endpoint,total,_ = inspect(K,J,R,I[1],I[0])
    exact = lambda t: np.sin(omega*t/2)**(2*s-2)
    assert abs(C-weights @ exact(nodes)) < 3e-14
    assert abs(total-2*weights @ exact(2*nodes)) < 3e-14
    assert abs(endpoint-exact(2)) < 3e-14
    A,E = frequency_constants(s)
    assert total <= A*A*C and endpoint <= E*E*C
    print(f" {s:2}             {C:.7e}   {endpoint:.7e}    {endpoint/C:10.3f}")


if __name__ == "__main__":
    print("Synthetic checks. tau=1, first test angle 0.5, second angle pi, r=0.5.")
    print("Known-axis matching clock, second error %.6f"%matching_axis())
    recurrence()
    print("Extrapolation coefficients checked through nine frequencies.")
    count = 0
    for a in (2,3,4):
        J = np.kron(np.eye(a)[:,[0]],I)
        for _ in range(5):
            K = 3*hermitian(2*a)
            full_axes(K,J,(np.eye(a)+hermitian(a))/2)
            R = (np.eye(2*a)+hermitian(2*a))/2
            inspect(K,J,R,I[1],I[0])
            count += 4
    print("Random matrix directions checked",count)
    print("Binomial packet. The last column compares the endpoint with the first integral.")
    print("  s             first integral  endpoint       ratio")
    for s in (2,4,6):
        delayed(s)
    print("Three axes. Lower uses the observed defects in the synthetic model.")
    print(" coupling   first error    max defect   second lower   second error")
    for g in (.01,.001,.0001):
        J = np.kron(I[:,[0]],I)
        row = full_axes(g*np.kron(X,X+.3*Z),J,I)
        print(f" {g:8.4f}   {row[0]:11.5g}   {row[1]:11.5g}   {row[2]:12.8f}   {row[3]:12.8f}")
    print("Guarantees using just the first tolerance and the stated resource bound.")
    print(" resource         first tol   l   known-axis lower   three-axis lower")
    for B,eps in [(.1,1e-6),(.25,1e-8),(.5,1e-10),(1.,1e-12)]:
        C = 60*eps
        eta,l = polynomial_bound(B,C)
        total = sqrt(C+eta*eta)
        print(f" B={B:<13g} {eps:9.1e}  {l:2}   {(.5-pi*total)/2:16.8f}"
              f"   {.5-(sqrt(5)*eta+pi*total)**2:16.8f}")
    for s,eps in [(2,1e-6),(3,1e-8),(4,1e-10)]:
        A,E = frequency_constants(s)
        total,eta = sqrt(60*eps)*np.array([A,E])
        print(f" s={s:<13d} {eps:9.1e}   -   {(.5-pi*total)/2:16.8f}"
              f"   {.5-(sqrt(5)*eta+pi*total)**2:16.8f}")
