"""Numerical check of the coupled detector and a deliberately miscalibrated launch."""
import numpy as np
from scipy.integrate import solve_ivp
from math import sin,cos
K=10**12
def ramp(x,a,b):
    z=(x-a)/(b-a)
    if z<=0:return 0.,0.
    if z>=1:return 1.,0.
    return z**5*(126+z*(-420+z*(540+z*(-315+70*z)))),630*z**4*(1-z)**4/(b-a)
def launch(n,g,w0,p):
    def rhs(s,y):
        c,u,w,v,q=y
        a,da=ramp(w,.28,.285)
        b,db=ramp(w,.76,.8)
        _,f=ramp(c,.027,.0275)
        h=sin(n*w)
        force=2*g*n*h**3*cos(n*w)/(1+g*h**4/K)**2
        # u=K*(chi_s-0.1), c=chi-3.5
        speed=.1+u/K
        return speed,p*(da+db)*f*v,v,force-p*(da+db)*f*speed,p+(a+b)*f*speed
    start=np.array([0.,0.,w0,1.,0.])
    assert n==0 or w0==0
    for t0,t1,step in [(0,.269,.003),(.269,.276,.00005),(.276,2.,.005)]:
        r=solve_ivp(rhs,(t0,t1),start,method='DOP853',rtol=2e-11,atol=1e-12,max_step=step)
        assert r.success
        c,u,w,v,q=r.y
        f=g*np.sin(n*w)**4
        error=.2*u+u*u/K+v*v-1-f/(1+f/K)
        assert max(abs(error))<1e-5
        start=r.y[:,-1]
    return start
def main():
    for n in (0,1,2,3,5):
        for g in (400,450,500):
            c,u,w,v,q=launch(n,g,0.,0.)
            assert abs(q-min(n,2))<1e-7 and abs(u)<1e-10
            assert abs(c-.2)<1e-8
        print('Harmonic %d, storage %.4f at s=2, all three strengths passed.'%(n,q))
    a=launch(0,400,.01,0.)
    b=launch(0,400,.01,.0001)
    assert a[1]==0 and abs(b[1])>.001 and abs(b[3]-1)>.001
    print('Off-calibration trial with small pointer momentum, clock impulse %.5f, output velocity change %.5f'%(b[1],b[3]-1))
if __name__=='__main__':main()
