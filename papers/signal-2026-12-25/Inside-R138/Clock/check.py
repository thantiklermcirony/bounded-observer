"""Autonomous three-field clock. Requires NumPy. Simulated data only."""
import numpy as np
from math import sqrt

G=1/8

def breather(x,t,v=0.,sign=1):
    gamma=1/sqrt(1-v*v)
    X=gamma*(x-v*t)
    T=gamma*(t-v*x)
    z=np.sin(2*T)/np.cosh(2*X)
    h=sign*4*np.arctan(z)
    u=sign*8*np.cos(2*T)/np.cosh(2*X)/(1+z*z)
    b=-sign*8*np.tanh(2*X)*z/(1+z*z)
    return h,gamma*(u-v*b),gamma*(b-v*u)

def quadrature():
    print('v / predicted rate / E / P / position at t=1 / tick residual')
    for v in (0.,.6,15/17,-.8):
        x=np.linspace(-24.,24.,24001)
        dx=x[1]-x[0]
        h,ht,hx=breather(x,1.,v)
        density=(ht**2+hx**2)/2+8*(1-np.cos(h))
        energy=density.sum()*dx
        impulse=-ht@hx*dx
        center=(density@x)*dx/energy
        rate=sqrt(1-v*v)
        assert abs(energy-32/rate)<1e-8 and abs(impulse-energy*v)<1e-8
        assert abs(center-v)<1e-8
        t=np.linspace(0,4,121)
        diff=max(abs(breather(v*t,t,v)[0]-breather(t*0,rate*t)[0]))
        assert diff<1e-12
        print('%+.6f %.6f %.6f %+.6f %+.6f <1e-12'%(v,rate,energy,impulse if v else 0.,center if v else 0.))

def acceleration(q,dx,eta=0.):
    r,a,h=q
    d=a+G*r*r
    b=h+G*(r*r+a*r)
    s=8*np.sin(b)
    f=(np.roll(q,1,axis=1)+np.roll(q,-1,axis=1)-2*q)/(dx**2)
    f[0]-=8*G*r*d+G*(2*r+a)*s
    f[1]-=4*d+G*r*s
    f[2]-=s
    if eta:
        slope=(np.roll(h,-1)-h)/dx
        f[2]+=eta*(slope**3-np.roll(slope**3,1))/dx
    return f

def energy(q,p,dx,eta=0.):
    r,a,h=q
    sx=(np.roll(q,-1,axis=1)-q)/dx
    return dx*(.5*(np.sum(sx*sx)+np.sum(p*p))+
               np.sum(2*(a+G*r*r)**2+8*(1-np.cos(h+G*(r*r+a*r)))+eta*sx[2]**4/4))


def evolve(N,eps,sign=1,v=0.,eta=0.,time=7):
    # Radius 16. N grid cells per unit length. Leapfrog, dt=dx/4.
    x=np.arange(-16*N,16*N,dtype=float)/N
    dx=1/N
    dt=dx/4
    r=eps*np.exp(-((x+3)/.45)**2)
    rt=r*(2*(x+3)/.45**2)
    h,hp,_=breather(x,0.,v,sign)
    q=np.array([r,r*0,h])
    p=np.array([rt,rt*0,hp])
    init=energy(q,p,dx,eta)
    accel=acceleration(q,dx,eta)
    for _ in range(time*4*N):
        p+=.5*dt*accel
        q+=dt*p
        accel=acceleration(q,dx,eta)
        p+=.5*dt*accel
    return q[1,18*N],q[2],abs(energy(q,p,dx,eta)/init-1),x

def read(N):
    _,base,drift,x=evolve(N,0.)
    exact=breather(x,7.)[0]
    err=max(abs(base-exact))
    vals=[]
    for eps in (.04,.02):
        plus,new,d,_=evolve(N,eps,1)
        minus,_,dd,_=evolve(N,eps,-1)
        drift=max(drift,d,dd)
        vals.append(((plus-minus)/2,max(abs(new-base))))
    print('%3d %.7f %+.8f %+.8f %.8f %.8f %.7f'%(N,err,vals[0][0],vals[1][0],vals[0][1],vals[1][1],drift))
    return err,vals,drift

if __name__=='__main__':
    quadrature()
    print('N / max clock grid error / signed read .04, .02 / clock changes .04, .02 / max relative final energy drift')
    results=[read(N) for N in (16,32,64)]
    for i,(err,vals,drift) in enumerate(results):
        if i:
            assert err*3.7<results[i-1][0] and drift*3.7<results[i-1][2]
        assert 1.85<vals[0][0]/vals[1][0]<2.05
        assert 3.8<vals[0][1]/vals[1][1]<4.1
    assert results[-1][2]<3e-5
    assert abs(results[-1][1][0][0]-results[-2][1][0][0])<1.2e-5
    print('Moving clock at speed 0.6, t=3. Max profile error without / with extra quartic gradient')
    for N in (16,32,64):
        _,base,d,x=evolve(N,0.,v=.6,time=3)
        _,other,w,_=evolve(N,0.,v=.6,time=3,eta=.01)
        exact=breather(x,3.,.6)[0]
        a,b=max(abs(base-exact)),max(abs(other-exact))
        print('%3d %.7f %.7f'%(N,a,b))
        assert d<.005 and w<.005 and a<.05 and 1.54<b<1.60
    assert a<.004
