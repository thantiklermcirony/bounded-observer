"""R231. Strict dominant energy sector, with the R230 contraction routine."""
from fractions import Fraction as F
from itertools import product, permutations, combinations_with_replacement
from math import prod
from random import Random


def rank(m):
    m = [list(map(F, row)) for row in m]
    n = 0
    for j in range(len(m[0])):
        i = next((i for i in range(n, len(m)) if m[i][j]), None)
        if i is None:
            continue
        m[n], m[i] = m[i], m[n]
        p = m[n][j]
        for i in range(n + 1, len(m)):
            a = m[i][j] / p
            m[i] = [x - a * y for x, y in zip(m[i], m[n])]
        n += 1
    return n


N = range(3)
I = range(4)
sig = (1, -1, -1, -1)
pairs = [(0, 1), (0, 2), (0, 3), (2, 3), (3, 1), (1, 2)]
space = list(combinations_with_replacement(N, 2))


def matrix(f):
    return [[f(i, j) for j in N] for i in N]


def sym(v):
    return matrix(lambda i, j: v[space.index(tuple(sorted((i, j))))])


def tr(a):
    return sum(a[i][i] for i in N)


def dot(a, b):
    return sum(a[i][j] * b[i][j] for i, j in product(N, repeat=2))


def blocks(a, b, c, stress=False):
    r = {}
    for k, (i, j) in enumerate(pairs):
        for l, (p, q) in enumerate(pairs):
            m = ((a, b), (list(zip(*b)), c))[k // 3][l // 3]
            v = m[k % 3][l % 3]
            r[i, j, p, q] = r[j, i, q, p] = v
            r[j, i, p, q] = r[i, j, q, p] = -v

    def R(i, j, p, q):
        return r.get((i, j, p, q), 0)

    assert all(R(i, j, p, q) + R(i, p, q, j) + R(i, q, j, p) == 0
               for i, j, p, q in product(I, repeat=4))
    ric = [[sum(sig[k]*R(k, i, k, j) for k in I) for j in I] for i in I]
    scalar = sum(sig[k]*ric[k][k] for k in I)
    q = sum(sig[i]*sig[j]*ric[i][j]**2 for i, j in product(I, repeat=2))
    sq = sum(prod(sig[i] for i in t)*v**2 for t, v in r.items())
    pn = 0
    for t in permutations(I):
        sign = (-1)**sum(i > j for k, i in enumerate(t) for j in t[k+1:])
        i, j, p, s = t
        pn += sign*sum(sig[k]*sig[l]*R(i, j, k, l)*R(p, s, k, l) for k, l in pairs)
    if stress:return [[ric[i][j]-sig[i]*int(i==j)*scalar/2 for j in I] for i in I]
    return [scalar, pn, sq - 4*q + scalar**2, q]


def check(a, b, c):
    scalar, pn, euler, q = blocks(a, b, c)
    d = matrix(lambda i, j: c[i][j] - a[i][j])
    l = matrix(lambda i, j: c[i][j] + a[i][j])
    s = matrix(lambda i, j: F(b[i][j]+b[j][i], 2))
    w = matrix(lambda i, j: b[i][j] - s[i][j])
    assert tr(b) == 0 and scalar == 2*tr(d) and pn == 8*dot(d, s)
    assert q == dot(l, l)+tr(d)**2-4*dot(w, w)
    assert euler == -8*(dot(a, c)+dot(b, list(zip(*b))))
    assert euler == 2*dot(d, d)-8*dot(s, s)-2*q+2*tr(d)**2
    basis = [sym([int(i == j) for i in range(6)]) for j in range(6)]
    columns = []
    for h in basis:
        j = [-2*tr(h), -8*dot(s, h), -8*dot(c, h), 2*(dot(l, h)-tr(d)*tr(h))]
        m, p = [blocks(matrix(lambda u, v: a[u][v]+t*h[u][v]), b, c) for t in (-1, 1)]
        assert [F(y-x, 2) for x, y in zip(m, p)] == j
        assert m[3]+p[3]-2*q == 2*(dot(h, h)+tr(h)**2)
        columns.append(j)
    if rank(columns) == 4:
        rows = []
        for i, j in combinations_with_replacement(range(6), 2):
            u, v = columns[i], columns[j]
            h, k = basis[i], basis[j]
            row = [2*(dot(h, k)+tr(h)*tr(k))]
            row.extend(u[m]*v[n] + (m != n)*u[n]*v[m]
                       for m, n in combinations_with_replacement(I, 2))
            rows.append(row)
        assert len(rows) == 21 and rank(rows) == 11
        return True
    return False



def test(rho,press,t,u,v):
    assert all(abs(p)<rho for p in press)
    scalar=sum(press)-rho
    d=scalar/2
    L=matrix(lambda i,j:(press[i]-rho-d)*int(i==j))
    B=matrix(lambda i,j:F(t)*int({i,j}=={0,1}))
    D=matrix(lambda i,j:(d/3)*int(i==j)+u*int({i,j}=={0,1})+v*int({i,j}=={1,2}))
    A=matrix(lambda i,j:(L[i][j]-D[i][j])/2)
    C=matrix(lambda i,j:(L[i][j]+D[i][j])/2)
    assert check(A,B,C)
    actual=blocks(A,B,C,stress=True)
    expected=[rho]+list(press)
    assert actual==[[expected[i]*int(i==j) for j in I] for i in I]
    R,P,G,Q=blocks(A,B,C)
    assert R==scalar and Q==rho*rho+sum(x*x for x in press)
    assert Q>(R*R/4 if R<0 else R*R)
    assert P==16*t*u and G==2*R*R/3+4*(u*u+v*v)-16*t*t-2*Q
    # Positive coefficients of the cube vertices in the rest frame
    weights={s:rho*prod((1+s[i]*press[i]/rho)/2 for i in N)
             for s in product((-1,1),repeat=3)}
    assert min(weights.values())>0 and sum(weights.values())==rho
    assert [sum(s[i]*w for s,w in weights.items()) for i in N]==list(press)
    return R,P,G,Q

if __name__=='__main__':
    count=0
    for z in [-5,2,5]:
        for t,u,v in product([1,3],[-2,0,4],[1,5]):
            data=test(F(6),[F(z)+F(j,2) for j in (-1,0,1)],F(t),F(u),F(v))
            count+=1
            if t==1 and u==4 and v==1:print("R P Euler Q",*data)
    print(count,"strict stress examples. All contractions, ranks 4 and 11, positive cube weights verified.")
