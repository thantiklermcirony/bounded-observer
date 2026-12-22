"""Resource and finite calibration margins for the chosen clock and wavefront law."""
from fractions import Fraction as Q
from math import log,pi,sqrt,factorial,exp
J=pi*sqrt(5)
lam=J/log(2)
def expense(S,q=0,K=1,Lambda=lam):
    return max(0,J-q*S)**2/(4*K*Lambda**2*S)
def cases(S):
    return [S,exp(S),expense(S),expense(S,1),2*expense(S)-S/2]
def test():
    # For positive p the function sqrt(p^2+(p+r)^2)-p increases in p and r.
    p=Q(31416,10000);r=Q(2237,100000)
    assert r*r>Q(2,4000)
    z=Q(13396,10000)
    assert (z+p-r)**2>p*p+(p+r)**2 and z<Q(314,200)
    bound=sum((-1)**k*z**(2*k+1)/factorial(2*k+1) for k in range(7))
    assert bound<Q(9735,10000)
    assert Q(9735,10000)+Q(301,100000)<Q(977,1000)
    print('paired gain arithmetic, angle below 1.3396, sine below 0.9735, finite mean below 0.977')
    print('area ratio   log cost D (clock)   D (mixed)   log nu0/nu1 (clock)')
    for S in [log(1.01),log(1.1),log(1.5),log(2),log(5),pi,2*pi,J]:
        _,T,A,B,H=cases(S)
        assert abs(2*lam*sqrt(S*A)-J)<1e-12
        assert abs(S+2*lam*sqrt(S*B)-J)<1e-12
        print('%10.5f %17.9f %14.9f %16.9f'%(T,A,B,H))
    assert abs(expense(log(2))-log(2)/4)<1.e-15
    # Speed profile along the ray. Nonuniformity increases the gravitational cost.
    for n in [2,3,11,137]:
        speeds=[Q(j,n) for j in range(1,n+1)]
        variance=n*sum(x*x for x in speeds)-sum(speeds)**2
        assert variance==sum((x-y)**2 for x in speeds for y in speeds)/2>0
    print('Four nonuniform profiles give strictly positive cost surplus.')
def intervention():
    import numpy as np
    from scipy.integrate import solve_ivp
    from scipy.linalg import expm
    p=Q(1)
    terms=Q(1)
    for j in range(1,10):
        p/=2*j
        terms+=p
    assert Q(16487,10000)<terms and terms+p/19<Q(16488,10000)
    assert Q(1,2)-(terms-Q(3,2))/2<Q(426,1000)
    assert Q(426,1000)+Q(3,100)<Q(463,1000)<Q(1,2)-Q(3,100)
    nu=2/sqrt(5)
    mu=3/sqrt(5)
    rot=np.array([[0.,-1.],[1.,0.]])
    H=np.diag([1.,-1.])
    L=H-mu*rot
    def g(x):
        return 1+(1-np.cos(nu*x))/nu**2+np.sin(nu*x)/nu
    def dg(x):
        return np.cos(nu*x)+np.sin(nu*x)/nu
    for x in np.linspace(0,J,257):
        B=expm(L*x/2)
        G=B.T@B
        D=B.T@H@B
        assert abs(G[0,0]-g(x))<1e-12 and abs(D[0,0]-dg(x))<1e-12
        assert abs(max(abs(np.linalg.eigvals(np.linalg.solve(G,D))))-1)<1e-11
    assert np.linalg.norm(expm(mu*rot*J/2)@B-rot)<1e-11
    print('Identical linear paths. Finite velocity launch. Area ratio sqrt(e).')
    print('b     scalar     deficit     proved min   proved max')
    for b in [0.,.25,.5,.75,1.]:
        def ode(s,y):
            chi,v=y
            xi=(1-b)*s+b*chi
            # Use a matrix exponential for the derivative, independently of dg.
            p=expm(L*xi/2)[:,0]
            return [v,-.5*b*exp(s)*(p@H@p)]
        ans=solve_ivp(ode,(0,.5),[0.,1.],method='DOP853',rtol=1e-12,atol=1e-13)
        assert ans.success
        x=ans.y[0,-1]
        w=b*(exp(.5)-1.5)
        assert w/2-1e-12<=.5-x<=3*w/4+1e-12
        print('%.2f  %.8f  %.8f  %.8f  %.8f'%(b,x,.5-x,w/2,3*w/4))
    print('Required peak at T=2, K=1, D=log(2)/4: pure %.8f, mixed %.8f'%(lam,lam-1))
if __name__=='__main__':
    test()
    intervention()
