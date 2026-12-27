"""Two alternative covariant signals and one common autonomous drive. Diagnostic floats."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root
from numpy.polynomial.chebyshev import chebval,chebder

a=T=.5
k=4*np.pi
duration=.32
def drive(y,c):
    u=y/duration
    if not 0<u<1:return 0.,0.
    x=2*u-1
    p=chebval(x,c)
    d=chebval(x,chebder(c))
    w=1-x*x
    return w**4*p,(w**4*d-8*x*w**3*p)*2/duration

def material(g,b,p,L,nonlinear):
    if nonlinear and g==.5:
        m=np.sqrt(1+L/T)
        v=p/np.sqrt((g*m+.5*b)**2+p*p/T)
        n=np.sqrt(1-v*v/T)
        return v,T*(g*(1-m*n)+.5*b*(1-n)),.5*T*(1-n),g*n/m
    h=.5*(1+b)
    v=p/h
    return v,(h*v*v-g*L)/2,.25*v*v,g

def local(y,s,c,g,nonlinear):
    X,R,Z,H,J,G,C,q,p=s
    b=1/(X*R)
    r=X**-2
    t=R**-2
    L=(k*q)**2*r
    v,F,Fb,eff=material(g,b,p,L,nonlinear)
    f,df=drive(y,c)
    lag=-.5*a*(r+t)-T*b+.5*C*C+F+f*np.sin(q)
    rho=v*p+C*C-lag
    px=lag+a*r+b*(T-Fb)+eff*L
    py=lag+a*t+b*(T-Fb)
    pz=lag
    return v,eff,rho,px,py,pz,f,df

def rhs(y,s,c,g,nonlinear):
    X,R,Z,H,J,G,C,q,p=s
    v,eff,rho,px,py,pz,f,df=local(y,s,c,g,nonlinear)
    m=(rho-px-py-pz)/2
    theta=H+J+G
    return np.array([X*H,R*J,Z*G,px+m-H*theta,py+m-J*theta,pz+m-G*theta,
      df*np.sin(q)-C*theta,v,f*np.cos(q)-eff*k*k*q/X**2-p*theta])/C

def run(c,g,nonlinear=True,n=0,tol=3e-10):
    s0=np.array([1.,1.,1.,1.,1.,.25,1.,0.,0.])
    tr=solve_ivp(rhs,(0.,duration*1.12 if n else duration),s0,
       rtol=tol,atol=tol*1e-3,args=(c,g,nonlinear),method='DOP853',
       t_eval=np.linspace(0.,duration*1.12,n) if n else None)
    assert tr.success and tr.y[6].min()>.2
    return tr if n else tr.y[-2:,-1]
def linear(y,s,i,g):
    X,Z,H,G,C,q,p=s
    b=X**-2
    h=(1+b)/2
    f,_=drive(y,np.eye(5)[i])
    return np.array([X*H,Z*G,b-H*(2*H+G),-G*(2*H+G),-C*(2*H+G),
             p/h,f-g*k*k*q*b-p*(2*H+G)])/C
def initial():
    M=[]
    for g in (.375,.5):
        end=[]
        for i in range(5):
            sr=solve_ivp(linear,(0,duration),[1.,1.,1.,.25,1.,0.,0.],
               args=(i,g),method='DOP853',rtol=2e-12,atol=2e-15)
            end.append(sr.y[-2:,-1])
        M.extend(np.array(end).T)
    M=np.array(M)
    u,w,v=np.linalg.svd(M,full_matrices=True)
    assert w[-1]>1e-6
    c=v[-1]
    if c[-1]<0:c=-c
    assert np.max(abs(M@c))<2e-14
    return M,c,w

def constraints(tr,c,g,nl):
    H,J,G=tr.y[3:6]
    R=H*J+G*(H+J)
    locs=np.array([local(y,s,c,g,nl) for y,s in zip(tr.t,tr.y.T)]).T
    err=np.max(abs(R-locs[2]))
    assert err<5e-10,err
    assert tr.y[6].min()>.2
    return err
def main():
    import json,sys
    charts=[]
    M,base,w=initial()
    print('Four terminal derivatives. Singular values',' '.join('%.6g'%x for x in w))
    print('Linear null direction',' '.join('%.8f'%x for x in base))
    for nl in [False,True]:
        print('Larger stiffness model:', 'single tension' if nl else 'quadratic')
        first=None
        for scale in [5.,10.,20.]:
            def res(x):
                v=scale*x
                return np.r_[*[run(v,g,nl)/scale for g in [.375,.5]],np.dot(x,base)-1]
            sol=root(res,base,jac=lambda x:np.vstack([M,base]),tol=3e-10)
            assert np.max(abs(res(sol.x)))<1e-10
            c=sol.x*scale
            print('scale %.2f, common profile'%scale,' '.join('%.7f'%x for x in c))
            d=[]
            for g in [.375,.5]:
                tr=run(c,g,nl,561,2e-12)
                constraints(tr,c,g,nl)
                X,R,Z,H,J,G,C,q,p=tr.y
                residual=np.max(np.abs([q[500:],p[500:]]))
                assert residual<3e-10,residual
                rate=(H-J)/C
                d.append(rate[500])
                if nl:
                    a=[[round(float(v),5) for v in ar[::4]] for ar in [1e3*q,1e6*rate]]
                    charts.append(a)
                print('  g %.3f peak |q| %.8f, final shear / clock %.7g, later %.7g'%(g,max(abs(q)),rate[500],rate[-1]))
                assert 0<rate[500] and rate[-1]>0
            assert d[1]>d[0]
            norm=(d[1]-d[0])/scale**2
            if first is None:first=norm
            assert abs(norm/first-1)<.06
            print('  gap per scale squared %.7g'%norm)
        wrong=run(scale*base,.375,nl,561,2e-12)
        residual=max(abs(wrong.y[-2:,500]))
        print('Untuned control endpoint error %.7g'%residual)
        assert residual>1e-8
    print('All 12 trajectories met the gravitational constraint to 5e-10.')
    print('Absolute signal and momentum residuals < 3e-10 through the extra 12 percent.')
    if '--chart' in sys.argv:print(json.dumps(charts,separators=(',',':')))
if __name__=='__main__':main()
