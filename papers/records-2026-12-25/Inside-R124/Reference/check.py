"""Internal comparison in the density model. Run with Python and NumPy, assertions on."""
from fractions import Fraction as F
from math import comb, isqrt, sin, cos, pi, sqrt
import numpy as np

P0=2**40
s=F(182012220447,10**18)
dr=F(1,2**20)

# Exact integrated even moments after setting x=2a-3.
def moment(n):
    return sum(F((-1)**i*comb(6*n,i),2*n+2*i+1) for i in range(6*n+1))/64**(2*n)
def coeff(n):
    c=F(1)
    for j in range(2*n):
        c*=F(1-2*j,2*j+2)
    return c
assert moment(1)==F(1,180180)
def atan(d,n):
    return sum(F((-1)**i,(2*i+1)*d**(2*i+1)) for i in range(n))
piL=16*atan(5,24)-4*atan(239,23)
piU=16*atan(5,23)-4*atan(239,24)
assert 3<piL<piU<F(22,7)
def angle(r):
    assert (4+s)/(64*r)<F(1,25)
    w=2*P0*sum(coeff(n)*moment(n)*((4-s)**(2*n)-(4+s)**(2*n))/r**(2*n)
                for n in range(1,11))
    assert w>0
    d=10**30
    k=isqrt(int(r*d*d))
    rem=8*P0*F(1,25)**21*F(25,24)
    return F(k,d)*w-rem,F(k+1,d)*w+rem
lo=angle(2+dr)[0]
hi=angle(2-dr)[1]
assert piU/2-lo<F(12,10**7) and hi-piL/2<F(12,10**7)
print("Writing phase certified over the full band. Absolute error below 1.2e-6.")

# Polynomial arithmetic in x=a-1 for the writing pressure.
def add(p,q,c=1):
    z=[F(0)]*max(len(p),len(q))
    for i,x in enumerate(p):z[i]+=x
    for i,x in enumerate(q):z[i]+=c*x
    return z
def scaled(p,c):
    return [c*x for x in p]
def D(p):
    r=[i*x for i,x in enumerate(p)][1:]
    return add(r,[F(0)]+r)
def bernstein(p):
    n=len(p)-1
    b=[sum(p[i]*F(comb(k,i),comb(n,i)) for i in range(k+1)) for k in range(n+1)]
    parts=[b]
    for _ in range(4):
        nxt=[]
        for a in parts:
            tri=[a]
            for _ in range(n):
                cur=tri[-1]
                tri.append([(p+q)/2 for p,q in zip(cur,cur[1:])])
            nxt.extend([[k[0] for k in tri],[k[-1] for k in tri[::-1]]])
        parts=nxt
    return min(min(a) for a in parts)
for k in [-4-s,4+s]:
    M=add([F(1)],[0,0,0,-1,5,-9,7,-2],k)
    T=add(M,D(M),-1)
    J=add(scaled(M,4),D(M),-1)
    B=add(J,D(J),-1)
    for poly in (M,T,add(scaled(M,3),T,-1),J,B,add(scaled(J,3),B,-1)):
        assert bernstein(poly)>0
print("Writing stress verified by rational Bernstein coefficients on 16 subintervals.")

# Gate f=140 t^3(1-t)^3 on scale [4,5]. Bound absolute pulse load by X.
assert sum(F(140*(-1)**i*comb(3,i),i+4) for i in range(4))==1
eta=piU/(4*P0)
X=2*eta*F(140,64)
X1=2*eta*420
X2=2*eta*2520
assert X<F(1,10**11)
assert (dr+X)*piU/8<F(4,10**7)
d=F(1,256)
for e,u,v in [(d,4*d,24*d),(d+X,5*X1,25*X2)]:
    # uniform |M-1|, |aM'|, |a^2 M''|
    assert 1-e-u>0 and 3*(1-e)>1+e+u
    assert 4-4*e-4*u-v>0 and 3*(4-4*e-u)>4+4*e+4*u+v
print("Ramp and pointer stress certified. Pointer angle error below 4e-7.")
w,qw=np.polynomial.legendre.leggauss(24)
u=(1+w)/2
f=140*u**3*(1-u)**3
for z in np.linspace(-1/256,1/256,33):
    for h in np.linspace(-float(dr),float(dr),17):
        R=2+z
        t=pi/(4*P0)*sqrt(R)*f
        # Rationalized difference of roots, avoiding catastrophic cancellation.
        alpha=P0*np.sum(qw*t/(np.sqrt(R+h+t)+np.sqrt(R+h-t)))
        assert abs(alpha-pi/4)<4e-7
print("561 pulse rotations checked.")

# Transverse pointer conditioned on the relative observable, with all kinetic
# coherences retained. Check both signs for several stages of the reading.
Y2=np.array([[0.,-1j],[1j,0.]])
X2=np.array([[0.,1.],[1.,0.]])
BX=np.kron(-Y2,X2)
answer=np.kron(np.eye(2),-Y2)
plus=np.array([1.,0.])
for progress in np.linspace(0.,1.,11):
    reduced=[]
    for sign in [-1,1]:
        states=[]
        for off in np.linspace(-float(dr),float(dr),17):
            a=float(angle(F(2)+F(off))[0])
            h=np.array([np.exp(.5j*sign*a),np.exp(-.5j*sign*a)])/sqrt(2)
            t=pi/(4*P0)*sqrt(2)*f
            alpha=progress*P0*np.sum(qw*t/(np.sqrt(2+off+t)+np.sqrt(2+off-t)))
            v=(cos(alpha)*np.eye(4)-1j*sin(alpha)*BX)@np.kron(h,plus)
            assert abs(np.vdot(v,BX@v))<1e-13
            if progress==1.:
                assert 1-sign*np.vdot(v,answer@v).real<1.05e-12
            states.append(v)
        H=np.stack(states)
        reduced.append(H@H.conj().T)
    assert np.max(abs(reduced[0]-reduced[1]))<1e-12
print("Opposite pointer signals and equal external Gram matrices on 17 lines at 11 rotation fractions.")

def sine(m):
    return np.sin(np.arange(1,m+1)*pi/(m+1))*sqrt(2/(m+1))
def outer(x):
    return np.outer(x,x.conj())
def charges(m):
    z=2*np.arange(m)-(m-1)
    return np.r_[z+1,z-1]
def V(rho,m):
    return 2*sum(abs(rho[i,m+i+1]) for i in range(m-1))
def twirl(rho,m):
    z=charges(m)
    return rho*(z[:,None]==z[None,:])
def pure_c(x,m):
    a,b=x[:m],x[m:]
    return 2*sqrt(max(0.,(np.vdot(a,a)*np.vdot(b,b)-abs(np.vdot(a,b))**2).real))
def validate(rho,m):
    # Sign difference after conditional writing. Use several distinct kinetic lines.
    z=charges(m)
    H=np.r_[np.ones(m),-np.ones(m)]
    D=np.array([float(lo),pi/2,float(hi)])
    p=np.array([.23,.45,.32])
    y=p@np.sin(D)
    diff=0j
    for d0,p0 in zip(D,p):
        r=np.exp(.5j*d0*H)
        diff+=p0*rho*(outer(r)-outer(r.conj()))
    proj=twirl(diff,m)
    assert abs(np.sum(abs(np.linalg.eigvalsh(proj)))/2-y*V(rho,m))<1e-12
    A=np.zeros_like(diff)
    for i in range(m-1):
        c=rho[i,m+i+1]
        a=1j*c/abs(c) if abs(c)>0 else 1j
        A[i,m+i+1]=a
        A[m+i+1,i]=a.conjugate()
    # Choose the positive answer on the two one-dimensional ties.
    A[m-1,m-1]=A[m,m]=1
    assert np.max(abs(A@A-np.eye(2*m)))<1e-11
    for t in [0,.5,1.,12.5,898.]:
        after=0j
        for r0,d0,p0 in zip([2-float(dr),2.,2+float(dr)],D,p):
            r=np.exp(.5j*d0*H)
            h=2*P0*(t*np.sqrt(r0+z/(256*m))+np.sqrt(r0+.2*z/(256*m)))
            rot=np.exp(-1j*h)
            after+=p0*rho*(outer(r)-outer(r.conj()))*outer(rot)
        assert abs(np.trace(after@A)/2-y*V(rho,m))<1e-11

rng=np.random.default_rng(7831)
for m in range(2,17):
    base=outer(np.kron(np.ones(2)/sqrt(2),sine(m)))
    assert abs(V(base,m)-cos(pi/(m+1)))<1e-13
    v=sine(m-1)/sqrt(2)
    joint=np.r_[v,0.,0.,v]
    assert abs(pure_c(joint,m)-sin(pi/m))<1e-12
    assert abs(V(outer(joint),m)-1)<1e-12
    validate(base,m)
    validate(outer(joint),m)
    validate(twirl(outer(joint),m),m)
    for _ in range(8):
        H=rng.normal(size=(2*m,3))+1j*rng.normal(size=(2*m,3))
        H=H/np.linalg.norm(H)
        rho=H@H.conj().T
        validate(rho,m)
        a,b=H[:m,0],H[m:,0]
        for t in [.01,1.,10.]:
            W=np.diag(np.ones(m-1),1)+t*np.eye(m)
            lam=np.linalg.norm(W,2)
            assert 2*(abs(a[:-1])@abs(b[1:])+t*abs(np.vdot(a,b))) <= lam*np.linalg.norm(H[:,0])**2+1e-12
    if m in [2,3,4,8,16]:
        print("m=%2d  separable visibility %.9f  least concurrence at unit visibility %.9f"%
              (m,V(base,m),pure_c(joint,m)))
print("165 density matrices, five delay checks each, and 360 singular-value bounds passed.")

# Two-level resource tradeoff, all mixtures at rational points of a triangular grid.
blind=twirl(outer(np.ones(4)/2),2)
bell=outer(np.array([1.,0.,0.,1.])/sqrt(2))
edge=np.diag([0.,.5,.5,0.])
middle=np.diag([.5,0.,0.,.5])
for a in range(101):
    for b in range(101-a):
        p=2*min(a,b)
        q=max(a-b,0)
        r=max(b-a,0)
        t=100-a-b
        assert p+q+r+t==100 and p+2*q==2*a and p+2*r==2*b
        rho=(p*blind+q*bell+r*edge+t*middle)/100
        assert np.min(np.linalg.eigvalsh(rho))>=-1e-13
        assert abs(V(rho,2)-a/100)<1e-12
        assert abs((charges(2)**2)@np.diag(rho)/4-b/100)<1e-12
        assert abs(max(0.,2*abs(rho[0,3])-2*sqrt(rho[1,1]*rho[2,2]))-q/100)<1e-12
print("5151 visibility and load mixtures attained the sharp concurrence bound.")

# Pure-state frontier from the leading singular pair.
for m in range(2,16):
    S=np.diag(np.ones(m-1),1)
    last=-1
    for t in np.geomspace(.0001,1e3,41):
        U,D,Vh=np.linalg.svd(S+t*np.eye(m))
        a,b=abs(U[:,0]),abs(Vh[0])
        visibility=a@S@b
        transverse=a@b
        assert transverse>last-1e-12
        assert abs(visibility+t*transverse-D[0])<1e-10
        assert abs(transverse**2+pure_c(np.r_[a,b]/sqrt(2),m)**2-1)<1e-11
        last=transverse
print("574 supporting singular pairs attained the pure-state bounds.")
