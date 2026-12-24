"""Exact small tests. Python 3.10+ with the standard library."""
from itertools import combinations_with_replacement as words, permutations
from math import comb, prod
from fractions import Fraction as Q

def kernel(n, degree, lorentz=False):
    # Coordinates are the symmetric derivative entries, without factorials.
    # A nonzero square minor modulo 1009 is also nonzero over the reals.
    p = 1009
    m = (1, -1, -1, -1)
    pivots = {}
    def add(terms):
        row = {}
        for word, value in terms:
            k = tuple(sorted(word))
            row[k] = (row.get(k, 0) + value) % p
            if not row[k]:
                del row[k]
        while row:
            k = max(row)
            if k not in pivots:
                scale = pow(row[k], -1, p)
                pivots[k] = {j: v * scale % p for j, v in row.items()}
                break
            scale = row[k]
            for j,v in pivots[k].items():
                row[j] = (row.get(j,0) - scale*v) % p
                if not row[j]:
                    del row[j]
    def traceless(dim, signs):
        for i in range(dim):
            for j in range(i):
                yield [(i,j,1),(j,i,1)]
            if i:
                yield [(i,i,signs[i]),(0,0,-signs[0])]
    for suffix in words(range(4*n), degree - 2):
        for field in traceless(n,[1]*n):
            for space in traceless(4,m):
                add([((4*a+i,4*b+j)+suffix,c*d)
                     for a,b,c in field for i,j,d in space])
    if lorentz:
        for word in words(range(4*n),degree):
            for i in range(4):
                for j in range(i):
                    terms=[]
                    for h,entry in enumerate(word):
                        a,b=divmod(entry,4)
                        if b in (i,j):
                            v=m[i] if b==j else -m[j]
                            terms.append((word[:h]+(4*a+i+j-b,)+word[h+1:],v))
                    add(terms)
    return comb(4*n+degree-1,degree) - len(pivots)

def det(A):
    n=len(A)
    return sum((-1)**sum(q[i]<q[j] for i in range(n) for j in range(i))
               * prod(A[i][q[i]] for i in range(n)) for q in permutations(range(n)))

def inverse(A):
    return [[(-1)**(i+j)*det([r[:i]+r[i+1:] for t,r in enumerate(A) if t != j])/det(A)
             for j in range(len(A))] for i in range(len(A))]

def dot(A,B):
    return sum(a*b for a,b in zip(A,B))

def mv(A,x):
    return [dot(r,x) for r in A]

def lor(x,y):
    return 2*x[0]*y[0]-dot(x,y)

def direct(n,c):
    # Rank-one variations X+t u k^T make the determinant at most quadratic in t.
    X=[[Q((5*i+7*j+3*i*j+1)%13-6,32) for j in range(4)] for i in range(n)]
    k=[Q(1),Q(-1,2),Q(1,4),Q(-1,3)]
    def M(Y):
        return [[Q(i==j)-c*lor(v,w) for j,w in enumerate(Y)] for i,v in enumerate(Y)]
    A=M(X)
    D=det(A)
    assert all(det([row[:i] for row in A[:i]])>0 for i in range(1,n+1))
    R=inverse(A)
    b=[lor(v,k) for v in X]
    cone=lor(k,k)+c*dot(b,mv(R,b))
    assert cone!=lor(k,k)
    for i,j in words(range(n),2):
        u=[int(t==i)+int(t==j) for t in range(n)]
        def d(t):
            return det(M([[x+t*y*z for x,z in zip(v,k)] for v,y in zip(X,u)]))
        d1=(d(1)-d(-1))/2
        d2=d(1)+d(-1)-2*D
        assert d(2)==D+2*d1+2*d2
        # Divide the Hessian of (1-sqrt(D))/c by sqrt(D).
        assert (d1*d1/(4*D**2)-d2/(2*D))/c == dot(u,mv(R,u))*cone

if __name__ == "__main__":
    assert __debug__, "Keep Python assertions on"
    for n in (2,3,4):
        d4=kernel(n,4,True)
        d5=kernel(n,5)
        print(f"{n} fields. Nullities mod 1009, Lorentz quartic {d4}, unrestricted fifth {d5}")
        assert (d4,d5)==(1+comb(n,4),0)
    for n in (2,3,4,5):
        for c in (-1,1):
            direct(n,c)
    print("Eight exact determinant and principal-symbol checks passed, including both signs.")

    for n in (2,3,4):
        d3=kernel(n,3)
        d4=kernel(n,4)
        print(f"{n} fields. No Lorentz constraints, cubic {d3}, quartic {d4}")
        assert (d3,d4)==(4*n+4*comb(n,3),1+comb(n,4))
