"""Check the exact local matrix by directly varying the action density.
All-lower Riemann formula, all 150 polynomial test variations, rational arithmetic.
"""
from itertools import product
from law import Jet,I,Q,M,sign,mm,series,det,evolve,pairs,columns

def lower(g,u):
    ch={(a,b,c): (g[a][b].d(c)+g[a][c].d(b)-g[b][c].d(a))*Q(1,2)
        for a,b,c in product(I,repeat=3)}
    quad={(a,b,c):sum(u[a][k]*ch[k,b,c] for k in I).cut(2) for a,b,c in product(I,repeat=3)}
    R={}
    for i,j in pairs:
        if i==j:continue
        for k,l in pairs:
            if k==l:continue
            one=(g[i][l].d(j).d(k)+g[j][k].d(i).d(l)-g[i][k].d(j).d(l)-g[j][l].d(i).d(k))*Q(1,2)
            two=sum(ch[a,i,l]*quad[a,j,k]-ch[a,i,k]*quad[a,j,l] for a in I)
            R[i,j,k,l]=(one+two).cut(2)
    return ch,quad,R

def verify(limit=10):
    bundle=evolve()
    g,u,_,rm,_,R,P=bundle
    vol=series(-det(g),Q(1,2),2)
    Y=columns(bundle)
    ch,quad,riem=lower(g,u)
    R0=Jet()
    for (i,j,k,l),v in riem.items():
        assert v==sum(g[i][a]*rm[a,j,k,l] for a in I).cut(2)
        R0+=2*(u[i][k]*u[j][l]-u[i][l]*u[j][k])*v
    assert R0.cut(2)==R
    r=R-R.val
    p=P-P.val
    rr=(r*r*Q(1,2)).cut(2)
    pp=(p*p*Q(1,2)).cut(2)
    rp=(r*p).cut(2)
    # Independent variable test polynomials in r,p. The first four
    # are -2, r, p, r^2/2. p has a constant Euler term P(0) g/2.
    def variation(i,j,m):
        h=Jet({m:1})
        e=M(lambda a,b:h if (a,b) in ((i,j),(j,i)) else Jet())
        du=M(lambda a,b:-(h*(u[a][i]*u[j][b]+(u[a][j]*u[i][b] if i!=j else 0))).cut(2))
        dc={(a,b,c):(e[a][b].d(c)+e[a][c].d(b)-e[b][c].d(a))*Q(1,2)
            for a,b,c in product(I,repeat=3)}
        dvol=(vol*h*u[i][j]*(Q(1,2) if i==j else 1)).cut(2)
        dR=Jet()
        dcur={}
        for (a,b,c,d),v in riem.items():
            w=(e[a][d].d(b).d(c)+e[b][c].d(a).d(d)-e[a][c].d(b).d(d)-e[b][d].d(a).d(c))*Q(1,2)
            for s in I:
                w+=dc[s,a,d]*quad[s,b,c]+dc[s,b,c]*quad[s,a,d]-dc[s,a,c]*quad[s,b,d]-dc[s,b,d]*quad[s,a,c]
            w-=h*(quad[i,a,d]*quad[j,b,c]-quad[i,a,c]*quad[j,b,d])
            if i!=j:w-=h*(quad[j,a,d]*quad[i,b,c]-quad[j,a,c]*quad[i,b,d])
            dcur[a,b,c,d]=w=w.cut(2)
            dR+=2*((u[a][c]*u[b][d]-u[a][d]*u[b][c])*w+
              (du[a][c]*u[b][d]+u[a][c]*du[b][d]-du[a][d]*u[b][c]-u[a][d]*du[b][c])*v)
        dR=dR.cut(2)
        def mixed(c,d):
            z=M(lambda a,b:Jet())
            for a,b in pairs:
                if a==b:continue
                for l in I:
                    r=(u[l][a]*dcur[a,b,c,d]+du[l][a]*riem[a,b,c,d]).cut(2)
                    z[l][b]+=r
                    z[l][a]-=(u[l][b]*dcur[a,b,c,d]+du[l][b]*riem[a,b,c,d]).cut(2)
            return z
        top=Jet()
        for a,b,c,s in ((1,2,3,1),(2,1,3,-1),(3,1,2,1)):
            z,y=mixed(0,a),mixed(b,c)
            top-=4*s*sum(z[i][j]*rm[j,i,b,c]+y[i][j]*rm[j,i,0,a] for i,j in product(I,repeat=2))
        dP=(top-dvol*P).cut(2)
        dR=(vol*dR).cut(2)
        return [f.get(m,0) for f in [-2*dvol,dvol*r+dR,dvol*p+dP,
                dvol*rr+r*dR,dvol*rp+p*dR+r*dP,dvol*pp+p*dP,
                rr*dR,rp*dR+rr*dP,pp*dR+rp*dP,pp*dP]]
    for k,(i,j) in enumerate(pairs[:limit]):
        D=[Q(0)]*10
        for m in [()]+[(a,) for a in I]+pairs:
            f=variation(i,j,m)
            D=[x+y*[15,-6,1][len(m)] for x,y in zip(D,f)]
        factor=-sign[i]*sign[j]*(1 if i==j else 2)
        D=[v/factor for v in D]
        expected=Y[k][:2]+[P.val*Y[k][0]/2]+Y[k][2:-1]
        assert D==expected,(i,j,D,expected)
        print("Action row",i,j,"exact, including the topological cancellation.")
if __name__=='__main__':verify()
