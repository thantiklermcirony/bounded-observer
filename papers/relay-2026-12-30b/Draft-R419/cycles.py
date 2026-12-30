"""Check whole cyclic processors at small sizes and their local actions at larger sizes."""
from itertools import product
from math import sqrt, pi, cos
import numpy as np


def check(n):
    e = np.eye(n)
    edges = [(i,(i+1)%n) for i in range(n)]
    # The pure qubit rays repeat after n turns through angle beta/2 up to sign.
    beta = pi*(1-1/n) if n%2 else pi
    q = np.array([[cos(j*beta/2),np.sin(j*beta/2)] for j in range(n)])
    w = {}
    p = (1+np.sin(beta/2))/2
    for i in range(n):
        a,b = q[i-1],q[i]
        _,vec = np.linalg.eigh(np.outer(a,a)-np.outer(b,b))
        for t,j,target in [(1,(i-1)%n,a),(0,(i+1)%n,b)]:
            bra = vec[:,t]
            w[i,j] = bra * np.sign(bra@target)
            assert abs(w[i,j]@target-sqrt(p))<1.e-12
    # Stack the actual Kraus operators and evaluate signed and endpoint scores.
    K = np.zeros((n,n,n,2))
    for t,(a,b) in enumerate(edges):
        K[t,b,a] = w[a,b]
        K[t,a,b] = w[b,a]
    F = K.reshape(n*n,2*n)
    assert np.max(np.abs(F.T@F-np.eye(2*n)))<1.e-12
    colors = [t%2 for t in range(n)]
    if n%2:
        colors[-1] = 2
    small = np.zeros((max(colors)+1,n,n,2))
    for t,color in enumerate(colors):
        small[color] += K[t]
    skinny = small.reshape(-1,2*n)
    assert np.max(np.abs(skinny.T@skinny-np.eye(2*n)))<1.e-12
    score = 0
    for t,(a,b) in enumerate(edges):
        for x,endpoint in [(e[a],True),(e[b],True),((e[a]+e[b])/sqrt(2),False),
                           ((e[a]-e[b])/sqrt(2),False)]:
            amplitudes = np.einsum('kajd,d,j,a->k',K,q[t],x,x)
            ret = amplitudes@amplitudes
            via_small = np.einsum('kajd,d,j,a->k',small,q[t],x,x)
            assert abs(ret-via_small@via_small)<1.e-12
            score += ((1-ret)/6 if endpoint else ret/3)/n
    assert abs(score-(1+2*p)/3)<1.e-12
    binary = 1-(5-2*sqrt(2))/(6*n) if n%2 else 1
    if n<=15:
        best = max(sum(code[i]!=code[i-1] for i in range(n))
                   for code in product((0,1),repeat=n))
        assert best == n-(n%2)
    print('%2d   %.9f   %.9f   %.9f   %.9f' %
          (n,1-(n%2)/(2*n),p,binary,score))


if __name__ == '__main__':
    print(' n   route bit     route qubit   joint bit     joint qubit')
    for n in list(range(3,16))+[21,31]:
        check(n)
    print('Both full and compressed cyclic isometries and 4n return tests per size passed.')
