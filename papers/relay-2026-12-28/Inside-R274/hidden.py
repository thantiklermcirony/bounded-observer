"""Positive-mass countermodels. Common spacing, distinct anchors. Late-layer ambiguity."""
import numpy as np
from scipy.integrate import solve_ivp

def twin(u,r0,p0,k):
    # All these geodesics have identically the same K, hence the same J(t).
    t=np.sqrt(k)*u
    P=r0/p0*np.cos(t)+(1-p0**-2)/2*np.sin(t)/np.sqrt(k)
    slope=-np.sqrt(k)*r0/p0*np.sin(t)+(1-p0**-2)/2*np.cos(t)
    z=1-2*slope
    assert min(P)>0 and min(z)>0
    p=z**-.5
    r=p*P
    mass=k*r**3
    dp=-k*P*p**3
    dr=slope*p+P*dp
    assert np.max(abs(dp+mass*p*p/r**2))<1.e-12
    assert np.max(abs(dr-((1-2*mass/r)*p*p-1)/(2*p)))<1.e-12
    return mass,np.cosh(np.sqrt(2*k)*u)

def drop(t,eps):
    if eps==0:return 5.
    x=np.clip((t+eps-1)/eps,0.,1.)
    return 5.-x*x*(3-2*x)

def rhs(t,y,eps):
    r,p,J,dJ=y
    m=drop(t,eps)
    return [((1-2*m/r)*p*p-1)/(2*p),-m*p*p/r**2,dJ,2*m*J/r**3]

def path(eps):
    args=dict(rtol=2.e-13,atol=2.e-15,dense_output=True)
    y0=[12.,.6,1.,.04]
    if eps==0:
        s=solve_ivp(lambda t,y:rhs(t,y,0),(0,1),y0,**args)
        assert s.success
        return s.sol
    base=path(0)
    s=solve_ivp(lambda t,y:rhs(t,y,eps),(1-eps,1.),base(1-eps),**args)
    assert s.success
    def branch(t):
        t=np.array(t)
        return np.where(t<1-eps,base(t),s.sol(np.maximum(1-eps,t)))
    return branch

def main():
    u=np.linspace(0,1,2001)
    a,x=twin(u,10.,.6,.004)
    b,y=twin(u,11.,.6,.004)
    assert np.array_equal(x,y) and abs(a[-1]-b[-1])>1.
    print('Same J throughout. Start masses %.4f %.4f, end masses %.4f %.4f.'%(
        a[0],b[0],a[-1],b[-1]))
    ref=path(0)(u)
    print('Layer width   max spacing gap   gap/width^2   end mass gap   weighted gap')
    for eps in (.5,.25,.125,.0625,.03125,.015625):
        test=path(eps)(u)
        delta=np.max(abs(test[2]-ref[2]))
        assert 0<delta<.01*eps**2
        assert abs(drop(1.,eps)-4)<1.e-12
        weights=u**2*(1-u)**2
        diff=(weights@(5-drop(u,eps)))/sum(weights)
        assert 0<diff<10*eps**3
        print('%.6f %17.10g %13.8g       1.000000   %.9g'%(eps,delta,delta/eps**2,diff))
    print('Prescribed mass along each trajectory. Advanced time increases, so M(w) exists.')
if __name__=='__main__':main()
