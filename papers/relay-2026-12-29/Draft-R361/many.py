"""Parallel CHSH, entropy and interaction rank. Finite checks, not observations."""
from fractions import Fraction as F
from itertools import product
from math import comb, exp, log, sqrt, acos, pi
import numpy as np


def certificate(x):
    # Lower and upper bounds for exp(x) on [0,1].
    assert 0 <= x <= 1
    total = term = F(1)
    for i in range(1, 22):
        term *= x/i
        total += term
    return total, total + term*x/22/(1-x/23)


def mgf(s,t):
    return (exp(s)+sum(comb(t,k)*exp(s*abs(2*k/t-1)) for k in range(t+1))/2**t)/2


def noisy():
    s,t = F(11,20),12
    up = (certificate(s)[1]+sum(comb(t,k)*certificate(s*abs(F(2*k,t)-1))[1]
               for k in range(t+1))/2**t)/2
    gap = s*F(7,10)-t*F(195,100000)
    assert gap == F(3616,10000)
    assert up < certificate(gap)[0]
    print("w>=.85: rational exponential enclosure proves 0.00195 nats per entry.")
    print("Coefficient (rounded)",format((float(s)*.7-log(mgf(float(s),t)))/t,'.10f'))
    # Every deterministic mapping of 2 input bits to 2 output bits.
    signs = np.array(list(product([1., -1.],repeat=8))).reshape(256,4,2)
    bits = np.array(list(product([0,1],repeat=2)))
    axes = 1-2*bits[:,None,:]*bits[None,:,:]
    for m in [2,5,12]:
        a = float(s)/m
        payoff = sum(np.exp(a*((signs[:,x,None,:]*signs[None,:,y,:])*axes[x,y]).sum(-1))
                 for x,y in product(range(4),repeat=2))/16
        assert np.max(payoff)**m <= mgf(float(s),m)**2+1.e-11
    print("65,536 pairs of whole-list answer functions for N=2. Three moment bounds checked.")


def close(a,b):
    assert np.max(np.abs(a-b)) < 2.e-9


def rotations():
    z,x = np.diag([1.,-1.]),np.eye(2)[::-1]
    for n in range(1,5):
        d = 2**n
        u = np.eye(1,d*d)[0]
        target = np.eye(d).reshape(-1)/sqrt(d)
        v = (sqrt(d)*target-u)/sqrt(d-1)
        g = 1j*(np.outer(v,u)-np.outer(u,v))
        theta = acos(1/sqrt(d))
        vals,vecs = np.linalg.eigh(g)
        close(np.max(abs(vals)),1.)
        close(vecs @ (np.exp(-1j*theta*vals)*vecs[0].conj()),target)
        reshaped = g.reshape((d,)*4).transpose(0,2,1,3).reshape(d*d,d*d)
        rank = np.linalg.matrix_rank(reshaped,1.e-9)
        assert rank == 2*(d-1) and np.count_nonzero(abs(vals)>1.e-10)==2
        for i in range(n):
            def embed(b):
                return np.kron(np.eye(2**i),np.kron(b,np.eye(2**(n-i-1))))
            a0,a1 = embed(z),embed(x)
            b0,b1 = (a0+a1)/sqrt(2),(a0-a1)/sqrt(2)
            close((np.kron(a0,b0+b1)+np.kron(a1,b0-b1)) @ target,2*sqrt(2)*target)
        print(f"N={n}  global angle {theta:.9f}  operator rank {rank:2d}  pairwise upper {n*pi/4:.9f}")


def entropy(a,d):
    p = np.linalg.svd(a.reshape(d,d),compute_uv=False)**2
    p = p[p>0]
    return -p @ np.log(p)


def rates():
    rng = np.random.default_rng(361)
    for d,r in product([2,3,5,8],[1,2,4,9,20]):
        def herm():
            a = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
            return a+a.conj().T
        for _ in range(4):
            h = sum(np.kron(herm(),herm()) for _ in range(r))
            e,v = np.linalg.eigh(h)
            op = max(abs(e))
            h /= op
            e /= op
            p = rng.dirichlet(np.full(d,1.5))
            state = np.diag(np.sqrt(p)).reshape(-1)
            c = v.conj().T @ state
            def ent(t):
                return entropy(v @ (np.exp(-1j*t*e)*c),d)
            diag = np.arange(d)*(d+1)
            a = h[np.ix_(diag,diag)]*np.sqrt(np.outer(p,p))
            l = np.log(p[:,None]/p[None,:])/2
            speed = 2*abs(np.sum(a*l))
            eps=1.e-6
            close(abs((ent(eps)-ent(-eps))/(2*eps)), speed)
            assert speed <= (2*sqrt(r) if r<=7 else exp(1)*log(r))+1.e-10
            for z in [-1+.2j,-.42+.9j,1.37j,.6-.3j,1-.3j]:
                assert abs(np.sum(a*np.exp(z*l))) <= r**(abs(z.real)/2)+1.e-10
    print("80 entropy derivatives and 400 complex strip checks passed.")


if __name__ == '__main__':
    noisy()
    rotations()
    rates()
