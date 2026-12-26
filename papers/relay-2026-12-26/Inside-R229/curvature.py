"""R229. Coordinate curvature, odd-mode action and two finite windows.
Python 3 standard library only. All checks use exact rational arithmetic.
"""
from fractions import Fraction as F
from itertools import permutations, product
from functools import lru_cache
from math import comb

# Laurent polynomials in a,b,c with ordinary indeterminates for their
# rates, the perturbation jet and e = epsilon. Uppercase A,B,C denote
# inverse scales. Work modulo e^3 throughout.
@lru_cache(maxsize=None)
def mon(a,b):
    s=a+b
    if s.count('e')>=3:return None
    for i in 'abc':
        k=min(s.count(i),s.count(i.upper()))
        s=s.replace(i,'',k).replace(i.upper(),'',k)
    return ''.join(sorted(s))

class Poly(dict):
    def __init__(self,x=0):
        if isinstance(x,str):super().__init__({x:F(1)})
        elif isinstance(x,dict):super().__init__({k:v for k,v in x.items() if v})
        else:super().__init__({'':F(x)} if x else {})
    def __add__(self,y):
        if not isinstance(y,Poly):y=Poly(y)
        z=dict(self)
        for k,v in y.items():z[k]=z.get(k,0)+v
        return Poly(z)
    __radd__=__add__
    def __neg__(self):return Poly({k:-v for k,v in self.items()})
    def __sub__(self,y):return self+-y
    def __rsub__(self,y):return -self+y
    def __mul__(self,y):
        if not isinstance(y,Poly):y=Poly(y)
        z={}
        for k,v in self.items():
            for l,w in y.items():
                key=mon(k,l)
                if key is not None:z[key]=z.get(key,0)+v*w
        return Poly(z)
    __rmul__=__mul__
    def coeff(self,n):
        return Poly({k.replace('e',''):v for k,v in self.items() if k.count('e')==n})

a,b,c,A,B,C,u,v,w,U,V,W,e,h,ht,hy,htt,hty,hyy=map(Poly,'abcABCuvwUVWefghijk')
rules={0:{'a':a*u,'b':b*v,'c':c*w,'u':U,'v':V,'w':W,
          'f':ht,'g':htt,'h':hty},
       2:{'f':hy,'g':hty,'h':hyy}}
def d(p,i):
    sm=Poly()
    for k,n in p.items():
        for j,q in enumerate(k):
            if q in rules.get(i,{}):
                sm+=Poly(k[:j]+k[j+1:])*n*rules[i][q]
    return sm

def check_metric(triangular):
    ix=range(4)
    g=[[Poly() for _ in ix] for _ in ix]
    gi=[[Poly() for _ in ix] for _ in ix]
    for j,p in enumerate([Poly(1),-a*a,-b*b,-c*c]):g[j][j]=p
    for j,p in enumerate([Poly(1),-A*A,-B*B,-C*C]):gi[j][j]=p
    if triangular:
        g[1][3]=g[3][1]=-e*c*c*h
        g[1][1]-=e*e*c*c*h*h
        gi[1][3]=gi[3][1]=e*A*A*h
        gi[3][3]-=e*e*A*A*h*h
    else:
        g[1][3]=g[3][1]=-e*a*c*h
        gi[1][3]=gi[3][1]=e*A*C*h
        gi[1][1]-=e*e*A*A*h*h
        gi[3][3]-=e*e*C*C*h*h
    nz=[(j,k,gi[j][k]) for j,k in product(ix,repeat=2) if gi[j][k]]
    for j,k in product(ix,repeat=2):
        assert sum(gi[j][m]*g[m][k] for m in ix)==Poly(int(j==k))
    @lru_cache(maxsize=None)
    def L(i,j,k):
        return F(1,2)*(d(g[i][j],k)+d(g[i][k],j)-d(g[j][k],i))
    @lru_cache(maxsize=None)
    def R(i,j,k,l):
        t=d(L(i,j,l),k)-d(L(i,j,k),l)
        for m,n,f in nz:
            t+=f*(L(m,i,l)*L(n,j,k)-L(m,i,k)*L(n,j,l))
        return t
    for i,j,k,l in product(ix,repeat=4):
        assert R(i,j,k,l)==-R(j,i,k,l)==R(k,l,i,j)
        assert not R(i,j,k,l)+R(i,k,l,j)+R(i,l,j,k)
    ric00=sum(f*R(i,0,k,0) for i,k,f in nz)
    assert ric00.coeff(0)==-(U+V+W+u*u+v*v+w*w)
    P=Poly()
    for perm in permutations(ix):
        i,j,k,l=perm
        sign=(-1)**sum(perm[x]>perm[y] for x in ix for y in range(x+1,4))
        for m,r,f in nz:
            for n,s,gf in nz:
                P+=F(sign,2)*R(i,j,m,n)*R(k,l,r,s)*f*gf
    # Corrections to inverse volume start at order 2 in the first
    # metric and vanish identically in the triangular metric.
    assert not P.coeff(0)
    P=P*A*B*C
    cx=U+u*u+v*w
    cy=V+v*v+w*u
    cz=W+w*w+u*v
    D=cx-cz
    E=(u-v)*cx+(w-u)*cy+(v-w)*cz
    Hty,H_y=(c*A*(hty+(w-u)*hy),c*A*hy) if triangular else (hty,hy)
    assert P==-4*e*B*(D*Hty+E*H_y)
    assert (P*P).coeff(2)==16*B*B*(D*Hty+E*H_y)*(D*Hty+E*H_y)
    r1,r2,r3=[R(0,i,j,k).coeff(1)*A*B*C for i,j,k in [(1,2,3),(2,3,1),(3,1,2)]]
    assert 2*r1==B*(Hty+(u-v)*H_y)
    assert 2*r2==B*(w-u)*H_y
    assert 2*r3==B*(-Hty+(v-w)*H_y)
    assert not r1+r2+r3
    if triangular:
        # The exact volume is abc, independent of epsilon.
        negR=-sum(f*g*R(i,j,k,l) for i,k,f in nz for j,l,g in nz)
        assert not negR.coeff(1)
        assert 2*negR.coeff(2)==c*c*A*A*(ht*ht-B*B*hy*hy)
    print("Triangular chart." if triangular else "Pure cross chart.",
          "All Riemann symmetries, Ricci 00, mixed components, P and P^2 matched.")
    if triangular:print("Quadratic -R kinetic and gradient terms matched.")

# Real polynomials in s = r-1. Here r is the ratio of y Jacobi lengths.
def power(n):
    return [F(comb(n,j)) for j in range(n+1)]
def mul(f,g):
    vals=[F(0)]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        for j,b in enumerate(g):vals[i+j]+=a*b
    return vals
def add(f,g):
    ret=[F(0)]*max(len(f),len(g))
    for f0 in (f,g):
        for j,b in enumerate(f0):ret[j]+=b
    return ret
def deriv(f):return [j*f[j] for j in range(1,len(f))]
def norm(coeff,width):
    return sum(abs(x)*width**i for i,x in enumerate(coeff))
def integ(coeff,l,r):
    return sum(y*(r**i-l**i)/i for i,y in enumerate(coeff,1))

def fit(z,D,degree=42):
    # (r^9+z r)Q'' + 4(r^8-z)Q' + D r^8 Q
    a=add(power(9),[z,z])
    b=add(mul([4],power(8)),[-4*z])
    c=mul([D],power(8))
    def residual(f):
        return add(add(mul(a,deriv(deriv(f))),mul(b,deriv(f))),mul(c,f))
    q=[F(1),F(0)]
    for i in range(degree-1):
        q.append(-residual(q)[i]/((i+1)*(i+2)*a[0]))
    rem=residual(q)
    assert all(v==0 for v in rem[:degree-1])
    delta=F(1,5)
    loss=delta**2/2*D*(1+delta)**3
    assert loss<1
    error=delta**2/2*norm(rem,delta)/(1-loss)
    assert error<F(1,10**9) and norm(q,delta)+error<2
    return q,error

def moment_weights(left,width):
    # psi=(t(1-t))^2 with t=(s-left)/width.
    t=[-left/width,1/width]
    f=mul(t,[1-t[0],-t[1]])
    psi=mul(f,f)
    # Weight functions in scalar moments of the record.
    zeroth=deriv(mul(power(4),deriv(mul(power(5),psi))))
    first=deriv(add(mul([5],psi),mul(power(1),deriv(psi))))
    second=mul(power(8),psi)
    return [zeroth,first,second]

def check_windows(z,D):
    q,err=fit(z,D)
    h=F(1,10)
    delta=F(1,10**6)
    unit=F(1,2**20)
    rows=[]
    for left in (F(0),h):
        measured=[integ(mul(q,w),left,left+h) for w in moment_weights(left,h)]
        assert abs(measured[0]+z*measured[1]+D*measured[2])<err*150*(1+z+D)
        row=[]
        for m in measured:
            tick=round(m/unit)
            assert -(2**29)<=tick<2**29
            assert abs(tick*unit-m)+150*err<delta
            row.append(tick*unit)
        rows.append(row)
    a,b,c=rows[0]
    d,e,f=rows[1]
    def det(x,y,v,w):
        drift=delta*(abs(x)+abs(y)+abs(v)+abs(w))+2*delta**2
        return x*y-v*w,drift
    den,d0=det(b,f,c,e)
    assert abs(den)>d0
    def ratio(num,d1):
        middle=num/den
        halfwidth=(d1+abs(middle)*d0)/(abs(den)-d0)
        return middle-halfwidth,middle+halfwidth
    z0,z1=ratio(*det(c,d,a,f))
    d1,d2=ratio(*det(a,e,b,d))
    assert z0<z<z1 and d1<D<d2
    assert z1<F(1,2) if z==0 else z0>F(1,2)
    print("Two-window test. True z, d:",z,D)
    print("30-bit signed counts",*[int(w/unit) for row in rows for w in row])
    def outward(x,y):
        return "[%.5f, %.5f]"%((x*100000//1)/100000,-(-y*100000//1)/100000)
    print("Certified z",outward(z0,z1),"d",outward(d1,d2))


def det3(rows):
    (a,b,c),(d,e,f),(g,h,i)=rows
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)

def shifted_test(z,D):
    # A deliberately unknown constant gain and offset. The fit takes the
    # nine measured integrals and the fixed weight integrals alone.
    q,err=fit(z,D)
    gain,offset=F(7,5),-F(3,5)
    shift=add(mul(q,[gain]),[offset])
    assert norm(shift,F(1,5))+abs(gain)*err<4
    h=F(1,15)
    unit=F(1,2**21)
    delta=F(1,10**6)
    data=[]
    for j in range(3):
        left=j*h
        weights=moment_weights(left,h)
        values=[integ(mul(shift,w),left,left+h) for w in weights]
        row=[]
        for m in values:
            tick=round(m/unit)
            assert -(2**31)<=tick<2**31
            assert abs(tick*unit-m)+200*abs(gain)*err<delta
            row.append(tick*unit)
        data.append(row+[integ(weights[2],left,left+h)])
    def bounds(i,j,k):
        values=[]
        for signs in product([-1,1],repeat=9):
            rows=[[r[s]+(0 if s==3 else signs[3*t+s]*delta)
                   for s in [i,j,k]] for t,r in enumerate(data)]
            values.append(det3(rows))
        return min(values),max(values)
    den=bounds(1,2,3)
    assert den[0]*den[1]>0
    def solve(num):
        ratios=[-a/b for a in num for b in den]
        return min(ratios),max(ratios)
    l,r=solve(bounds(0,2,3))
    g,h=solve(bounds(1,0,3))
    assert l<z<r and g<D<h
    assert r<F(1,2) if z==0 else l>F(1,2)
    def out(x,y):
        return "[%.4f, %.4f]"%((x*10000//1)/10000,-(-y*10000//1)/10000)
    print("Shifted three-window test. Certified z",out(l,r),"d",out(g,h))

if __name__=='__main__':
    check_metric(False)
    check_metric(True)
    for z,D in ((0,4),(1,8)):
        check_windows(F(z),F(D))
        shifted_test(F(z),F(D))
