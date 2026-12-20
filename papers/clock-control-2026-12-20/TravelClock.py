"""Spatial source check. Classical evolution, vacuum identities and an impulse norm.
Run python -B TravelClock.py next to SlowClock.py. No outside data."""
import numpy as np
from scipy.integrate import solve_ivp
from SlowClock import modes, graph, gates, nuclear

def travel(n,kind,T,j,tol=1e-9,arm=1):
    D=graph(n,kind)
    weight=(abs(D).sum(1)/2)**2
    B=D/np.sqrt(weight[:,None])
    A=abs(B)*.5
    # h on every site. The only sign dependence is one initial momentum.
    v2=32/n
    init=np.zeros((8,n))
    init[0]=-T
    init[1]=1
    init[5,0]=j
    def eval_deriv(t,y,E=False):
        z,zd,theta,u,w,S,Q,P=y.reshape(8,n)
        h,g,hx,gx=gates(z/T)
        h=h*arm
        hx=hx*arm
        X=Q+h*S
        Y=P+g*X
        U=X+2*g*Y
        ht=A@h
        gt=A@g
        dz=B@z
        du=B@u
        dw=B@w
        a=B@theta-ht*du
        b=du-2*gt*dw
        if E:
            return (v2*(zd@zd)+S@S+X@X+2*(Y@Y)+weight@(v2*dz**2+a**2+b**2+2*dw**2))/2
        sa,sb=weight*a,weight*b
        R1=hx*(S*U-A.T@(sa*du))
        R2=2*gx*(X*Y-A.T@(sb*dw))
        acc= -B.T@(weight*dz)-(R1+R2)/(T*v2)
        return np.stack([zd,acc,S+h*U,U,Y,-B.T@sa,
                         B.T@(ht*sa-sb),B.T@(gt*sb-weight*dw)]).ravel()
    t=np.linspace(0,5*T,101)
    ans=solve_ivp(eval_deriv,(0,5*T),init.ravel(),method='DOP853',atol=tol/10,
                  rtol=tol,max_step=T/40,t_eval=t)
    assert ans.success
    data=ans.y.T.reshape(-1,8,n)
    vals=np.array([eval_deriv(s,u,True) for s,u in zip(t,ans.y.T)])
    assert np.max(abs(vals-16.5))<1e-5
    assert np.max(abs(data[:,5:,:].sum(axis=2)-[j,0,0]))<1e-9
    w=data[80:,4,:]*j*n/T
    assert np.min(data[80:,0,:])>T
    if not arm:
        assert np.max(abs(w))==0
    return w

def spectrum(D):
    n=D.shape[1]
    f,_=modes(D)
    for g,h in [(0.,0.),(.4,.1),(.7,1.),(1.,1.)]:
        M=np.array([[1.,-h,0,0],[0,1,-g,-g],[0,0,1,0],[0,0,0,1]])
        kin=np.kron(np.linalg.inv(M.T@M),np.eye(n))
        pot=np.kron(M.T@M,D.T@D)
        root=np.linalg.cholesky(kin)
        vals=np.linalg.eigvalsh(root.T@pot@root)
        assert np.max(abs(vals-np.repeat(np.r_[0,f*f],4)))<1e-10
    # A local unit momentum translation creates a coherent packet in each
    # relative source mode. Compare the exact mean with the energy sum.
    _,W=modes(D)
    means=W[0,:]**2/(2*f)
    assert abs(means@f+.5/n-.5)<1e-11
    # Symbolic identity checked here on two input scales.
    for delta in (.125,1.):
        overlap=np.exp(-.5*delta**2*means.sum())
        assert 0<overlap<1 and 2*(1-overlap)<=delta**2*means.sum()
    return f.sum()/2,np.exp(-means.sum())

if __name__=='__main__':
    print('Travelling source, unit inertias. Baseline for the fields alone excludes clock vacuum.')
    print('graph   sites   clock vacuum   probability no relative source excitation after kick')
    for kind in ['path','star','uneven']:
        for n in [3,5,8,16]:
            z,p=spectrum(graph(n,kind))
            print('%-7s %4d    %.6f       %.6f'%(kind,n,z,p))
    print('Classical full equations, 5 sites. Clock and four fields have matching free spectra.')
    print('graph     T   signed n*w/T at site 5, time 4T     minimum over sites and 21 read times')
    for kind in ['path','star','uneven']:
        for T in [1,4,16,64]:
            w=travel(5,kind,T,1)
            print('%-7s %3d           %+.7f                         %+.7f'%(kind,T,w[0,-1],w.min()))
            if T==64:
                assert w.min()>.25
                assert np.max(abs(travel(5,kind,T,-1,1e-10)-w))<1e-5
    travel(5,'path',4,1,arm=0)
    print('Initial energy 16.5. Charge sums, energy drift, sign reversal and disabled loading passed.')

def expanding():
    from scipy.integrate import quad
    # V=physical volume for a unit comoving cell. Units with 8 pi G=1.
    rho=2.5
    def slope(x):
        h,g,_,_=gates(x)
        return np.sqrt(4-h*h*(1+2*g*g))
    def read(x):
        h,g,_,_=gates(x)
        return h*g/slope(x)
    t1=quad(lambda x:1/slope(x),0,1,points=[.5],epsabs=1e-13,epsrel=1e-13)[0]
    w1=quad(read,0,1,points=[.5],epsabs=1e-13,epsrel=1e-13)[0]
    def critical(u):
        return rho/np.sinh(np.sqrt(3*rho)*u)**2
    print('Homogeneous expanding room. Gate width, required affine interval,')
    print('pointer at end, critical vacuum density for completion and for 1/4 extra displacement.')
    for width in (.5,1.,2.,4.):
        threshold=critical(t1*width)
        print(' %.1f   %.8f    %.8f   %.8e   %.8e'%(
            width,t1*width,w1*width,threshold,critical(t1*width+.25)))
    print('Independent proper-time evolution at unit width. Lambda relative to critical.')
    for ratio in (0.,.25,.9,1.,1.1,4.):
        lam=ratio*critical(t1)
        stop=100 if not lam else 12/np.sqrt(3*lam)
        for j in [-1,1]:
            # Evolve r,w in proper time, using their actual stress in the volume equation.
            def rhs(t,z):
                V,r,rd,w,wd,u=z
                h,g,hx,gx=gates(r)
                source=j/V
                b=source*h
                density=(rd*rd+source**2+b*b+2*wd*wd)/2
                expansion=np.sqrt(3*(lam+density))
                return [expansion*V,rd,-expansion*rd-hx*source*(b+2*g*wd)-2*gx*b*wd,
                        wd,-expansion*wd+(gx*h+g*hx)*rd*source,1/V]
            sol=solve_ivp(rhs,(0,stop),[1,0,2,0,0,0],method='DOP853',atol=1e-14,rtol=2e-12)
            assert sol.success
            V,r,rd,w,wd,u=sol.y[:,-1]
            if lam:
                t=np.sqrt(3*lam)*stop
                exactV=np.cosh(t)+np.sqrt(1+rho/lam)*np.sinh(t)
                cap=np.arcsinh(np.sqrt(rho/lam))/np.sqrt(3*rho)
                exactu=cap-np.arcsinh(np.sqrt(rho/lam)/exactV)/np.sqrt(3*rho)
            else:
                exactV=1+stop*np.sqrt(3*rho)
                exactu=np.log(exactV)/np.sqrt(3*rho)
            h,g,_,_=gates(r)
            assert abs(V/exactV-1)<1e-8 and abs(u-exactu)<1e-8
            assert abs((V*rd)**2+1+h*h+2*(V*wd)**2-2*rho)<1e-6
            assert abs(V*wd-j*g*h)<1e-6
            assert abs(quad(lambda x:1/slope(x),0,r,points=[.5,1])[0]-u)<1e-8
            assert abs(quad(read,0,r,points=[.5,1])[0]-j*w)<1e-8
            assert (r>=1)==(ratio<1)
        print(' %.2f   r=%.6f   |w|=%.6f   crossed=%s'%(ratio,r,abs(w),bool(r>=1)))
    print('Volume, energy, affine time, position, sign and threshold checks passed.')
if __name__=='__main__':
    expanding()
