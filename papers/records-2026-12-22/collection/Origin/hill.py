"""Numerical multi-scale exercise on the tuned past, separate from the interval proofs."""
from math import sqrt, sin, cos, exp, log, pi, gamma
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from ceiling import A,C,M,beta
lam=float(A)/M**2
ht=sqrt(lam+1/3)
nu=sqrt(2.25+1/ht**2)
rate=nu-1.5
sample=np.array([.5,1.,2.,2.5,3.5,4.5,5.5,6.5,7.5,8.5,9.5,12.,20.,29.99])
n=np.rint(np.sqrt(sample**2*1.e7+1)-1)
b=np.sqrt(1.e-7*n*(n+2))
def trial(x0=1.e-6,ratio=100.,tol=1.e-10,elapsed=420.):
    def background(t,w):
        x,r,N=w
        h=sqrt(lam+(r*r+cos(x)**2)/3)
        return [r,sin(x)*cos(x)-3*h*r,h]
    def state(x,r,N):
        return sqrt(lam+(r*r+cos(x)**2)/3)
    def exit_accel(t,w):return state(*w)-w[1]
    exit_accel.direction=-1
    res=solve_ivp(background,[0.,elapsed],[x0,ht*rate*x0,0.],method='DOP853',
              dense_output=True,events=exit_accel,rtol=tol,atol=tol*1e-4)
    assert res.success and len(res.t_events[0])>0
    x,r,Nf=res.y[:,-1]
    h=state(x,r,Nf)
    # Use first-order corrected energy for late matching. This is not an exact C shoot.
    corrected=r*r+cos(x)**2-3*h*r*cos(x)
    yf=(corrected*M**2/(3*float(C)))**(1/3)
    def y(t):return yf*exp(Nf-res.sol(t)[2])
    ex=res.t_events[0][0]
    ye=y(ex)
    horizon=M*state(*res.sol(ex))/ye
    assert 9.1e7<ye<2.25e8 and 153<horizon<425
    def factors(t):
        x,r,N=res.sol(t)
        h=state(x,r,N)
        s=cos(x)
        v=-r
        w=sin(x)
        return h,1-2*s*s+6*v*v-2*v**4/h**2+4*w*v*s/h
    def solve(t1,t2,z,k):
        # Initial amplitude has been divided out. Store the two quadratures as complex.
        def rhs(t,z):
            h,d=factors(t)
            Q,U=z.reshape(2,-1)
            return np.r_[U,-3*h*U-(d+(k*y(t)/M)**2)*Q]
        sol=solve_ivp(rhs,[t1,t2],z.ravel(),method='DOP853',rtol=tol,atol=tol*1.e-4)
        assert sol.success
        return sol.y[:,-1].reshape(2,-1)
    join=[]
    norm=[]
    turns=[]
    for degree,k in zip(n,b):
        def find(R):
            return brentq(lambda t:k*y(t)/M-R*factors(t)[0],0.,ex)
        t=find(ratio)
        X=k*y(t)/M
        st=np.array([1.+0j,-factors(t)[0]-1j*X])
        join.append(solve(t,ex,st,k).ravel())
        norm.append(beta*X*(1+1/(degree*(degree+2)))**.75)
        turns.append(res.sol(find(1.))[0])
    z=solve(ex,elapsed,np.array(join).T,b)
    Q,U=z
    # sin(alpha)=cos(x), omega/m=sin(x), v/m=-r
    v=-r
    s=cos(x)
    w=sin(x)
    J=v*v+s*s
    T=h*((v+s*v*v/(w*h))*Q-s*U/w)/(J+3*h*v*s/w)
    P=((-3*h*v-s*w+v**3/h)*Q-v*U)/(b*yf/M)**2
    predicted=ht*beta*2**rate*gamma(nu)/gamma(1.5)/(rate*np.array(turns))
    return ye,horizon,h,yf,np.array(turns),abs(T)*norm,abs(P/T),predicted
def check():
    a=trial()
    c=trial(3.e-7,200.,3.e-11,880.)
    d=trial(1.e-6,100.,2.e-11,420.)
    print('nu %.9f   n_s %.9f   beta %.10g'%(nu,4-2*nu,beta))
    print('exit y, H_exit/y_exit, h_match, y_match')
    for run in [a,c,d]:print('%.7g  %.7f  %.6g  %.7g'%run[:4])
    print('b        x_cross   rms T_match   |P/T|   ratio_to_peak_formula  joint_variation')
    for j,k in enumerate(b):
        print('%9.5f  %.6g  %.7g  %.6f  %.6f   %+.4g'%(k,c[4][j],c[5][j],c[6][j],c[5][j]/c[7][j],c[5][j]/a[5][j]-1))
    print('max numerical changes, tolerance only %.4g, joint %.4g'%(max(abs(d[5]/a[5]-1)),max(abs(c[5]/a[5]-1))))
    index=1+2*log(c[5][10]/c[5][3])/log(b[10]/b[3])
    print('estimated index on 2.5 to 9.5 %.7f'%index)
    assert -.585<index<-.584 and max(abs(d[5]/a[5]-1))<1e-7
    assert max(abs(c[5]/a[5]-1))<2e-4
    assert max(abs(c[5]/c[7]-1))<.003 and max(c[5])<8.e-47
    assert max(abs(c[6][3:11]-.6))<.001
if __name__=='__main__':check()
