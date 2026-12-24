"""Independent area-time solution and numerical detector from raw stretches.
This cross-check is floating point. Interval guarantees live in loaded.py and meter.py.
"""
from math import exp,log,sqrt,fsum
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
lam=1/64
beta=1/1024
def smooth(x):
    z=max(0.,min(1.,x))
    return z**3*(10-15*z+6*z*z)
def s(A):
    z=max(0.,min(1.,(A-4)/1e-8))
    return sum(smooth((1+k)*z/(1+k*z)) for k in [100,10000])/2
def force(y):
    ph,p,x,v,w,b,B,R=y
    z=max(0.,min(1.,(ph-log(4))/.15))
    f=.3*(4*z*(1-z))**3
    fp=384*z*z*(1-z)**2*(1-2*z)
    H=.2+f*exp(w)*(x**3-x)
    return H,fp*exp(w)*(x**3-x),f*exp(w)*(3*x*x-1)
def rhs(A,y):
    ph,p,x,v,w,b,B,R=y
    H,hp,hx=force(y)
    r=R/A
    S=s(A)
    E=p*p+v*v*exp(-ph)+b*b+H
    Bp=(.75*A*E+lam*(1-S+S*exp(B))+beta)/R-r/4
    return np.array([p,-r*p-.5*(exp(-ph)*v*v+hp),v,(p-r)*v-.5*exp(ph)*hx,b,
                     -r*b-.5*(H-.2),Bp,lam*exp(B)*S])/R
def evolve(sign):
    y=np.array([log(4),.25,sign,0.,0.,0.,0.,1.])
    def event(A,y):return y[0]-log(4)-.15
    def run(l,h,y,n):
        sol=solve_ivp(rhs,[l,h],y,rtol=3e-14,atol=1e-15,events=event,method='DOP853',
                      max_step=(h-l)/n,dense_output=True)
        assert sol.success
        return sol
    ramp=run(4,4+1e-8,y,20)
    bulk=run(4+1e-8,5.2,ramp.y[:,-1],750)
    end=bulk.t_events[0][0]
    assert abs(end-(4.7401290465 if sign==1 else 4.882873984))<2e-8
    print('sign',sign,'exit %.7f'%end)
    return bulk.sol
def readings(solution,a,c,points):
    nodes,weights=leggauss(points)
    rows=[]
    for start in (4.751,4.911,4.961):
        def tick(A):
            y=solution(A)
            return c*exp(y[6])/(y[7]*A**1.5)
        end=start+.0005
        q0=.00025*fsum(w*tick(start+.00025*(z+1))*smooth((z+1)/2)
                         for z,w in zip(nodes,weights))
        assert q0<.00025
        path=solve_ivp(lambda q,y:[1/tick(y[0])],[q0,.00125],[end],method="DOP853",
            rtol=3e-14,atol=1e-15,dense_output=True,max_step=.00005)
        assert path.success and path.y[0,-1]<start+.019
        row=[]
        # Split where k'' changes sign. Suppress affine cancellation errors
        # by subtracting a constant from F, using the exact integral of k''.
        top=1/sqrt(11)
        ref=a*exp(solution(end)[6])/sqrt(end)
        for left,right in [(-1,-top),(-top,top),(top,1)]:
            for node,wt in zip(nodes,weights):
                z=(left+right+(right-left)*node)/2
                q=.00075+.0005*z
                dq=.00025*wt*(right-left)
                A=path.sol(q)[0]
                y=solution(A)
                k=(1-z*z)**6
                ddk=48*(1-z*z)**4*(11*z*z-1)*1e6
                f=a*exp(y[6])/sqrt(A)
                W=A**2/f
                row.append((dq*ddk,f,ref,dq*k*W,A,force(y)[0]))
        rows.append(row)
    return rows
def decide(rows,noise=0.):
    gain=1
    records=[]
    truth=None
    for i,row in enumerate(rows):
        def fac(v):return 1+(noise if v>=0 else -noise) if not i else 1
        n=fsum(v*((f-base)+f*(fac(v)-1)) for v,f,base,d,A,H in row)
        d=fsum(j/fac(v) for v,f,base,j,A,H in row)
        m=fsum(j/(fac(v)*A) for v,f,base,j,A,H in row)
        if not i:truth=fsum(j*(.2-H) for v,f,base,j,A,H in row)/fsum(j for v,f,base,j,A,H in row)
        records.append((m/d,n/(1.5*d)))
    (x,u),(y,v),(z,w)=records
    return 3750*(v+(x-y)/(y-z)*(v-w)-u),3750*truth
for sign in [1,-1]:
    solution=evolve(sign)
    for a,c in [(1,1),(.96,1.04),(1.04,.96)]:
        for N in (12,24):
            rows=readings(solution,a,c,N)
            theta,ref=decide(rows)
            target=ref*(a/c)**2
            assert abs(theta-target)<.003,(theta,target)
            if sign<0:
                assert 1.2<theta<4.95
                zero=brentq(lambda z:decide(rows,z)[0],0,1e-8,xtol=1e-17)
                assert abs(decide(rows,zero)[0])<.001 and 0<zero<1e-8
            else:assert abs(theta)<.003
        print('a %.2f c %.2f | stretch phase %.3f | direct H %.3f | alias ppb %s'%
              (a,c,abs(theta),target,('%.2f'%(zero*1e9) if sign<0 else '-')))
print('PASS')
