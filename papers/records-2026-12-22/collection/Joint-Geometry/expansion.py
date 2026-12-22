"""Retrospective test with all 13 DESI DR2 combined BAO summaries. No early-time inference."""
from pathlib import Path
import numpy as np
from math import asinh,sqrt
from scipy.stats import norm
from scipy.integrate import quad
from scipy.optimize import least_squares
import hashlib
root=Path(__file__).resolve().parent.parent/'Clock-Sky'
for fname,h in [('mean','9ac154ab583ce759c0f7eef3c978c7c70a6ead2d18774caceadf1a350a640585'),
                ('cov','252a143274c8a07c78694c119617d36594f6d7965d00319ca611c6ffb886e509')]:
    assert hashlib.sha256((root/(fname+'.txt')).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==h
# Compare the exact clock solution and the enclosure, including the nonlinear example.
for gamma,a,P,k,A in [(1.,1.,1.,1.,1.),(.23,2.4,-1.1,.15,1.9),(3.,.9,1.,.07,.7)]:
    def excursion(nl):
        def integrand(x):
            q=P*x**3
            W=.5*(k*x)**2
            h=(a*q*q/2+W/a)
            b=1/a
            if nl:
                u=q*q+2*W+2*q*q*W
                h=u/(sqrt(1+u)+1)
                b=sqrt((1+q*q)/(1+2*W))
            assert 4*h+1e-12>=4*abs(q)*sqrt(2*W)
            H=sqrt(4*h/(6*gamma))
            return abs(P)*x*x/(b*H)
        return quad(integrand,0,1/A,epsabs=1e-11)[0]
    exact=sqrt(3*gamma*a)/2*asinh(a*abs(P)/(k*A*A))
    assert abs(excursion(False)-exact)<1e-9
    m=1/sqrt(1+(k/A)**2)
    M=sqrt(1+(P/A**3)**2)
    Z=asinh(abs(P)/(k*A*A*sqrt(m*M)))
    low,high=sqrt(3*gamma*m)*Z/(2*M),sqrt(3*gamma*M)*Z/(2*m)
    other=excursion(True)
    assert low<=other<=high
    print('Free %.7f, nonlinear %.7f in [%.7f, %.7f]'%(exact,other,low,high))
# At the shared minimum, check the two widths using independent finite differences.
for P,k in [(1.,1.),(1.25,.6),(-.75,1.5)]:
    A=sqrt(abs(P)/k)
    def L(t,nl):
        u=A*np.exp(t)
        q,w=P/u**3,k*k/(2*u*u)
        h=np.sqrt((1+q*q)*(1+2*w))-1 if nl else q*q/2+w
        return u**4*4*h
    for law in (False,True):
        step=.0002
        y=L(0.,law)
        assert abs(y-4*abs(P)*k)<1e-12
        width=(L(step,law)-2*y+L(-step,law))/(step**2*y)
        expected=4/(1+(P/A**3)**2) if law else 4.
        assert abs(width-expected)<1e-6
        print('Crossing A %.6f, nonlinear %s, minimum %.6f, width %.5f'%(A,law,y,width))
# Independent local Hessians and log-scale differences. Negative lambda
# is used only on the regular side of the square-root singularity.
cases=0
for lam in (-.35,0.,.1,1.,3.):
    for a in (.55,1.,1.7):
        for qstar in (.22,.6,1.):
            gstar=a*qstar
            def energy(q,W):
                u=a*q*q+2*W/a+2*lam*q*q*W
                return u/(np.sqrt(1+lam*u)+1)
            def curve(t):
                return np.exp(4*t)*energy(qstar*np.exp(-3*t),.5*gstar**2*np.exp(-2*t))
            def second(f,x,d=.0007):
                return (-f(x+2*d)+16*f(x+d)-30*f(x)+16*f(x-d)-f(x-2*d))/(12*d*d)
            W=gstar**2/2
            hqq=second(lambda q:energy(q,W),qstar)
            ds=1e-5
            b=(energy(qstar,W+ds)-energy(qstar,W-ds))/(2*ds)
            w=b*hqq
            width=second(curve,0.)/curve(0.)
            assert abs(width-4*w)<3e-6
            hqW=(energy(qstar+ds,W+ds)-energy(qstar+ds,W-ds)
                 -energy(qstar-ds,W+ds)+energy(qstar-ds,W-ds))/(4*ds**2)
            hWW=second(lambda t:energy(qstar,t),W)
            for mu in [-1.,-.4,0.,.4,1.]:
                d=gstar*mu
                r=np.sqrt(hqq*(b+hWW*d**2))
                for s in (-hqW*d-r,-hqW*d+r):
                    assert abs((s-(w-1)*mu)**2-w*(1+(w-1)*mu**2))<4e-5
            cases+=1
print('Local wave / cosmological shape comparisons:',cases,'loads, 5 angles and 2 roots each.')
rows=[x.split() for x in (root/'mean.txt').read_text().splitlines() if not x.startswith('#')]
cov=np.loadtxt(root/'cov.txt')
z,y=np.array([[float(t),float(v)] for t,v,w in rows]).T
kind=np.array([w.split('_')[0] for t,v,w in rows])
assert len(y)==len(cov)==13
idx=np.where(kind=='DH')[0]
assert len(idx)==6 and np.all(np.diff(z[idx])>0)
sd=np.sqrt(np.diag(cov))
factor=norm.ppf(1-.05/(2*len(idx)))
assert np.min(y[idx]-factor*sd[idx])>0
def limits(k):
    return sorted([(((y[j]-k*sd[j])**-2-(y[i]+k*sd[i])**-2)/
              ((1+z[j])**4-(1+z[i])**4),z[i],z[j]) for i in idx for j in idx if j>i])
for k in [0.,factor]:
    print('k %.7f, smallest Xi upper endpoint %.10f from z %.3f and %.3f'%((k,)+limits(k)[0]))
print('Smallest three simultaneous upper endpoints')
for val,i,j in limits(factor)[:3]:print('%.10f %.3f %.3f'%(val,i,j))
# Flat late-time distance fits. Expand in powers [0,2,3,6] with nonnegative weights.
scale=np.array([.001,.001,.001,.00001])
powers=np.array([0,2,3,6])
grid,weights=np.polynomial.legendre.leggauss(64)
basis=(1+z[:,None])**powers
integral=(1+z[:,None,None]*(1+grid[None,:,None])/2)**powers
invL=np.linalg.inv(np.linalg.cholesky(cov))
def predict(u):
    dh=1/np.sqrt(basis@u)
    dm=(z/2)*((1/np.sqrt(integral@u))@weights)
    return np.where(kind=='DH',dh,np.where(kind=='DM',dm,(z*dm*dm*dh)**(1/3)))
print('Fits to all 13. First column gives powers included. The remaining columns')
print('are chi-square, then 1000 times coefficients of 0,2,3,6 respectively.')
for cols in ('26','026','03','023','036','0236'):
    sel=np.array([str(p) in cols for p in powers])
    def u(t):
        a=np.zeros(4)
        a[sel]=t*scale[sel]
        return a
    def residual(t):
        return invL@(predict(u(t))-y)
    tests=[]
    for initial in [np.full(4,.3),[1.,.05,.3,.2],[.3,.8,.01,.01]]:
        r=least_squares(residual,np.array(initial)[sel],bounds=(0,np.inf),
            ftol=1e-13,xtol=1e-13,gtol=1e-13,max_nfev=3000)
        assert r.success
        tests.append((2*r.cost,u(r.x)))
    assert np.ptp([v[0] for v in tests])<1e-6
    chi,fit=min(tests,key=lambda t:t[0])
    for i in np.where(kind=='DM')[0]:
        dm=quad(lambda v:1/sqrt(((1+v)**powers)@fit),0,z[i])[0]
        assert abs(dm-predict(fit)[i])<1e-9
    print('%4s %9.4f'%(cols,chi),' '.join('%.6f'%v for v in 1000*fit))
    if cols=='026':
        c0,g0,_,s0=fit
        print('  implied Xi %.9f, z* %.4f, ratio stiff/gradient at 1+z=101: %.2f'%
            (sqrt(3*g0*s0),(g0/s0)**.25-1,(s0/g0)*101**4))
# Direct denominator recurrence in Direction.md, using the four gradients.
U=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/sqrt(3)
def coefficients(direction,d,w,e):
    mu=U@direction
    m=d*mu
    r=w*(1+e*mu**2)
    coeff=[np.ones(4),2*m]
    for j in range(3):
        coeff.append(2*m*coeff[-1]-(m*m-r)*coeff[-2])
    return np.mean(coeff,axis=1)
def compare(d,w,e):
    assert abs(d*d-(w-1)*e)<1e-12
    raw=coefficients(U[0],d,w,e)-coefficients(np.eye(3)[0],d,w,e)
    theory=[0.,0.,0.,8*d*e*(2*w-1)/9,4*e**2*(16*w*w-20*w+5)/27]
    assert max(abs(raw-theory))<1e-10
    return raw
for w in [.25,.5,1.,1.5,2.]:
    for e in np.sign(w-1 if w!=1 else 1)*np.arange(1,10)/10:
        for sign in (-1,1):
            raw=compare(sign*sqrt((w-1)*e),w,e)
            assert max(abs(raw))>1e-6
assert max(abs(compare(0,1,0)))==0
test=compare(-.5,.5,-.5)
assert abs(test[3])<1e-12 and abs(test[4]+1/27)<1e-12
print('90 directional response checks plus the free control pass.')
print('At the nonlinear unit crossing: odd difference zero, even %.9f.'%test[4])
