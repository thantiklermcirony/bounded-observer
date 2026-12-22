"""Two coherent counters for the alternating singlet test. Python + NumPy.
Direct mode-index queries, including a complex entangled spectator. No randomness.
"""
from math import comb, sqrt
import numpy as np

N = 442
sizes = (2, 3, 4)
overlaps = 1/np.array(sizes)
flips = np.sqrt(1-overlaps**2)


def close(a, b):
    assert np.linalg.norm(a-b) < 3e-11


def count(j, n):
    m = n*n
    return np.sqrt([comb(j, k)*(m-1)**(j-k)/m**j for k in range(j+1)])


def source(n, physical):
    if not physical:
        return np.array([1., 0]), np.array([1/n, sqrt(1-1/n**2)])
    i = np.arange(n)
    x = np.exp(2j*np.pi*np.outer(i, i)/n)/n
    u = np.einsum("il,jk->ijkl", x, np.eye(n)/sqrt(n))
    return u.ravel(), u.transpose(2, 1, 0, 3).ravel()


def query_terms(n, u, v):
    if len(u) == 2:
        def projected(a, odd):
            y = v if odd else u
            return np.outer(a@y, y)
    else:
        def projected(a, odd):
            t = a.reshape(-1, n, n, n, n)
            if odd:  # P12
                y = np.einsum("aiikl,rs->arskl", t, np.eye(n)/n)
            else:  # P23
                y = np.einsum("aijjl,rs->airsl", t, np.eye(n)/n)
            return y.reshape(a.shape)
    return projected


def xor_query(state, odd, projected):
    # Raw scratch answer 0 for yes and 1 for no. Arbitrary scratch input.
    diff = state[:, 0] - state[:, 1]
    t = projected(diff, odd)
    return np.stack((state[:, 1]+t, state[:, 0]-t), axis=1)


def ordinary_step(z, j, projected, omit_sign=False):
    k = np.arange(len(z))
    prev_no = ((j-1-k) % 2 == 1)
    z = xor_query(z, j % 2, projected)
    if not omit_sign:
        z[prev_no, 1] *= -1
    z[~prev_no] = z[~prev_no, ::-1]
    z[:, 1] = np.roll(z[:, 1], 1, axis=0)
    c, s = np.sqrt(1-k[:j+1]/j)[:, None], np.sqrt(k[:j+1]/j)[:, None]
    change, same = z[:j+1, 0], z[:j+1, 1]
    z[:j+1] = np.stack((c*change+s*same, c*same-s*change), axis=1)
    return z


def ordinary(n, limit, physical):
    u, v = source(n, physical)
    projected = query_terms(n, u, v)
    d = 1 << limit.bit_length()
    z = np.zeros((d, 2, len(u)), dtype=complex)
    z[0, 0] = u
    yes, no = u, (v-u/n)/sqrt(1-1/n**2)
    for j in range(1, limit+1):
        z = ordinary_step(z, j, projected)
        if j % 2:
            yes, no = v, (u-v/n)/sqrt(1-1/n**2)
        else:
            yes, no = u, (v-u/n)/sqrt(1-1/n**2)
        flags = (j-np.arange(j+1)) % 2
        expected = count(j, n)[:, None]*np.stack((yes, no))[flags]
        close(z[:j+1, 0], expected)
        close(z[j+1:], 0)
        close(z[:, 1], 0)
    return np.linalg.norm(z[:limit+1, 0]-expected)


def audit_steps(n):
    u, v = source(n, False)
    proj = query_terms(n, u, v)
    # Every column, including used scratch and out-of-range count labels.
    for j in range(1, 8):
        eye = np.eye(32)
        gate = np.array([ordinary_step(row.reshape(8, 2, 2), j, proj).ravel()
                         for row in eye])
        close(gate@gate.T, np.eye(32))
    init = np.zeros((4, 2, 2))
    init[0, 0] = u
    one = ordinary_step(init, 1, proj)
    wrong = ordinary_step(one, 2, proj, True)
    bad = np.linalg.norm(wrong[:, 1])**2
    # Irreversibly dephasing the first count removes the interference.
    decohered = 0.
    for label in (0, 1):
        branch = np.zeros_like(one)
        branch[label] = one[label]
        decohered += np.linalg.norm(ordinary_step(branch, 2, proj)[:, 1])**2
    p = 1/n**2
    close(bad, 2*p*(1-p))
    close(decohered, p*(1-p))
    print(f"n={n} scratch failure at j=2: no sign={bad:.8f} dephased={decohered:.8f}")


def compile_small():
    # Three promise columns in each parity sector. The same gates run for all n.
    f = np.zeros((8, 3))
    f[0] = 1
    gates = []
    for j in range(1, N+1):
        g = np.zeros_like(f)
        q = []
        for bit in [0, 1]:
            same = (np.arange(8)//4 == bit)[:, None]
            incoming = f*np.where(same, overlaps, flips)
            rot, tri = np.linalg.qr(incoming, mode="complete")
            close(rot.T@rot, np.eye(8))
            close(tri[3:], 0)
            g[4*bit:4*bit+3] = tri[:3]
            q.append(rot.T)
        gates.append(q)
        f = g
    return gates, f


def clean_return(z, projected):
    # Independent reconstruction of Recovery.md with actual P12/P23 contractions.
    angles = 2*np.arccos(overlaps)
    coeff = np.array([1., 1.])
    for i, t in enumerate(angles):
        for w in angles[i:]:
            coeff = np.convolve(coeff, [1., -2*np.cos(t+w), 1.])
    a = np.sqrt(coeff/coeff.sum())
    powers = np.arange(-6, 8)
    cols = a[:, None]*np.exp(1j*np.outer(powers, angles))
    basis = np.linalg.qr(cols)[0]
    P = basis@basis.conj().T
    F = np.eye(14)+(1j-1)*P+(-1j-1)*P.conj()
    close(F.conj().T@F, np.eye(14))

    def apply_slots(stack, slots):
        for t in slots:
            active = ((powers >= 0) & (t < 2*powers)) | (
                (powers < 0) & (1 <= t) & (t <= -2*powers))
            block = stack[active].reshape(-1, z.shape[1])
            stack[active] = (2*projected(block, t % 2 == 0)-block).reshape(stack[active].shape)

    # Only the no sector needs the clock. Test return to the prepared clock
    # vector before the inverse preparation, including relative phases.
    stack = a[:, None, None]*z[None, 4:]
    apply_slots(stack, range(14))
    stack = (F@stack.reshape(14, -1)).reshape(stack.shape)
    apply_slots(stack, reversed(range(14)))
    back = (a@stack.reshape(14, -1)).reshape(z[4:].shape)
    close(stack, a[:, None, None]*back[None])
    return np.vstack((z[:4], back))


def small(n, gates, f, decoder):
    u, v = source(n, True)
    projected = query_terms(n, u, v)
    z = np.zeros((8, 2, len(u)), dtype=complex)
    z[0, 0] = u
    for j, pair in enumerate(gates, 1):
        z = xor_query(z, j % 2, projected)
        z[4:, 1] *= -1
        for bit in (0, 1):
            z[:, bit] = pair[bit]@z[:, bit]
        # Swap old high bit and scratch. No projection or discard here.
        z = z.reshape(2, 4, 2, -1).transpose(2, 1, 0, 3).reshape(8, 2, -1)
        close(z[:, 1], 0)
    amp = count(N, n)
    close(np.linalg.norm(z[4:])**2, np.sum(amp[1::2]**2))
    restored = clean_return(z[:, 0], projected)
    close(restored, f[:, sizes.index(n), None]*u)
    final = decoder@restored
    close(final, amp[:, None]*u)
    return np.linalg.norm(final-amp[:, None]*u)


print("Full unitarity checks for steps 1..7 on a 32-dimensional space.")
for n in sizes:
    audit_steps(n)
    ordinary(n, 11, True)
for n in (*sizes, 5, 11):
    ordinary(n, N, False)
print("Universal counter verified at each step: full modes to 11, sector to 442.")
gates, f = compile_small()
basis, tri = np.linalg.qr(f)
target = np.column_stack([count(N, n) for n in sizes])
decode3 = target@np.linalg.inv(tri)
close(decode3.T@decode3, np.eye(3))
decoder = decode3@basis.T
close(target.T@target, f.T@f)
print("Promise circuit: 442 mode queries + 28 controlled reflection slots.")
for n in sizes:
    small(n, gates, f, decoder)
    print(f"n={n} scratch, clock, restored source with spectator, count amplitudes: PASS")
trace_lb = np.max(target**2, axis=1).sum()
assert 2 < trace_lb <= 3
print(f"Minimum output dimension: trace lower bound {trace_lb:.8f}, construction 3.")
print("PASS: absolute vector errors < 3e-11. No hidden count readout before recovery.")
