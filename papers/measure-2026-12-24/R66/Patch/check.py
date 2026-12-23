"""R66 local material design, calibration and direct orbit checks."""
from flint import arb as B, arb_series as S, ctx
import numpy as np
from scipy.integrate import solve_ivp
ctx.prec=176
ctx.cap=23
A=B(9)/8
D=B(3)/8
mu=B(1)/4
alpha=B(1)/16

def primitive(t):
    r=(t*alpha).sqrt()
    u=(1+t*alpha).sqrt()
    return (r*u-(r+u).log())/(alpha*alpha.sqrt())

def jets(v):
    V=S([v,1],19)
    x=(V-A)/D
    U=(V.log()/3).exp()
    rho=1/(3*V**3*(1+alpha/U)).sqrt()
    tau=B(3).sqrt()*(primitive(B(1))-primitive(1/U[0]))+rho.integral()
    b=V*(V-1)**2*(2-V)**4
    g=(V.log()*4/3).exp()*tau**2
    f=rho*(x*(1-x))**6
    return [f*b,f*b*x,f*g,f*g*x]
def moments(N):
    step=D/N
    y=[B(0)]*4
    for i in range(N):
        v=A+i*step
        for j,(p,t) in enumerate(zip(jets(v),jets(v.union(v+step)))):
            assert t.prec>=18 and p.prec>=17
            a=t[17]/18
            for k in reversed(range(17)): a=p[k]/(k+1)+step*a
            y[j]+=step*a
    c=y[1]/y[0]
    R=y[3]-c*y[2]
    assert 0<c<1 and R>0
    return c,R
def bounds(c,R,N):
    step=D/N
    maxw=maxd=maxh=B(0)
    J=Z=B(0)
    for i in range(N):
        V=S([ (A+i*step).union(A+(i+1)*step),1],7)
        x=(V-A)/D
        f=(x*(1-x))**6*(x-c)
        b=alpha/(V.log()/3).exp()
        h=3*V**2*(1+b)*f.derivative().derivative()+V*(9+8*b)*f.derivative()/2+(mu+b/3)*f
        assert h.prec>=3
        maxw=maxw.max(abs(h[0]))
        maxd=maxd.max(abs(h[1]))
        maxh=maxh.max(2*abs(h[2]))
        J+=step*abs(f[1])
        Z+=step*abs(f[0])/(3*V[0]**3).sqrt()
    print('Profile sup bounds',*[u.upper().str(9) for u in [maxw,maxd,maxh]])
    print('Total variation and weighted integral bounds',J.upper().str(9),Z.upper().str(9))
    print('Relative coefficient bound',((6*Z+3*J)/R).upper().str(10))
    return (maxw,maxd,maxh,(6*Z+3*J)/R)
if __name__=='__main__':
    c,R=moments(128)
    t,u=moments(64)
    assert c.overlaps(t) and R.overlaps(u)
    print('Pulse center',c.str(16),'signal',R.str(16))
    w,d,h,err=bounds(c,R,4096)
    assert w<B('.11') and d<4 and h<140 and err<26000
    # Local state integration. H,U are the exact exponential factors for the two stretches.
    def profile(v):
        x=(v-1.125)/.375
        y=x*(1-x)
        dp=6*y**5*(1-2*x)
        ddp=30*y**4*(1-2*x)**2-12*y**5
        z=y**6*(x-float(c))
        zp=(dp*(x-float(c))+y**6)/.375
        zpp=(ddp*(x-float(c))+2*dp)/.375**2
        b=v**(-1/3)/16
        return 3*v*v*(1+b)*zpp+(4.5+4*b)*v*zp+(.25+b/3)*z
    def trial(e,K,beta):
        d=e**2
        def rhs(V,state):
            r,p,z,v,f,rec=state
            H,U=np.exp(-4*d*d*r/3),np.exp(2*d*d*r/3)
            b=V*(V-1)**2*(2-V)**4
            L=V+d*d*d*d*(p*p/3+V*r*r/12+2*beta*b*r/3)
            L+=d*(v*v+V**(4/3)*(H*f*f+2*U))/2
            u=d*d*r
            rad=V**(2/3)/48
            L+=rad*(np.exp(-2*u/3)+2*np.exp(u/3))
            Y=-np.expm1(-2*d*d*r)*U/(d*d)
            F=-V*r/4-beta*b-V**(4/3)*(K*H*z*z+d*Y)
            F+=rad*np.exp(u/3)*np.expm1(-u)/(d*d)
            write=profile(V) if 1.125<=V<=1.5 else 0.
            return np.array([p,F,f*v,K*d*V**(4/3)*H*f*z,-K*d*z*v,V*write*r])/(V*np.sqrt(3*L))
        y=[0.,0.,0.,1.,1.,0.]
        for u0,u1 in [(1.,1.125),(1.125,1.5)]:
            sol=solve_ivp(rhs,[u0,u1],y,method='DOP853',rtol=2.e-13,atol=1e-19,max_step=.00625)
            assert sol.success
            y=sol.y[:,-1]
        assert abs(y[4]**2+K*d*y[2]**2-1)<2.e-13
        return -y[-1]/float(R)
    print('Numerical normalized signed phase at bias -1,0,+1')
    for K in (-1,0,1):
        for e in (1/8,1/32,1/128):
            vals=[trial(e,K,b) for b in (-1,0,1)]
            print('K=%2d  e=1/%3d'%(K,1/e),*(format(v,'.8f') for v in vals))
            assert max(abs(v-K) for v in vals)<6*e**2
    # m = hbar = 8 pi G = 1. One finite cube encodes a logical three-state system.
    e=B(1)/4096
    scale=B(1)/2**60
    side=512
    count=side**3
    mesh=(B(1)/scale)**(B(2)/3)
    angle=2*B.pi()/3
    coupling=angle*scale/(count*R*e**4)
    assert 0<coupling<B(1)/512
    assert count==2**27
    assert (mesh*scale*side).contains(B(1)/2048)
    # Each circuit layer is guaranteed at least 4 initial cell spacings of proper time.
    assert 4*3*(side-1)*mesh*scale<B(1)/40
    assert 4*(3*(side-1)+2)*mesh*scale<B(1)/10
    aerr=angle*26000*e**2
    loss=2*aerr*aerr/3
    assert loss<B('0.000008')
    print('Cell count',count,'fractional edge', (mesh*scale*side).str(9))
    print('Coupling',coupling.str(12),'phase error <=',aerr.str(9),'failure <=',loss.str(9))
    print('Guaranteed processing budgets per phase in scaled time,',
          (4*3*(side-1)*mesh*scale).str(8),(4*(3*(side-1)+2)*mesh*scale).str(8))
    longest=12*(3*(side-1)+2)*mesh*scale/B(3).sqrt()
    assert longest<B('0.01015')
    print('Either scheduled phase in scaled time at most',longest.str(9))
    print('Bound conditional on ideal local gates and a classical metric sourced by mean stress.')
