"""Finite excitation difference for local switches. Vacuum baseline stays separate."""
import numpy as np
from scipy.fft import dst
from scipy.integrate import cumulative_trapezoid as integ
from receiver import evaluate,squeeze,spectral,pi,sqrt

def calculate(n,nt,last=False,gain=216*pi,radius=.25):
    env=evaluate(n,nt,True,True,gain,radius)
    dt,dr,r,t,g,f,A,Am,c,noise,pad,w=[env[k] for k in
       'dt dr r t g f A Am c noise pad w'.split()]
    dk=pi/(dr*pad)
    k=np.arange(1,pad)*dk
    target=np.column_stack([spectral(dt*fj*r,dr,0.,t,pad) for fj in f])
    # mode functions normalized in the radial measure dk
    assert abs(2*np.vdot(target[:,0],target[:,1]).imag-c)<1.e-7
    freq=np.tile(w,2)
    sig,Ds,ns,Ws,Ls=squeeze(target,k,sign=1,full=True)
    meter,Dm,nm,Wm,Lm=squeeze(noise,freq,full=True)
    # Unit signal-to-noise displacement in each outgoing record.
    mean=np.zeros(4)
    mean[:2]=np.linalg.solve(Ls[:,:2],np.full(2,sqrt(c)))
    assert np.allclose(Ls@mean,sqrt(c))
    Ds=Ds+np.outer(mean,mean)
    ns=ns+np.outer(mean[:2],mean[:2])/2
    C=np.zeros((8,8))
    C[:4,:4]=Ds
    C[4:,4:]=Dm
    C-=np.eye(8)/2
    def profiles(b,omega,full=False):
        # b shape [k,2]. Radial u_q(s,r) = integral b_q exp(-iwt) j0(kr) k/(2 pi sqrt(w)).
        d=k*sqrt(dk)/(2*pi*np.sqrt(omega))
        fac=b.T*(d/k)
        if full:
            rad=np.arange(1,pad)*dr
            def tr(b):return dst(b,type=1,axis=-1)/(2*rad)
            val=tr(fac)
            velocity=tr(-1j*omega*fac)
            radial=np.gradient(val,dr,axis=-1,edge_order=2)
            return val,velocity,radial
        q=np.empty((4,len(t),n))
        for j in range(2):
            vals=dst(np.exp(-1j*t[:,None]*omega)*fac[j],type=1,axis=1)[:,:n]/(2*r)
            q[j]=sqrt(2)*vals.real
            q[2+j]=-sqrt(2)*vals.imag
        return q
    def balanced(b,omega,nmat,mass2):
        # Normal part of stress. Phase companion cancels anomalous terms.
        h,v,hp=profiles(b,omega,True)
        def form(h):return np.einsum('ir,ij,jr->r',h.conj(),nmat,h).real
        return form(v)+form(hp)+mass2*form(h)
    mparts=np.split(meter,2)
    rho=4*(balanced(sig,k,ns,0)+sum(balanced(x,w,nm,4/9) for x in mparts))
    assert rho.min()>-1.e-11
    radial=dr*np.arange(pad)
    rho=np.r_[rho[0],rho]
    mass=integ(4*pi*radial**2*rho,radial,initial=0)
    em=np.sum(Wm*nm).real
    es=np.sum(Ws*ns).real
    assert abs(mass[-1]/(4*(es+em))-1)<.02
    # Grid has a reflecting radial boundary at radius 20 in the spectral test.
    maxcompact=np.max(2*mass[1:]/radial[1:])
    print("balanced integrated density / spectral energy %.7f, peak density %.6g"%
          (mass[-1]/(4*(es+em)),rho.max()))
    print("signal energy %.7g, probe pair %.7g, four sets %.7g, max 2M/r %.7g"%
          (es,em,4*(em+es),maxcompact))
    # Incoming free quadratures, propagated only where the coupling acts.
    shape=(8,len(t),n)
    psi0=np.zeros(shape)
    psi0[:4]=profiles(sig,k)
    chi0=np.zeros((2,)+shape)
    for i in range(2):chi0[i,4:]=profiles(mparts[i],w)
    def fw(G,x):return np.stack([G(y,True) for y in x])
    psi=psi0
    for _ in range(10 if gain!=216*pi else 4):
        chi=chi0+np.array([fw(Am,gi*psi) for gi in g])
        psi=psi0+fw(A,(g[:,None]*chi).sum(axis=0))
    cross=np.einsum('itx,ij,ljtx->ltx',psi,C,chi,optimize=True)
    def dot(du):return np.sum(du*cross,axis=0)
    def deriv(y,h,axis):
        out=np.gradient(y,h,axis=axis,edge_order=2)
        view=np.moveaxis(out,axis,0)
        x=np.moveaxis(y,axis,0)
        view[2:-2]=(x[:-4]-8*x[1:-3]+8*x[3:-1]-x[4:])/(12*h)
        return out
    ft=dot(deriv(g,dt,1))
    fr=dot(deriv(g,dr,2))
    work=4*pi*dr*dt*np.sum(ft*r**2)
    # Spectral energy change from the three outgoing fields. The free energy
    # in undeviated incoming data cancels before multiplication.
    def change(J,om,b,offset,mass):
        a=np.zeros((pad-1,8),complex)
        a[:,offset:offset+2]=b/sqrt(2)
        a[:,offset+2:offset+4]=1j*b/sqrt(2)
        j=np.stack([1j*spectral(dt*y*r,dr,mass,t,pad) for y in J],axis=1)
        return np.einsum('kl,kl->',(2*a+j).conj(),(j@C)*om[:,None]).real
    kinetic=change((g[:,None]*chi).sum(axis=0),k,sig,0,0.)
    for i in range(2): kinetic+=change(g[i]*psi,w,mparts[i],4,2/3)
    print("outgoing energy change %.8f  signed sum with label work %.8f"%(kinetic,work+kinetic))
    # Retarded temporal source and radial displacements on the support.
    def primitive(h):return -integ(h[:,::-1],dx=dr,axis=1,initial=0)[:,::-1]
    def grad(u):return np.gradient(u,dr,axis=1,edge_order=2)
    def vel(u):return np.gradient(u,dt,axis=0,edge_order=2)
    timekick=A(ft,True)
    rodkick=grad(A(primitive(fr),True))
    MT=np.max(np.abs(vel(timekick))+np.abs(grad(timekick)))
    MR=np.max(np.abs(vel(rodkick))+np.maximum(np.abs(grad(rodkick)),np.abs(rodkick/r)))
    print("switch work on labels % .8f   time and rod gradient scales %.7g %.7g"%
          (work,MT,MR))

    if last:
        # Physical scales used in the previous conditional comparison
        lp=1.616255e-35
        rd=147*3.085677581491367e22
        radii=[2.3e-3,2.3e-4,2.3e-2]
        x,y=2.321,3.33
        dy=.009706559
        for R in radii:
            # dimensionless S_T R^4 with 0.475 of this pair headroom per sector
            time2=.475*12*dy*R**4/(16*pi*(lp*rd)**2*(y**6-x**6))
            rod2=.475*12*dy*R**4/(16*pi*(lp*rd)**2*3*(y*y-x*x))
            early=3*R**4/(16*pi*(lp*rd)**2*1000**4)
            print("R=%.2f mm   G*max(2M/r)=%.4g   time2=%.4g  rod2=%.4g"%(R*1e3,
                    (lp/R)**2*maxcompact,time2,rod2))
            print("late 0.475 split fractions %.6g %.6g   pre-drag fraction at load ceiling %.6g"%
                  (MT/time2,MR/rod2,MT/early))
        # Free wave energy of the difference response, a diagnostic only.
        t0=spectral(dt*ft*r,dr,0.,t,pad)
        g0=spectral(dt*primitive(fr)*r,dr,0.,t,pad)
        dT=np.sum(k*abs(t0)**2)
        dR=np.sum(k**3*abs(g0)**2)
        print("quadratic label response coefficients T and R %.7g %.7g"%(dT,dR))
        print("late split wave energy at 2.30 mm %.7g"%(dT*1.e4/time2+dR*1.e4/rod2))
        assert abs(work+kinetic)<.003 and 2.9<kinetic<3.
        assert .996<mass[-1]/(4*(em+es))<1.004
    return np.array([mass[-1],maxcompact,work,MT,MR])
if __name__=='__main__':
    first=calculate(56,128)
    second=calculate(84,192)
    third=calculate(112,256,True)
    print("relative change on final refinement",*[format(abs(x),'.4g') for x in third/second-1])
    assert np.max(abs(third/second-1))<.04
