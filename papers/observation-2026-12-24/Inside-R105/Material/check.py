"""Loaded homogeneous Einstein trajectory in scalar units."""
from math import pi, log, exp, cosh, cos, sin, sqrt
h=log(2)
width=.05
rows=[]
for a in (1,2/3):
    r=exp(a*h)
    A=2*pi/((r+1/r)*cosh(h)**a-2)
    assert (1+2*A*(4/(3*width))*exp(.01+.01*(h+width)))/1024<.59
    rows.append((r,A))

def pulse(s):
    j=round(s/h)
    t=s-j*h
    if abs(t)>=width or abs(j)>1:return 1.,1.,0.,0.,0.,0.
    u=pi*t/(2*width)
    f=4/(3*width)*cos(u)**4
    fp=-8*pi/(3*width**2)*cos(u)**3*sin(u)
    (r,A),(z,B)=rows
    U=A*(2 if not j else r**(-j))
    T=B*(2 if not j else z**(-j))
    sign=1 if j else -1
    return 1+U*f/2,1+T*f/2,U*fp/2,T*fp/2,sign*U*f,sign*T*f

def integrate(q,num):
    # u=log(V/q), w=W/q, p=kinetic charge divided by q.
    ell=exp(-1)/2
    w=1.
    for i in range(14):w=sqrt(1+(ell*w+(ell*w)**(2/3))/q)
    state=(log(ell*w),w,1.,0.,0.,0.)
    def fun(t,y):
        u,w,p,_,_,_=y
        v=exp(u)
        z=v**(2/3)
        M,K,Ms,Ks,U,T=pulse(t)
        return (w/p,(v*M+2*z*K/3)/(2*p*q),-(v*Ms+z*Ks)/(2*p*q),
                v*U/(2*p),z*T/(2*p),v/(2*p))
    def step(y,d,K):return tuple(a+d*b for a,b in zip(y,K))

    err=0.
    for i in range(num):
        dt=2.25/num
        s=-1+i*dt
        a=fun(s,state)
        b=fun(s+dt/2,step(state,dt/2,a))
        c=fun(s+dt/2,step(state,dt/2,b))
        d=fun(s+dt,step(state,dt,c))
        state=step(state,dt/6,(l+2*m+2*n+o for l,m,n,o in zip(a,b,c,d)))
        u,w,p,_,_,_=state
        v=exp(u)
        M,K=pulse(s+dt)[:2]
        err=max(err,abs(p*p+(M*v+K*v**(2/3))/q-w*w))
        assert p>0
    return state,err
print("q denotes nominal scalar charge. All pulses at nominal calibration.")
print("charge        mass phase        light phase      physical duration")
for q in (10000,100000,1000000,2**48):
    y,err=integrate(q,18000)
    z,coarse=integrate(q,9000)
    assert max(abs(a-b) for a,b in zip(y,z))<3e-9 and err<3e-10
    print(f"{q:15} {y[3]: .8f}       {y[4]: .8f}       {y[5]:.7f}")
    if q==2**48:assert max(abs(y[3]),abs(y[4]))<1e-9
print("Independent scalar equation vs constraint, scaled residual < 3e-10")
print("Step doubling check < 3e-9. Both lapse multipliers strictly between 0 and 0.59.")
print("PASS")
