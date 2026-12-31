"""Histories.md. Exhaustive short protocols in small reversible models.
Python 3.11+, NumPy. No trial data or external files.
"""
from itertools import product
from math import ceil, log, log1p

import numpy as np


def same(a, b):
    np.testing.assert_allclose(a, b, atol=1e-11, rtol=0)


def model(n, signs, incoming):
    """The last vertex is the full subset. Act on columns from the right."""
    N = 2**n
    k = np.arange(N)
    ports = []
    for p, twist in enumerate(signs):
        U = np.eye(N)[:, k ^ (1 << (p % n))]
        if twist:
            U[:, -1] *= -1
            if incoming:
                U[:, (N-1) ^ (1 << (p % n))] *= -1
        same(U.T @ U, np.eye(N))
        if incoming:
            same(U, U.T)
        ports.append(U)
    return np.array(ports)


def loss_profiles(n, U, leak):
    """Unnormalized children for both reported signs at every query."""
    N, m = 2**n, len(U)
    ports = np.arange(m)
    masks = 1 << (ports % n)
    # First visits determine the honest transcript. Verify every prefix,
    # collecting only nonzero branches up to the penultimate read.
    rows = np.eye(N)[:1]
    seen = np.array([0])
    word = np.array([0])
    last = np.array([-1])
    for depth in range(n+1):
        mass = (rows**2).sum(axis=1)
        turned = U @ rows.T
        first = (seen[None, :] & masks[:, None]) == 0
        old = (word[None, :] & masks[:, None]) != 0
        next_layer = []
        for b in (0, 1):
            children = ((rows.T[None, :, :] + (-1)**b*turned)/2).transpose(0, 2, 1)
            prob = (children**2).sum(axis=2)/mass[None, :]
            expected = np.where(first, 0.5, old == b)
            if depth == n:
                expected = np.where(seen[None, :] == N-1,
                                    np.where(old == b, 1-leak[:, last], leak[:, last]),
                                    expected)
            same(prob, expected)
            if depth < n:
                p, r = np.nonzero(prob > 1e-12)
                next_layer.append((children[p, r], seen[r] | masks[p],
                                   word[r] | b*masks[p], p))
        if depth < n:
            rows, seen, word, last = [np.concatenate(t) for t in zip(*next_layer)]


def final_pairs(n, U, leak):
    """All final port pairs, one order per completing port, all answer words."""
    size, N = len(U), 2**n
    roots = np.arange(size)
    targets = np.array(list(product((1, -1), repeat=n))).T
    states = np.zeros((size, N, N))
    states[:, 0, :] = 1
    for offset in range(1, n+1):
        p = (roots+offset) % n if offset < n else roots
        states = (states + targets[p % n, None, :]*(U[p] @ states))/2
    same((states**2).sum(axis=1), 1/N)
    signs = targets[roots % n]
    wrong = states[None] - signs[:, None, None, :]*(U[:, None] @ states)
    same((wrong**2).sum(axis=2)*N/4, np.repeat(leak[:, :, None], N, axis=2))


def schedules(n, sharp):
    # Prefix by A, then B or C. Prefix by B, then A.
    for j in (1, 2):
        for i in range(n):
            yield tuple(range(n)) + (j*n+i,)
    for i in range(n-int(sharp)):
        yield tuple(range(n, 2*n)) + (i,)


def controls(n, sharp):
    size = 3*n
    tests = list(schedules(n, sharp))
    assert len(tests) == size-int(sharp)
    invisible = 0
    for signs in product(range(2), repeat=size):
        U = model(n, signs, sharp)
        s = np.asarray(signs)
        if sharp:
            leak = (s[:, None] != s[None, :]) * 2.0**(1-n)
        else:
            leak = np.repeat(s[:, None], size, axis=1) / 2**n
        final_pairs(n, U, leak)
        if n <= 2:
            loss_profiles(n, U, leak)
        detected = sum(leak[t[-1], t[-2]] for t in tests)
        good = len(set(signs)) == 1 if sharp else not any(signs)
        assert (detected == 0) == good
        if good:
            invisible += 1
            same(U, np.tile(U[:n], (3, 1, 1)))
            same(U @ U, np.tile(np.eye(2**n), (size, 1, 1)))
            same(U[:, None] @ U[None, :], U[None, :] @ U[:, None])
    assert invisible == 1+sharp
    print(f"n={n}, reflections={sharp}: {2**size} twists, {len(tests)} schedules, "
          f"{invisible} compatible")


def order_control(n, sharp):
    N = 2**n
    h = np.ones(N)/np.sqrt(N)
    Z = np.diag((-1.)**(np.arange(N) % 2))
    P = np.outer(h, h)
    if sharp:
        P += Z @ P @ Z
    C = Z @ (np.eye(N)-2*P)
    same(C.T @ C, np.eye(N))
    if sharp:
        same(C, C.T)
    # A complete A sheet leaves the normalized state at one basis column.
    same(((C-Z)**2).sum(axis=0)/4, (1+sharp)/N)
    direct = sum(np.linalg.norm((np.eye(N)-s*Z) @ (h+s*C@h)/4)**2 for s in (1, -1))
    same(direct, 1)
    delta_sq = 0.
    for x in range(N):
        s = (-1)**(x % 2)
        after = (h+s*C@h)/2
        after[np.arange(N)//2 != x//2] = 0
        same(after, np.eye(N)[x ^ 1]/np.sqrt(N))
        delta_sq += np.linalg.norm(after-np.eye(N)[x]/np.sqrt(N))**2
    same(delta_sq, 2)


if __name__ == "__main__":
    for n in (1, 2, 3):
        for sharp in (False, True):
            controls(n, sharp)
            order_control(n, sharp)
    for sharp in (False, True):
        n = 16
        p = 2.0**(int(sharp)-n)/(3*n-int(sharp))
        trials = ceil(log(.01)/log1p(-p))
        assert (1-p)**trials <= .01 < (1-p)**(trials-1)
        print(f"16 bits, reflections={sharp}: one exposed schedule, "
              f"loss={p:.10g}, independent trials for 99% detection={trials}")
