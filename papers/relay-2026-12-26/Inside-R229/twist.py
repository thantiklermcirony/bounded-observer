"""R229. Bianchi II. Exact frame test, then a uniform finite gate certificate.
Standard Python only. Assertions must be enabled. No use of a compiled ODE solver.
"""
from fractions import Fraction as F
from itertools import permutations,product

def frame(H,d,k,H1,d1):
    # +---, e_{0123} upper orientation +1.
    e=range(4)
    sign=[1,-1,-1,-1]
    def connections(H,d,k):
        C=dict.fromkeys(product(e,repeat=3),F(0))
        for i in (1,2,3):
            h=H+(2 if i==3 else -1)*d/3
            C[i,0,i]=-h
            C[i,i,0]=h
        C[3,1,2]=k
        C[3,2,1]=-k
        G={(a,b,c):(C[a,b,c]+sign[a]*(sign[c]*C[c,a,b]-sign[b]*C[b,c,a]))/2
           for a,b,c in product(e,repeat=3)}
        return C,G
    C,G=connections(H,d,k)
    _,D=connections(H1,d1,k*(-H+4*d/3))
    R={}
    for a,b,c,j in product(e,repeat=4):
        v= (c==0)*D[a,j,b]-(j==0)*D[a,c,b]
        v+=sum(G[p,j,b]*G[a,c,p]-G[p,c,b]*G[a,j,p]-C[p,c,j]*G[a,p,b] for p in e)
        R[a,b,c,j]=v*sign[a]
    scalar=sum(sign[a]*sign[b]*R[a,b,a,b] for a,b in product(e,repeat=2))
    pseu=F(0)
    for perm in permutations(e):
        eps=(-1)**sum(x>y for i,x in enumerate(perm) for y in perm[i+1:])
        a,b,c,j=perm
        pseu+=eps*sum(sign[u]*sign[v]*R[a,b,u,v]*R[c,j,u,v] for u,v in product(e,repeat=2))/2
    assert scalar==-6*H1-12*H**2-2*d**2/3+k**2/2
    assert pseu==8*k*d*(d1+(H+2*d/3)*d-k*k)
    assert pseu==3*H*(4*k*d*d-2*k**3)+(4*d*d-6*k*k)*k*(-H+4*d/3)+8*k*d*d1
    return scalar,pseu

# Outward intervals with integer endpoints in 2^(-140) units.
Q=1<<140
def ceil(x,d):return -((-x)//d)

class Ball:
    __slots__=('l','h')
    def __init__(self,l,h):
        assert l<=h
        self.l,self.h=l,h
    def __repr__(self):
        return f"[{self.l/Q:.6g}, {self.h/Q:.6g}]"
    def __neg__(self):return Ball(-self.h,-self.l)
    def __add__(self,y):
        if isinstance(y,Series): return NotImplemented
        y=ball(y)
        return Ball(self.l+y.l,self.h+y.h)
    __radd__=__add__
    def __sub__(self,y):return self+(-y)
    def __rsub__(self,y):return -self+y
    def __mul__(self,y):
        if isinstance(y,Series):return NotImplemented
        y=ball(y)
        z=(self.l*y.l,self.h*y.l,self.h*y.h,self.l*y.h)
        return Ball(min(z)//Q,ceil(max(z),Q))
    __rmul__=__mul__
    def __truediv__(self,y):
        if isinstance(y,Series):return NotImplemented
        y=ball(y)
        assert y.l>0
        return self*Ball(Q*Q//y.h,ceil(Q*Q,y.l))
    def __rtruediv__(self,y):return ball(y)/self
    def contains(self,v):return self.l<=v*Q<=self.h
    def inside(self,b):return b.l<self.l and self.h<b.h

def ball(v):
    if isinstance(v,Ball):return v
    if isinstance(v,int):return Ball(v*Q,v*Q)
    assert isinstance(v,F)
    return Ball(v.numerator*Q//v.denominator,ceil(v.numerator*Q,v.denominator))

class Series:
    def __init__(self,c):self.a=c
    def __getitem__(self,i):return self.a[i]
    def __len__(self):return len(self.a)
    def constant(self,v):return Series([ball(v)]+[ball(0)]*(len(self)-1))
    def __add__(self,y):
        if not isinstance(y,Series):y=self.constant(y)
        assert len(y)==len(self)
        return Series([a+b for a,b in zip(self,y)])
    __radd__=__add__
    def __neg__(self):return Series([-a for a in self])
    def __sub__(self,y):return self+(-y)
    def __rsub__(self,y):return -self+y
    def __mul__(self,y):
        if not isinstance(y,Series):return Series([a*y for a in self])
        assert len(y)==len(self)
        return Series([sum(self[j]*y[i-j] for j in range(i+1)) for i in range(len(self))])
    __rmul__=__mul__
    def __truediv__(self,y):
        if not isinstance(y,Series):return Series([a/y for a in self])
        assert len(y)==len(self)
        z=[]
        for i,a in enumerate(self):
            z.append((a-sum(z[j]*y[i-j] for j in range(i)))/y[0])
        return Series(z)
    def __rtruediv__(self,y):return self.constant(y)/self

def initial(chi):
    return list(map(ball,[1,F(1,2),1,1,F(7,24),1,F(1,2),0,F(1,2),chi]))

def rhs(x,extra):
    # n density, b pressure energy, A,B reference and comparison amplitudes.
    H,d,k,n,b,A,B,v,w,chi=x
    W=A*A+B*B
    U=chi*chi
    tau=n*(1+W/2)-v*v-w*w+2*W
    rho=n*(1+W/2)+b+(v*v+w*w+W)/2
    HD=(tau-2*U-12*H*H-2*d*d/3+k*k/2)/6
    if extra:
        dD=chi/(4*k*d)-(H+2*d/3)*d+k*k
        chiD=(6*H*H-2*d*d/3-k*k/2+U-2*rho)/(8*k*d*d)
    else:
        dD=-3*H*d-k*k
        chiD=0*chi
    proper=[HD,dD,(-H+4*d/3)*k,-3*H*n,-4*H*b,v,w,
            -3*H*v-(1+n)*A,-3*H*w-(1+n)*B,chiD]
    return [a/(A*A) for a in proper]

def enclose(x,extra,h):
    # An a priori enclosure over [0,h] by strict first-exit exclusion.
    t=Ball(0,ball(h).h)
    box=x
    for _ in range(25):
        assert all(box[j].l>0 for j in [0,1,2,3,4,5,6])
        assert (box[6]/box[5]).h<Q  # Positive phase below pi/2
        img=[a+t*f for a,f in zip(x,rhs(box,extra))]
        if all(z.inside(b) for z,b in zip(img,box)):return box
        box=[Ball(z.l-(z.h-z.l)//4-Q//(10**12),z.h+(z.h-z.l)//4+Q//(10**12)) for z in img]
    raise ValueError('tube did not close')

def ratejet(box,extra,degree):
    x=[Series([a]) for a in box]
    for i in range(degree):
        f=rhs(x,extra)
        for a,r in zip(x,f):
            a.a.append(r[i]/(i+1))
    u=x[6]/x[5]
    return u*u

def moment(i):
    return F(32,(i+3)*(i+4)*(i+5))

def bound(h,degree,bins):
    # For printing: gap scaled by h^5. All decisions use integer inequalities.
    e=initial(0)
    base=ratejet(e,False,degree-1)
    tube=enclose(e,False,h)
    rem=ratejet(tube,False,degree)[degree]
    result=[]
    for j in range(bins):
        z=ball(F(2*j-bins,bins))
        chi=Ball(z.l,ball(F(2*j+2-bins,bins)).h)
        x=initial(chi)
        f=ratejet(x,True,degree-1)
        t=enclose(x,True,h)
        high=ratejet(t,True,degree)[degree]
        # Coefficients 0..2 are equal analytically, the cubic is chi^2/12.
        for i in range(3):assert (f[i]-base[i]).contains(0)
        sq=chi*chi
        sq=Ball(max(0,sq.l),sq.h)
        gap=sq/(126*h)
        # Exact quartic coefficient difference derived in the note.
        q4=(chi*sq-9*sq+chi/6+F(17,18))/48
        assert (f[3]-base[3]-sq/12).contains(0)
        assert (f[4]-base[4]-q4).contains(0)
        gap+=q4*moment(4)
        for i in range(5,degree):
            gap+=(f[i]-base[i])*(moment(i)*h**(i-4))
        gap+=(high-rem)*(moment(degree)*h**(degree-4))
        result.append(gap)
    return Ball(min(z.l for z in result),max(z.h for z in result))

def minor_test():
    for n in range(1,9):
        q,h,k,d,v=F(n,3),F(3-n,5),F(n,4),F(2-n,7),F(3,n)
        u=F(-4,3)*q-8*k*h*v
        w=-8*k*d*h
        M=[[12*q,0,6],[0,u,w],[6,w,0]]
        det=sum((-1)**sum(i>j for a,i in enumerate(p) for j in p[a+1:])*
            M[0][p[0]]*M[1][p[1]]*M[2][p[2]] for p in permutations(range(3)))
        J=q+6*k*h*v-16*k*k*d*d*q*h*h
        assert det==48*J
        assert -12*(-w*w)==48*16*k*k*d*d*h*h

def family_test():
    # Two Einstein histories with equal R and P but different projections.
    # The whole argument for open sets is analytic.
    d=F(1)
    stress=F(1,9)
    g0=F(1)
    def observables(H,k):
        dH=-(2*H-2*d/3)*d-2*k*k-g0*stress
        p=8*k*d*dH
        Z=F(4,3)*k*d*d/H
        jac=(F(4,3)*d*d/(H*H))*(-8*k*d*((4*H-2*d/3)*d+6*k*k+g0*stress))
        assert jac
        return p,Z
    p,z=observables(F(3),F(1))
    # Solve for H at the second choice of k to preserve P.
    k=F(1,2)
    H=(-p/(8*k*d)-2*k*k-g0*stress)/(2*d)+d/3
    p2,z2=observables(H,k)
    assert p==p2 and z!=z2
    print('Geometric comparison at the same P:',p,'with distinct slopes',z,z2)

if __name__=='__main__':
    # A direct curvature computation at rational data of both handednesses.
    for n in range(16):
        frame(F(n,2),F(2*n-7,5),F((-1)**n,3),F(5-n,4),F(n,7))
    print('16 oriented frame contractions and total derivative checks passed.')
    H,d,k=F(1),F(1,2),F(1)
    R,p=frame(H,d,k,F(-187,144),F(-5,2))
    assert (R,p)==(F(-31,8),F(-34,3))
    print('Einstein initial R, P:',R,p)
    for j in (-1,0,1):
        R,p=frame(H,d,k,F(-187,144)-F(j*j,3),F(1,3)+F(j,2))
        assert (R,p)==(F(-31,8)+2*j*j,2*j)
        y=F(j*j,2)
        assert 6*H*H-2*d*d/3-k*k/2-8*k*d*d*y+j*j==F(16,3)
        print('chi, R, P, Dchi:',j,R,p,y)
    family_test()
    minor_test()
    print('Eight mixed-branch Hessian checks passed.')
    for j in range(-4,5):
        z=F(j,4)
        a=ratejet(initial(z),True,4)
        b=ratejet(initial(0),False,4)
        assert (a[3]-b[3]).contains(z*z/12)
        assert (a[4]-b[4]).contains((z**3-9*z*z+z/6+F(17,18))/48)
    w=F(1,16)
    z=bound(w,10,32)
    assert z.l>Q*F(9,10000) and z.h<Q*F(121,1000)
    print('Nine series checks. Degree 10 remainder. All 32 chi intervals covered.')
    print('Gate length 1/16. Phase gap / length^5 strictly between 0.0009 and 0.121.')
    assert F(9,10000)*w**5>F(85,10**11)
    print('Every initial chi in [-1,1] gives phase gap > 8.5e-10 rad.')
