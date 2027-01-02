"""R573. Exact sample checks for Shapes.md. Standard Python, assertions on."""
from fractions import Fraction as F
from itertools import combinations
from math import prod


if not __debug__:
    raise RuntimeError("Enable assertions")


def reduce_rows(M):
    A = [[F(x) for x in row] for row in M]
    rank = 0
    for j in range(len(A[0])):
        pivot = next((i for i in range(rank, len(A)) if A[i][j]), None)
        if pivot is None:
            continue
        A[rank], A[pivot] = A[pivot], A[rank]
        A[rank] = [x/A[rank][j] for x in A[rank]]
        for i, row in enumerate(A):
            if i != rank and row[j]:
                A[i] = [x-row[j]*y for x, y in zip(row, A[rank])]
        rank += 1
    return rank, A


def rank(M):
    return reduce_rows(M)[0]


def inverse(M):
    n = len(M)
    r, A = reduce_rows([row+[int(i == j) for j in range(n)] for i, row in enumerate(M)])
    assert r == n and all(row[i] == 1 for i, row in enumerate(A))
    return [row[n:] for row in A]


def distance2(a, b):
    return sum((x-y)**2 for x, y in zip(a, b))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def scores(d, bent):
    # Two determinant-one edge bases, both sharing squared length q_01 = 1.
    P = [[0]*d]+[[int(i == j or (bent and j < i)) for j in range(d)] for i in range(d)]
    E = list(combinations(range(d+1), 2))
    q = [distance2(P[i], P[j]) for i, j in E]
    G = [[dot(x,y) for x in P[1:]] for y in P[1:]]
    A = inverse(G)
    # Columns of G^-1 B, transposed.
    R = [[-sum(row) for row in A]]+A
    g = [[-sum(r)]+r for r in R]
    assert all(sum(row) == 0 for row in g)
    angle = [[] for e in E]
    volume = []
    for e in E:
        def dq(i, j):
            return F(tuple(sorted((i,j))) == e)
        D = [[(dq(0,i)+dq(0,j)-dq(i,j))/2 for j in range(1,d+1)]
             for i in range(1,d+1)]
        volume.append(sum(dot(x,y) for x,y in zip(A,D))/2)
        dg = [[-dot([dot(t,r) for t in D],s) for s in R] for r in R]
        for k, (i, j) in enumerate(E):
            # dtheta multiplied by the strictly positive transverse Gram root.
            assert g[i][i]*g[j][j] > g[i][j]**2
            angle[k].append(dg[i][j] - g[i][j]*(dg[i][i]/g[i][i]+dg[j][j]/g[j][j])/2)
    assert all(dot(r,q) == 0 for r in angle)
    assert dot(volume,q) == F(d,2)
    assert rank(angle) == len(E)-1
    for i in range(len(E)):
        assert rank(angle[:i]+angle[i+1:]+[volume]) == len(E)
    return angle, volume


def check_shapes(d):
    a, va = scores(d, False)
    b, vb = scores(d, True)
    n = len(a)
    # Independent channel ranks equal the rank of stacked score rows.
    # Equal volumes let us use the sum of log-volume rows for the scale coin.
    for shared in (0, 1):
        left = [r+[0]*(n-shared) for r in a]
        right = [([r[0]]+[0]*(n-1)+r[1:]) if shared else ([0]*n+r) for r in b]
        total = va+vb
        if shared:
            total = [va[0]+vb[0]]+va[1:]+vb[1:]
        r = rank(left+right+[total])
        assert r == 2*n-1
        print(f"d={d} shared edges={shared} variables={2*n-shared} Fisher rank={r}")
    print(f"  Two simplices checked separately, all {2*n} single omissions full rank")


def check_refinement(d):
    # Unit orthosimplex, parent vertices 0,e_1,...,e_d.
    P = [[0]*d]+[[int(i == j) for j in range(d)] for i in range(d)]
    h2 = [F(1,d)]+[F(1)]*d
    lam = [F(2*i,(d+1)*(d+2)) for i in range(1,d+2)]
    assert sum(lam) == 1
    # The old volume is multiplied by H_i / h_i in each new child.
    assert all(x > 0 for x in lam)
    bound = min(h*x*x for h,x in zip(h2,lam))
    heights = []
    for z in (-bound/2, F(0), F(1)):
        r = [distance2(v,lam[1:])+z for v in P]
        foot = [(1+r[0]-s)/2 for s in r[1:]]
        assert foot == lam[1:] and r[0]-dot(foot,foot) == z
        H2 = [h*x*x+z for h,x in zip(h2,lam)]
        assert min(H2) > 0
        if z == 0:
            assert [a/b for a,b in zip(H2,h2)] == [x*x for x in lam]
        heights.append(prod(H2))
    assert heights[0] < heights[1] < heights[2]
    # Directly compute the determinant of the categorical information.
    C = [[F(i == j)/lam[i]+1/lam[0] for j in range(1,d+1)] for i in range(1,d+1)]
    det = 1
    for i, row in enumerate(C):
        det *= row[i]
        for j in range(i+1,d):
            C[j] = [x-C[j][i]*y/row[i] for x,y in zip(C[j],row)]
    assert det*prod(lam) == 1


if __name__ == "__main__":
    for dim in (2,3,4):
        check_shapes(dim)
        check_refinement(dim)
    # After extracting pi^5 the tetrahedron integral is int_0^1 x^2(1-x)^2 dx.
    assert F(1,3)-F(2,4)+F(1,5) == F(1,30)
    # Triangle metric determinant and normalized translated-area integral.
    assert 2*2-1*1 == 3
    for count in (1,2,8):
        assert F(1,3)*F(1,2*count+1) == F(1,6*count+3)
    print("Tetrahedron integral factor 1/30 and triangle area factor sqrt(3)/2")
    print("Refinement heights and categorical determinants checked in d=2,3,4")
