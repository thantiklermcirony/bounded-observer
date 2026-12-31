"""Exact, independent check of three spectator formula for all local dimensions.
No random sampling. Number slots 1 to 6, write each swap as ij.
"""
from collections import Counter
from itertools import permutations, product
P=[('25 36 15 26 14','23 13 36 15'),('35 13 16 24','35 34 23 15 36'),('12 23 14 25 26','16 36 45 24 34')]
def paths(w):
    paths=Counter()
    for how in product([0,1],repeat=len(w.split())):
        labels=list(range(6))
        for (i,j),side in zip(w.split(),how):
            i,j=int(i)-1,int(j)-1
            if side:labels[i],labels[j]=labels[j],labels[i]
            else:labels=[i if a==j else j if a==i else a for a in labels]
        paths[tuple(labels)]+=1
    return paths
def contraction(p,q):
    # Independently identify endpoints by joining equal colours via equivalence classes.
    # 0..5 inputs and 6..11 outputs of first observable, 12..23 of second.
    cls=list(range(24))
    def unify(i,j):
        a,b=cls[i],cls[j]
        for k,v in enumerate(cls):
            if v==b:cls[k]=a
    for i in range(6):
        unify(6+i,p[i])
        unify(18+i,12+q[i])
    for i in range(3,6):
        unify(6+i,12+i)
        unify(18+i,i)
    ins=cls[:3]+cls[12:15]
    outs=cls[6:9]+cls[18:21]
    assert len(set(ins))==6 and set(ins)==set(outs)
    return tuple(ins.index(x) for x in outs), len(set(cls))-6
S=list(permutations(range(3)))
def sgn(a):
    return (-1)**sum(a[i]>a[j] for i in range(3) for j in range(i+1,3))
def check():
    actual=Counter()
    for (u,v),weight,power in zip(P,[1,-2,2],[0,0,1]):
        for x,m in paths(u).items():
            for y,n in paths(v).items():
                p,k=contraction(x,y)
                for a,b in product(S,repeat=2):
                    g=a+tuple(i+3 for i in b)
                    q=tuple(g[p[g.index(i)]] for i in range(6))
                    actual[q,k+power]+=sgn(a)*sgn(b)*weight*m*n
    expected=Counter()
    for r,s in product([1,-1],repeat=2):
        # output gets input at i-r for R^r
        p=tuple((i-r)%3 for i in range(3))+tuple(3+(i-s)%3 for i in range(3))
        expected[p,2]=-36*8*r*s
    print('Nonzero terms',[(p,k,v) for (p,k),v in sorted(actual.items()) if v])
    assert actual==expected
    print('All 720 permutations, identity coefficient by coefficient in D')
    print('T-K = 32 D^4 (N1 - 2N2 + 4 D N3)')
if __name__=='__main__':check()
