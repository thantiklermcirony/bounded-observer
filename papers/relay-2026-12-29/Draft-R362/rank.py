"""Internal access, generator rank and the single new preparation in Rank.md."""
from fractions import Fraction as F
from math import comb, pi
import numpy as np


def modular_rank(a, p=65521):
    # Independence modulo a small prime certifies ordinary integer independence.
    # A reduced product of two entries is below 2**32 before reduction.
    h = a.copy() % p
    r = 0
    for col in h.T:
        hits = np.flatnonzero(col[r:])
        if not len(hits):
            continue
        k = r + hits[0]
        h[[k, r]] = h[[r, k]]
        h[r] = h[r] * pow(int(col[r]), -1, p) % p
        h[r+1:] = (h[r+1:] - col[r+1:, None] * h[r]) % p
        r += 1
    return r


def realign(a, d):
    return a.reshape(d,d,d,d).transpose(0,2,1,3).reshape(d*d,d*d)


def main():
    seed = np.array([[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]],
                    dtype=np.int64)
    s = np.kron(seed, seed)
    d = len(s)
    n = d*d
    eye = np.eye(d, dtype=np.int64)
    one = np.ones_like(s)
    assert np.array_equal(s @ s, d*eye)
    assert np.all(np.diag(s)==1) and np.all(s[:,0]==1)
    w = s-2*eye
    assert np.array_equal(w @ (s+2*eye), (d-4)*eye)
    assert np.array_equal((s+2*eye)**2, 8*eye+one)
    g = w.ravel()
    j = np.kron(one-eye, s-eye)
    twist = g[:,None]*j*g[None,:]
    for a in [j, twist]:
        for axis in [0,1]:
            assert not a.reshape(d,d,d,d).trace(axis1=axis,axis2=axis+2).any()
    assert modular_rank(realign(j,d))==1
    assert modular_rank(realign(twist,d))==d*d-d
    singular = np.linalg.svd(realign(twist,d),compute_uv=False)
    assert singular[d*d-2*d-1] >= (np.sqrt(d)-2)**2-1.e-9
    print("d=16. Exact crossing ranks 1 and 240. Both partial traces vanish.")

    # After clearing denominators, max matrix entry is 4096. Matrix-vector
    # products with 256 terms and reduced coordinates fit signed int64.
    a = 4096*j+np.diag(np.arange(n,dtype=np.int64))
    cols = np.zeros_like(a)
    v = np.zeros(n, dtype=np.int64)
    v[0] = 1
    for k in range(n):
        cols[:,k] = v
        v = a @ v % 65521
    assert modular_rank(cols)==n
    print("Integer Krylov certificate. One product launch spans all 256 dimensions.")

    def flight(h):
        e,u = np.linalg.eigh(h/4096)
        def at(t):
            return (u*np.exp(-1j*t*e)) @ u.T
        return at
    u0,u1 = flight(a),flight(g[:,None]*a*g[None,:])
    rng=np.random.default_rng(362)
    lengths=[.01,.041,.073,.112,.64]
    pairs=[(u0(t),u1(t)) for t in lengths]
    for x,y in pairs:
        assert np.allclose(g[:,None]*x*g[None,:],y,rtol=0,atol=1.e-10)
    for _ in range(20):
        v = np.eye(n,dtype=complex)[:,0]
        z = v.copy()
        for x,y in pairs:
            mask=np.exp(1j*rng.normal(size=(2,d)))
            mask=np.kron(*mask)
            v,z=x @ (v*mask), y @ (z*mask)
            assert max(abs(z-g*g[0]*v)) < 1.e-10
    print("100 masked flight prefixes checked, including all joint basis outputs.")

    # A known mixing control plus labelled projectors exposes a sign loop.
    # For launch 00, mixer to 10, hop to 21, hop to 00 the loop sign flips.
    for h,sign in [(j,1),(twist,-1)]:
        assert h[2*d+1,d]*h[0,2*d+1]==sign*j[2*d+1,d]*j[0,2*d+1]
    t=pi/(2*np.sqrt(d)*(d-1))
    start=np.kron(np.ones(d)/np.sqrt(d),np.eye(d)[1])
    def leave(f):
        return 1-np.linalg.norm((f(t) @ start).reshape(d,d)[:,1])**2
    p0,p1=leave(u0),leave(u1)
    ideal0=1-1/d
    ideal1=ideal0*(4/d**2+(1-4/d**2)*np.sin(pi/(2*(d-1)))**2)
    assert max(abs(p0-ideal0),abs(p1-ideal1)) <= t*(n-1)/4096
    assert p0>=.935 and p1<.03
    print(f"One extra left preparation. Right departure probabilities {p0:.8f}, {p1:.8f}.")

    # Rational worst-case bounds using pi < 22/7.
    assert F(22,7)/120*F(255,4096) < F(1,400)
    assert F(15,16)-F(1,400)==F(935,1000)
    assert F(1,64)+(F(22,7)/30)**2+F(1,400)<F(3,100)
    assert comb(11,6)*F(65,1000)**6<F(35,10**6)
    print("11-shot decision. Conditional model error below 35 per million.")


if __name__ == "__main__":
    main()
