"""Closed history clocks. Python 3 with NumPy. No network or external data."""
import os
os.environ['OPENBLAS_NUM_THREADS'] = '1'
os.environ['MKL_NUM_THREADS'] = '1'
from fractions import Fraction as Fr
from math import acos, acosh, ceil, comb, cos, cosh, exp, log, pi, sin, sqrt, tanh
import numpy as np


def coefficients(degree, alpha):
    # Rows of 2*C_{j+1}=2*alpha*cos(theta)*2*C_j - 2*C_{j-1}.
    # C_j=T_j(alpha*cos(theta)), entries are Laurent coefficients.
    previous, current = [1], [alpha/2, alpha/2]
    for j in range(1, degree):
        new = [0]*(j+2)
        for k, v in enumerate(current):
            new[k] += alpha*v
            new[k+1] += alpha*v
        for k, v in enumerate(previous):
            new[k+1] -= v
        previous, current = current, new
    return current


def orthogonal(x, w, count):
    # Orthogonalized polynomials as columns in weighted energy coordinates.
    assert np.all(w > 0) and abs(w.sum() - 1) < 1e-11
    v = np.zeros((len(x), count))
    v[:, 0] = np.sqrt(w)
    for r in range(1, count):
        z = x * v[:, r-1]
        for _ in range(2):
            z -= v[:, :r] @ (v[:, :r].T @ z)
        v[:, r] = z / np.linalg.norm(z)
    assert np.max(abs(v.T @ v - np.eye(count))) < 1e-10
    return v


def evaluate(x, w, v, times):
    return np.exp(-1j*np.outer(times, x)) @ (np.sqrt(w)[:, None] * v)


def binomial_checks():
    m, n = 64, 12
    hops = np.sqrt(np.arange(1,m+1) * np.arange(m,0,-1))/m
    k = np.diag(hops,1) + np.diag(hops,-1)
    e, u = np.linalg.eigh(k)
    assert np.max(abs(e - np.linspace(-1,1,m+1))) < 1e-12
    a = pi*m/4
    times = np.linspace(0,4*a,257)
    wave = np.exp(-1j*np.outer(times,e)) @ (u[0,:,None]*u.T)
    p = np.sin(times/m)**2
    predicted = np.stack([comb(m,j)*p**j*(1-p)**(m-j) for j in range(m+1)],axis=1)
    assert np.max(abs(abs(wave)**2-predicted)) < 1e-11
    failure = np.sum(abs(wave[:,:n])**2,axis=1)
    exact = Fr(sum(comb(m,j) for j in range(n)),2**m)
    rho = (n-1)/m
    chernoff = exp(-m*(rho*log(2*rho)+(1-rho)*log(2*(1-rho))))
    observed = max(failure[64:193])
    assert abs(observed-float(exact)) < 1e-12
    assert float(exact) <= chernoff <= exp(-m/8)
    weighted = np.sum(1/hops[:n])/(2*cos(pi/(n+2)))
    assert np.min(times+1e-9 - (1-failure)*max(n, weighted)) >= 0
    assert log(1/float(exact))*(1/a-1/(3*a)) <= pi
    print('Binomial clock, N=12, M=64, half-width=1')
    print(f'  interval [{a:.6f}, {3*a:.6f}]   exact peak failure {exact} = {float(exact):.9g}')
    print(f'  Chernoff {chernoff:.9g}   weighted speed scale {weighted:.6f}')


def gate_checks():
    # Rational one-factor law. T_m(17/15)=((5/3)^m+(3/5)^m)/2.
    n, m = 3, 8
    total = 2*n*m
    alpha = Fr(17,15)
    coefficients_m = coefficients(m,alpha)
    normalizer = (Fr(5,3)**m + Fr(3,5)**m)/2
    assert min(coefficients_m)>0 and sum(coefficients_m) == normalizer
    assert coefficients_m == coefficients_m[::-1]
    exact_return = 1/normalizer**2
    union = comb(2*n,n)*exact_return**n
    baseline = np.array([float(t/normalizer) for t in coefficients_m])
    w = np.ones(1)
    for _ in range(2*n):
        w = np.convolve(w, baseline)
    x = np.linspace(-1,1,total+1)
    theta0 = acos(1/float(alpha))
    a, b = total*theta0, total*(pi-theta0)
    loose = 16**n*exp(-a)
    assert float(union) <= loose
    variance = tanh(m*acosh(float(alpha)))/(total*sin(theta0))
    assert abs(w @ (x*x) - variance)<1e-13
    v = orthogonal(x,w,len(x))
    path = v.T @ (x[:,None]*v)
    hops = path.diagonal(1)
    assert min(hops) > 0
    assert np.max(abs(path-np.diag(hops,1)-np.diag(hops,-1))) < 1e-11
    # Build all blocks of the history Hamiltonian using three elementary gates.
    gates = [np.kron(np.array([[1,1],[1,-1]])/sqrt(2),np.eye(2)),
             np.eye(4)[[0,1,3,2]], np.diag([1,-1,1,-1])]
    h = np.zeros((4*len(x),4*len(x)))
    p = [np.eye(4)]
    for j,hop in enumerate(hops):
        gate = gates[j] if j<n else np.eye(4)
        h[4*j+4:4*j+8,4*j:4*j+4] = hop*gate
        p.append(gate@p[-1])
    h = h + h.T
    energy, u = np.linalg.eigh(h)
    assert np.max(abs(energy-np.repeat(x,4))) < 1e-11
    times = np.linspace(a,b,1001)
    full = (np.exp(-1j*np.outer(times,energy)) @ (u[0,:,None]*u.T)).reshape(len(times),len(x),4)
    clock = evaluate(x,w,v,times)
    expected = clock[:,:,None] * np.array(p)[None,:,:,0]
    assert np.max(abs(full-expected)) < 1e-10
    failure = np.sum(abs(full[:,:n,:])**2,axis=(1,2))
    assert max(failure) <= float(union) + 1e-18
    # Compare the actual reduced work output at a subset of times.
    for j in range(0,len(times),20):
        reduced = full[j].T @ full[j].conj()
        ideal = np.outer(p[-1][:,0],p[-1][:,0])
        trace_distance = np.sum(abs(np.linalg.eigvalsh(reduced-ideal)))/2
        assert trace_distance <= failure[j] + 1e-11
    assert abs(w @ np.exp(-1j*x*total*pi))>1-1e-10
    print('Chebyshev path, N=3, M=48, half-width=1, full 196-dimensional circuit')
    print(f'  interval [{a:.6f}, {b:.6f}]   energy standard deviation {sqrt(variance):.9f}')
    print(f'  exact single-factor worst survival {exact_return}')
    print(f'  union bound {float(union):.9g}   simplified bound {loose:.9g}')
    print(f'  sampled peak unfinished {max(failure):.9g}   full return at {total*pi:.6f}')
    # A one-gate X write subject to a commuting static X error.
    X = np.array([[0.,1.],[1.,0.]])
    drift = .3/b
    bad = np.kron(path, np.eye(2)) + drift*np.kron(np.eye(len(x)), X)
    bad[0:2,2:4] = bad[2:4,0:2] = hops[0]*X
    e_bad, u_bad = np.linalg.eigh(bad)
    output = u_bad @ (u_bad[0]*np.exp(-1j*e_bad*b))
    wrong = np.sum(abs(output[::2])**2)
    q = abs(clock[-1,0])**2
    assert abs(wrong-sin(.3)**2-q*cos(.6)) < 1e-11
    print(f'  perturbed single-bit error {wrong:.9f} at static drift {drift:.9g}')


def compression():
    n, eps, width = 4, .2, 2400.
    a = n*log(16) + log(16/eps)
    k = 2*n
    m = int((2*a+width)/(pi*k)) + 1
    M = k*m
    alpha = 1/cos(a/M)
    law = np.array(coefficients(m,alpha))
    law /= np.sum(law)
    w = np.ones(1)
    for _ in range(k):
        w = np.convolve(w,law)
    x = np.linspace(-1,1,M+1)
    v = orthogonal(x,w,n)
    leverage = np.sum(v*v,axis=1)/w
    prob = w*(1+leverage/n)/2
    rng = np.random.default_rng(46)
    draw = rng.choice(M+1,size=256,p=prob)
    ix, freq = np.unique(draw, return_counts=True)
    w2 = freq/(1+leverage[ix]/n)
    w2 /= np.sum(w2)
    x2 = x[ix]
    v2 = orthogonal(x2,w2,n)
    # Bound the amplitude at intermediate times via the derivative norm <= 1.
    # Floating calculation, without interval rounding.
    grid = np.linspace(a,a+width,24001)
    peak = 0.
    for chunk in np.array_split(grid,50):
        amp = np.linalg.norm(evaluate(x2,w2,v2,chunk),axis=1)
        peak = max(peak,float(max(amp)))
    envelope = (peak+.05)**2
    assert envelope < eps
    assert len(ix) > 1+log((a+width)/a,8)
    assert w2@w2 <= eps+(1-eps)*(2*a/(a+width)-(a/(a+width))**2)
    G = 2+ceil(16*sqrt(n)*width/sqrt(eps))
    D = ceil(max(32*n**2,512*n/eps*log(4*G)))
    print('Importance-sampled example, N=4, half-width=1, seed 46')
    print(f'  interval [{a:.6f}, {a+width:.6f}]   original sites {len(x)}')
    print(f'  conservative sample bound {D}   actual draws 256   distinct levels {len(ix)}')
    print(f'  sampled peak failure {peak**2:.9f}   Lipschitz estimate {envelope:.9f}   target {eps:.3f}')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    binomial_checks()
    gate_checks()
    compression()
    print('All checks passed.')
