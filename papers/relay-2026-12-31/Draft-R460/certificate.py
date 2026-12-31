"""R460. Exact-rank and signed-preparation checks using small integer matrices."""
from fractions import Fraction as Q
from itertools import permutations
from math import factorial
import numpy as np


def rank(rows):
    pivots = {}
    for row in rows:
        v = list(map(lambda x: Q(int(x)), row))
        for i in sorted(pivots):
            if v[i]:
                v = [x-v[i]*y for x,y in zip(v, pivots[i])]
        j = next((j for j,x in enumerate(v) if x), None)
        if j is not None:
            pivots[j] = [x/v[j] for x in v]
    return len(pivots)


def gram_rank(words, R):
    return rank([[int(np.trace(a.T@b@R)) for b in words] for a in words])


def basis(generators, R):
    B = [np.eye(len(R), dtype=np.int64)]
    steps = [1]
    while True:
        old = B.copy()
        for g in generators:
            for a in old:
                trial = B+[g@a]
                if gram_rank(trial, R) > len(B):
                    B = trial
        steps.append(len(B))
        if len(B) == len(old):
            return steps, B


def signed(M, k):
    # Uniform average over permutations. M is an unnormalized positive mixture.
    n = int(np.trace(M))
    power = {a: int(np.trace(np.linalg.matrix_power(M, a))) for a in range(1,k+1)}
    total = 0
    for s in permutations(range(k)):
        left = set(range(k))
        v = 1
        while left:
            i = min(left)
            l = 0
            while i in left:
                left.remove(i)
                i = s[i]
                l += 1
            v *= (-1)**(l-1)*power[l]
        total += v
    return Q(total, factorial(k)*n**k)


def check(R, generators, expected):
    steps,B = basis(generators,R)
    M = sum(b@R@b.T for b in B)
    e = []
    for k in range(1,7):
        e.append(signed(M,k))
        if e[-1] == 0:
            break
    assert len(e)==expected+1 and e[-1]==0 and min(e[:-1])>0
    assert rank(M)==expected
    print("Local ranks",steps,"signed weights",",".join(map(str,e)),"dimension",expected)


def main():
    up = np.diag([1,1,1],-1)
    A = [up,up.T]
    single = np.diag([1,0,0,0])
    H = np.diag([3,1,0,0])
    check(single, A, 4)
    check(H, A, 4)
    check(H, [np.eye(4,dtype=int)], 2)
    assert signed(single,2) == 0 and signed(H,3)==0
    print("Bare ranks 1 and 2 would both miss a reachable dimension of 4.")
    # Power sums one through three identical; a fourth distinct positive mode.
    # Elementary coefficients of three positive roots (.5, .3, .2).
    def base(x):
        return x*(x-Q(1,2))*(x-Q(3,10))*(x-Q(1,5))
    # q(x)=base(x)+1/100000 has a positive root in each interval.
    z = [Q(0),Q(1,10),Q(1,4),Q(2,5),Q(1)]
    signs = [base(t)+Q(1,100000)>0 for t in z]
    assert signs == [True,False,True,False,True]
    assert all(base(t)+Q(1,100000) for t in z)
    print("Rank 3 vs 4: identical moments through 3. Fourth alternating gap 1/100000.")
    # Affine shift assigns no loss to launch |0> at one tick.
    loss = np.diag([1,0,0,0])
    assert int(np.trace(loss@single@loss))==1
    assert int(np.trace(loss@up@single@up.T@loss))==0
    print("Loss invisible on launch. Shift then wait reveals complete loss.")


if __name__ == "__main__":
    main()
