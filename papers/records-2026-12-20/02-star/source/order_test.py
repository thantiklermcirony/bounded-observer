"""Flat periodic chain. Direct canonical derivatives and independent finite differences.
Density q_i=p_i/h, w_i=(phi_{i+1}-phi_i)/h. K=g=1. No gravity evolution.
"""
import numpy as np
from math import pi


def matter(q,x):
    # q = n sqrt(1+X/(1+2n)^2); fixed q>0, X>=0.
    n=q.copy()
    for _ in range(14):
        u=1+2*n
        t=np.sqrt(1+x/u**2)
        n-=(n*t-q)*t/(1+x/u**3)
    v=np.sqrt((1+2*n)**2+x)
    np.testing.assert_allclose(q,n*v/(1+2*n),atol=1e-12,rtol=1e-12)
    return q*v-n*n, v, q/(2*v)


def ham(phi,p,scale,h,swap):
    q=p/h
    w=(np.roll(phi,-1)-phi)/h
    f,v,A=matter(q,.5*(w*w+np.roll(w,1)**2))
    d=scale*v
    bond=(scale*A+np.roll(scale*A,-1))*w
    local=scale*f
    if swap:
        # Shift the quadratic gradient price to the other endpoint, leaving
        # the sum at constant scale identical. Keep all higher terms unchanged.
        a=q/(2*(1+2*q))
        diff=scale-np.roll(scale,-1)
        adiff=np.roll(a,-1)-a
        local=local+.5*diff*adiff*w*w
        d=d+.5*(np.roll(diff*w*w,1)-diff*w*w)*(.5/(1+2*q)**2)
        bond=bond+diff*adiff*w
    return h*local.sum(),np.roll(bond,1)-bond,d


def compare(n,amplitude,rough=False,verify=False):
    h=2*pi/n
    x=h*np.arange(n)
    q=.4+(.2*(-1.)**np.arange(n) if rough else .21*np.cos(2*x+.2))
    phi=amplitude*np.sin(x)
    p=h*q
    N=1+.13*np.cos(2*x)
    M=np.sin(x)
    w=(np.roll(phi,-1)-phi)/h
    xi=(N*np.roll(M,-1)-M*np.roll(N,-1))/h
    target=h*np.sum(xi*w*.5*(q+np.roll(q,-1)))
    pred=-h*np.sum(xi*w*(q-np.roll(q,-1))**2/((1+2*q)*np.roll(1+2*q,-1)))
    values=[]
    energy=[]
    for mode in (False,True):
        energy.append(ham(phi,p,np.ones(n),h,mode)[0])
        _,a,b=ham(phi,p,N,h,mode)
        _,c,d=ham(phi,p,M,h,mode)
        if verify:
            for z,dx,dy in ((N,a,b),(M,c,d)):
                for i in range(n):
                    e=np.zeros(n)
                    e[i]=1.e-6
                    fd=(ham(phi+e,p,z,h,mode)[0]-ham(phi-e,p,z,h,mode)[0])/(2.e-6)
                    fd2=(ham(phi,p+e,z,h,mode)[0]-ham(phi,p-e,z,h,mode)[0])/(2.e-6)
                    if abs(fd-dx[i])>3e-8 or abs(fd2-dy[i])>3e-8: raise ArithmeticError("gradient check")
        bracket=np.dot(a,d)-np.dot(b,c)
        values.append((bracket-target)/target)
    assert abs(energy[0]-energy[1])<1e-12
    return pred/target,values[0],values[1]


def jacobi_target(t):
    # If the target D_ij were the bracket, this cyclic sum would vanish.
    n=8
    h=1/n
    q=np.array([.4,.2,.6,.3,.5,.7,.3,.4])
    phi=h*np.array([0.,t,t,t,t,t,t,t])
    def edge(u):
        v=(u+1)%n
        w=(phi[v]-phi[u])/h
        Q=(q[u]+q[v])/2
        return Q*(np.eye(n)[v]-np.eye(n)[u])/h,w*(np.eye(n)[v]+np.eye(n)[u])/(2*h)
    trial=0.
    for a,b in ((0,1),(2,0)):
        _,df,dp=ham(phi,h*q,np.eye(n)[a],h,True)
        gf,gp=edge(b)
        trial+=df@gp-dp@gf
    return trial*2*h/t**2, (.5/(1+2*q[1])**2)*(q[1]+q[2])/2


def separated(t):
    n=8
    h=1/n
    q=np.array([.4,.2,.6,.3,.5,.7,.3,.4])
    phi=h*np.array([0.,t,2*t,0.,0.,0.,0.,0.])
    _,a,b=ham(phi,h*q,np.eye(n)[0],h,True)
    _,c,d=ham(phi,h*q,np.eye(n)[2],h,True)
    coeff=(q[1]/(2*(1+2*q[1])))*(.5/(1+2*q[1])**2)
    return (a@d-b@c)/t**3,coeff


if __name__=="__main__":
    if not __debug__: raise RuntimeError("Use assertions")
    compare(12,.3,verify=True)
    print("PASS Direct phase/momentum gradients vs centered differences, both placements and both smearing functions.")
    print("Relative bracket residuals. The two Hamiltonians agree at uniform smearing.")
    print("density     n  amplitude  predicted-linear      original          other-end")
    for rough in (False,True):
        for n in (16,32,64,128,256):
            for amp in ((.2,.02,.002) if n==32 else (.002,)):
                z=compare(n,amp,rough)
                print(f"{'alternating' if rough else 'smooth':11} {n:3} {amp:8.3f}   {z[0]: .8e}   {z[1]: .8e}  {z[2]: .8e}")
                if amp==.002:
                    assert abs(z[1]-z[0])<1.e-6 and abs(z[2])<1.e-6
                    if rough: assert abs(z[1])>.1
    print("PASS Weak-flow test. Residual for finite flows remains.")
    for t in (.2,.02,.002,.0002):
        r,pred=separated(t)
        print(f"Two sites apart. t={t} residual/t^3={r:.10f} predicted limit={pred:.10f}")
    assert abs(r/pred-1)<1e-6 and pred>0
    for t in (.2,.02,.002,.0002):
        r,pred=jacobi_target(t)
        print(f"Target cyclic sum. t={t} normalized={r:.10f} predicted limit={pred:.10f}")
    assert abs(r/pred-1)<1e-6 and pred>0
