"""Independent propagation of four amplitudes on a periodic Fourier grid."""
from math import sqrt, pi, exp
from decimal import Decimal, getcontext
import numpy as np
from scipy.fft import fft, ifft, fftfreq

getcontext().prec=60
pitch=2*Decimal("3.14159265358979323846264338327950288419716939937510582097494")
P=2**34
n0=round(Decimal(P)/pitch)
offset=float(n0*pitch-P)
D=2.**-14
w=1/64
d=1/128
v0=1/sqrt(2)+1/sqrt(5)
def experiment(N,J,frozen=False,gap=5,sign=1,cold=False,linear=False):
    """N modes, J time steps. No comparison targets in the propagator."""
    assert not linear or cold  # compare the transport symmetry on one common metric
    ds=1/J
    x=(np.arange(N)-N//2)/N
    r=offset+2*pi*fftfreq(N,1/N)
    dr=r*(2*P+r)
    h=round(w*N)
    at=slice(N//2-h,N//2+h+1)
    # b times pi/2, separate geometric multiplier
    b=sign*pi/(4*w)*(1+np.cos(pi*x[at]/w))
    g=np.sqrt(8/(5*d*N))*np.cos(pi*np.clip(x/d,-1,1)/2)**3
    g[np.abs(x)>=d]=0.
    # Remove the periodic carrier e^(2 pi i n0 x) and retain the fractional offset.
    a0=np.exp(-1j*offset*x)*g
    psi=np.tile(fft(a0,norm="ortho")/2,(4,1))
    assert abs(np.vdot(psi,psi)-1)<1e-12
    assert np.linalg.norm(psi*r)<1024
    m=P*np.array([1.,2.])[:,None,None]
    dm=gap*np.array([[1.,-1.],[-1.,1.]])[:,:,None]
    dm2=dm*(2*m+dm)
    me2=(m+dm)**2
    def matter(alpha):
        y=exp(-2*alpha)
        a=sqrt(1+y)
        c=sqrt(4+y)
        v=y*(1/a+1/c)
        z=2*v-y*y*(1/a**3+1/c**3)
        if linear:
            zlabel=gap*np.array([[1.],[-1.]])
            E=v*r+zlabel*(1/a-2/c)
            K=z*r-zlabel*y*(1/a**3-2/c**3)
            return E,K,a+c,v,(v0 if frozen else v),(0. if frozen else z)
        # Exact square-root dispersion in rationalized difference form.
        hc=P*np.array([a,c])[:,None,None]
        rr=y*dr
        he=np.sqrt(me2+(P*P*y+rr))
        de=(dm2+rr)/(hc+he)
        dk=(rr-(P*P*y/hc)*de)/he
        return de[0]+de[1],dk[0]+dk[1],a+c,v,(v0 if frozen else v),(0. if frozen else z)
    def density(amp):
        t=abs(amp)**2
        return t[0]+t[1],t[2]+t[3]
    def contact(amp):
        z=amp[:,at]
        return b@(abs(z[0])**2+abs(z[3])**2+2*(z[1]*z[2].conj()).real)
    def expectation(M,pop):
        return M[0]@pop[0]+M[1]@pop[1]
    def prob(amp):
        z=amp[::2]-amp[1::2]
        return np.vdot(z,z).real/2
    def snapshot(alpha,amp):
        E,K,f,v,u,z=matter(alpha)
        pop=density(amp)
        gate=contact(ifft(amp,norm="ortho"))
        er=expectation(E,pop)+u*gate
        kr=expectation(K,pop)+z*gate
        return (f if cold else f+er/P),(v if cold else v+kr/P),er,kr
    alpha=beta=0.
    f,_,er0,_=snapshot(0.,psi)
    A=B=sqrt(D*f/3)
    accrued=0.
    drift=0.
    norm=0.
    cmax=0.
    readings=[]
    history=[]
    pop=density(psi)
    tail=0.
    band=np.abs(r)>pi*N*.9
    for j in range(J):
        mid=alpha+.5*ds*A
        midb=beta+.5*ds*B
        E,K,f,v,u,z=matter(mid)
        phase=np.exp(-.5j*ds*E)
        psi.reshape(2,2,N)[:]*=phase[:,None,:]
        position=ifft(psi,norm='ortho')
        gate=contact(position)
        phi=ds*u*b
        tmp=position[:,at]
        tmp[:]=np.cos(phi)*tmp-1j*np.sin(phi)*tmp[[0,2,1,3]]
        psi=fft(position,norm="ortho")
        psi.reshape(2,2,N)[:]*=phase[:,None,:]
        pop1=density(psi)
        avg=((pop1[0]+pop[0])*.5,(pop1[1]+pop[1])*.5)
        pop=pop1
        er=expectation(E,avg)+u*gate
        kr=expectation(K,avg)+z*gate
        scale=D*exp(-mid-2*midb)
        rho=scale*(f if cold else f+er/P)
        pr=scale*(v if cold else v+kr/P)
        da,db=.5*(rho+pr),.5*(rho-pr)
        am=A+.5*ds*(da-A*(A+2*B))
        bm=B+.5*ds*(db-B*(A+2*B))
        alpha+=ds*am
        beta+=ds*bm
        A+=ds*(da-am*(am+2*bm))
        B+=ds*(db-bm*(am+2*bm))
        accrued-=ds*am*kr
        if j+1 in (J//4,J//2,3*J//4,7*J//8,15*J//16):
            history.append(prob(psi))
        if (j+1)*100>=91*J:
            readings.append(prob(psi))
        if (j+1)%max(1,J//128)==0 or j==J-1:
            en,press,es,_=snapshot(alpha,psi)
            drift=max(drift,abs(es-er0-accrued))
            norm=max(norm,abs(np.vdot(psi,psi)-1))
            cmax=max(cmax,abs(2*A*B+B*B-D*exp(-alpha-2*beta)*en))
            tail=max(tail,np.sum(pop[0][band]+pop[1][band]))
    return readings[-1],np.ptp(readings),norm,cmax,drift,tail,history

def tangent(M,J):
    """Signed response coefficient at zero inverse momentum, common cold metric."""
    from scipy.integrate import solve_ivp
    def rhs(t,y):
        x,b,A,B,X=y
        z=exp(-2*x)
        c,e=sqrt(1+z),sqrt(4+z)
        v=z*(1/c+1/e)
        scale=.5*D*exp(-x-2*b)
        return A,B,-A*(A+2*B)+scale*(c+e+v),-B*(A+2*B)+scale*(c+e-v),v
    H=sqrt(D*(sqrt(2)+sqrt(5))/3)
    ds=1/J
    times=(np.arange(J)+.5)*ds
    o=solve_ivp(rhs,(0.,1.),[0,0,H,H,0],t_eval=times,rtol=2e-13,atol=1e-15,method="DOP853")
    assert o.success
    # The first variation remains supported in the original comoving window.
    dz=2*d/M
    y=np.linspace(-d,d,M+1)
    g=np.sqrt(8*dz/(5*d))*np.cos(pi*y/(2*d))**3
    g[0]=g[-1]=0
    psi=np.tile(g/2,(4,1)).astype(complex)
    eta=np.zeros_like(psi)
    labels=np.array([1,1,-1,-1])[:,None]
    for x,X in zip(o.y[0],o.y[4]):
        z=exp(-2*x)
        c,e=sqrt(1+z),sqrt(4+z)
        v=z*(1/c+1/e)
        phase=np.exp(-.5j*ds*5*(1/c-2/e)*labels)
        psi*=phase
        eta*=phase
        # Integrate both the unperturbed transport and its first derivative.
        def halfkick():
            r=(X+y+.5)%1-.5
            mask=abs(r)<w
            if mask.any():
                angle=ds*v*pi/(8*w)*(1+np.cos(pi*r[mask]/w))
                cs,sn=np.cos(angle),-1j*np.sin(angle)
                for U in (psi,eta):
                    t=U[:,mask]
                    U[:,mask]=cs*t+sn*t[[0,2,1,3]]
        halfkick()
        q=-.5j/dz*(psi[:,2:]-psi[:,:-2])
        q2=(2*psi[:,1:-1]-psi[:,2:]-psi[:,:-2])/dz**2
        kinetic=(q2-10*labels*q+25*psi[:,1:-1])/c**3
        kinetic+=(4*q2+20*labels*q+25*psi[:,1:-1])/e**3
        eta[:,1:-1]-=.5j*ds*z*kinetic
        halfkick()
        psi*=phase
        eta*=phase
    minus=lambda U:(U[::2]-U[1::2])/sqrt(2)
    return 4*np.vdot(minus(psi),minus(eta)).real

def main():
    levels=[(512,2048),(1024,2048),(2048,2048),(4096,2048),
            (2048,1024),(2048,4096),(2048,8192)]
    allruns={}
    print("Full periodic evolution. Modes, steps, P(-) at s=1, spread over final grid times < bound.")
    for fixed in [False,True]:
        print("Fixed strength" if fixed else "Speed-weighted")
        out={key:experiment(*key,frozen=fixed) for key in levels}
        allruns[fixed]=out
        for (n,j),row in out.items():
            p,span,norm,constraint,work,tail,history=row
            span_bound={512:5e-7,1024:1e-9,2048:1e-11,4096:1e-12}[n]
            print("%4d %4d %.10f < %.0e"%(n,j,p,span_bound))
            assert span<span_bound and norm<1e-10 and constraint<3e-15
            assert work<2e5/j**2
            assert tail < {512:1e-5,1024:5e-8,2048:5e-10,4096:5e-12}[n]
        # Test trends before any comparisons with separate analytical work.
        s=[out[n,2048][0] for n in (512,1024,2048,4096)]
        ds=abs(np.diff(s))
        assert ds[2]<ds[1]<ds[0] and ds[2]<1e-10
        t=[out[2048,j][0] for j in (1024,2048,4096,8192)]
        dt=abs(np.diff(t))
        assert np.all(abs(dt[:-1]/dt[1:]-4)<.05) and dt[2]<4e-7
        print("Successive time-difference ratios %.3f %.3f, extrapolation %.9f"%
              (dt[0]/dt[1],dt[1]/dt[2],(4*t[-1]-t[-2])/3))
        print("s=1/4,1/2,3/4,7/8,15/16:"," ".join("%.8f"%p for p in out[2048,8192][-1]))
        print("Sampled energy-work residual over temporal refinements:",
              " ".join("%.4g"%out[2048,j][4] for j in (1024,2048,4096,8192)))
    print("All sampled norm errors <1e-10 and Hamiltonian constraint errors <3e-15.")
    assert experiment(1024,1024,gap=0)[0]<1e-23
    assert experiment(1024,1024,sign=0)[0]<1e-23
    print("Zero gap and no coupling controls: P(-) < 1e-23.")
    # A proposed small difference. Do not use this output as a continuum error bound.
    print("Speed-weighted signed difference, positive minus reversed coupling:")
    for n,j in [(512,2048),(2048,2048),(4096,2048),(2048,4096)]:
        p=allruns[False][n,j][0]
        alt=experiment(n,j,sign=-1)[0]
        print("%4d %4d %.3e"%(n,j,p-alt))
    for linear in (False,True):
        a,b=(experiment(2048,2048,sign=sign,cold=True,linear=linear)[0] for sign in [1,-1])
        print("Common cold metric, "+("linear transport" if linear else "full dispersion")+
              ", signed difference %.2e"%(a-b))
        if not linear:full=a-b
    coef=[tangent(m,m*8) for m in [128,256,512]]
    print("Independent signed tangent coefficients:"," ".join("%.5f"%c for c in coef))
    print("Leading signed contribution at 2^34, cold: %.4e"%(coef[-1]/P))
    assert abs(coef[2]-coef[1])<abs(coef[1]-coef[0])/3
    assert abs(coef[-1]/P-full)<2e-12
    # Compare only after computing the primary and control runs.
    for frozen,(low,high) in [(False,(.52630,.52695)),(True,(.52534,.52743))]:
        for p,span,*_ in allruns[frozen].values():
            assert low<p-span and p+span<high
    print("Every post-passage grid sample agrees with the corresponding Contact enclosure.")

if __name__=="__main__":
    main()
