"""R419. Exact trine program and channel controls in Q(sqrt(3)). Python 3.11."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, product
from math import sqrt


@dataclass(frozen=True)
class R:
    a: F = F(0)
    b: F = F(0)

    def __add__(self,t):
        t = real(t)
        return R(self.a+t.a,self.b+t.b)

    __radd__ = __add__

    def __neg__(self):
        return R(-self.a,-self.b)

    def __sub__(self,t):
        return self+(-t)

    def __rsub__(self,t):
        return -self+t

    def __mul__(self,t):
        t = real(t)
        return R(self.a*t.a+3*self.b*t.b,self.a*t.b+self.b*t.a)

    __rmul__ = __mul__

    def __truediv__(self,t):
        t=real(t)
        u=self*R(t.a,-t.b)
        d=t.a*t.a-3*t.b*t.b
        assert d
        return R(u.a/d,u.b/d)

    def nonnegative(self):
        if self.b>=0:
            return self.a>=0 or self.a*self.a<=3*self.b*self.b
        return self.a>=0 and self.a*self.a>=3*self.b*self.b

    def __float__(self):
        return float(self.a)+float(self.b)*sqrt(3)


def real(t):
    if isinstance(t,R):
        return t
    assert isinstance(t,(int,F))
    return R(F(t))


def dot(x,y):
    return sum((a*b for a,b in zip(x,y,strict=True)),R())


def sparse(n, i):
    return [int(j==i) for j in range(n)]


edges = list(combinations(range(3),2))
s = R(F(0), F(1))
programs = [(real(1),real(0)),(-real(1)/2,s/2),(-real(1)/2,-s/2)]
v = 2-s
norm = 1-v+v*v
p = (2+s)/4


def operators(mode):
    # Use unnormalized bras and divide all probabilities by their squared norm.
    ops=[]
    for e,(i,j) in enumerate(edges):
        K = [[R() for _ in range(6)] for _ in range(3)]
        for a,b in [(i,j),(j,i)]:
            f = next(u for u,edge in enumerate(edges) if u!=e and a in edge)
            w=[x+v*y for x,y in zip(programs[e],programs[f])]
            assert dot(w,w)==norm and dot(w,programs[e])==s/2
            w=[-x for x in w] if mode=="opposite" and a==i else w
            K[b][2*a:2*a+2]=w
            if mode=="record direction":
                ops.append(K)
                K = [[R() for _ in range(6)] for _ in range(3)]
        if mode!="record direction":
            ops.append(K)
    for i,j in product(range(6),repeat=2):
        z=sum(row[i]*row[j] for K in ops for row in K)
        assert z == (norm if i==j else R())
    return ops


def score(ops,Q,divisor,skewed=False):
    def returned(x,q):
        # x is a unit endpoint or a raw two-term vector of squared norm 2.
        inp=[a*b for a in x for b in q]
        amps=[dot(x,[dot(row,inp) for row in K]) for K in ops]
        return dot(amps,amps)/(divisor*dot(x,x)*dot(x,x))

    total=R()
    for e,(i,j) in enumerate(edges):
        a,b=sparse(3,i),sparse(3,j)
        q=Q[e]
        ends=returned(a,q)+returned(b,q)
        signs=sum(returned([x+k*y for x,y in zip(a,b)],q) for k in (1,-1))
        pair=(2-ends+2*signs)/6
        # Verify all four tests directly against the independent slack identity.
        def branch(o,u):
            return [dot(K[o][2*u:2*u+2],q) for K in ops]
        aa,bb=branch(i,i),branch(j,j)
        c,d=branch(j,i),branch(i,j)
        assert ends==(dot(aa,aa)+dot(bb,bb))/divisor
        assert pair==(2+(2*dot(aa,bb)+dot(c,c)+dot(d,d)+2*dot(c,d))/divisor)/6
        total += ((2-ends)*3+4*signs)/14 if skewed else pair
    return total/3


def classicalization():
    # Trine POVM 2/3 |q><q|. The determinant method gives each two-label set
    # probability 1/3 and no repetitions. Check all subsets and program inputs.
    M=[[[x*y*F(2,3) for x in q] for y in q] for q in programs]
    def det(outcomes):
        a,b,c,d=[sum((M[k][i][j] for k in outcomes),R())
                 for i,j in product(range(2),repeat=2)]
        return a*d-b*c
    for j in range(3):
        assert det([j]) == R()
    for i,j in edges:
        assert det([i,j])-det([i])-det([j])==real(F(1,3))
    for mask in range(8):
        subset = {j for j in range(3) if mask>>j&1}
        chance=real(F(sum(bool(set(e)&subset) for e in edges),3))
        assert chance==1-det(set(range(3))-subset)
        for q in programs:
            actual=sum((dot(q,[dot(row,q) for row in M[k]]) for k in subset),R())
            assert (chance-actual).nonnegative()


def main():
    assert all(dot(q,q)==real(1) for q in programs)
    assert all(dot(programs[i],programs[j])==-real(1)/2 for i,j in edges)
    assert s*s==real(3) and (p-F(1,2))*2==s/2
    for mode,expected in [("coherent",(4+s)/6),
                          ("record direction",(6+s)/12),
                          ("opposite",real(F(1,3)))]:
        ops=operators(mode)
        actual=score(ops,programs,norm)
        assert actual==expected
        print(mode,"| operators",len(ops),"| score",f"{float(actual):.10f}")
    # Identity on the qutrit with the program discarded.
    identity = [[sparse(6,2*j+t) for j in range(3)] for t in range(2)]
    assert score(identity,programs,real(1))==real(F(2,3))
    # Ignore the program, use a half-weight symmetric transfer on each edge.
    # In the skewed negative control each endpoint has weight 3/14 per
    # chosen edge, each sign has 2/7. This is a different game.
    shared=[]
    for i,j in edges:
        for t in range(2):
            K=[[0]*6 for _ in range(3)]
            K[i][2*j+t]=K[j][2*i+t]=1
            shared.append(K)
    assert score(shared,programs,real(2))==real(F(2,3))
    assert score(shared,programs,real(2),True)==real(F(5,7))
    print("Shared symmetric route | actual game 2/3 | skewed control 5/7")
    classicalization()
    print("All Kraus completeness, direct score and edge identity tests passed")
    print("Program-only trine POVM | 3 pairs and 24 subset tests passed")


if __name__=="__main__":
    main()
