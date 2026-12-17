"""Numbers for the closed map. Nothing here is needed for the proofs. It is a second look from another side."""
import numpy as np
rng = np.random.default_rng(20261217)

def state(d, r):
    z = rng.normal(size=(d, r)) + 1j * rng.normal(size=(d, r))
    return z / np.linalg.norm(z)

print("1. Nearly every small place is almost empty: mean of tr (rho - 1/d)^2, 4000 random wholes each")
for d, r in [(2, 2), (2, 8), (3, 9), (4, 32), (2, 128)]:
    m = np.mean([np.sum(np.abs(p @ p.conj().T - np.eye(d) / d) ** 2) for p in (state(d, r) for _ in range(4000))])
    f = (d * d - 1) / (d * (d * r + 1))
    print(f"   part {d}, rest {r}: counted {m:.5f}, formula {f:.5f}")

print("2. A box of ten smallest records empties one by one: doubt outside, and the most that what is left allows (in units of log 2)")
whole = state(1024, 1).ravel()
for k in range(11):
    s = np.linalg.svd(whole.reshape(2 ** k, 2 ** (10 - k)), compute_uv=False) ** 2
    s = s[s > 1e-15]
    print(f"   {k:2d} out: doubt {max(0.0, -np.sum(s * np.log2(s))):6.3f}, limit {min(k, 10 - k):2d}")

print("3. Whoever is sure is alone: largest entry of rho - rho_A x rho_E when A is sure, and when it is not")
v = state(3, 1).ravel(); e = state(4, 4); e = e @ e.conj().T
rho = np.kron(np.outer(v, v.conj()), e)
def miss(rho, n, m):
    t = rho.reshape(n, m, n, m)
    return np.abs(rho - np.kron(np.einsum("ikjk->ij", t), np.einsum("ikil->kl", t))).max()
p = state(12, 1).ravel()
print(f"   sure: {miss(rho, 3, 4):.1e}; a random pair: {miss(np.outer(p, p.conj()), 3, 4):.2f}")

print("4. What spills is what pushes: random loops that close round every box")
sg = np.array([-1.0, 1, 1, 1]); worst = 0
for _ in range(200):
    F = rng.normal(size=(4, 4)); F = F - F.T
    A = rng.normal(size=(4, 4, 4)); A = A + A.transpose(1, 0, 2)          # second steps of a name, alike in their order
    G = np.einsum("abc->abc", A) - A.transpose(0, 2, 1)                    # G[a,b,c] = d_a (d_b A_c - d_c A_b)
    box = G + G.transpose(2, 0, 1) + G.transpose(1, 2, 0)
    flows = np.einsum("a,aac->c", sg, G)
    spill = np.einsum("a,c,aac,dc->d", sg, sg, G, F) + np.einsum("a,c,ac,adc->d", sg, sg, F, G) - 0.5 * np.einsum("a,c,ac,dac->d", sg, sg, F, G)
    worst = max(worst, np.abs(box).max(), np.abs(spill - np.einsum("c,dc,c->d", sg, F, flows)).max())
print(f"   largest miss: {worst:.1e}")

print("5. How much room there is, if the largest empty edge is that of our sky")
lam, lp2 = 1.1e-52, 2.612e-70
print(f"   log room = 12 pi / Lambda / (4 lp^2) = {12 * np.pi / lam / (4 * lp2):.2e}")