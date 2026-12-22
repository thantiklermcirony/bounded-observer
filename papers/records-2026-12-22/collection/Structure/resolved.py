"""Independent numerical check in proper time at resolvable lower masses."""
import numpy as np
from scipy.integrate import solve_ivp
from transfer import A,C,w
A,C,w=map(float,(A,C,w))

def solve(m,n,r0):
    v0=(3*C)**.5
    H0=(A+C)**.5
    k20=w*n*(n+2)
    x0,u0=.6,.4
    q0=v0*u0/H0
    dr0=0.
    p0=(-k20*x0-3*H0*(v0*q0+dr0))/v0
    start=[1,0,v0,r0,dr0,x0,q0,p0,x0,u0]
    def rhs(t,z):
        y,alpha,v,r,dr,P,q,p,X,U=z
        s=m*np.sin(alpha)
        om=m*np.cos(alpha)
        J=v*v+s*s
        H=(A+J/3)**.5
        k2=k20*y*y
        phi=P-3*r
        dtP=-H*phi+v*q
        dp=-3*H*p-(k2+om*om-s*s)*q+3*v*(dtP+dr)-s*om*phi
        R=J/H**2
        f=v*v/J
        g=v*s/J
        K=k2/H**2
        eta=H/om
        d=(-K*X-3*dr/H-3*R*f*U)/(R*(1+3*g*eta))
        dx=-X+3*r+R*(f*U+g*eta*d)
        du=X-3*r+(3*(2*f-1)-R*f)*U-3*g*eta*(dx+dr/H)+K*g*eta*U+(K-R)*(1-f)*eta**2*d
        return [-H*y,v,-3*H*v-om*s,dr,-3*H*dr-k2*r,dtP,p+v*phi,dp,H*dx,H*du]
    times=np.linspace(0,12,3001)
    sol=solve_ivp(rhs,[0,12],start,method='DOP853',rtol=3.e-12,atol=3.e-14,t_eval=times,max_step=.35/m)
    assert sol.success
    y,alpha,v,r,dr,P,q,p,X,U=sol.y
    s=m*np.sin(alpha)
    om=m*np.cos(alpha)
    J=v*v+s*s
    H=np.sqrt(A+J/3)
    W=H*(v*q-s*p/om)/J
    k2=k20*y*y
    F=v*p+s*om*q+3*H*(v*q+dr)+k2*P
    diff=max(abs(W-U)+abs(P-X))
    err=max(abs(F))
    waves=(dr*dr+k2*r*r)/y**2
    assert max(waves-waves[0])<1e-11
    assert err<2.e-9 and diff<2.e-8,(err,diff)
    print('%4d %5d %6.3f %6d %15.3g %15.3g %12.7f'%(m,n,r0,np.sum(v[:-1]*v[1:]<0),err,diff,P[-1]))
if __name__=='__main__':
    print('Forward from today for 12 ruler light times. Two formulations in one solve.')
    print('   m     n     r0  turns   constraint    state mismatch      final P')
    for m in (5,20,80):
        for n,r0 in [(1,0),(1000,0),(3000,.04)]:
            solve(m,n,r0)
