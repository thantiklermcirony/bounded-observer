"""Rational certificates for a three-site stationary example. No dependencies."""
from fractions import Fraction as F
from itertools import permutations


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def matvec(A, x):
    return tuple(dot(r, x) for r in A)


def det(A):
    terms = []
    for i, j, k in permutations(range(3)):
        sign = (-1)**((i > j) + (j > k) + (i > k))
        terms.append(sign*A[0][i]*A[1][j]*A[2][k])
    return sum(terms)


def matrix(m, t):
    v = (1,-2,1)
    H = ((-1,1,0),(1,-2,1),(0,1,-1))
    return tuple(tuple(H[i][j] - F(m-3, 6)*v[i]*v[j] + t*(i == j == 0)
                       for j in range(3)) for i in range(3))


def polynomial(m, t, x):
    return 6*x*(x+1)*(x+m) - t*(2*(x+1)*(x+m)+3*x*(x+m)+x*(x+1))


def roots(m, t):
    # Matrix t is on site 1. Distinct sign brackets certify all three roots.
    A = matrix(m,t)
    for x in range(4):
        B = [[x*(i == j) - A[i][j] for j in range(3)] for i in range(3)]
        assert polynomial(m,t,x) == 6*det(B)
    out = []
    for c in (0,-1,-m):
        lo,hi = (F(c), F(c)+t) if t>0 else (F(c)+t, F(c))
        p = polynomial(m,t,lo)
        assert p*polynomial(m,t,hi) < 0
        for _ in range(55):
            mid = (hi+lo)/2
            w = polynomial(m,t,mid)
            if not w:
                lo = hi = mid
                break
            if p*w < 0:
                hi = mid
            else:
                lo = mid
        out.append((lo,hi))
    assert all(a[0] > b[1] for a,b in zip(out,out[1:]))
    assert out[0][1] < 2 and out[1][0] > -2 > out[2][1]
    return out


def show(lo,hi):
    k=10**9
    return f'[{int(lo*k//1)/k:.9f}, {-int((-hi*k)//1)/k:.9f}]'


def solve(rows):
    A=[list(map(F,row)) for row in rows]
    for i in range(len(A)):
        p=next(j for j in range(i,len(A)) if A[j][i])
        A[i],A[p]=A[p],A[i]
        A[i]=[v/A[i][i] for v in A[i]]
        for j in range(len(A)):
            if i!=j:
                A[j]=[v-A[j][i]*w for v,w in zip(A[j],A[i])]
    return [a[-1] for a in A]


def recover():
    from math import prod
    from itertools import combinations
    # Inverse interlacing recipe creates the synthetic observations.
    E=list(map(F,[0,-1,-2,-3,-4,-5,-7,-12]))
    X=[e+F(1,4) for e in E]
    t=sum(X)-sum(E)
    w=[-prod(e-x for x in X)/prod(e-y for y in E if y!=e)/t for e in E]
    assert min(w)>0 and sum(w)==1 and t==2
    assert all(sum(p/(x-e) for e,p in zip(E,w))==1/t for x in X)
    print('Six visible spectral weights',*(str(v) for v in w[:6]))
    # From this point the inverse calculation uses only visible inputs.
    known=list(zip(E[:6],w[:6]))
    shifted=X[:6]
    def R(x,y):
        return -sum(p/((x-e)*(y-e)) for e,p in known)
    M=[[R(x,y) for y in shifted[1::2]] for x in shifted[::2]]
    assert det(M)==0
    minors=[M[i][j]*M[k][l]-M[i][l]*M[k][j]
            for i,k in combinations(range(3),2) for j,l in combinations(range(3),2)]
    assert len(minors)==9 and min(minors)>0
    print('Visible divided-difference matrix has exact rank 2.')
    # Rigorous entrywise interval radii from corners, using the first
    # and last row/column. Unshifted levels and weights are fixed here.
    def entry(i,j,tol):
        x,y=shifted[i],shifted[j]
        lo=hi=0
        for e,p in known:
            assert min(abs(x-e),abs(y-e))>tol
            vals=[-p/((x-e+u)*(y-e+v)) for u in (-tol,tol) for v in (-tol,tol)]
            lo+=min(vals)
            hi+=max(vals)
        assert 0<lo<=R(x,y)<=hi
        return lo,hi
    tol=F(1,10**7)
    a,b,c,d=(entry(i,j,tol) for i in (0,4) for j in (1,5))
    lower=a[0]*d[0]-b[1]*c[1]
    upper=a[1]*d[1]-b[0]*c[0]
    print('At 1e-7 shifted-level error, corner minor',show(lower,upper))
    assert lower>0
    # Monic denominator degree two. Rational flux through first five roots.
    def visible(x):
        return sum(p/(x-e) for e,p in known)
    def equation(x):
        y=visible(x)
        return [1,x,x*x,-y,-x*y,x*x*y]
    n0,n1,n2,d0,d1=solve([equation(x) for x in shifted[:5]])
    def den(x):
        return x*x+d1*x+d0
    def num(x):
        return n2*x*x+n1*x+n0
    assert all(den(x) and visible(x)==num(x)/den(x) for x in shifted)
    assert n2!=0
    assert (d0,d1)==(84,19)
    assert den(-7)==den(-12)==0
    hidden=[-num(z)/(2*z+d1) for z in (-7,-12)]
    print('Recovered denominator x^2 +',d1,'x +',d0,'and strength',1/n2)
    print('Hidden sites in the spectrum',-7,-12,'with weights',*(str(v) for v in hidden))
    print('Sixth visible shifted root checks the recovered response.')
    assert 1/n2==t and hidden==w[6:]

def main():
    for m in (3,6):
        for v,E in [((1,1,1),0),((1,0,-1),-1),((1,-2,1),-m)]:
            assert matvec(matrix(m,0),v)==tuple(E*x for x in v)
    print('Same retained eigenvectors and clock labels q=0,1. Hidden q=3 or 6.')
    for t in (F(1,2), F(-1,2)):
        original, rival = roots(3,t), roots(6,t)
        print('Offset',str(t))
        for j in range(2):
            a,b=original[j]
            c,d=rival[j]
            print(' q',j+1,show(-b,-a),'vs',show(-d,-c),'gap',show(a-d,b-c))
            assert a>d
    # Compare arbitrary *common* gain in the rival to the actual gain.
    # Monotonicity gives at least one signed gap at least this large.
    for t in [F(1,2),F(1,4),F(1,8),F(1,16),F(1,32)]:
        opts=[]
        for j in range(2):
            gaps=[]
            for s in (t,-t):
                a,b=roots(3,s)[j]
                c,d=roots(6,s)[j]
                gaps.append((a-d,b-c))
            opts.append((min(x for x,y in gaps),min(y for x,y in gaps)))
        print('t',str(t),'signed guarantee, ranks 1,2',*(show(*o) for o in opts))
        if t==F(1,2):
            assert opts[1][0]>F('0.0036844')
    recover()
    print('PASS')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    main()
