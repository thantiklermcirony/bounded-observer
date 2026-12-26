"""An exact fourth-order jet with fourteen separately conserved positive dust streams."""
from stream import Q,velocities,idx,free,div,basis,check
from jets import M,I,J,Jet,sign,T,X,Y,Z,curvature,det,series,mm,trace
from itertools import product
from math import factorial
xyz=[T,X,Y,Z]
def inv0(x):
    return series(x*(1/x.val),-1,2)*(1/x.val)

def make(L,extra=None):
    eta=M(lambda a,b:Jet(int(a==b)*sign[a]))
    S=M(lambda a,b:sum(Q(u[a]*u[b],64) for u in velocities)*sign[a]*sign[b])
    if extra is not None:S=M(lambda a,b:S[a][b]+extra[a][b])
    tr=sum(sign[i]*S[i][i] for i in I)
    s=sum((eta[a][b]*tr*Q(1,3)-S[a][b])*xyz[a]*xyz[b]*Q(1,4)
          for a,b in product(I,repeat=2))
    g=M(lambda a,b:(1+2*s+2*s*s)*eta[a][b])
    g[2][2]+=X*X*X*X*Q(L,24)
    u,gam,rm,ric,R,P=curvature(g)
    G=M(lambda a,b:(ric[a][b]-g[a][b]*R*Q(1,2)).cut(2))
    assert all(G[a][b].val==S[a][b] for a,b in product(I,repeat=2))
    B=mm(u,mm(G,u))
    return g,u,gam,R,M(lambda a,b:B[a][b].cut(2))

def matter(g,gam,c,linear=None):
    vol=series(-det(g),Q(1,2),2)
    result=M(lambda a,b:Jet())
    pairs=list((i,j) for i in J for j in J if i<=j)
    for k,u in enumerate(velocities):
        w=list(map(Jet,u))
        def force(a):
            return (-sum(w[b]*w[d]*gam[a,b,d] for b,d in product(I,repeat=2))
                    -sum(w[i]*w[a].d(i) for i in J)).cut(1)
        for l in (0,1):
            w=[w[a]+T*(force(a)*inv0(w[0])).cut(1).tp(l)*Q(1,l+1) for a in I]
        assert all((w[0]*w[a].d(0)-force(a)).cut(1)==Jet() for a in I)
        initial=Jet(Q(1,64))+u[0]**2*sum(c[6*k+p]*xyz[i]*xyz[j] for p,(i,j) in enumerate(pairs))
        if linear is not None:initial+=u[0]*sum(linear[3*k+i-1]*xyz[i] for i in J)
        N=(vol.tp(0)*initial*w[0].tp(0)).cut(2)
        def rhs():
            return -sum((N*w[i]*inv0(w[0])).cut(2).d(i) for i in J)
        for l in (0,1):N+=T*rhs().tp(l)*Q(1,l+1)
        assert N.d(0)==rhs()
        d=(N*inv0(vol*w[0])).cut(2)
        assert (d.tp(0)-initial).cut(2)==Jet() and d.val>0
        for a,b in product(I,repeat=2):result[a][b]+=(d*w[a]*w[b]).cut(2)
    return result

def run(L,B,den):
    g,u,gam,R,G=make(L)
    src=matter(g,gam,[Q()]*84)
    residual=M(lambda a,b:G[a][b]-src[a][b])
    assert all(not r.cut(1) for row in residual for r in row)
    data={(a,b,k):residual[a][b].d(k[0]).d(k[1]).val for a,b,k in idx(2)}
    assert not any(div(data,2))
    v=[val for key,val in data.items() if free(key)]
    c=[sum(t*x for t,x in zip(row,v))/den for row in B]
    out=matter(g,gam,c)
    assert G==out
    assert all(not t.d(a).val for row in g for t in row for a in I)
    R2=2*R.val*G[0][0].val+R.val**2/2-2*sum(R.d(i).d(i).val for i in J)
    assert G[0][0].val==Q(7,8)
    print(L,R.val,G[0][0].val,R2,G[0][0].val+R2/100, max(map(abs,c)))
    return c,R2,data

if __name__=='__main__':
    _,B,den,_,_=check(2)
    print('L, scalar, G00, squared-curvature energy, E00(R+R^2/100), max abs coefficient')
    vals=[run(i,B,den) for i in (-100,0,100)]
    assert vals[2][1]-vals[1][1]==vals[1][1]-vals[0][1]==200
    assert vals[0][1]/100+Q(7,8)<0
    print('Unit shift in stress Hessian')
    print({k:(v-vals[1][2][k])/100 for k,v in vals[2][2].items() if v!=vals[1][2][k]})
    print('Each row gives the six quadratic coefficients of the unnormalized stream density for L=-100.')
    for i in range(14):print(i+1,*(4*x for x in vals[0][0][6*i:6*i+6]))
