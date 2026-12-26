"""R213. Independent ODE and radial wave checks of local reciprocal records."""
from itertools import product
import numpy as np
from scipy.integrate import solve_ivp

T=1/8
threshold=1476/512

def local(u,v,p,q):
    def flow(t,z):
        a,b,x,y=z
        return [x,y,-a*b*b,-b*a*a]
    r=solve_ivp(flow,[0,T],[u,v,p,q],method='DOP853',atol=1e-14,rtol=1e-12,max_step=T/12)
    assert r.success
    a,b,x,y=r.y[:,-1]
    assert abs((p*p+q*q+(u*v)**2)-(x*x+y*y+(a*b)**2))<1e-10
    return np.array([a,b,-8*x,-8*y])

def score(m,n,z):
    a,b,s,t=z
    assert (2*m-3)*(a-1.5)>1/4 and (2*n-3)*(b-1.5)>1/4
    return min((2*n-3)*(s-threshold),(2*m-3)*(t-threshold))-1/32

def radial(m,n,N,perturbed):
    # Three spatial dimensions, radial, a=lambda=1. rZ vanishes at the
    # central node. Evolve only the interior. Outer endpoint at r=2.
    r=np.arange(1,2*N)/N
    mask=np.clip(3-2*r,0,1)
    mask=mask**3*(10-15*mask+6*mask*mask)
    d=.01*np.cos(7*r) if perturbed else 0*r
    state=np.stack([r*mask*(m+d),r*mask*(n-d),r*mask*d/2,-r*mask*d/2])
    def lap(f):
        return np.diff(f,n=2,prepend=0.,append=0.)*(N*N)
    def flow(state):
        x,y,p,q=state
        return np.stack([p,q,4*lap(x)-x*(y/r)**2,lap(y)-y*(x/r)**2])
    dt=1/(4*N)
    # Weak readout. The time and radial weights vanish with first derivative.
    # Simpson weights on the 2N spatial intervals. Both boundary terms vanish.
    R=.5
    z=(r/R)**2
    s=np.clip(1-z,0,1)
    vol=r*r*np.where(np.arange(1,2*N)%2,4.,2.)
    W=vol*s**4
    lapW=vol*(-24*s**3+48*z*s**2)/R**2
    num=np.zeros(2)
    den=np.zeros(2)
    ref=np.zeros(2)
    for j in range(N//2+1):
        tau=j/(N//2)
        fac=1 if j in (0,N//2) else (4 if j%2 else 2)
        h=fac*tau**2*(1-tau)**2
        ddh=fac*(2-12*tau+12*tau*tau)/T**2
        vals=state[:2]/r
        den+=h*(vals@W)
        num+=h*np.array([4.,1.])*(vals@lapW)-ddh*(vals@W)
        ref+=h*((vals*vals[::-1]**2)@W)
        if j==N//2:break
        A=flow(state)
        B=flow(state+dt/2*A)
        C=flow(state+dt/2*B)
        D=flow(state+dt*C)
        state=state+dt/6*(A+2*B+2*C+D)
    j=N//8-1
    return state[:,j]/r[j]*[1,1,-8,-8],num/den,ref/den

if __name__=='__main__':
    pairs=list(product([1,2],repeat=2))
    least=1e10
    for m,n in pairs:
        z=local(m,n,0,0)
        print('%d %d  own %.7f %.7f  partner scores %.7f %.7f'%(m,n,*z))
        for i,j,k,l in product([-1,1],repeat=4):
            out=local(m+i/32,n+j/32,k/64,l/64)
            least=min(least,score(m,n,out))
    assert least>19/512
    print('64 corner preparations. Minimum cross margin with readout error %.7f'%least)
    history=[]
    for N in [32,64,128,256]:
        err=max(np.max(abs(radial(m,n,N,False)[0]-local(m,n,0,0))) for m,n in pairs)
        cases=[radial(m,n,N,True) for m,n in pairs]
        signals=np.stack([v[0] for v in cases])
        worst=min(score(m,n,z) for (m,n),z in zip(pairs,signals))
        weak=np.stack([v[1] for v in cases])
        true=np.stack([v[2] for v in cases])
        norm=np.max(abs(weak-true))
        assert worst<-.5 and err<2e-6
        assert np.all(signals[2,2:]>threshold+1/32)
        assert np.array_equal(weak>2,np.array(pairs)[:,::-1]==2)
        print('radial N %3d  core error %.3e  simple margin %.6f  weak error %.6g'%(N,err,worst,norm))
        assert norm<.26
        history.append((signals,weak))
    for i,name in enumerate(['point','weak']):
        ratio=np.max(abs(history[-2][i]-history[-3][i]))/np.max(abs(history[-1][i]-history[-2][i]))
        print('%s perturbed change ratio %.5f'%(name,ratio))
    assert norm<1e-4 and 3.8<np.max(abs(history[-2][0]-history[-3][0]))/np.max(abs(history[-1][0]-history[-2][0]))<4.2
    for (m,n),z,w in zip(pairs,signals,weak):
        print('%d %d ripple  point %9.6f %9.6f  weak %9.6f %9.6f'%(m,n,*z[2:],*w))
    print('Point failure retained. Both weak readings correct for all four pairs on every mesh.')
