"""TensorChoice.md. Exact finite checks in real arithmetic, Python 3.9+."""
from fractions import Fraction as Q
from itertools import product, permutations
from math import isqrt

I=tuple(range(3))
unit=tuple(tuple(Q(i==j) for j in I) for i in I)


def mul(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in I) for j in I) for i in I)


def combine(*terms):
    return tuple(tuple(sum(c*A[i][j] for c,A in terms) for j in I) for i in I)


def dot(A,B):
    return sum(A[i][j]*B[i][j] for i,j in product(I,repeat=2))


def sym(v,w):
    return tuple(tuple((v[i]*w[j]+v[j]*w[i])/2 for j in I) for i in I)


basis=[sym(unit[i],unit[j]) for i,j in product(I,repeat=2) if i<=j]
zero=combine((0,unit))


def direction(k):
    r=isqrt(sum(x*x for x in k))
    assert r*r==sum(x*x for x in k)
    n=tuple(Q(x,r) for x in k)
    nn=sym(n,n)
    P=combine((1,unit),(-1,nn))
    x,y,z=n
    C=((0,-z,y),(z,0,-x),(-y,x,0))

    def tt(U):
        return combine((1,mul(mul(P,U),P)),(-dot(P,U)/2,P))

    def turn(U):
        return combine((Q(1,2),mul(mul(C,U),P)),(-Q(1,2),mul(mul(P,U),C)))

    assert tt(unit)==turn(unit)==zero
    assert all(tt(sym(u,n))==turn(sym(u,n))==zero for u in unit)
    for U in basis:
        T,J=tt(U),turn(U)
        assert tt(T)==T and tt(J)==J and turn(T)==J
        assert turn(J)==combine((-1,T))
        assert dot(U,T)==dot(T,T) and dot(J,J)==dot(T,T)
        for V in basis:
            assert dot(U,tt(V))==dot(T,V) and dot(U,turn(V))==-dot(J,V)
    for u in list(unit)+[(Q(1),Q(2),Q(-4))]:
        A=sym(u,u)
        assert dot(A,tt(A))==dot(A,P)**2/2
        assert dot(A,turn(A))==0
    U=combine((1,basis[3]),(-1,basis[5]))
    V=combine((2,basis[4]))
    assert dot(V,turn(U))==x*(1+x*x)
    for alpha in [Q(1,9),Q(1),Q(9)]:
        lower=min(alpha/2,2*alpha/(3+alpha))
        assert (2-lower)*(1+alpha-lower)>=2 and 2>=lower
        for U in basis+[combine((1,unit),(3,nn)),P,nn]:
            cost=dot(unit,U)**2+alpha*sum(dot(sym(a,n),U)**2 for a in unit)
            assert cost>=lower*(dot(U,U)-dot(U,tt(U)))


def angular():
    rows=set()
    for v in [(0,0,1),(1,2,2),(2,3,6)]:
        for p in permutations(v):
            for sign in product((-1,1),repeat=3):
                rows.add(tuple(a*b for a,b in zip(p,sign)))
    for row in rows:
        direction(row)
    print(len(rows),"directions. TT and quarter turn, rank-one ambiguity, leakage checks.")


def kernel():
    # Terms multiply e^(p R) p^i R^(-j), omitting a common 1/(4 pi).
    # Differentiate by R at fixed p=i omega.
    def derivative(F):
        out={}
        for (i,j),v in F.items():
            out[i+1,j]=out.get((i+1,j),0)+v
            out[i,j+1]=out.get((i,j+1),0)-j*v
        return out
    def add(*terms):
        out={}
        for c,power,F in terms:
            for (i,j),v in F.items():
                out[i,j+power]=out.get((i,j+power),0)+c*v
        return {a:b for a,b in out.items() if b}
    F={(0,1):1}
    A=derivative(F)
    B=derivative(A)
    assert add((1,0,B),(2,1,A))=={(2,1):1}
    assert add((4,2,B),(-4,3,A))=={(0,5):12,(1,4):-12,(2,3):4}
    # Crossed transverse pair: 1/2 * (p^4 F' + p^2 F''').
    D=derivative(B)
    odd=add((Q(1,2),0,{(i+4,j):v for (i,j),v in A.items()}),
            (Q(1,2),0,{(i+2,j):v for (i,j),v in D.items()}))
    assert odd=={(5,1):1,(4,2):-2,(3,3):3,(2,4):-3}
    print("Axial retarded multiplier verified. Static coefficient 3/(pi R^5).")


def interpolation():
    samples=(Q(0),Q(1),Q(4))
    def estimate(s,ys):
        total=0
        for a,y in zip(samples,ys):
            for b in samples:
                if b!=a:
                    y*=(s-b)/(a-b)
            total+=y
        return total
    def extra(s):
        return 1+(s*(s-1)*(s-4))**2
    for law in (lambda s: Q(1),lambda s: 1+2*s+3*s*s):
        ys=[law(s) for s in samples]
        for s in (Q(2,3),Q(5),Q(36)):
            assert estimate(s,ys)==law(s)
    assert all(extra(s)==1 for s in samples) and extra(2)==17
    for z in (Q(0),Q(1,3),Q(1),Q(12)):
        assert 1-z+z*z==(1-z)**2+z and 1-z+z*z>=Q(3,4)
    assert sum(abs(estimate(Q(2),[Q(a==b) for a in samples]))
               for b in samples)==2
    print("Three frequencies. Exact interpolation and a higher-derivative impostor.")
    print("Squared frequency 2: absolute error amplification 2.")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    angular()
    kernel()
    interpolation()
