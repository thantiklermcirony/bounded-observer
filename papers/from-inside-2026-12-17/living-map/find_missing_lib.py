import numpy as np


def hops(A):
    n = len(A); H = np.full((n, n), 99); N = [np.where(A[i])[0] for i in range(n)]
    for s in range(n):
        H[s, s] = 0; front = [s]; d = 0
        while front:
            d += 1; nxt = []
            for a in front:
                for b in N[a]:
                    if H[s, b] == 99: H[s, b] = d; nxt.append(b)
            front = nxt
    return H


def auc(pos, neg):
    allv = np.concatenate([pos, neg]); o = np.argsort(allv, kind="stable"); r = np.empty(len(allv)); r[o] = np.arange(1, len(allv) + 1)
    for v in np.unique(allv):  # ties share their rank
        m = allv == v
        if m.sum() > 1: r[m] = r[m].mean()
    return 1 - (r[:len(pos)].sum() - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg))
