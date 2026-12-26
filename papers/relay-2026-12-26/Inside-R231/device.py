"""Exact centred matter and metric jets with an expanding massive recorder."""
from physical import *
from itertools import combinations_with_replacement
eps=Q(1,16)
n0=Q(1,8)
rho0=9*eps**2+n0+Q(5,64)+7*n0*eps**2
p0=-7*eps**2+Q(5,192)
extra=M(lambda i,j:(rho0 if i==0 else p0)*int(i==j))

def integral(f):return Jet({(0,)+k:v/(k.count(0)+1) for k,v in f.items()})
def recorder(g,u,gam):
    h=[g[i][i] for i in I]
    a=[u[i][i] for i in I]
    assert all(not g[i][j] for i in I for j in I if i!=j)
    V=series(-det(g),Q(1,2),2)
    # number, spatial velocity components, wave jets
    nd=Jet(n0)
    b=[x*Q(1,12) for x in xyz]
    def unit(b):
        sq=(1-sum(h[i]*b[i]*b[i] for i in J))*a[0]
        return [series(sq,Q(1,2),2)]+b[1:]
    U=unit(b)
    y=xyz[1:]
    psi=[Jet(),T]+y+[T*x for x in y]+[xyz[i]*xyz[j]*Q(1,1+int(i==j))
                                     for i,j in combinations_with_replacement(J,2)]
    initial=[(1+p)*eps for p in psi]
    F=initial
    def acc(z):
        # diagonal inverse metric, solve wave equation for second time derivative
        y=sum(a[i]*z.d(i).d(i) for i in J)+(nd+1)*z
        y-=sum(a[i]*gam[k,i,i]*z.d(k) for i,k in product(I,repeat=2))
        return -(h[0]*y).cut(1)
    def eos():
        W=sum(x*x for x in F).cut(2)
        p=series(nd*8,Q(4,3),2)*Q(5,192)
        rho=(nd+3*p+nd*W*Q(1,2)).cut(2)
        return W,p,rho
    def updates():
        W,p,rho=eos()
        f=[(p.d(j)+nd*W.d(j)*Q(1,2)).cut(1) for j in I]
        drive=sum(U[j]*f[j] for j in I)
        def vb(i):
            v=(a[i]*f[i]-U[i]*drive)*inv0(rho+p)
            v-=sum(U[j]*U[k]*gam[i,j,k] for j,k in product(I,repeat=2))
            v-=sum(U[j]*U[i].d(j) for j in J)
            return b[i]+integral((v*inv0(U[0])).cut(1))
        newU=unit([Jet()]+[vb(i) for i in J])
        rhs=-sum((V*nd*U[i]).cut(2).d(i) for i in J)
        newn=(((V*U[0]).tp(0)*n0+integral(rhs))*inv0(V*U[0])).cut(2)
        return newU,newn,[q+integral(integral(acc(z))) for q,z in zip(initial,F)]
    for _ in range(4):U,nd,F=updates()
    assert (U,nd,F)==updates()
    assert not sum((V*nd*U[i]).cut(2).d(i) for i in I)
    assert all(not (z.d(0).d(0)-acc(z)).cut(1) for z in F)
    assert nd.d(0).val==-n0/4
    W,p,rho=eos()
    D=M(lambda i,j:sum(z.d(i)*z.d(j) for z in F).cut(2))
    iso=p+(sum(a[i]*D[i][i] for i in I)-W)*Q(1,2)
    S=M(lambda i,j:((rho+p)*U[i]*U[j]+a[i]*a[j]*D[i][j]-u[i][j]*iso).cut(2))
    assert all(S[i][j].val==extra[i][j] for i,j in product(I,repeat=2))
    for i in I:
        divergence=sum((V*S[i][j]).cut(2).d(j) for j in I)
        divergence+=V*sum(gam[i,j,k]*S[j][k] for j,k in product(I,repeat=2))
        assert not divergence.cut(1)
    # Rank in the initial spacetime coordinates
    from stream import sym
    def row(z):
        return [z.val]+[z.d(i).val for i in I]+[z.d(0).d(i).val for i in J]+[z.d(i).d(j).val for i,j in sym(J,2)]
    m=[row(z) for z in F]
    for j in range(14):
        assert m[j][j]==eps
        for k in range(j+1,14):
            m[k]=[x-y*m[k][j]/eps for x,y in zip(m[k],m[j])]
    return S

def solve(residual,m):
    def entry(z,k):
        for i in k:z=z.d(i)
        return z.val
    data={(a,b,k):entry(residual[a][b],k) for a,b,k in idx(m)}
    assert not any(div(data,m))
    _,B,den,_,selected=check(m)
    v=[val for key,val in data.items() if free(key)]
    coeff=[Q()]*(14*(3 if m==1 else 6))
    for k,row in zip(selected,B):coeff[k]=sum(t*x for t,x in zip(row,v))/den
    return coeff

def trial(L):
    g,u,gam,R,G=make(L,extra)
    S=recorder(g,u,gam)
    def residual(c,z=None):
        A=matter(g,gam,c,z)
        return M(lambda i,j:G[i][j]-S[i][j]-A[i][j])
    z=solve(residual([Q()]*84),1)
    c=solve(residual([Q()]*84,z),2)
    assert not any(t for r in residual(c,z) for t in r)
    R2=2*R.val*G[0][0].val+R.val**2/2-2*sum(R.d(i).d(i).val for i in J)
    hidden=G[0][0].val-S[0][0].val+R2/100
    assert G[0][0].val==Q(7,8)+rho0
    print(L,R.val,G[0][0].val,R2,hidden,hidden+rho0)
    return hidden,z

if __name__=='__main__':
    print("Recorder density, pressure, number derivative, wave minor")
    print(rho0,p0,-n0/4,eps**14)
    print("L, scalar, G00, squared-curvature response, hidden and total required by trial")
    left,z1=trial(-100)
    base,z2=trial(0)
    right,z3=trial(100)
    assert z1==z2==z3
    assert base-left==right-base==2 and left+rho0<0 and base>0
    print("Critical L for hidden energy", -50*base)
    print("All stream, wave and number equations, recorder divergence and Einstein two-jet checks passed.")
