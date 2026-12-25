"""Exact directed reflection checks with an additional direction test in Decimal."""
from fractions import Fraction as F
from itertools import combinations, permutations
from decimal import Decimal as D, localcontext

edges=((0,2),(1,3),(0,3),(1,2))


def records(points,L,R):
    gains=[]
    for i,j in edges:
        t,e=points[i]
        u,g=points[j]
        k=u-t
        v=(g-e)/k
        assert L<v<R
        inc=k*(v-L)/(R-L)
        back=k*(R-v)/(R-L)
        if type(k) is F:
            assert inc+back==k and e+R*inc==g-L*back
        gains.append(back/inc)
    p,q,r,s=gains
    return gains,p*q/(r*s)


def floor(points,L,C,R):
    p,q,r,s=((points[j][1]-points[i][1])/(points[j][0]-points[i][0]) for i,j in edges)
    assert L<p<r<q<C<R and p<s<q
    def delta(j):
        return records(points,L,j)[1]-1
    d=(r-p)*(q-r)*(r-L)*(s-L)*(C-L)*(R-L)*(R-C)
    a=(r-L)*(C-r)*(C-L)*(R-r)*(R-s)*(p-L)*(q-L)
    b=(r-L)*(R-r)*(R-L)*(C-r)*(C-s)*(p-L)*(q-L)
    assert d==a*delta(R)-b*delta(C)
    assert max(abs(delta(R)),abs(delta(C)))>=d/(a+b)>0
    return d/(a+b)


def coordinates(points,L,R):
    return [(e-L*t,e-R*t) for t,e in points]


def recover(pts):
    (a,u),(b,v),(c,w)=pts[:3]
    area=(b-a)*(w-u)-(c-a)*(v-u)
    assert area
    A=((b-a)*(c*w-a*u)-(c-a)*(b*v-a*u))/area
    B=((b*v-a*u)*(w-u)-(c*w-a*u)*(v-u))/area
    K=(a-A)*(u-B)
    for t,y in pts:
        value=(u-w)*(v-y)*(t-a)*(c-b)-(u-y)*(v-w)*(c-a)*(t-b)
        assert -value==area*((t-A)*(y-B)-K)
    return A,B,K


def energy(x,K=1,A=0,B=0):
    return ((x+A-(K/x+B))/2,(x+A+(K/x+B))/2)


def exact():
    grid=[F(i,8) for i in range(2,14)]
    n=0
    for four in combinations(grid,4):
        points=[energy(x) for x in four]
        gains,ratio=records(points,-1,1)
        assert gains==[1/(four[i]*four[j]) for i,j in edges] and ratio==1
        pts=coordinates(points,-1,1)
        assert recover(pts)==(0,0,1)
        assert records(points,-1,F(1,2))[1]!=1
        floor(points,-1,F(1,2),1)
        pts2=coordinates([energy(x,F(3,2),F(-1,2),F(7,5)) for x in four],-1,1)
        assert recover(pts2)==(F(-1,2),F(7,5),F(3,2))
        n+=1
    print(n,'quartets each on two shells, wrong-channel floor checked')
    X=[F(1,4),F(1),F(5,4),F(3,2)]
    points=[energy(x) for x in X]
    for j in (F(1),F(1,2)):
        gains,ratio=records(points,-1,j)
        print('speed',j,'gains',*(str(g) for g in gains),'ratio',ratio)
    print('worst relative discrepancy at least',floor(points,-1,F(1,2),1))
    for perm in permutations(coordinates(points,-1,1)):
        assert recover(perm)==(0,0,1)
    # Compare one kick against two. Body and total transfer agree for any graph.
    rival=records([(x,1+x*x/10) for x in X],-1,1)[1]
    assert rival==F(39151,39215)
    print('unit-return quadratic example, ratio',rival)
    for pts in [points, [(x,x*x/10) for x in X]]:
        (a,u),(b,v),(c,w),(d,z)=coordinates(pts,-1,1)
        assert (b-a)+(d-b)==d-a and (u-v)+(v-z)==u-z
        k=(1-X[1]**2)/(1+X[1]**2) if pts==points else X[1]/5
        vbody=-k if pts==points else k
        closure=((u-v)/(b-a))*((v-z)/(d-b))/(((u-z)/(d-a))*((1-vbody)/(1+vbody)))
        print('split check',closure)
        assert (closure==1)==(pts==points)
    n=0
    for four in combinations(grid,4):
        pts=[(x,x*x/10) for x in four]
        floor(pts,-1,F(1,2),1)
        n+=1
    print(n,'quadratic control quartets and 24 anchor permutations')
    # A convex nonconic through any four distinct chosen points on an interval.
    # In X coordinates Y = 1/X + t product(X-X_i), t=1/1000 here.
    def changed(x):
        out=F(1,1000)
        for r in X:out*=x-r
        y=1/x+out
        return (x-y)/2,(x+y)/2
    assert [changed(t) for t in X]==points
    miss=records([changed(t) for t in X[:3]+[F(11,8)]],-1,1)[1]-1
    print('control matching the original four, new fourth residual',miss)
    assert miss


def spatial():
    with localcontext() as ctx:
        ctx.prec=60
        def quad(p):
            x,y,z=p
            return 2*x*x+3*y*y+4*z*z+2*x*y+2*y*z
        def common(p):return (D(1)+quad(p)).sqrt()
        def split(p):return sum((D(1)+x*x).sqrt() for x in p)
        def test(f,p,n,c):
            rows=[]
            for a in [-4,-1,2,5]:
                t=D(a)/4
                rows.append((t,f([D(x)+v*t for x,v in zip(p,n)])))
            return records(rows,-c,c)[1]-1
        basis=[[1,0,0],[0,1,0],[0,0,1]]
        diag=[1,1,1]
        size=0
        for i in range(-3,4):
            for k in range(-3,4):
                p=[i,k,i-2*k]
                for n in basis+[diag]:
                    assert abs(test(common,p,n,D(quad(n)).sqrt()))<D('1e-48')
                    size+=1
                for n in basis:
                    assert abs(test(split,p,n,D(1)))<D('1e-48')
        assert abs(test(split,[0,0,0],diag,D(3)))<D('1e-48')
        miss=test(split,[0,1,0],diag,D(3))
        print(size,'four-direction tests on a tilted quadratic form')
        print('three-axis rival passes all basis tests and the centred diagonal')
        print('translated diagonal residual',format(miss,'.10f'))
        assert abs(miss)>D('1e-4')


if __name__=='__main__':
    exact()
    spatial()
    print('PASS')
