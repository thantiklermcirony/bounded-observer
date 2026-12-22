"""Resources.md. Python 3.11 and NumPy. Exact integers for the tail tests."""
from itertools import product
from math import comb, log2
import numpy as np


def tick(state, coin):
    """Two target bits as integer 0..3. Both tape heads advance modulo length."""
    x, A, B, i, j = state
    A, B = list(A), list(B)
    odd = x in (1, 2)
    first = (not odd) or coin
    second = coin if odd else A[i] != x//2
    if second and A[i] == B[j]:
        if odd:
            x = 3-x
        else:
            A[i], B[j], x = x//2, x//2, 3-x
    return x, tuple(A), tuple(B), (i+first) % len(A), (j+second) % len(B)


def reversibility():
    words = list(product(range(2), repeat=2))
    states = list(product(range(4), words, words, range(2), range(2)))
    for coin in range(2):
        images = [tick(state,coin) for state in states]
        assert set(images) == set(states)
        for (x,A,B,i,j),(y,C,D,h,l) in zip(states,images):
            assert x.bit_count()+sum(A)+sum(B) == y.bit_count()+sum(C)+sum(D)
            even = A[i] == B[j]
            expected = (3*A[i] if x in (0,3) else 3-x if coin else x) if even else x
            assert y == expected
    print("Bijection, excitation count, and target rule: 512 cases passed.")


def capacity(k,p,q,t):
    # b=p/q. Integer weights for holds and for the k-1 possible flips.
    a = q-p
    den = 2*q*q*(k-1)
    x = np.arange(2**k)
    edges = np.arange(k-1)
    rates = np.array([2*p*p,a*a+p*p,a*a+p*p,2*a*a])
    flip = rates[(x[None,:] >> edges[:,None]) & 3]
    other = x[None,:] ^ (3 << edges[:,None])
    hold = den-flip.sum(axis=0)
    both = 2*p*a*(k-1)  # denominator times probability of hold and B advance
    assert min(hold) >= both
    pi = np.array([p**j*a**(k-j) for j in map(int.bit_count,range(2**k))],
                  dtype=object)
    rows = np.vstack((hold,flip)).T/den
    entropy = -np.sum(rows*np.log2(rows),axis=1) @ (pi.astype(float)/q**k)

    # c[d,x] is an integer weight, before normalization, for d second-tape
    # advances and terminal state x. No truncation and no Monte Carlo.
    c = pi[None,:]
    for _ in range(t):
        nxt = np.zeros((len(c)+1,len(x)),dtype=object)
        nxt[:-1] += c*(hold-both)
        nxt[1:] += c*both
        for e in edges:
            y = other[e]
            nxt[1:] += c[:,y]*flip[e,y]
        c = nxt
    counts = c.sum(axis=1)
    total = q**k * den**t
    assert sum(counts) == total
    assert sum(d*w for d,w in enumerate(counts))*q*q == total*t*2*p*a
    assert all(c.sum(axis=0) == pi*den**t)
    m = next(m for m in range(t+1) if 100*sum(counts[m+1:]) <= total)
    print(f"{p}/{q:2d}    {t*entropy:9.5f}   {t*(1+p*a/q**2):8.4f}   "
          f"{2*t*p*a/q**2:8.4f}   {m:3d}   {t+m:4d}   "
          f"{sum(counts[m+1:])/total:.9f}   {sum(counts[m:])/total:.9f}")


def degree(k,t):
    # Highest b coefficient of P^t, multiplied by (k-1)^t.
    x = np.arange(2**k)
    highest = -(k-1)*np.eye(len(x),dtype=object)
    for j in range(k-1):
        highest[x, x^(3<<j)] += 1
    diagonal = np.linalg.matrix_power(highest,t).diagonal()
    target = (-2)**t*sum(comb(k-1,j)*j**t for j in range(1,k))
    assert all(diagonal*2**(k-1) == target)
    print(f"k={k}, t={t}, scaled leading return coefficient {diagonal[0]}.")


def ledger(b):
    # Nonstationary target. Use two bath bits plus the fair coin.
    a = 1-b
    eq = np.array([a*a,a*b,a*b,b*b])
    mu = np.array([0.1,0.3,0.2,0.4])
    reservoir = np.kron(eq, [0.5,0.5])
    out = np.zeros((4,8))
    for x,z,c in product(range(4),range(4),range(2)):
        y,r = x,z
        if z in (0,3):
            if x in (0,3):
                y,r = z,x
            elif c:
                y = 3-x
        out[y,2*r+c] += mu[x]*reservoir[2*z+c]
    dst, bath = out.sum(axis=1), out.sum(axis=0)
    def kl(p,q):
        return np.sum(p*np.log2(p/q))
    lost = kl(mu,eq) - kl(dst,eq)
    stored = kl(bath,reservoir)
    corr = kl(out,np.outer(dst,bath))
    assert abs(lost-stored-corr) < 1e-12
    print(f"One tick, b=1/26. Target KL loss {lost:.8f} = "
          f"bath KL {stored:.8f} + mutual information {corr:.8f} bits.")


def fixed_count(N,r,t):
    # TV distance between the two raw strings equals TV between counts.
    n = 2*t
    denom = comb(N,n)
    hyper = [comb(r,j)*comb(N-r,n-j) for j in range(n+1)]
    bino = [comb(n,j)*r**j*(N-r)**(n-j) for j in range(n+1)]
    assert sum(hyper)==denom and sum(bino)==N**n
    num = sum(abs(u*N**n-v*denom) for u,v in zip(hyper,bino))
    print(f"{N:6d}  {r:4d}   {num/(2*N**n*denom):.9f}")


if __name__ == "__main__":
    reversibility()
    for k,t in [(2,1),(3,4),(6,8),(7,9)]:
        degree(k,t)
    b = 1/26
    ledger(b)
    corr = 2*b*(1-b)
    print(f"k=2 lag-two correlations, reused 1 vs fresh {corr**2:.9f}.")
    print("k=6, t=128, stationary product start, first tape capacity 128.")
    print("  b       path bits    E[used]      E[B]     m    total    Pr(B>m)       Pr(B>m-1)")
    for q in [10,26,50]:
        capacity(6,1,q,128)
    print(f"Exact paths need at least {128*log2(6):.3f} bits of log support, all reserves.")
    print("Fixed total, b=1/26, 256 raw bits read. Upper bound on target path TV.")
    print("     N     r   raw TV")
    for n in [260,520,2600,5200,13000]:
        fixed_count(n,n//26,128)
