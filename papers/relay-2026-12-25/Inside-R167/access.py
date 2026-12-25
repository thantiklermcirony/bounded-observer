"""R167. Reconstruct additive conservation from synthetic exchange records."""
from itertools import combinations
from math import prod, sqrt
import numpy as np


I, X, Y, Z = np.array([np.eye(2), [[0, 1], [1, 0]], [[0, -1j], [1j, 0]],
                       [[1, 0], [0, -1]]], complex)
rng = np.random.default_rng(167)
tol = 1e-8


def close(a, b):
    np.testing.assert_allclose(a, b, atol=tol, rtol=0)


def adj(a):
    return a.conj().T


def move(u, a):
    return u @ a @ adj(u)


def tr(a):
    return np.trace(a)


def centered(a):
    return a-np.eye(len(a))*tr(a)/len(a)


def turn(x):
    return (np.eye(len(x))+1j*x)/sqrt(2)


def swap(d):
    return np.eye(d*d).reshape(d, d, d*d).transpose(1, 0, 2).reshape(d*d, d*d)


def two_signs(a, b, w):
    # Sum the four joint probabilities, including the first signed outcome.
    S = swap(len(a))
    initial = np.kron(a, b)
    U = np.kron(w, np.eye(len(a)))
    answer = 0.
    for s in (1, -1):
        post = move((np.eye(len(S))+s*S)/2, initial)
        out = move(U, post)
        for t in (1, -1):
            answer += s*t*tr((np.eye(len(S))+t*S) @ out).real/2
    close(answer, (tr(a@w)*tr(b@w).conjugate()).real)
    return answer


def uniform(source):
    # The examples have full-rank sources. No enlargement of the reachable span.
    e, powers, moments = [1.], [], [1.]
    for k in range(1, len(source)+2):
        powers.append(source if k == 1 else powers[-1] @ source)
        moments.append(tr(powers[-1]).real)
        e.append(sum((-1)**(j-1)*e[k-j]*moments[j] for j in range(1, k+1))/k)
        if abs(e[k]) < 1e-11:
            d = k-1
            break
    assert d == len(source)
    a = sum((-1)**(j-1)*e[d-j]*powers[j-1] for j in range(1, d+1))/(d*e[d])
    close(a, np.eye(d)/d)
    return d, a


def reader(source):
    D, uniform_state = uniform(source)

    def p(a, b):
        return abs(tr(uniform_state @ adj(a) @ b))**2
    return D, p


def blocks(probes, p):
    # Test binary spectral shape, then connect noncommuting labels.
    for b in probes:
        one = np.eye(len(b))
        close(p(one, b@b@b@b), 1)
        assert p(one, b@b) < 1-tol
        close(2*p(one, b), 1+p(one, b@b))
    graph = [set() for _ in probes]
    for i, j in combinations(range(len(probes)), 2):
        a, b = probes[i], probes[j]
        if p(a@b, b@a) < 1-tol:
            graph[i].add(j)
            graph[j].add(i)
    left = set(range(len(probes)))
    groups = []
    while left:
        stack = [left.pop()]
        found = []
        while stack:
            i = stack.pop()
            found.append(i)
            for j in sorted(graph[i] & left):
                stack.append(j)
                left.remove(j)
        groups.append([probes[j] for j in sorted(found)])
    return sorted(groups, key=len)


def cross(probes, U, p):
    # Each entry uses two forward paths. The second control inverse equals
    # its cube up to a phase, so this uses no synthesized inverse of U.
    return np.array([[p(a@U, U@b)-p(a@U, U@b@b@b) for b in probes]
                     for a in probes])


def basis(group, p):
    one = np.eye(len(group[0]))
    out = []

    def add(b):
        candidates = out+[b]
        if np.linalg.eigvalsh(cross(candidates, one, p))[0] > tol:
            out.append(b)
    for b in group:
        add(b)
    start = len(out)
    i = 0
    while i < len(out):
        for b in group:
            add(move(b, out[i]))
        i += 1
    return start, out


def walk(probes, D, p):
    # Evaluate the random-word trace via its linear recursion, and also
    # enumerate every two-step word directly as an independent check.
    entries = [(np.eye(D), .5)]
    for b in probes:
        entries.extend([(b, .25/len(probes)), (adj(b), .25/len(probes))])
    Q = sum(w*np.kron(a, a.conj()) for a, w in entries)
    second = D*D*sum(u*v*p(np.eye(D), a@b) for a, u in entries for b, v in entries)
    close(second, tr(Q@Q))
    M = np.eye(D*D)
    for k in range(1, 501):
        M = Q @ M
        if tr(M).real < 2-1e-6:
            return k
    raise AssertionError("no scalar commutant witness in this example")


def twirl(group):
    # Candidate lists are tested from the swap readings before use.
    if len(group) == 2:
        a, b = (u@u for u in group)
        return [np.eye(len(a)), a, b, a@b]
    return [b@b for b in group]


def cost(words, D, p):
    return D*D*sum(p(a, b) for a in words for b in words)/len(words)**2


def mix(words, a):
    return sum(move(u, a) for u in words)/len(words)


def product_residual(channels, source):
    # Two blocks. A retained, signed swap gives the Jordan product.
    a, b = [mix(words, source) for words in channels]
    product = len(a)*(a@b+b@a)/2
    # Each of these three traces is a final exchange expectation.
    return (tr(source@source)+tr(product@product)-2*tr(source@product)).real


def marginal_residual(basis_list, source, u):
    out = move(u, source)
    residual = []
    for b in basis_list:
        diff = 2*(two_signs(source, source, b)+two_signs(out, out, b)
                  -2*two_signs(source, out, b))
        close(diff, abs(sqrt(2)*tr((source-out)@b))**2)
        residual.append(diff)
    return max(residual)


def spectrum(axes, motions, p):
    G = cross(axes, np.eye(len(axes[0])), p)
    T = sum(cross(axes, u, p) for u in motions)/len(motions)
    M = 2*G-T-T.T
    close(G, G.T)
    values, vectors = np.linalg.eigh(G)
    assert values.min() > tol
    W = (vectors/np.sqrt(values)) @ vectors.T
    lam, coeff = np.linalg.eigh(W @ ((M+M.T)/2) @ W)
    close(coeff.T @ W @ G @ W @ coeff, np.eye(len(G)))
    assert lam[0] >= -tol and lam[-1] <= 4+tol
    return lam, W@coeff, G, M


def decode(b):
    # For validation only. The reconstruction above uses no generator labels.
    # The mean phase alone is biased when the two ranks differ.
    second = (tr(b)/len(b))**2-tr(b@b)/len(b)
    a = b*np.exp(-.5j*np.angle(second))
    if tr(a).real < 0:
        a = -a
    return centered((a-adj(a))/(1j*sqrt(2)))


def verify_generator(probes, motions, p, source):
    lam, coeff, G, M = spectrum(probes, motions, p)
    axes = [decode(b) for b in probes]
    actual = np.zeros_like(M)
    for u in motions:
        rows = np.array([(move(u, a)-a).ravel() for a in axes])
        actual += (rows.conj() @ rows.T).real/(len(u)*len(motions))
    close(actual, M)
    recovered = sum(x*a for x, a in zip(coeff[:, 0], axes))
    ev, v = np.linalg.eigh(source)
    Q = centered((v*(-np.log(ev))) @ adj(v))
    close(abs(tr(recovered @ Q)/len(Q))**2, tr(Q@Q)/len(Q))
    assert abs(lam[0]) < tol and lam[1] > .01
    return lam, G, M


def experiment(local_axes, motions, source, expected_dims):
    D = len(source)
    # Erase the input frame, the site labels and the individual phases.
    frame, _ = np.linalg.qr(rng.normal(size=(D, D))+1j*rng.normal(size=(D, D)))
    probes = [move(frame, turn(x))*np.exp(1j*rng.uniform(-3, 3)) for x in local_axes]
    rng.shuffle(probes)
    source = move(frame, source)
    motions = [move(frame, u) for u in motions]
    D, p = reader(source)
    walk(probes, D, p)
    groups = blocks(probes, p)
    chosen = [basis(group, p) for group in groups]
    dims = [round(sqrt(1+len(bs))) for _, bs in chosen]
    assert dims == expected_dims
    assert prod(1+len(bs) for _, bs in chosen) == D*D
    axes = [a for _, bs in chosen for a in bs]
    channels = [twirl(group) for group in groups]
    for words, dim in zip(channels, dims):
        close(cost(words, D, p), (D//dim)**2)
    close(cost([a@b for a in channels[0] for b in channels[1]], D, p), 1)
    close(product_residual(channels, source), 0)
    for u in motions:
        close(marginal_residual(axes, source, u), 0)
    lam, G, M = verify_generator(axes, motions, p, source)
    print("D =", D, "blocks", dims, "initial ranks", [r for r, _ in chosen],
          "complete ranks", [len(bs) for _, bs in chosen])
    print("Product, unchanged marginals and a unique conserved line verified.")
    return lam, G, M, groups, axes, frame, p, channels, motions


def two_qubits():
    local = [np.kron(a, b) for a, b in ((X, I), (Z, I), (I, X), (I, Z))]
    motion = [np.kron(turn(Z), turn(Z)), (np.eye(4)-1j*swap(2))/sqrt(2)]
    a = np.diag([.75, .25])
    data = experiment(local, motion, np.kron(a, a), [2, 2])
    lam, G, M, groups, axes, frame, p, channels, motions = data
    close(lam, [0, 1, 1, 1, 2, 2])
    close(G, np.eye(6))
    for u, count in zip(motions, (2, 3)):
        sub = spectrum(axes, [u], p)[0]
        assert np.count_nonzero(abs(sub) < tol) == count
    print("Squared motion spectrum 0, 1, 1, 1, 2, 2. Separate nullities 2 and 3.")
    # One missing conserved axis would give a false uniqueness claim.
    witness = [move(frame, np.kron(turn(Z), turn(Y)))]
    restricted = spectrum(sum(groups, []), witness, p)[0]
    complete = spectrum(axes, witness, p)[0]
    assert np.count_nonzero(abs(restricted) < tol) == 1
    assert np.count_nonzero(abs(complete) < tol) == 2
    corr = move(frame, np.diag([.4, .1, .1, .4]))
    close(product_residual(channels, corr), .09)
    close(marginal_residual(axes, corr, witness[0]), 0)
    assert np.linalg.norm(move(witness[0], corr)-corr) > .1
    print("Incomplete-axis nullity 1 becomes 2. A correlated input hides changed joint motion.")
    # A weak exchange gives a small, strictly positive second eigenvalue.
    angle = .02
    weak = move(frame, np.cos(angle)*np.eye(4)-1j*np.sin(angle)*swap(2))
    close(spectrum(axes, [motions[0], weak], p)[0][1], 2*np.sin(angle)**2)
    # Compare the logarithm of the measured product to the exact first line.
    norm = lambda x: np.linalg.norm(x)/sqrt(len(x))
    approx = move(frame, np.kron(a, a+.002*Z)+.0004*np.kron(Z, Z))
    left, right = [mix(words, approx) for words in channels]
    prod_state = 2*(left@right+right@left)
    ev, v = np.linalg.eigh(prod_state)
    Q = centered((v*(-np.log(ev)))@adj(v))
    first = move(frame, np.kron(I, Z)+np.kron(Z, I))
    sine_sq = 1-abs(np.vdot(Q, first))**2/(np.vdot(Q, Q)*np.vdot(first, first)).real
    b = norm(approx-prod_state)
    rhs = sum((norm(move(u, approx)-approx)+2*b)**2 for u in motions)/(2*ev[0]**2)
    observed = sum(norm(move(u, Q)-Q)**2 for u in motions)/2
    assert 0 < sine_sq <= observed/(lam[1]*norm(Q)**2)+tol
    assert observed <= rhs < lam[1]*norm(Q)**2
    assert 288*np.exp(-180000*.01**2/2) < .05
    close(lam[1]-4*6*.01, .76)
    print("At a measured second eigenvalue of one the fixed-Gram lower bound is 0.76.")


def qubit_qutrit():
    # Nine nonorthogonal rank-one projections on a qutrit.
    local = [np.kron(a, np.eye(3)) for a in (X, Z)]
    for k in range(3):
        v = np.array([0, 1, -np.exp(2j*np.pi*k/3)])/sqrt(2)
        for j in range(3):
            x = np.roll(v, j)
            local.append(np.kron(I, 2*np.outer(x, x.conj())-np.eye(3)))
    u = np.diag(np.exp(.61j*np.arange(6)))
    v = np.eye(6, dtype=complex)
    for i, j in ((1, 3), (2, 4)):
        v[np.ix_([i, j], [i, j])] = (I-1j*X)/sqrt(2)
    source = np.kron(np.diag([2., 1.])/3, np.diag([4., 2., 1.])/7)
    lam, G, M, *_ = experiment(local, [u, v], source, [2, 3])
    assert np.linalg.norm(G-np.eye(len(G))) > .1
    # Independent perturbations within the per-return error allowance.
    r = len(G)
    eta = .00001
    for _ in range(32):
        dG = rng.uniform(-2*eta, 2*eta, G.shape)
        dG = (dG+dG.T)/2
        dT = rng.uniform(-2*eta, 2*eta, G.shape)
        hat = G+dG
        hat_m = M+2*dG-dT-dT.T
        vals, vec = np.linalg.eigh(hat)
        g = vals[0]
        w = (vec/np.sqrt(vals))@vec.T
        observed = np.linalg.eigvalsh(w@hat_m@w)[1]
        bound = (observed-8*r*eta/g)/(1+2*r*eta/g)
        assert g > 2*r*eta and 0 < bound <= lam[1]+tol
    print("32 perturbed nonorthogonal Gram and motion estimates retain a positive lower bound.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    two_qubits()
    qubit_qutrit()
    print("PASS. Synthetic matrices only. Absolute comparison tolerance 1e-8.")
