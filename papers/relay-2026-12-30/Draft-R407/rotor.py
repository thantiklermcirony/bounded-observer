"""Rotor.md. Python 3.11 and NumPy. No laboratory input.

Check the binary joint POVM, the two binomial clock projections, and the
full qubit channel on matrix units. For small orders also compress the
spectral columns through their environmental Gram matrix. No tensor-product
Hamiltonian or full clock-by-program projection matrix is formed.
"""
from math import ceil, comb, cos, log, pi, sin, sqrt

import numpy as np


I = np.eye(2)
Z = np.diag([1., -1.])
GROUND = np.diag([1., 0.])
T0 = pi/2
T1 = 3*pi/4
UNITS = np.eye(4, dtype=complex).reshape(4, 2, 2)
CARRIER = np.sin((np.arange(5)+1)*pi/6)/sqrt(3)
TOL = 2e-10


def adj(a):
    return a.conj().swapaxes(-1, -2)


def check(a, b, tol=TOL):
    np.testing.assert_allclose(a, b, atol=tol, rtol=0.)


def axis(t):
    phi = 4*(t-T1)
    return np.array([[0., np.exp(-1j*phi)], [np.exp(1j*phi), 0.]])


def threshold(n):
    return 1/(n*sin(pi/(2*n)))


def joint_effects(eta):
    # Basis order within an effect: visible qubit, then program label.
    coupling = np.zeros((10, 10))
    for j in range(4):
        coupling[j, 5+j+1] = coupling[5+j+1, j] = 1.
    gain = eta/cos(pi/6)
    assert 0 < gain < 1
    check(CARRIER @ CARRIER, 1.)
    check(CARRIER[1:] @ CARRIER[:-1], cos(pi/6))
    effects = [(np.eye(10)+sign*gain*coupling)/2 for sign in (1., -1.)]
    roots = []
    for e in effects:
        vals, vecs = np.linalg.eigh(e)
        assert min(vals) > 0 and max(vals) < 1
        roots.append((vecs*np.sqrt(vals)) @ adj(vecs))
    check(effects[0]+effects[1], np.eye(10))
    check(adj(roots[0]) @ roots[0]+adj(roots[1]) @ roots[1], np.eye(10))
    return np.array(effects), np.array(roots)


def clock_coefficients(r):
    p = np.array([comb(r, j)/2**r for j in range(r+1)])
    check(p.sum(), 1.)
    return np.sqrt(p)


def survival(b, dt):
    # The same projector on two independent clocks, with a relative initial phase.
    state = b*np.exp(-1j*np.arange(len(b))*dt)
    amp = np.vdot(b, state)
    keep = abs(amp)**2
    # Subtract the common phase before projecting out the initial state.
    # This gives an exact zero at dt=0, where 2**(-r) can be far below
    # the roundoff floor of a naive residual norm squared.
    delta = b*np.expm1(-1j*np.arange(len(b))*dt)
    other = np.linalg.norm(delta-b*np.vdot(b, delta))**2
    check(keep+other, 1.)
    check(keep, cos(dt/2)**(2*(len(b)-1)), 3e-13)
    return keep, other


def channels(t, b, eta, effects, roots):
    x, active = survival(b, t)
    z, measure = survival(b, t-T0)
    program = CARRIER*np.exp(-4j*np.arange(5)*(t-T1))
    inject = np.kron(I, program[:, None])
    induced = adj(inject) @ effects @ inject
    check(induced[0]-induced[1], eta*axis(t), 2e-14)
    check(induced[0]+induced[1], I, 2e-14)
    # Output b writes the bit. Orthogonal environments retain the result b
    # and the corresponding 10-dimensional square-root output.
    labels = roots @ inject
    rows = np.zeros((2, 10, 2, 2), complex)
    for k in (0, 1):
        rows[k, :, k, :] = labels[k]
    kraus = rows.reshape(20, 2, 2)
    check((adj(kraus) @ kraus).sum(axis=0), I)
    reset = np.zeros((2, 2, 2))
    reset[:, 0] = I
    K = np.concatenate([sqrt(x)*I[None, :, :], sqrt(active*z)*reset,
                        sqrt(active*measure)*kraus])
    check((adj(K) @ K).sum(axis=0), I)
    return (K @ UNITS[:, None] @ adj(K)).sum(axis=1)


def target(t, r, eta):
    x = cos(t/2)**(2*r)
    z = cos((t-T0)/2)**(2*r)
    expected = []
    for u in UNITS:
        measurement = (np.trace(u)*I+eta*np.trace(u @ axis(t))*Z)/2
        stage = z*np.trace(u)*GROUND+(1-z)*measurement
        expected.append(x*u+(1-x)*stage)
    return np.array(expected)


def projectors(b):
    # Conditional on total clock energy j+k=s the normalized clock vector
    # has amplitude b[j]*b[k]*exp(i*k*T0)/sqrt(prob[s]) at j,k.
    probs = np.convolve(b*b, b*b)
    n = len(b)
    width = 2*n-1
    px = np.zeros((n, width), complex)
    pz = np.zeros_like(px)
    both = np.zeros((1, width), complex)
    for j in range(n):
        k = np.arange(n)
        amp = b[j]*b[k]*np.exp(1j*k*T0)/np.sqrt(probs[j+k])
        px[k, j+k] = b[j]*amp
        pz[j, j+k] = b[k]*amp
        both[0, j+k] += b[j]*b[k]*amp
    # The effects of the three disjoint clock sectors on these columns.
    X, Zc, XZ = adj(px) @ px, adj(pz) @ pz, adj(both) @ both
    sectors = [X, Zc-XZ, np.eye(width)-X-Zc+XZ]
    check(sum(sectors), np.eye(width))
    return probs, sectors


def compress(b, effects):
    """Construct the orbit of a Hamiltonian on at most 4*(2r+17) environment states.

    S_k maps the two input columns isometrically onto a joint eigenspace k.
    Its environmental columns are indexed by energy, output and input. Only
    their inner products are needed. The Hamiltonian is sum k S_k S_k^dagger,
    extended by zero outside those mutually orthogonal subspaces.
    """
    probs, sectors = projectors(b)
    width = len(probs)
    count = width+16
    initial_program = CARRIER*np.exp(4j*np.arange(5)*T1)
    amp = np.zeros((count, 5), complex)
    for l in range(5):
        amp[4*l:4*l+width, l] = np.sqrt(probs)*initial_program[l]
    weights = np.linalg.norm(amp, axis=1)
    check(weights @ weights, 1.)
    assert np.min(weights) > 0
    amp /= weights[:, None]
    # Environment overlaps within each clock sector. Orthogonal sectors have
    # zero cross entries. The active one can be obtained from the POVM itself.
    G = np.zeros((count, 4, count, 4), complex)
    idle = np.outer(I.ravel(), I.ravel())
    reset = np.kron(GROUND, I)
    for l in range(5):
        sl = slice(4*l, 4*l+width)
        for k in range(5):
            sk = slice(4*k, 4*k+width)
            scale = np.outer(amp[sl, l].conj(), amp[sk, k])
            active = np.zeros((4, 4))
            for j in range(2):
                active[2*j:2*j+2, 2*j:2*j+2] = effects[j, l::5, k::5]
            block = G[sl, :, sk, :]
            if k == l:
                for sector, env in zip(sectors[:2], (idle, reset)):
                    block += (scale*sector)[:, None, :, None]*env[None, :, None, :]
            if np.any(active):
                block += (scale*sectors[2])[:, None, :, None]*active[None, :, None, :]
    ortho = np.trace(G.reshape(count, 2, 2, count, 2, 2), axis1=1, axis2=4)
    check(ortho.reshape(2*count, 2*count), np.eye(2*count))
    G = G.reshape(4*count, 4*count)
    check(G, adj(G))
    vals, vecs = np.linalg.eigh(G)
    assert vals.min() >= -1e-11
    # Keep all columns. Clip only roundoff in the positive Gram factorization.
    B = np.sqrt(np.maximum(vals, 0.))[:, None]*adj(vecs)
    S = B.reshape(4*count, count, 2, 2).transpose(2, 0, 1, 3)
    S = S.reshape(8*count, 2*count)
    check(adj(S) @ S, np.eye(2*count))
    def columns(t):
        f = weights*np.exp(-1j*t*np.arange(count))
        return (S @ np.kron(f[:, None], I)).reshape(2, 4*count, 2)
    launch = columns(0.)
    # The environmental vector must be the same for both visible basis inputs.
    check(launch[0, :, 0], launch[1, :, 1], 5e-7)
    check(launch[1, :, 0], 0., 5e-7)
    check(launch[0, :, 1], 0., 5e-7)
    def evolve(t):
        K = columns(t).transpose(1, 0, 2)
        return (K @ UNITS[:, None] @ adj(K)).sum(axis=1)
    return evolve


def audit(n):
    c = threshold(n)
    eta = (c+threshold(n-1))/2
    gap = eta-c
    r = ceil(log(gap**2/64)/log(cos(pi/8)**2))
    assert cos(pi/8)**(2*r) <= gap**2/64 < cos(pi/8)**(2*r-2)
    b = clock_coefficients(r)
    effects, roots = joint_effects(eta)
    # Gram factorizations are independent of the channel calculation. Limit
    # the largest eigenproblem to 788 by 788. No residual rank is assumed.
    compressed = compress(b, effects) if n <= 4 else None
    knots = [T0]+[T1+j*pi/(4*n) for j in range(n)]
    extra = [0., .173, .832, 1.11, 1.86, 2.226, 2.597, 2.899, pi]
    contrasts = []
    for j, t in enumerate(knots+extra):
        output = channels(t, b, eta, effects, roots)
        check(output, target(t, r, eta))
        if compressed is not None:
            check(compressed(t), output)
        if j == 0:
            p1 = ((output[0]+output[3])/2)[1, 1].real
            assert p1 >= 0.
            # Use absolute tolerance once tiny survival amplitudes approach
            # cancellation error in the direct binomial Fourier sum.
            check(sqrt(2*p1), 2.**(-r/2), 1e-14)
        elif j <= n:
            phi = (j-1)*pi/n
            sigma = np.array([[0., np.exp(-1j*phi)], [np.exp(1j*phi), 0.]])
            check(sigma, axis(t), 2e-14)
            image = np.einsum("k,kij->ij", sigma.ravel(), output)
            contrasts.append(np.trace(Z @ image).real/2)
    W = sum(contrasts)/n
    margin = W-c-2*sqrt(p1)
    assert margin > .75*gap
    assert eta*(1-gap**2/64)**2-c-sqrt(2*gap**2/64) > .75*gap
    # A fixed absolute allowance on each measured probability and on W.
    assert W-1e-14 > c+2*sqrt(p1+1e-14)
    print(f"n={n:2d}, r={r:3d}, environment <= {4*(2*r+17):4d}, "
          f"W={W:.10f}, margin > {(.75*gap):.5e}.")
    return len(knots)+len(extra)


if __name__ == "__main__":
    cases = (2, 3, 4, 8, 16, 32, 64)
    count = sum(audit(n) for n in cases)
    print(f"{count} channels, {4*count} matrix units, tolerance 2e-10.")
    print("Joint effects, both clocks, axis directions and all witness margins passed.")
    print("Spectral Gram compression verified for n=2,3,4. Synthetic models only.")
