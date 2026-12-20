"""Exact transverse characteristic tests for ConeLight.md. Standard library only."""
from fractions import Fraction as F
from itertools import product

I=((1,0),(0,1))
Z=((0,0),(0,0))
J=((0,-1),(1,0))

def add(x,y):
    return tuple(a+b for a,b in zip(x,y))
def scale(c,x):
    return tuple(c*a for a in x)
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def tr(A):
    return tuple(zip(*A))
def ma(A,B):
    return tuple(add(a,b) for a,b in zip(A,B))
def sm(c,A):
    return tuple(scale(c,a) for a in A)
def mv(A,x):
    return tuple(dot(a,x) for a in A)
def mm(A,B):
    return tuple(mv(tr(B),a) for a in A)
def det(A):
    (a,b),(c,d)=A
    return a*d-b*c
def inv(A):
    (a,b),(c,d)=A
    return sm(F(1,det(A)),((d,-b),(-c,a)))
def diag(a,b):
    return ((a,0),(0,b))
def positive(A):
    return A==tr(A) and A[0][0]>0 and det(A)>0
def nonnegative(A):
    return A==tr(A) and A[0][0]>=0 and A[1][1]>=0 and det(A)>=0
def U(E,B,q):
    return tr((add(E,scale(q,mv(J,B))),add(B,scale(-q,mv(J,E)))))
def displacement(E,B,q):
    M=U(E,B,q)
    return sm(q*q-1,inv(mm(tr(M),M)))
def Q(E,B,q,K):
    M=U(E,B,q)
    return ma(sm(1-q*q,I),mm(M,mm(K,tr(M))))

def constitutive(E,B,q,H,a,g):
    """Linearize in all three spatial components, retaining Gauss and Ampere."""
    def cross(x):
        return (-x[1],x[0],0)
    E=E+(0,)
    B=B+(0,)
    def column(e):
        b=scale(q,cross(e))
        x,y=dot(E,e)-dot(B,b),dot(B,e)+dot(E,b)
        da,dg=mv(H,(x,y))
        D=add(add(scale(a,e),scale(g,b)),add(scale(da,E),scale(dg,B)))
        M=add(add(scale(a,b),scale(-g,e)),add(scale(da,B),scale(-dg,E)))
        assert b[2]==0 and D[2]==a*e[2]
        return add(D,scale(q,cross(M)))
    vectors=((1,0,0),(0,1,0),(0,0,1))
    return tr(tuple(column(e) for e in vectors))

def invariants(E,B):
    return (F(dot(E,E)-dot(B,B),2),dot(E,B))

def born(E,B,T):
    X,Y=invariants(E,B)
    D=1-F(2*X,T)-F(Y*Y,T*T)
    assert D>0
    return ((F(1,T*D),F(Y,T*T*D)),(F(Y,T*T*D),F(1,T)+F(Y*Y,T**3*D)))

def audit():
    # Midpoint quadrature integrates linear functions on the edges exactly.
    # Compare a response from a quadratic density with a nonintegrable response.
    def rectangle(a,b):
        p=[(0,0),(2,0),(2,3),(0,3),(0,0)]
        total=0
        for (x,y),(u,v) in zip(p,p[1:]):
            m,n=F(x+u,2),F(y+v,2)
            total-=a(m,n)*(u-x)+b(m,n)*(v-y)
        return total
    assert rectangle(lambda x,y:1+x+2*y,lambda x,y:2*x+5*y)==0
    assert rectangle(lambda x,y:1,lambda x,y:x)==-6
    print('Closed homogeneous work, potential and nonintegrable example: 0 and -6.')
    passing=0
    count=0
    for x,y,h,k in product(range(-2,3),repeat=4):
        E,B=(x,y),(h,k)
        M=tr((E,B))
        if det(M)>0 or M==Z:
            continue
        r=dot(E,E)+dot(B,B)
        c=-det(M)
        G=mm(tr(M),M)
        last=None
        for q in (F(1,4),F(2,3),F(1),F(5,4),F(17,3)):
            P=U(E,B,q)
            gram=ma(sm(1-q*q,G),sm(2*q*c+q*q*r,I))
            assert mm(tr(P),P)==gram and det(P)!=0
            if q==1:
                assert gram==sm(r+2*c,I)
            D=displacement(E,B,q)
            if last is not None:
                assert positive(ma(D,sm(-1,last)))
            last=D
            for a,g,K in [(2,-5,((1,1),(1,-3))),(1,0,Z),(3,11,born(E,B,32))]:
                raw=constitutive(E,B,q,sm(a,K),a,g)
                (u,v),(w,z)=sm(a,Q(E,B,q,K))
                assert raw==((u,v,0),(w,z,0),(0,0,a))
                congruence=mm(inv(P),mm(Q(E,B,q,K),tr(inv(P))))
                assert congruence==ma(K,sm(-1,D))
                count+=1
        passing+=1
    print(f'{passing} oriented nonzero fields, {count} exact 3D symbol and congruence checks.')
    print('Strict matrix ordering at five trial indices per field passed.')

    E,B=(3,0),(0,-1)
    lo,hi=F(99,100),F(101,100)
    d1,d2=displacement(E,B,lo),displacement(E,B,hi)
    m=max(-d1[0][0],-d1[1][1],d2[0][0],d2[1][1])
    bound=max(hi**2-1,1/lo**2-1)/16
    assert m==F(199,397**2) and m<=bound
    K=diag(d1[0][0],d2[1][1])
    assert all(det(Q(E,B,q,K))==0 for q in [lo,hi])
    print('Window 0.99 through 1.01, sharp norm limit',m,'simpler limit',bound)

    # Independent count from the two signed scalar propagation equations
    # when the background and constitutive axes are diagonal.
    windows=0
    for u,v in [(1,0),(3,1),(2,2),(7,6)]:
        E,B=(u,0),(0,-v)
        def channel(q,m,n):
            return F(q*q-1,(m+q*n)**2)
        for q1,q2 in product((F(1,3),lo,F(1),hi,F(5,2)),repeat=2):
            K=diag(channel(q1,u,v),channel(q2,v,u))
            assert Q(E,B,q1,K)[0][0]==Q(E,B,q2,K)[1][1]==0
            if q1==q2:
                assert Q(E,B,q1,K)==Z
            for l,h in [(lo,hi),(F(1,2),F(3)),(F(1),F(1))]:
                inside=(l<=q1<=h and l<=q2<=h)
                D1,D2=displacement(E,B,l),displacement(E,B,h)
                assert inside==(nonnegative(ma(K,sm(-1,D1))) and nonnegative(ma(D2,sm(-1,K))))
                windows+=1
    print(windows,'finite window classifications with known roots passed.')

    for E0,B0 in product(range(-3,4),repeat=2):
        E,B=(E0,0),(B0,0)
        P=U(E,B,1)
        K=born(E,B,16)
        s=F(16+B0**2,16-E0**2)
        assert mm(P,mm(K,tr(P)))==diag(s-1,1-1/s)
    print('49 parallel Born-Infeld tests of the common shifted speed passed.')
    for u,gam,q in [(F(0),1,F(5,4)),(F(3,5),F(5,4),F(13,5)),(F(4,5),F(5,3),None)]:
        assert gam**2*(1-u**2)==1
        E,B=(3*gam*u,0),(0,-3*gam)
        K=born(E,B,16)
        assert invariants(E,B)==(F(-9,2),0)
        if q is not None:
            assert Q(E,B,q,K)==Z
            print(f'Boost {u}, both phase indices {q}')
        else:
            assert K==diag(F(1,25),F(1,16))
            print('Boost 4/5, both attain the excluded upper endpoint. No finite positive index.')
    for a in (1,2,3):
        E,B=(a,0),(0,-a)
        K=born(E,B,16)
        q=F(16+a*a,16-a*a)
        assert Q(E,B,q,K)==Z and Q(E,B,1,K)!=Z
        assert Q(E,(0,a),1,K)==Z
    assert Q((0,0),(0,0),1,((1,2),(2,4)))==Z
    print('Three nonzero null backgrounds pass along the flux and fail at index 1 against it.')
    def slope(x):
        return 1+F(1,100)*(F(x**7,7)-F(8*x**5,5)+F(16*x**3,3))
    def curve(x):
        return F((x**3-4*x)**2,100)
    assert slope(-2)>0
    for x in (-2,0,2):
        assert curve(x)==0
    s=1+2*curve(1)/slope(1)
    assert s==F(12797,10907)
    print('Analytic rival matches X = -2, 0, 2. At X = 1 the squared indices are 1 and',s)
    # Published PVLAS-FE differential result, Ejlli et al., arXiv:2005.12913.
    # All numbers here are in units of 1e-23.
    z0,zq=F(12,17),(12-F(5,2))/17
    print('PVLAS comparison, residual in quoted uncertainties, zero and QED:',
          format(float(z0),'.3f'),format(float(zq),'.3f'))
    print('No new physical measurements. The absolute phase index was not inferred.')

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    audit()
