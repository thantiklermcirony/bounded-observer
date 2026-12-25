"""Critical two-speed envelope. NumPy only, no external data."""
import os
for var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[var] = "1"
import numpy as np
from math import pi, sqrt, ceil, log2

if not __debug__:
    raise RuntimeError("Enable assertions.")


def gate(x):
    s = np.clip(x, 0., 1.)
    return s**4*(35+s*(-84+s*(70-20*s)))


def out(x, t):
    return gate(x+1)*gate(t+1-x)


def inc(x, t):
    return gate(x+2)*gate(4*t/3+1-x)


def integrate(t, subdivisions=8, order=32):
    # r = interaction position on the one-conversion path.
    # a = length of its outgoing leg. X = r+a, Y = r+(t-a)/3.
    nodes, weights = np.polynomial.legendre.leggauss(order)
    unit = (1+nodes)*.5
    J = weights@(gate(unit)**2)*.5
    div = sqrt((t+2*J)*(4*t/3+1+2*J))
    trig = np.sin(pi*unit/2)**2
    a = (np.arange(t*subdivisions)+.5)/subdivisions
    r = (np.arange(-(t+18)*subdivisions, 18*subdivisions)+.5)/subdivisions
    occupation = matched = 0.
    for i in range(0, len(r), 64):
        u = r[i:i+64, None]
        X, Y = u+a, u+(t-a)/3
        x, y = np.tanh(X), np.tanh(Y)
        D = np.maximum(0., 1+x*y-np.tanh(u)*(x+y))
        m = 1-np.minimum(1., (1/np.cosh(u))**2/np.maximum(D, 1e-200))
        E = sum(w*np.sqrt(1-m*s) for s, w in zip(trig, weights))*.5
        K = sqrt(3)/8*np.sqrt(D)*E
        occupation += np.sum(K*K)
        matched += np.sum(K*out(X,t)*inc(Y,t))
    factor = 4/(3*subdivisions**2)
    return matched*factor/div, occupation*factor


def exponential(A):
    # Scale a small real matrix to a row-sum norm of at most 1/2.
    s = max(0, ceil(log2(2*np.linalg.norm(A, np.inf))))
    B = A/2**s
    eye = np.eye(len(B))
    U = eye
    for j in range(17, 0, -1):
        U = eye+B@U/j
    for _ in range(s):
        U = U@U
    return U


def galerkin(t, length, n):
    # Constant, positive cosines, positive sines on the periodic interval.
    k = np.arange(n+1)*(2*pi/length)
    def coeff(x):
        return pi/(2*sqrt(3)*length*np.cosh(pi*x/2))
    dif = coeff(k[:,None]-k)
    plus = coeff(k[:,None]+k)
    size = 2*n+1
    V = np.zeros((size, size))
    V[:n+1, :n+1] = dif+plus
    V[0] /= sqrt(2)
    V[:, 0] /= sqrt(2)
    V[n+1:, n+1:] = (dif-plus)[1:, 1:]
    D = np.zeros_like(V)
    D[1:n+1, n+1:] = np.diag(k[1:])
    D[n+1:, 1:n+1] = -np.diag(k[1:])
    G = np.block([[-D,V],[V,D/3]])
    U = exponential(t*G)
    beta = U[:size, size:]
    other = U[size:, :size]
    direct = U[size:, size:]
    assert np.max(abs(direct.T@direct-beta.T@beta-np.eye(size))) < 1e-8
    number = np.sum(beta*beta)
    assert abs(number-np.sum(other*other)) < 1e-8
    def project(shape):
        x = np.arange(16384)*length/16384
        x[x>=length/2] -= length
        z = np.fft.rfft(shape(x,t))[:n+1]
        w = np.r_[z[0].real/sqrt(2),z[1:].real,-z[1:].imag]
        return w/np.linalg.norm(w)
    left, right = project(out), project(inc)
    value = left@beta@right
    op = np.linalg.svd(beta,compute_uv=False)[0]
    assert abs(value) <= op <= sqrt(number)
    return value, number, op, np.linalg.norm(beta.T@left)**2, np.linalg.norm(beta@right)**2


def run():
    print("Line kernel. T, R139 amplitude, total pairs, amplitude/T, pairs/T^2")
    line = {}
    for t in (4,8,12,16,24,40,64,128):
        lo = np.array(integrate(t,8,40))
        hi = np.array(integrate(t,16,40))
        a,b = line[t] = (4*hi-lo)/3
        assert max(abs(hi-lo)) < .0002
        print(f"{t:3}  {a:.6f}  {b:.6f}  {a/t:.7f}  {b/t**2:.7f}")
    coarse = np.array(integrate(12,32,56))
    fine = np.array(integrate(12,64,56))
    assert max(abs((4*fine-coarse)/3-line[12])) < 2e-7
    print(f"Limits {1/(8*pi):.7f} and {1/(8*pi*pi):.7f}")
    print("Periodic Galerkin. T, length, index, max |k|, amplitude, pairs, s0, receiver count, input gain squared")
    tails = []
    for t,L,n in [(4,64,96),(8,64,96),(12,64,32),(12,64,64),(12,64,128),
                  (12,64,256),(12,48,96),(12,80,160),(16,80,160),(24,96,192),(40,144,288)]:
        a,b,o,f,g = galerkin(t,L,n)
        assert a*a <= min(f,g) <= max(f,g) <= o*o+1e-9
        if 2*pi*n/L >= 12:
            assert abs(a-line[t][0]) < 2e-6
            assert abs(b-line[t][1]) < .006
        if t == 12 and L == 64:
            tails.append((line[t][1]-b)*2*pi*n/L)
        print(f"{t:2} {L:3} {n:3}  {2*pi*n/L:.3f}  {a:.6f}  {b:.6f}  {o:.6f}  {f:.6f}  {g:.6f}")
    print("T=12, L=64. Cutoff times missing count", *(f"{v:.6f}" for v in tails))
    print(f"Input-only line projection asymptote {3/(16*pi):.6f}")
    print("Short duration. T and pairs/T on line, fixed ring L=64 and index 64")
    for d in (8,32,128):
        q = 1/d
        lin = integrate(q, max(16,d), 40)[1]/q
        limited = galerkin(q,64,64)[1]/q
        assert abs(lin-1/8) < 1e-4 and limited < lin
        print(f"{q:.7f}  {lin:.7f}  {limited:.7f}")
    mu = (pi*pi*(2*np.arange(100000)+1))**-2
    for z in (.5,1.,2.):
        sample = np.exp(-np.log1p((2*pi*z)**2*mu).sum())
        assert abs(sample-1/np.cosh(z)) < 2e-6
    assert abs((mu*mu).sum()/mu.sum()**2-2/3) < 4e-6
    print("Vacuum law. Three limiting Laplace products and relative variance checked.")


if __name__ == "__main__":
    run()
