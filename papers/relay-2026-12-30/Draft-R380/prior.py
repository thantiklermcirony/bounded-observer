"""Replay the finite support calculations in Prior.md."""
assert __debug__
from math import comb
for D,r,n0,n in [(4,2,117,55),(16,4,1032,623)]:
    assert 100*D**2*comb(n0+r*D**2-1,n0) <= r**n0
    b = 2*r*sum(comb(k+D-1,k)*comb(n-k+(r-1)*D**2-D,n-k)
                for k in range((n+r-1)//r,n+1))
    assert 100*b <= r**n
    print(b/r**n)

from itertools import combinations
import numpy as np
p, N, z = 65521, 1716, 1
W = list(combinations(range(13), 6))
M = np.empty((N,N),dtype=np.int64)
for b in range(0,N,16):
    T = np.empty(32,dtype=np.int64)
    for i in range(32):
        z = 16807*z % 2147483647
        T[i] = z % p
    A = np.eye(4,dtype=np.int64)
    for j in range(13):
        A = A @ T.reshape(2,4,4)[[int(j in w) for w in W]] % p
    M[b:b+16] = A.reshape(N,16).T[:N-b]
det = 1
for j in range(N):
    a = int(M[j,j]) % p
    det = det*a % p
    row = (M[j,j+1:] % p)*pow(a,-1,p) % p
    M[j+1:,j+1:] -= (M[j+1:,j,None] % p)*row
assert det==46314
print(det)

W = """131 232 010 212 313 020 030 121 323 303 202 101
22 3 02 23 31 20 13 2 11 0 21 03 30 01 10 33 1 12 00 32""".split()
z = ''.join(W)
assert [i for i in range(70) if z[i:i+3] in W[:12]] == list(range(0,36,3))
def count(i, left):
    if not left: return int(i == len(z))
    return sum(count(i+len(w),left-{w}) for w in left if z.startswith(w,i))
assert count(36,set(W[12:])) == 1
print("Word check passed.")
