"""Exact comparisons on cyclic diagonal actions. No experimental measurements."""
from itertools import product, combinations
from fractions import Fraction as F

def power(z,n):
    a,b=z
    c,d=1,0
    for _ in range(n):
        c,d=c*a-d*b,c*b+d*a
    return c

def check(rows, weights):
    m=len(rows[0])
    assert all(len(r)==m for r in rows)
    W=sum(weights)
    def avg(f): return sum(w*f(x) for w,x in zip(weights,rows))/W
    fixed=all(v==rows[0] or tuple(-a for a in v)==rows[0] for v in rows)
    diag=[avg(lambda v:v[i]**2) for i in range(m)]
    p=max(range(m),key=diag.__getitem__)
    M=diag[p]
    if M==0:
        assert fixed
        return True
    cross=[avg(lambda v:v[i]*v[p]) for i in range(m)]
    R=[diag[i]-cross[i]**2/M for i in range(m)]
    a=F(m-1,m)
    four=avg(lambda v:power((a,v[p]),4))
    V=four-a**4+6*a*a*M-M**2
    assert V==avg(lambda v:(v[p]**2-M)**2)
    assert min(R)>=0 and V>=0
    assert all(r==avg(lambda v:(v[i]-cross[i]*v[p]/M)**2) for i,r in enumerate(R))
    assert (max(R)==V==0)==fixed
    if fixed:
        assert all(v[i]*v[j]==cross[i]*cross[j]/M for v in rows
                   for i in range(m) for j in range(m))
    return fixed

def menu():
    # Each generator of C4^3 acts on its own two levels by i or -i
    # in dimension six. All other levels are idle.
    grid=list(product([F(-1,3), F(0), F(1,3)], repeat=3))
    n=single=0
    for k in [1,2,3]:
        for rows in combinations(grid,k):
            single+=check(rows,list(range(1,k+1)))
            n+=1
    print("One to three settings on six levels",n,"fixed up to reflection",single)

def obstruction():
    G=list(product(range(3),repeat=2))
    def sub(g,h): return tuple((a-b)%3 for a,b in zip(g,h))
    def f(g): return F(1) if g==(0,0) else F(-1,2)
    for g in G:
        assert (f(tuple(2*x%3 for x in g))+1)/2==f(g)**2
        for h in G:
            assert f(sub(g,h))==F(3,2)*int(g==h)-F(1,2)
    assert sum(map(f,G))==-3
    sums={sum(f((sum(a*b for a,b in zip(g,h))%3,0)) for g in G) for h in G}
    assert sums=={0,9}
    print("One level, C3 x C3, singleton sum -3, possible pure sums 0 or 9")

if __name__=="__main__":
    menu()
    obstruction()
