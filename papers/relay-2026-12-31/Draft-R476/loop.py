"""Two-vertex checks for R476. Python 3.11 and NumPy, no external inputs.
The reported bounds use integers only. Physical-matrix checks are separate.
"""
import os
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key] = "1"
from fractions import Fraction as F
import numpy as np


def line(n,d):
    assert 0 <= n <= d
    return "%d.%010d" % (n//d, (n%d)*10**10//d)


def two_site_ring(parity):
    # Exactly 69 steps, the R474 ring with both nonzero links including the seam.
    # x=(route, spin, position, sign at 0, sign at 1, 1 or sqrt(5), 1 or i).
    # Positive sector of second spin. All operations have unbounded integer entries.
    v = np.array([2,1,1,1,1],dtype=object)
    x = np.zeros((5,2,2,2,2,2,2),dtype=object)
    x[:,:,0,0,1,0,0] = v[:,None]*np.array([1,-1])
    x[:,:,0,1,0,0,0] = parity*x[:,:,0,0,1,0,0]
    def i(y):
        return np.stack((-y[...,1],y[...,0]),axis=-1)
    def root(y):
        return np.stack((5*y[...,1,:],y[...,0,:]),axis=-2)
    for _ in range(69):
        y=3*x[:,::-1].copy()
        y[1:]*=-1
        for z in (0,1):
            # Inverse transport acts on upper output, forward on lower.
            y[3,0,z]=-3*np.flip(x[3,1,1-z],axis=z)
            y[3,1,z]=-3*np.flip(x[3,0,1-z],axis=1-z)
            a=np.array([1,-1],dtype=object).reshape((2,1,1,1) if z==0 else (1,2,1,1))
            u,w=x[4,:,z]
            y[4,0,z]=a*root(u)-2*w
            y[4,1,z]=-2*u-a*root(w)
        j=3*x+i(y)
        k=v.reshape(5,1,1,1,1,1,1)
        x=4*j-i(k*(k*j).sum(axis=0)-4*j)
    n=x.reshape(5,2,2,2,2,2,2)
    a=n[...,0,:]
    b=n[...,1,:]
    axes=(0,1,3,4,5)
    p=(a*a+5*b*b).sum(axis=axes)
    q=(2*a*b).sum(axis=axes)
    den=32*24**138
    assert sum(p)==den and sum(q)==0
    # Outward enclosure for sqrt(5) at 100 binary places.
    from math import isqrt
    h=isqrt(5<<200)
    z=int(parity==1)
    lo=(p[z]<<100)+(h+int(q[z]<0))*q[z]
    hi=(p[z]<<100)+(h+int(q[z]>0))*q[z]
    assert 865*(den<<100)<1000*lo and line(lo,den<<100)==line(hi,den<<100)
    print("unchanged ring",parity,"69",line(lo,den<<100))
    return lo/(den<<100)


def trig(m,t):
    # Powers of [[2 cos(theta),-1],[1,0]].
    def mul(x,y):
        a,b,c,d=x
        f,g,h,k=y
        return a*f+b*h,a*g+b*k,c*f+d*h,c*g+d*k
    n=t
    a=(1,0,0,1)
    b=(4+m,-4,4,0)
    while n:
        if n&1:
            a=mul(a,b)
        n//=2
        if n:
            b=mul(b,b)
    c=8*a[0]-(4+m)*a[2]
    s=8*a[2]
    assert 64*c*c+(64-(4+m)**2)*s*s==64*(8*4**t)**2
    return c,s


def loop(t,show=True):
    c,s=zip(*(trig(m,t) for m in range(4)))
    D=8*4**t
    d=64*D*D
    r=[64*c[m]*c[m+1]+(40-4*(2*m+1)-m*(m+1))*s[m]*s[m+1] for m in range(3)]
    # Correct sign for the stationary pointer and overlap with ideal full state.
    p=2*d-r[0]-r[2],2*d+2*r[1]
    z=[(8*c[m],(m-4)*s[m]) for m in range(4)]
    target=[sum(sum(a*b for a,b in zip(v,q))**2 for v in zip(*z))
            for q in [(-1,1,1,-1),(0,2,2,0)]]
    if show:
        print(t,*(line(x,4*d) for x in p),*(line(x,16*d) for x in target))
    if t==36261:
        assert min(p)*10000>9983*4*d and min(target)*1000>993*16*d
        assert min(p)**5*10000>9915*(4*d)**5
        if show:
            print("all five",*(line(x**5,(4*d)**5) for x in p))
    return [x/(4*d) for x in p],[x/(16*d) for x in target]


def two_routes(t):
    # Parallel two-bond loop, T2=T4=I. Compare sectors differing in both
    # signs. Here the real inner product uses <S v,S'v>=1/2.
    c,s=zip(*(trig(m,t) for m in range(3)))
    d=64*(8*4**t)**2
    r02=64*c[0]*c[2]+24*s[0]*s[2]
    r11=64*c[1]*c[1]+23*s[1]*s[1]
    nums=d-r02,d+r11
    print("two routes",t,*(line(x,2*d) for x in nums))
    assert min(nums)*10000>9999*2*d
    return [x/(2*d) for x in nums]


def physical(case):
    # Direct matrix simulation on the physical register, with both spinors
    # in one conserved second-spin sector. No use of lifted coordinates.
    X=np.array([[0.,1.],[1.,0.]])
    Z=np.diag([1.,-1.])
    I=np.eye(2)
    def k(*ops):
        from functools import reduce
        return reduce(np.kron,ops)
    v=np.array([2,1,1,1,1])/np.sqrt(8.)
    r=2*np.outer(v,v)-np.eye(5)
    a=np.array([1.,0.])
    b=X@a
    pair=[(k(a,b)+p*k(b,a))/np.sqrt(2) for p in (1,-1)]
    if case=="ring":
        x0=k(np.outer(b,a),X,I)+k(np.outer(a,b),I,X)
        phase=(k(np.diag(a),Z,I)+k(np.diag(b),I,Z))*np.sqrt(5)/3
        eye=np.eye(8)
        chi=k(X,eye)
        rails=[chi,-chi,-chi,-np.block([[0*eye,x0.T],[x0,0*eye]]),
               k(Z,phase)-2*chi/3]
        labels=[k(a,u) for u in pair]
    else:
        p=case=="three"
        pa=[X,I,I][:2+int(p)]
        pb=[I,X,I][:2+int(p)]
        eye=np.eye(8*(1+int(p)))
        chi=k(X,eye)
        rails=[chi,-k(X,X,*pa),-k(X,X,*pb),
               -k(X,X,I,I,X) if p else -chi,-chi]
        labels=[k(a,u,a) if p else k(a,u) for u in pair]
    spin=(a+(-1 if case=="ring" else 1)*b)/np.sqrt(2.)
    size=len(chi)
    S=np.zeros((5*size,5*size))
    for j,q in enumerate(rails):
        S[j*size:(j+1)*size,j*size:(j+1)*size]=q
    U=(np.eye(5*size)-1j*k(r,np.eye(size)))@(np.eye(5*size)+1j*S)/2
    init=np.array([k(v,spin,y) for y in labels]).T
    if case=="three":
        flip=k(np.eye(5),I,I,X,I,X)
        targets=np.stack((flip@init[:,0],init[:,1]),axis=1)
        parity=k(np.eye(5),I,I,X,X,I)
        assert np.allclose(U@parity,parity@U)
        t=36261
        p,f=loop(t,False)
    elif case=="two":
        t=1617
        p=two_routes(t)
    else:
        t=69
        p=[two_site_ring(j) for j in (1,-1)]
    out=np.linalg.matrix_power(U,t)@init
    result=[]
    for j in (0,1):
        if case=="three":
            data=out[:,j].reshape(-1,2)[:,1-j]
            assert abs(abs(np.vdot(targets[:,j],out[:,j]))**2-f[j])<1.e-9
        else:
            data=out[:,j].reshape(10,2,4)[:,1-j,:]
        result.append(np.linalg.norm(data)**2)
    assert np.max(abs(np.array(result)-p))<1.e-9


def moments():
    a=[]
    for m in range(3):
        g=40-4*(2*m+1)-m*(m+1)
        q=F(g*g,(64-(4+m)**2)*(64-(5+m)**2))
        a.append((1+q)/4)
    assert a==[F(11,26),F(17,42),F(11,30)]
    sym=F(1,2)+(a[0]+a[2])/8
    anti=F(1,2)+a[1]/2
    assert sym==F(467,780) and anti==F(59,84)
    print("long-time agreement, + and -",sym,anti,"accuracy",(1+anti-sym)/2)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("tick    sign+, sign-    full+, full-    truncated at 10 decimals")
    for t in (1,105,765,16896,36260,36261,36262):
        loop(t)
    for test in ("three","two","ring"):
        physical(test)
    print("direct physical matrices agree within 1e-9")
    moments()
