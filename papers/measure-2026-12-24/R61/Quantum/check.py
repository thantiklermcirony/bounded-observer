"""Finite-matrix checks for a local converter and reusable quantum pump."""
import math
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def solve(n, bare=False, angle=math.pi/2):
    fractions = np.arange(1, n+1)/n
    w = np.sin(angle*(np.sqrt(fractions) if bare else np.ones(n)))
    mat = np.diag(w/2, 1)+np.diag(w/2, -1)
    val, vec = np.linalg.eigh(mat)
    x = abs(vec[:, -1])
    assert np.linalg.norm(mat@x-val[-1]*x) < 1e-11
    if not bare:
        assert abs(val[-1]-math.sin(angle)*math.cos(math.pi/(n+2))) < 1e-12
        assert abs((x*x)@np.arange(n+1)-n/2) < 1e-8
    return (1-val[-1])/2, x


def direct(n, bare, angle):
    error, x = solve(n, bare, angle)
    m = n+1
    # Basis r,a,b,d. Absolute frequencies 5,3,5,3 and pump gap 2.
    energy = np.repeat([5, 3, 5, 3], m)+2*np.tile(np.arange(m), 4)
    U = np.eye(4*m)
    X = np.kron(np.array([[0,0,1,0],[0,0,0,1],[1,0,0,0],[0,1,0,0]]), np.eye(m))
    for ell in range(1, m):
        a, b = m+ell, 2*m+ell-1
        phi = angle*(math.sqrt(ell/n) if bare else 1)
        U[a, a] = U[b, b] = math.cos(phi)
        U[b, a] = math.sin(phi)
        U[a, b] = -math.sin(phi)
    assert np.max(abs((energy[:, None]-energy)*U)) == 0
    assert np.max(abs((energy[:, None]-energy)*X)) == 0
    assert np.max(abs(U.T@U-np.eye(4*m))) < 1e-12
    channels = {}
    for sign in [1,-1]:
        init = np.kron(np.array([[1], [sign], [0], [0]])/np.sqrt(2), np.eye(m))
        psi = init@x
        uncompute = U.T@((np.eye(4*m)+sign*X)/2)@U
        Q = init.T@uncompute@init
        assert np.linalg.norm(Q@x-(1-error)*x) < 1e-12
        channels[sign] = (uncompute@init).reshape(4, m, m)
        # Time averaging by the integer energy projectors.
        rho = np.outer(psi, psi)*(energy[:, None] == energy)
        assert abs(np.trace(uncompute@rho)-(1-error)) < 1e-12
        # An arbitrary pump number state gives no decision contrast.
        assert np.max(abs(np.diag(Q)-.5)) < 1e-12
    rho = np.outer(x, x)
    for k, sign in enumerate([1,1,-1,-1,1,-1,1,-1,1,1,-1,1],1):
        rho = sum(A@rho@A.T for A in channels[sign])
        assert np.trace(rho) >= (1-error)**(2*k)-1e-12
    if n == 2 and angle == math.pi/2:
        full_cycle(U, X, energy, psi, 1-error)
    return np.trace(rho), (1-error)**(2*k)


def full_cycle(U, X, energy, psi, p):
    # One negative sign, N=2. Stage x rails x pump x file, J=1.
    I = np.eye(len(energy))
    conv = np.kron(U, np.eye(2))
    copy = np.kron((I+X)/2, np.eye(2))+np.kron((I-X)/2, [[0,1],[1,0]])
    idle = np.eye(len(conv))
    gates = [conv, copy, conv.T, idle, idle, idle]
    d = len(conv)
    H = np.eye(7*d)
    for j, gate in enumerate(gates):
        link = math.sqrt((j+1)*(6-j))/6*gate
        H[(j+1)*d:(j+2)*d,j*d:(j+1)*d] = link
        H[j*d:(j+1)*d,(j+1)*d:(j+2)*d] = link.T
    e = np.tile(np.repeat(energy,2),7)
    assert np.max(abs((e[:,None]-e)*H)) == 0
    vals, vec = np.linalg.eigh(H)
    assert vals.min() > -1e-12 and vals.max() < 2+1e-12
    half = (vec*np.exp(-3j*math.pi*vals))@vec.T
    start = np.zeros(7*d)
    start[:d:2] = psi
    finish = half@start
    assert np.linalg.norm(finish[:-d]) < 1e-12
    assert np.linalg.norm(half@finish-start) < 1e-12
    correct = finish.copy()
    correct[::2] = 0
    assert abs(np.vdot(correct, correct)-p) < 1e-12
    assert abs(np.vdot(start, half@correct)-p) < 1e-12


def program(L):
    # In the history basis test every eigenvalue and the retention interval.
    edge = np.sqrt(np.arange(1,L+1)*np.arange(L,0,-1))/L
    val, vec = np.linalg.eigh(np.diag(edge,1)+np.diag(edge,-1))
    assert max(abs(val-np.linspace(-1,1,L+1))) < 1e-12
    for r in [0, math.pi/3, 1.25, math.pi/2, 2*math.pi/3, math.pi]:
        state = vec@(np.exp(-1j*r*L*val)*vec[0])
        p = math.sin(r)**2
        law = np.array([math.comb(L,i)*p**i*(1-p)**(L-i) for i in range(L+1)])
        assert max(abs(abs(state)**2-law)) < 1e-12
        if p > .749999:
            assert sum(law[:L//2]) <= (.75)**(L//2)+1e-13


print("N    flat error     bare error     flat guarantee for 100 stored signs")
for n in [1,2,4,8,16,32,64,128,256]:
    f, _ = solve(n)
    e, _ = solve(n, True)
    assert f <= e+1e-12 and e >= 1/(16*n+2)
    length = math.ceil(math.sqrt(n))
    assert e <= math.pi**2/(4*(length+1)**2)+math.pi**2*length**2/(16*n**2)
    print(f"{n:3d}  {f:.9f}    {e:.9f}    {(1-f)**200:.9g}")
for n in [1,2,3,7,13]:
    for a in np.linspace(0, math.pi, 61):
        e, _ = solve(n, True, a)
        assert e >= 1/(16*n+2)-1e-12
    for a in [.42, math.pi/2, 2.25]:
        for bare in [False, True]:
            actual, bound = direct(n,bare,a)
            if n == 13 and a == math.pi/2:
                print("12 reused signs, N=13,", "bare" if bare else "flat",
                      f"all correct {actual:.9f}, joint return bound {bound:.9f}")
for L in [6,12,30,72]:
    program(L)
print("Direct commutation, twirling, conditional reuse, program and reset checks passed.")
