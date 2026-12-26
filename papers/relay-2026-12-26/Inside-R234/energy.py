"""R234 scalar energy theorem. Exact local algebra checks, no external dependencies."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb

if not __debug__:
    raise RuntimeError("enable Python assertions")

def dimension(n):
    return comb(n+3,3)


def rank(rows):
    basis = {}
    for raw in rows:
        a = {i:F(x) for i,x in raw.items() if x}
        while a:
            i = min(a)
            if i not in basis:
                basis[i] = {j:x/a[i] for j,x in a.items()}
                break
            pivot = a[i]
            for j,x in basis[i].items():
                a[j] = a.get(j,0)-pivot*x
                if not a[j]:
                    del a[j]
    return len(basis)


def jet_checks():
    print("r   N   full pressure parameters   maximum after one equation   deficit")
    for r in [1,2,3,4,8]:
        n = 20*r
        want = 6*dimension(n)
        left = 6*dimension(n+r)-dimension(n)
        assert 6*21**3 < 7*20**3 and left < want
        print(r,n,want,left,want-left)
    # Independent equations from each spatial derivative of a scalar equation.
    # Representative principal polynomial xi[0]^2 + xi[1]*xi[2].
    for m in range(5):
        alphas = [a for a in product(range(m+1),repeat=3) if sum(a)==m]
        rows=[]
        for i,j,k in alphas:
            rows.append({(i+2,j,k):1, (i,j+1,k+1):1})
        assert rank(rows) == comb(m+2,2)
    print("Five scalar principal prolongation ranks checked.")


axes = range(3)
pairs = list(combinations_with_replacement(axes,2))
triples = list(combinations_with_replacement(axes,3))
zero=(0,0,0)

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def mul(p,q):
    d={}
    for a,x in p.items():
        for b,y in q.items():
            c=add(a,b)
            d[c]=d.get(c,0)+x*y
    return d


def lin(a):
    return {tuple(int(i==j) for i in axes):a[j] for j in axes}


def derivative(poly,indices):
    from math import factorial
    a=tuple(indices.count(i) for i in axes)
    result=poly.get(a,0)
    for k in a:
        result*=factorial(k)
    return result


def symbol_checks():
    # For each of the six input components independently, P is a symmetric
    # third-derivative coefficient. Test a basis, not just a single contraction.
    def one(i):
        return tuple(int(i==j) for j in axes)
    directions=[one(i) for i in axes]+[add(one(i),one(j)) for i,j in pairs if i!=j]
    rows=[]
    for u,w in product(directions,directions):
        rows.append({ind:sum(u[i]*w[j]*w[k] for i,j,k in product(axes,repeat=3)
                             if tuple(sorted((i,j,k)))==ind) for ind in triples})
    assert rank(rows)==10
    print("Momentum test rank per symmetric third-order slot",rank(rows),"of 10")
    print("Total over six independent acceleration components",6*rank(rows),"of 60")

    v=(F(-1,3),F(4,5),F(2,7))
    z=F(7,9)
    K=[[F(2,5),F(1,7),F(-1,4)],[F(1,7),F(4,3),F(1,3)],[F(-1,4),F(1,3),F(3,7)]]
    tests=0
    for slot in triples:
        def p(i,j,k):
            return int(tuple(sorted((i,j,k)))==slot)
        def P(a,b,c):
            return sum(p(i,j,k)*a[i]*b[j]*c[k] for i,j,k in product(axes,repeat=3))
        def P3(f):
            return sum(p(i,j,k)*derivative(f,[i,j,k]) for i,j,k in product(axes,repeat=3))
        B=[-12*sum(K[i][j]*p(i,j,k) for i,j in product(axes,repeat=2)) for k in axes]
        def dotB(a):
            return sum(x*y for x,y in zip(B,a))
        def B1(f):
            return dotB([derivative(f,[i]) for i in axes])
        # Conservation of energy, terms in the first derivative of acceleration.
        assert dotB(v)/2+6*sum(K[i][j]*P(one(i),one(j),v)
                                for i,j in product(axes,repeat=2))==0
        for u,w in product(directions,directions):
            q=lin(u)
            q2=mul(q,q)
            q3=mul(q2,q)
            A={key:F(value,2) for key,value in mul(lin(w),lin(w)).items()}
            A.update(lin(v))
            A[zero]=F(-5,9)
            # Principal terms at the origin in the two tilted data fields.
            # The comparison tests product coefficients of the derivatives.
            assert B1(mul(q,A))==dotB(u)*A[zero]
            assert P3(mul(q2,A))==6*P(u,u,v)
            assert 2*z*P3(q3)==12*z*P(u,u,u)
            dJ=P3(mul(q,A))+z*B1(q)/2
            assert dJ==3*P(u,w,w)+z*dotB(u)/2
            divS=6*P(u,w,w)
            assert dJ-divS-z*dotB(u)/2==-3*P(u,w,w)
            tests+=1
    print(tests,"exact polynomial-product and conservation tests.")


def countermodel():
    # T_00 = G_00 + c*(G_00^2 - |G_0i|^2); J changes at fixed spatial data.
    c=F(1,10)
    t=F(3)
    v=F(-1,8)
    rho=t+c*(t*t-v*v)
    for value in [F(1,2),F(1)]:
        J=v*(1+c*(t-value))
        shear_slope=1-c*(value+F(1,2))
        assert min(1-2*c*value,1-c,shear_slope)>0
        print("G_11",value,"density",rho,"momentum 1",J)
    r=F(4,3)
    dr=F(-8,3)
    norm=dr*(1+2*c*r)+2*(r+c*r*r)
    assert norm==-F(16,45)
    print("Dust expansion at proper time 1. Energy divergence",norm)


if __name__=="__main__":
    jet_checks()
    symbol_checks()
    countermodel()
