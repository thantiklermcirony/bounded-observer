"""R114 finite thresholds. Exact rational checks, no packages or input files."""
from fractions import Fraction as Q
from itertools import combinations
from math import factorial, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

mass, P, F, L = Q(89,6000), Q(3,20), Q(1,3), Q(1,4)
ha, hb, kappa = Q(607,1920), Q(1,12), Q(3,2)
theta, E = ha+2*hb, P*P*L
assert P*P+F*mass == Q(247,9000)


def selected(r):
    return list(range(1,6))+list(range(6,4*r+1,2))


def moment(measure,n):
    return sum(c*z**n for z,c in measure.items())


def common_polynomial(r,A,B):
    # Coefficients in increasing powers, excluding the monic term.
    nodes=sorted(set(A)|set(B))
    assert len(nodes)<=2*r
    p=[Q(1)]
    for z in nodes+[0]*(2*r-len(nodes)):
        p=[x-z*y for x,y in zip([0]+p,p+[0])]
    assert p[-1]==1 and len(p)==2*r+1
    for z in nodes:
        assert sum(x*z**j for j,x in enumerate(p))==0
    return p[:-1]


def closure_test(nu,p):
    # General rational state, independent of the launch series.
    R,B=Q(-3,11),Q(4,13)
    x={z:Q(2*z+1,5+z) for z in nu}
    v={z:Q(3-z,z+7) for z in nu}
    force={z:R*v[z]-B*z*x[z] for z in nu}
    def weighted(f,l):
        return sum(c*z**l*f(z) for z,c in nu.items())
    A,V,C=[[weighted(f,l) for l in range(len(p))]
           for f in (lambda z:x[z]**2,lambda z:x[z]*v[z],lambda z:v[z]**2)]
    for row in [A,V,C]:
        row.append(-sum(u*b for u,b in zip(row,p)))
    for l in range(len(p)):
        assert weighted(lambda z:2*x[z]*v[z],l)==2*V[l]
        assert weighted(lambda z:v[z]**2+x[z]*force[z],l)==C[l]+R*V[l]-B*A[l+1]
        assert weighted(lambda z:2*v[z]*force[z],l)==2*R*C[l]-2*B*V[l+1]
    assert C[-1]==weighted(lambda z:v[z]**2,len(p))


def interlace(r):
    nodes=[i*i for i in range(1,2*r+1)]
    weights=[Q(1,prod(z-y for y in nodes if z!=y)) for z in nodes]
    assert all((v>0)==(j%2==1) for j,v in enumerate(weights))
    norm=mass/sum(v for v in weights if v>0)
    A,B=[{z:sign*c*norm for z,c in zip(nodes,weights) if sign*c>0}
         for sign in [1,-1]]
    assert len(A)==len(B)==r and moment(A,0)==moment(B,0)==mass
    assert all(moment(A,j)==moment(B,j) for j in range(2*r-1))
    assert moment(A,2*r-1)-moment(B,2*r-1)==norm
    # The signed moment Jacobian after fixing any one of the 2r weights.
    for fixed in range(2*r):
        used=[z for j,z in enumerate(nodes) if j!=fixed]
        jac=[[z**n*(1 if z in A else -1) for z in used] for n in range(2*r-1)]
        det,_=solve(jac,[1]*len(used))
        assert abs(det)==prod(y-z for z,y in combinations(used,2))!=0
    return A,B


class S:
    """Truncated ordinary series in log volume s."""
    n=0
    def __init__(self,x):
        self.c=x if isinstance(x,list) else [Q(x)]+[Q(0)]*self.n
    def __neg__(self):
        return S([-x for x in self.c])
    def __add__(self,y):
        if not isinstance(y,S):
            return S([self.c[0]+y]+self.c[1:])
        return S([x+z for x,z in zip(self.c,y.c)])
    __radd__=__add__
    def __sub__(self,y):
        return self+(-y)
    def __rsub__(self,y):
        return -self+y
    def __mul__(self,y):
        if not isinstance(y,S):
            return S([v*y for v in self.c])
        return S([sum(self.c[j]*y.c[k-j] for j in range(k+1)) for k in range(self.n+1)])
    __rmul__=__mul__
    def inv(self):
        z=[1/self.c[0]]
        for k in range(1,self.n+1):
            z.append(-sum(self.c[j]*z[k-j] for j in range(1,k+1))/self.c[0])
        return S(z)


def series(nu,p,eta,order):
    # Full coupled evolution in s using only the first 2r moments and p.
    # The initial geometry, P and active fraction (=1/2) are common.
    m=len(p)
    init=[L,Q(1,3),Q(1,6),ha,hb,hb,F,P]+[0]*(2*m)+[moment(nu,j) for j in range(m)]
    rows=[[Q(x)] for x in init]
    out=[Q(0)]
    for n in range(order):
        S.n=n
        y=[S(row) for row in rows]
        a,b,z,h,i,j,f,u=y[:8]
        A,V,C=y[8:8+m],y[8+m:8+2*m],y[8+2*m:]
        for row in (A,V):
            row.append(-sum(q*v for q,v in zip(p,row)))
        inv=(h+i+j).inv()
        # Integrate (w-s)^2 t'(s) ds exactly on each monomial.
        out.append(2*inv.c[n]/((n+1)*(n+2)*(n+3)))
        if n+1==order:
            break
        s=S(([Q(0),Q(1)]+[Q(0)]*n)[:n+1])
        g1,g2=1-20*s,1-Q(200,23)*s
        energy=Q(1,1000)*(1+(g1*g1+g2*g2-2)*Q(1,8192))
        du=-Q(1,4096000)*(20*g1+Q(200,23)*g2)
        load=Q(3,4)*(energy+du)*z
        W=b*A[1]
        D=eta*a*W
        Pnow=u*(1+D).inv()
        R=Pnow-(h+i+j)
        speed=b*(1-eta*a*Pnow*Pnow*f.inv())
        Y=z*f.inv()
        rho=energy*z+Q(1,2)*(Pnow*u+f*(C[0]+W+(Y*Y+a)*Q(1,96))+a*Q(1,5))
        assert (h*i+h*j+i*j-kappa*rho).c[n]==0
        rates=[-2*h*a,-2*i*b,-(h+i+j)*z,
               kappa*a*(Q(1,5)+f*Q(1,96))+load-(h+i+j)*h,
               kappa*f*W+load-(h+i+j)*i,
               kappa*D*Pnow*Pnow+load-(h+i+j)*j,
               -Pnow*f,-(h+i+j)*u-Q(1,2)*f*((Y*Y-a)*Q(1,96)+C[0]-W)]
        rates.extend(2*V[l] for l in range(m))
        rates.extend(C[l]+R*V[l]-speed*A[l+1] for l in range(m))
        rates.extend(2*R*C[l]-2*speed*V[l+1] for l in range(m))
        for row,g in zip(rows,rates):
            row.append((g*inv).c[n]/(n+1))
    assert all(isinstance(t,Q) for t in out)
    return out


def diagonal(j):
    # Multiplier from s^(j)(0) to [w^(j+2)]H for j>=2.
    return -2/((j+1)*(j+2)*factorial(j)*theta**(j+1))


def leading_matrix():
    a,b={1:mass},{4:mass}
    p=common_polynomial(1,a,b)
    x,y,z=series(a,p,6,5),series(b,p,6,5),series(a,p,7,5)
    # At fixed lower inputs these entries are affine in M1 and eta separately.
    u,v=[(y[j]-x[j])/(3*mass) for j in (4,5)]
    g,h=[z[j]-x[j] for j in (4,5)]
    det=u*h-v*g
    pivot=F*P*L*(6*P*P-6*(theta+ha)*P-3*(P*P+F*mass)+F*Q(1,96)*L)
    assert det==diagonal(4)*diagonal(5)*(kappa*Q(2,3))**2*mass*pivot!=0
    assert u==diagonal(4)*kappa*Q(2,3)*(F+6*E)!=0
    assert g==diagonal(4)*kappa*Q(2,3)*mass*E!=0
    print("Launch block determinant and inverse eta slope passed")


def rank_one():
    a,b={441:mass},{400:mass}
    p=common_polynomial(1,a,b)
    eta=((F+E)*441/400-F)/E
    assert 1<eta<12
    x,y=series(a,p,1,5),series(b,p,eta,5)
    assert x[:5]==y[:5] and x[5]!=y[5]
    dP=-theta*P-F*mass/2
    dE=2*P*L*(dP-ha*P)
    gap=-3*F*P*(441-400)+(3*dE+F*P*L*L/96)*(441-400*eta)
    assert x[5]-y[5]==diagonal(5)*kappa*Q(2,3)*mass*gap
    print("r=1, k=21 vs 20, eta=1 vs",eta,"first differ at j=5")


def solve(mat,b):
    rows=[[Q(x) for x in row]+[Q(z)] for row,z in zip(mat,b)]
    det=Q(1)
    for i in range(len(rows)):
        j=next(j for j in range(i,len(rows)) if rows[j][i])
        if j!=i:
            rows[i],rows[j]=rows[j],rows[i]
            det=-det
        pivot=rows[i][i]
        det*=pivot
        rows[i]=[x/pivot for x in rows[i]]
        for j in range(len(rows)):
            if j!=i:
                rows[j]=[u-rows[j][i]*v for u,v in zip(rows[j],rows[i])]
    return det,[row[-1] for row in rows]


def elimination(r,points):
    # Solve the leading system with coefficient 1 on the largest power.
    powers=[j+2 for j in selected(r)]
    assert len(points)==len(powers)-1==2*r+2
    mat=[[x**e for e in powers[:-1]] for x in points]
    det,u=solve(mat,[-x**powers[-1] for x in points])
    u.append(Q(1))
    assert det>0 and all(u)
    # All columns, adding one more positive distinct threshold.
    det,_=solve([[x**e for e in powers] for x in points+[2*max(points)]],
                [1]*len(powers))
    assert det>0
    negative=False
    for i,j in combinations(range(len(powers)),2):
        terms={n:(v,powers[n]) for n,v in enumerate(u)}
        # Divide by the highest available pure power, then differentiate.
        # Retain only the specified two terms. Negative powers are intentional.
        for l in sorted(set(terms)-{i,j},reverse=True):
            _,e=terms.pop(l)
            terms={k:(v*(d-e),d-e-1) for k,(v,d) in terms.items()}
            negative|=any(t<0 for _,t in terms.values())
        (v,e),(w,f)=terms.values()
        assert f-e==powers[j]-powers[i]
        assert min(points)**(f-e) < -v/w < max(points)**(f-e)
        bound=prod(abs(Q(powers[j]-t,powers[i]-t))
                   for t in powers if t not in (powers[i],powers[j]))
        assert abs(u[i]/u[j])<bound*max(points)**(f-e)
    assert negative
    return u


def main():
    leading_matrix()
    rank_one()
    for r in range(2,8):
        a,b=interlace(r)
        p=common_polynomial(r,a,b)
        for side in (a,b):
            closure_test(side,p)
        if r<=3:
            n=2*r-1
            j=2*n+2
            x,y=series(a,p,6,j),series(b,p,6,j)
            assert x[:j]==y[:j]
            speed=(1-6*E/F)/3
            factor=kappa*(F+6*E)/3*2**(2*n-1)*(-speed)**(n-1)
            assert x[j]-y[j]==diagonal(j)*factor*(moment(a,n)-moment(b,n))!=0
            print(f"r={r} coupled H series first differ at j={j}, power {j+2}")
    print("r=2..7 interlacing, all deleted-column Jacobians and common closure passed")
    a,b={0:Q(1),9:Q(2)},{9:Q(4),Q(9000001,1000000):Q(3)}
    p=common_polynomial(4,a,b)
    closure_test(a,p)
    closure_test(b,p)
    print("Shared node, near collision, zero atom and repeated padding passed")
    for r in range(1,6):
        x=[Q(j,128) for j in range(1,2*r+3)]
        u=elimination(r,x)
        v=elimination(r,[z/7 for z in x])
        q=max(selected(r))
        assert all(b==a/7**(q-j) for a,b,j in zip(u,v,selected(r)))
        elimination(r,[Q(10**6+j,10**8) for j in range(1,2*r+3)])
    print("r=1..5 exact leading matrices, negative exponents and all ratio bounds passed")
    print("These finite checks do not evaluate the nonlinear fixed point or a safe scale.")
    print("PASS")


if __name__=="__main__":
    main()
