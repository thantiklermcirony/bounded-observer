"""Local inverse-metric response at a Minkowski-frame event. Exact rationals."""
from law import Q, I, J, M, sign, Jet, product, permutations, sg, prod
from itertools import combinations, combinations_with_replacement
from math import factorial

names="RPGQ"
keys=[(0,),(3,)]+[t for n in (2,3) for t in combinations_with_replacement(I,n)]
def name(t):return ''.join(names[i] for i in t)

def invariants(bundle):
    _,u,_,rm,ric,R,P=bundle
    mixed=M(lambda i,j:sum(u[i][k]*ric[k][j] for k in I).cut(2))
    q=sum(mixed[i][j]*mixed[j][i] for i,j in product(I,repeat=2)).cut(2)
    two=list(combinations(I,2))
    sq=Jet()
    for a,b in two:
        for c,d in two:
            minor=(u[a][c]*u[b][d]-u[a][d]*u[b][c]).cut(2)
            if minor:
                sq-=2*minor*sum(rm[i,j,a,b]*rm[j,i,c,d] for i,j in product(I,repeat=2)).cut(2)
    return R,P,(sq-4*q+R*R).cut(2),q

def metric(i,j):return sign[i]*int(i==j)
def add(X,Y):return M(lambda i,j:X[i][j]+Y[i][j])
def zero():return M(lambda i,j:Q())
def ricci_derivatives(bundle,second=False):
    _,_,gam,_,ric,_,_=bundle
    D={(c,i,j): (ric[i][j].d(c)-sum(gam[l,c,i]*ric[l][j]+gam[l,c,j]*ric[i][l]
                         for l in I)).cut(1) for c,i,j in product(I,repeat=3)}
    if not second:return {k:t.val for k,t in D.items()}
    return {(c,d,i,j): D[d,i,j].d(c).val-sum(
          gam[l,c,d].val*D[l,i,j].val+gam[l,c,i].val*D[d,l,j].val+
          gam[l,c,j].val*D[d,i,l].val for l in I) for c,d,i,j in product(I,repeat=4)}

def qdiff(D):
    div=sum(sign[a]*sign[b]*D[a,b,a,b] for a,b in product(I,repeat=2))
    return M(lambda i,j:metric(i,j)*div+sum(sign[a]*(
        D[a,a,i,j]-D[a,i,j,a]-D[a,j,i,a]) for a in I))

def operators(bundle):
    g,u,gam,rm,ric,R,_=bundle
    assert all(g[i][j].val==metric(i,j) for i,j in product(I,repeat=2))
    D=ricci_derivatives(bundle)
    def hess(z):
        return M(lambda i,j:z.d(i).d(j).val-sum(gam[l,i,j].val*z.d(l).val for l in I))
    def A(z):
        h=hess(z)
        tr=sum(sign[a]*h[a][a] for a in I)
        return M(lambda i,j:metric(i,j)*tr-h[i][j])
    def C(z):
        h=hess(z)
        v=[z.d(i).val for i in I]
        w=zero()
        for a,i,c,d in permutations(I):
            m=sg([a,i,c,d])*sign[i]
            for j in I:
                w[i][j]+=m*(sum(h[a][l]*rm[l,j,c,d].val for l in I)+v[a]*(D[c,j,d]-D[d,j,c]))
        return M(lambda i,j:w[i][j]+w[j][i])
    def dbl(a,b,c,d):
        return (sign[a]*rm[a,b,c,d].val
                -metric(a,c)*ric[b][d].val+metric(a,d)*ric[b][c].val
                +metric(b,c)*ric[a][d].val-metric(b,d)*ric[a][c].val
                +R.val*Q(1,2)*(metric(a,c)*metric(b,d)-metric(a,d)*metric(b,c)))
    def G(z):
        h=hess(z)
        return M(lambda i,j:4*sum(sign[c]*sign[d]*dbl(i,c,j,d)*h[c][d]
                             for c,d in product(I,repeat=2)))
    def B(z):
        h=hess(z)
        v=[z.d(i).val for i in I]
        return qdiff({(c,d,i,j):h[c][d]*ric[i][j].val+v[c]*D[d,i,j]+v[d]*D[c,i,j]
           for c,d,i,j in product(I,repeat=4)})
    return A,C,G,B

def basis(bundle):
    rv=invariants(bundle)
    r,_,_,q=[v.val for v in rv]
    ric=bundle[4]
    W=operators(bundle)
    res={(0,):M(lambda i,j:ric[i][j].val-metric(i,j)*r/2),(1,):zero(),(2,):zero(),
         (3,):add(qdiff(ricci_derivatives(bundle,True)),M(lambda i,j:
                 2*sum(sign[a]*ric[i][a].val*ric[a][j].val for a in I)-metric(i,j)*q/2))}
    for t in keys[2:]:
        value=zero()
        for i in sorted(set(t)):
            a=list(t)
            a.remove(i)
            z=prod(rv[j]-rv[j].val for j in a)*Q(1,prod(factorial(a.count(j)) for j in I))
            value=add(value,W[i](z.cut(2)))
        res[t]=value
    assert all(v[i][j]==v[j][i] for v in res.values() for i,j in product(I,repeat=2))
    return res

def project(v):
    return [v[i][j] for i,j in combinations(I,2)]+[v[i][i]-v[3][3] for i in (1,2)]

def block(bundle):
    res=basis(bundle)
    return list(map(list,zip(*(project(res[k]) for k in keys))))
