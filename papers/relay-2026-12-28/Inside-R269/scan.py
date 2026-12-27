"""Reconstruct a meeting distribution from the gap response. No experimental data."""
import os
for t in ['OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS']:
    os.environ[t]='1'
from math import asin,sqrt,pi
from itertools import product
import numpy as np

def coords(a,b):
    X=(b*b-a*a)/4
    time=np.sqrt(1+X*X+(a*a+b*b)/2)
    return time,X,(X+1)/time,(X-1)/time

def cost(a,b):
    t=coords(a,b)[0]
    return .5+(4+a*a+b*b)/(8*t)

def base(n,A=.6,B=.8):
    # D=3. The limits below use these two specified bands.
    x,w=np.polynomial.legendre.leggauss(n)
    x,w=(x+1)/2,w/2
    lower=asin((2/3-B)/A)
    width=pi/2-lower
    u=A*np.sin((lower+width*x*x)[:,None])
    span=pi/2+np.arcsin((u-2/3)/B)
    v=B*np.sin(-pi/2+span*x)
    tau,X=2/(u-v),(u+v)/(u-v)
    mass=(2*width*x*w)[:,None]*span*w*sqrt((1-A*A)*(1-B*B))/pi**2
    mass=mass/((1-u*u)*(1-v*v))*2*(u-v)/((1+u)*(1-v))
    a,b=tau*np.sqrt(1-u*u),tau*np.sqrt(1-v*v)
    t,x1,ur,vr=coords(a,b)
    assert max(np.max(abs(q)) for q in (tau-t,X-x1,ur-u,vr-v,cost(a,b)-(1+u)*(1-v)/(2*(u-v))))<1e-12
    return a,b,np.array([mass,mass*u/A,mass*v/B,mass*u*v/(A*B)])

def point(n):
    a,b,basis=base(n)
    def row(h,k):return np.sum(basis*np.cos(h*a)*np.cos(k*b),axis=(1,2))
    M=np.array([row(0,0),row(0,2.5),row(2.5,0)])
    return M,row(1.25,1.75)

def lines(slopes):
    # Pairs of equal-mass measures inside a small square.
    dirs=[]
    for h,k in slopes:
        for sg in [1,-1]:
            dirs.append(np.array([-sg*k,h])/np.hypot(h,k))
    D=np.array([v*.02/(3**i) for i,v in enumerate(dirs)])
    data=np.array([[*(1.8+np.array(z)@D),np.prod(z)] for z in product([1,-1],repeat=len(dirs))])
    a,b,w=data.T
    t,x,u,v=coords(a,b)
    assert t.max()<3 and abs(u).max()<.6 and abs(v).max()<.8
    w=w*.5/(len(w)//2)
    for sign in (1,-1):assert np.maximum(sign*w,0)@cost(a,b)<1
    def diff(h,k):return abs((w*np.cos(a*h))@np.cos(b*k))
    on=max(diff(s*h,s*k) for h,k in slopes for s in np.linspace(0,1000,121))
    off=max(diff(i,j) for i in range(400,10000,197) for j in range(1000,9000,233))
    assert on<1e-10 and off>1e-5
    print('Settings on',len(slopes),'lines. Atoms per law',len(w)//2)
    print('Largest sampled difference on the lines below 1e-10. Off-line example %.6g'%off)

if __name__=='__main__':
    M,H=point(72)
    S,R=point(54)
    assert np.max(abs(M-S))<1.e-12 and np.max(abs(R-H))<1.e-12
    print('Rows. Total mass, right only, left only. Columns 1, r, s, t.')
    for r in M:print(*(f'{x: .8f}' for x in r))
    print('Signed determinant %.9f. Condition number %.4f.'%(np.linalg.det(M[:,1:]),np.linalg.cond(M[:,1:])))
    rng=np.random.default_rng(269)
    for _ in range(1200):
        z=rng.dirichlet(np.ones(4))
        coeff=np.array([[1,i,j,i*j] for i,j in product([1,-1],repeat=2)]).T@z
        y=M@coeff
        a=np.linalg.solve(M[:,1:],y-M[:,0])
        assert np.max(abs(a-coeff[1:]))<1e-12 and abs(H@np.r_[1,a]-H@coeff)<1e-13
    print('1200 mixtures and held out predictions checked.')
    lines([(1,0),(0,1),(1,1)])
