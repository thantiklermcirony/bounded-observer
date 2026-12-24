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


q=2**36
omega=6*pi/4096
r,A=rows[-1]
area=A*(r+2+1/r)/2
assert .30/2.002*area>3.4 and 1.2/1.998*area<14
assert omega*15.1<.07 and 1.2/1.998*1.8<1.1
assert 3.4*omega/2-(exp(.07)-1-.07)>.005
print("Analytic finite-mode lower bound on opposite amplitude > 0.005")
def run(n):
    w0=1.
    ell=exp(-1)/2
    for j in range(12):w0=sqrt(1+(ell*w0+(ell*w0)**(2/3))/q)
    init=(log(ell*w0),w0,1.+0j,1.+0j,0.,0.,0.,0.,0.)
    def fun(t,state):
        u,y,a,b=state[:4]
        M,K,_,_,_,signal=pulse(t)
        v=exp(u)
        l=v**(2/3)
        p=sqrt(y*y-(v*M+l*K)/q)
        assert 0.999<p<1.001 and .18<v<1.3 and 1<=y<1.001
        eta=l/(2*p)
        # Energy of the balanced gauge triad per coordinate conformal time
        # in units of q^(1/3) is K=1/Z. F=K-1.
        F=K-1
        return (y/p,(v*M+2*l*K/3)/(2*q*p),
                -1j*omega*eta*K*b,-1j*omega*eta*a/K,
                eta,eta*F,eta*(K-1/K),eta*signal,eta*abs(signal))
    def add(y,t,d):return tuple(i+t*j for i,j in zip(y,d))
    dt=1.8/n
    z=init
    for i in range(n):
        t=-1+i*dt
        a=fun(t,z)
        b=fun(t+dt/2,add(z,dt/2,a))
        c=fun(t+dt/2,add(z,dt/2,b))
        d=fun(t+dt,add(z,dt,c))
        z=add(z,dt/6,(a+2*b+2*c+d for a,b,c,d in zip(a,b,c,d)))
    u,y,a,b,T,I,J,net,absolute=z
    alpha,beta=(a+b)/2,(a-b)/2
    tau=omega*(T+I)
    rem=exp(tau)-1-tau
    assert abs(abs(alpha)**2-abs(beta)**2-1)<1e-10
    assert abs(2*I-absolute)<1e-11 and abs(net)<1e-6
    assert abs(beta+1j*omega*J/2)<=rem
    assert abs(beta)>=omega*I/2-rem>.005
    return (T,I,J,net,absolute,abs(beta),abs(beta)**2)
v=run(12000)
y=run(24000)
assert max(abs(a-b) for a,b in zip(v,y))<1e-9
for name,s in zip(["scaled T","scaled I","scaled J","net electric phase","absolute electric phase","opposite amplitude","squared modulus"],y):
    print(f"{name}: {s:.9f}")
print("Current, phase identity, finite-frequency remainder and step doubling passed.")
print("PASS")
