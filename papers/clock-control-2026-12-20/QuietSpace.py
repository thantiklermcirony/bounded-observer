"""Independent small checks for QuietSpace.md. Standard library, no data files."""
from fractions import Fraction as Q
from itertools import product
from math import asinh, cos, cosh, exp, log, pi, sinh, sqrt

def shifted(x,j,t):
    return tuple(a+(t if i==j else 0) for i,a in enumerate(x))

def potential(p,j,x):
    u,v,w=x
    if p==0:
        return (u/2,Q(0),Q(0))[j]
    if p==1:
        return (u*v/2,-u**2/4,Q(0))[j]
    return (u*(v*v+w*w)/4-u**3/12+u/48,
            v*(-u*u+w*w)/4-v**3/12+v/48,
            -w*(u*u+v*v)/4+w**3/12-w/48)[j]

def partial(p,i,j,x):
    return potential(p,j,shifted(x,i,Q(1,2)))-potential(p,j,shifted(x,i,Q(-1,2)))

def chart():
    total=0
    for x0 in product(range(-2,3),repeat=3):
        for i,j in product(range(3),repeat=2):
            x=tuple(Q(v)+Q((i==k) != (j==k),2) for k,v in enumerate(x0))
            for p in range(3):
                val=partial(p,i,j,x)+partial(p,j,i,x)
                if p==2 and i==j:
                    val+=(x[0]**2+x[1]**2-x[2]**2)/2
                assert val==(x[1]**p if i==j==0 else 0)
                total+=1
    print('Coordinates, ordered ports and powers checked exactly:',total)
    # Lift about z=0. The chosen lifts of x,y must realize their short displacement.
    pairs=0
    for R in range(1,24):
        for L in (4*R+3,4*R+4,4*R+7):
            short=lambda n:(n+L//2)%L-L//2
            for x,y in product(range(L),repeat=2):
                if abs(short(y-x))<=R and min(abs(short(x)),abs(short(y)))<=R:
                    assert max(abs(short(x)),abs(short(y)))<=2*R
                    assert short(y)-short(x)==short(y-x)
                    pairs+=1
    assert 8*(1+16*30)<4096 and 2*sqrt(4096)+2==130
    print('Anchored periodic pairs checked:',pairs)
    # Unwrapped fourth moment of m^2 P_(n-1)(1-m/8)/8.
    f={}
    g={k:Q(v,8) for k,v in zip(range(-2,3),(1,-4,6,-4,1))}
    for n in range(1,65):
        assert sum(k**4*v for k,v in g.items())==3*n
        assert all(sum(k**j*v for k,v in g.items())==0 for j in range(4))
        f,g=g,{k:(6*g.get(k,0)+g.get(k-1,0)+g.get(k+1,0))*Q(1,4)-f.get(k,0)
               for k in range(-n-2,n+3)}
    print('Unwrapped moments zero to four through lag 64. Fourth moment = 3n.')

def mm(A,B):
    return tuple(tuple(sum(a*b for a,b in zip(r,c)) for c in zip(*B)) for r in A)

def diff(A,B):
    return tuple(tuple(a-b for a,b in zip(r,s)) for r,s in zip(A,B))

def comm(A,B):
    return diff(mm(A,B),mm(B,A))

def tr(A):
    return sum(r[j] for j,r in enumerate(A))

def norm_upper(A):
    # Integer upper bound by sum of entry magnitudes for real matrices.
    return sum(abs(x) for row in A for x in row)

def matrix_checks():
    X=((0,1),(1,0))
    Y=((0,-1j),(1j,0))
    P=((1,0),(0,0))
    Z=((0,0),(0,0))
    assert mm(mm(P,X),P)==mm(mm(P,Y),P)==Z
    assert 1j*mm(mm(P,comm(Y,X)),P)[0][0]==2
    print('Discarding the complement gives zero instead of two in the single-spin control.')
    # S=sum [Y_i,X_i] symmetric for real skew Y_i and symmetric X_i.
    n=5
    zero=tuple((0,)*n for _ in range(n))
    I=tuple(tuple(int(j==k) for j in range(n)) for k in range(n))
    S=zero
    Xs=[]
    Ys=[]
    for j in range(n-1):
        X=tuple(tuple(int(a==b==j) for a in range(n)) for b in range(n))
        Y=tuple(tuple(int(a==j and b==j+1)-int(a==j+1 and b==j)
                      for a in range(n)) for b in range(n))
        Xs.append(X)
        Ys.append(Y)
        S=diff(S,comm(X,Y))
    assert S==tuple(zip(*S)) and tr(S)==0
    powers=[I]
    for _ in range(18):
        powers.append(mm(powers[-1],S))
    for q in range(1,10):
        v=tr(powers[2*q])
        assert v==sum(tr(mm(comm(x,powers[2*q-1]),y)) for x,y in zip(Xs,Ys))
        bound=sum(norm_upper(comm(x,S))*norm_upper(y) for x,y in zip(Xs,Ys))
        assert 0<v<=(2*q-1)*bound*tr(powers[2*q-2])
    print('Exact cyclic trace and power estimates through degree 18.')

def avg(v,offset):
    b=v.copy()
    L=len(v)
    for j in range(offset,L,2):
        k=(j+1)%L
        b[j]=b[k]=(v[j]+v[k])/2
    return b

def sq(v):
    return sum(t*t for t in v)

def costly(v):
    return sum((v[i]-v[i-1])**2 for i in range(len(v)))/2

def filters():
    # Single excitation of spin exchange checks. Pass means average on a bond.
    cases=0
    for L in (8,16,32,64,128):
        v=[cos(4*pi*(j//2)/L) for j in range(L)]
        u=avg(avg(v,0),1)
        c=avg(u,0)
        lam=cos(2*pi/L)**2
        assert abs(sum(v))<1e-12 and 0<lam<1
        assert max(abs(x-lam*y) for x,y in zip(c,v))<1e-12
        assert abs(costly(u)/sq(u)-(1-lam))<1e-12
        for j in range(L):
            z=[int(i==j) for i in range(L)]
            a=avg(avg(z,0),1)
            assert costly(a)<=4*(sq(z)-sq(a))+1e-12
    print('Two layers of spin exchange checks, sides 8 to 128. Slow mode and failure cost checked.')
    for eta,m in product((Q(1,100),Q(1,3),Q(3,2)),(1,2,3,7,11,25)):
        def poly(x):
            u=Q(1)
            v=x
            for _ in range(1,m):
                u,v=v,2*x*v-u
            return v
        denom=poly(1+2*eta)
        assert abs(float(denom)/cosh(2*m*asinh(sqrt(eta)))-1)<1e-12
        for j in range(65):
            x=Q(j,64)
            val=poly(2*(1+eta)*x-1)/denom
            assert abs(val)<=1
            if x<=1/(1+eta):
                assert abs(val)<=1/denom
            cases+=1
    print('Exact normalized polynomial tests:',cases)

def family():
    # A conditional inequality, not a proposed device.
    a,b,d,g,nu,B,f=2,3,1,2,2,1,3
    print('Illustration: a=2 b=3 d=1 layers=2 neighbours=2 B=1 f=3 p=L^3')
    print('side     degree    gap bound        one-sweep spin example cost (separate system)')
    for L in (1024,4096,16384,65536,262144,1048576):
        m=(L-4*(a+b)-3)//(16*d*g)
        assert 4*(a+b+4*d*g*m)+2<L<=4*(a+b+4*d*g*(m+1))+2
        p=L**3
        threshold=Q(f*f,130**2*B**4*p*L**15)
        eta=sinh(log(4/threshold)/(2*m))**2
        assert 1/cosh(2*m*asinh(sqrt(eta)))<=0.5000001*float(threshold)
        print('%7d  %7d  %15.8g  %15.8g'%(L,m,nu**2*eta,1-cos(2*pi/L)**2))
    print('Family values use floating-point arithmetic. The two columns describe different systems.')

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    chart()
    matrix_checks()
    filters()
    family()
