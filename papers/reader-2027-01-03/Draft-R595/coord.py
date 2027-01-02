"""R595 coordinate cross-check. Python 3.11, NumPy and SciPy. No external files."""
from itertools import product
from math import exp, log
from types import SimpleNamespace as NS
import numpy as np
from scipy.integrate import solve_ivp

B=45/64
N=B/2
RATE=10**6
TOP=.8
DY=1e-5
LOW=TOP*exp(-DY)
END=.5
BIAS=[-1,-.5,-1/3,0,.5,1]
PK=np.array(list(product((-1.,1.),repeat=3)))

def ricci(h,k):
    # Transverse coordinate block G(z)=R(kz)^T diag(h_x,h_y) R(kz).
    # tr(G^{-1}G') vanishes. Primes here denote spatial derivatives.
    g=np.diag(h[:2])
    a=np.array([[0.,k],[-k,0.]])
    dg=g@a-a@g
    d2g=dg@a-a@dg
    L=dg/h[:2,None]
    xy=(dg@L-d2g)/(2*h[2])
    assert abs(xy[0,1])+abs(xy[1,0])<1e-11
    return np.array([xy[0,0],xy[1,1],-np.trace(L@L)/4])

def run(beta,rate=RATE,k=2,s=.75,method='DOP853',twin=False):
    # The same number of gas particles starts on every turn of the coframe.
    weights=(1+beta*PK.prod(axis=1))/2
    h0=np.sqrt((s*s+(9+B)/3)/3)
    # h, K=dh/dt/2, z, canonical P_z, incoming ray translation, daughter
    # radiation coefficient, gas work, total radiation work, independent C.
    y0=np.r_[np.ones(3),h0+s,h0-s,h0,np.zeros(8),PK[:,2],0.,0.,0.,0.,B,0.,0.]
    def physics(y,q):
        h,K=y[:3],y[3:6]
        z,P=y[6:14],y[14:22]
        # Evaluate a reference ray for each stream launched at z=0. The
        # displacements from other launch points are the same by helical symmetry.
        c=np.cos(k*z)
        d=np.sin(k*z)
        px=c*PK[:,0]+d*PK[:,1]
        py=-d*PK[:,0]+c*PK[:,1]
        p=np.stack([px,py,P],axis=1)
        energy=np.sqrt(1+(p*p/h).sum(axis=1))
        zdot=P/(h[2]*energy)
        Pdot=k*px*py*(1/h[1]-1/h[0])/energy
        vol=np.sqrt(h.prod())
        w=1/np.sqrt(h[2])
        C=B*q+y[23]
        gas=weights@energy
        light=C*w
        mass=N*(1-q)
        density=(1+mass+gas+light)/vol
        S=(p.T*(weights/energy))@p
        gasP=S.diagonal()/h
        pressure=(gasP+np.array([0.,0.,light]))/vol
        gwork=(K/h)@gasP
        lwork=(K[2]/h[2])*light
        ric=ricci(h,k)
        expan=K/h
        theta=expan.sum()
        matter=h*(pressure+(density-sum(pressure))/2)
        Kdot=2*K*expan-theta*K-ric+matter/3
        return NS(w=w,C=C,mass=mass,P=pressure,v=vol,rho=density,gas=gas,
                  gasP=gasP,light=light,Kdot=Kdot,zdot=zdot,Pdot=Pdot,
                  gw=gwork,lw=lwork,bz=expan[2],mom=weights@p,S=S,
                  constraint=theta**2-expan@expan+sum(ric/h)-2*density/3)
    def initial(t):return 1.,0.
    def window(t):
        q=1/(1+rate*t)
        return q,rate*q*q
    worst=np.zeros(6)
    def stage(y0,duration,frac,until=None):
        def reaction(t,y):
            if not twin:
                q,loss=frac(t)
                return q,loss,0.,0.
            # Two equal populations of parent pairs. The first rate is
            # proportional to local parent densities. The second also
            # includes the local density of a conserved catalyst.
            D=1/np.sqrt(y[:3].prod())
            q1,q2=1/(1+y[27:29])
            a=rate*D if frac is window else 0.
            return (q1+q2)/2,a*(q1*q1+D*q2*q2)/2,a,a*D
        def rhs(t,y):
            q,loss,d1,d2=reaction(t,y)
            a=physics(y,q)
            # Per converted pair, the two opposite outgoing photons together
            # have energy 2w-1. Each one's physical momentum is w-1/2.
            outgoing=N*loss*(2*a.w-1)/a.w
            return np.r_[2*y[3:6],a.Kdot,a.zdot,a.Pdot,a.w,outgoing,a.gw,a.lw,
                         -N*loss/a.w,d1,d2]
        def edge(t,y):return 1/np.sqrt(y[2])-until
        edge.direction=-1
        edge.terminal=True
        sol=solve_ivp(rhs,(0,duration),y0,method=method,events=None if until is None else edge,
                      atol=5e-15,rtol=1e-13)
        assert sol.success and (until is None or len(sol.t_events[0])==1)
        for t,y in zip(sol.t,sol.y.T):
            q,*_=reaction(t,y)
            a=physics(y,q)
            assert a.bz>0 and min(y[:3])>0 and a.light>0 and q>0 and y[23]>=0
            err=np.abs([a.constraint,max(abs(a.mom)),np.max(np.abs(a.S-np.diag(a.S.diagonal()))),
                        a.gas+y[24]-8,a.mass+a.light+y[25]-B,a.C-y[26]])
            worst[:]=np.maximum(worst,err)
        return sol.t[-1],sol.y[:,-1]
    ta,ya=stage(y0,END,initial,TOP)
    dt,yb=stage(ya,5e-5,window,LOW)
    q,_=window(dt)
    if twin:q=np.mean(1/(1+yb[27:29]))
    tb=ta+dt
    assert abs(physics(ya,1).w-TOP)<1e-13 and abs(physics(yb,q).w-LOW)<1e-13
    def final(t):return q,0.
    _,yf=stage(yb,END-tb,final)
    a,b,f=physics(ya,1),physics(yb,q),physics(yf,q)
    # An analytic bracket holds because 1/w lies in [1/TOP,1/LOW].
    assert B-b.mass/LOW-1e-12<=b.C<=B-b.mass/TOP+1e-12
    assert max(worst)<1e-10
    return NS(beta=beta,ta=ta,tb=tb,dt=dt,a=a,b=b,f=f,q=q,ya=ya,yb=yb,yf=yf,
              ca=ya[22],cb=yb[22],cf=yf[22],worst=worst)

# Separate rigorous calculation. Reuse the previous edition's frozen
# integer interval solver only up to the trigger. No array from the
# floating-point solution above supplies bounds in this calculation.
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
def old_solver():
    parent=Path(__file__).resolve().parents[1]
    choices=[parent/'Draft-R594'/'helix.py',parent.parent/'outputs'/'Draft-R594'/'helix.py']
    p=next(p for p in choices if p.is_file())
    raw=p.read_bytes()
    assert sha256(raw).hexdigest()=='e9b31d609c8b9888576c10e5f746d3b3c63ceb1229262de6bd5e49f36f63a757'
    ns={'__name__':'archived_helix'}
    exec(compile(raw,str(p),'exec'),ns)
    return NS(**ns)

def certify():
    z=old_solver()
    picks=(243288213,243113517,243055350,242939117,242765015,242591213)
    bounds=[]
    T=Q(1,75000)
    theta=Q(27,8)
    A=theta*theta*T
    bands=[]
    twin=[]
    print('Trigger boxes, integer endpoints of 10^9 times B3,V,chi')
    for beta,pick in zip([Q(-1),Q(-1,2),Q(-1,3),Q(0),Q(1,2),Q(1)],picks):
        start=Q(pick-100,10**9)
        t=z.I(Q(200,10**9))
        y=z.solve(beta,t=start)
        end=z.step(y,beta,t,6,z.K,z.BEAM)
        assert y[9].a>4*z.U//5>end[9].b
        # The previous step verifies a strict first-exit test for the box y +/- 10t.
        near=[x+z.I(-10*z.U,10*z.U)*t for x in y]
        a,b=(Q(near[2].a,z.U),Q(near[2].b,z.U))
        u,v=(Q(z.U,near[8].b),Q(z.U,near[8].a))
        assert a*(1-theta*T)>Q(3,4) and v<2*(1-theta*T)
        # chi increases, with w<=1 in the trigger bracket, w<=4/5 thereafter.
        lo,hi=Q(y[10].a,z.U),Q(y[10].b+t.b,z.U)
        bands.append((lo,hi+Q(4,5)*T))
        twin.append((u,v/(1-theta*T)))
        floor=lambda x:10**9*x.numerator//x.denominator
        print(str(beta),floor(a),-floor(-b),floor(u),-floor(-v),floor(lo),-floor(-hi))
        bounds.append(((a*(1-theta*T),b+Q(2,3)*A),(a*u,b*v+Q(4,3)*A)))
    phasegap=min(x[0]-y[1] for x,y in zip(bands,bands[1:]))
    print('Universal phase gap >',floor(phasegap),'/ 10^9')
    assert phasegap>Q(37,10**6)
    for r,d in enumerate(zip(*bounds)):
        pairs=[(x[1],y[0]) for x,y in zip(d,d[1:])]
        # separation for all profiles with common positive area
        assert all(l<h for l,h in pairs)
        print('Rate density exponent',r,'relative area half-width >',
              floor(min((h-l)/(h+l) for l,h in pairs)),'/ 10^9')
        for area in [Q(10), Q(31,40) if not r else Q(3,2)]:
            # Area is integral lambda(y) dy. Dropping a common power of 10
            # leaves no floating arithmetic in any strict lower bound.
            worst=lambda e:min(area*(1-e)/(area*(1-e)+l)-area*(1+e)/(area*(1+e)+h) for l,h in pairs)
            err=Q(1,10000)
            gap=worst(0)
            robust=worst(err)
            assert gap>robust>0
            print('area',area,'fraction gap >',floor(gap),'/ 10^9',
                  'with +/- 0.01% >',floor(robust),'/ 10^9')
    # The ratio in a matched pair of sensors is a positive weighted mean
    # of V throughout the window without any calibration of the common rate.
    pairs=[(a[0],b[1]) for a,b in zip(twin,twin[1:])]
    toler=min((a-b)/(a+b) for a,b in pairs)
    assert toler>Q(40,10**6)
    print('Twin ratio relative mismatch tolerance >',floor(toler),'/ 10^9')
    for ppm in [0,20,40]:
        e=Q(ppm,10**6)
        gap=min(a/(1+e)-b/(1-e) for a,b in pairs)
        assert gap>0
        print('Twin ratio gap at mismatch',ppm,'ppm >',floor(gap),'/ 10^9')
        if ppm==20:
            # Relative change of (1-q)/q is at most delta / ((q-delta)*(1-q)).
            delta=Q(5,10**7)
            err=delta/min((q-delta)*(1-q) for q in (Q(6,100),Q(75,100)))
            largest=max(y for x,y in twin)/(1-e)
            shift=largest*2*err/(1-err)
            assert 2*shift<gap and shift<Q(35,10**6)
            print('Twin raw survival errors of 5e-7 on [0.06,0.75] move ratio < 35e-6')
    return bounds,bands,twin

def main():
    data=[run(beta) for beta in BIAS]
    ref=[run(beta,rate=0) for beta in BIAS]
    print('Coordinate calculation in proper time. Columns use model units.')
    print('beta start_time duration chi_start chi_end B3_start B3_end')
    for x in data:
        print('% .8f %.12f %.12f %.12f %.12f %.12f %.12f'%
              (x.beta,x.ta,x.dt,x.ca,x.cb,x.a.bz,x.b.bz))
    print('beta surviving_q mass_written C_end daughter_C radiation_work_in_window')
    for x in data:
        print('% .8f %.11f %.11f %.11f %.11f %.11f'%
              (x.beta,x.q,x.b.mass,x.b.C,x.yb[23],x.yb[25]-x.ya[25]))
    print('beta t=1/2 w_capture w_clear P3_capture P3_clear rho_capture rho_clear')
    for x,m in zip(data,ref):
        print('% .8f %.10f %.10f %.10f %.10f %.10f %.10f'%
              (x.beta,x.f.w,m.f.w,x.f.P[2],m.f.P[2],x.f.rho,m.f.rho))
        assert x.ca==m.ca and x.f.w>m.f.w and x.f.P[2]<m.f.P[2] and x.f.rho>m.f.rho
    def bounds(name,values):
        vals=list(values)
        print('%s [%.10g, %.10g]'%(name,min(vals),max(vals)))
    bounds('phase gap between adjacent full windows',(x.ca-y.cb for x,y in zip(data,data[1:])))
    bounds('survival gap',(y.q-x.q for x,y in zip(data,data[1:])))
    bounds('record mass gap',(x.b.mass-y.b.mass for x,y in zip(data,data[1:])))
    bounds('later normalized frequency change',(x.f.w-m.f.w for x,m in zip(data,ref)))
    bounds('later total axial pressure drop in percent',
           (100*(1-x.f.P[2]/m.f.P[2]) for x,m in zip(data,ref)))
    bounds('later total comoving work change',
           (x.yf[24]+x.yf[25]-m.yf[24]-m.yf[25] for x,m in zip(data,ref)))
    for x in data+ref:
        # Matter conservation, scalar constraint and symmetry checked at all nodes.
        assert max(x.worst)<1e-11
    # A separate integrator checks capture event handling and residue.
    for i in [0,2,5]:
        r=run(BIAS[i],method='RK45')
        x=data[i]
        assert max(abs(r.yf-x.yf))<1e-10
        assert abs(x.q-r.q)<1e-9 and abs(x.ca-r.ca)<1e-11 and abs(x.cb-r.cb)<1e-11
    print('Sampled constraints, momenta, off-diagonal stress, gas and radiation work, C: <1e-11')
    print('RK45 control for three biases versus DOP853 final states: <1e-10')
    # No twist removes the sign. No unequal initial transverse expansion also does.
    for kwargs in (dict(k=0),dict(s=0.)):
        x,y=[run(j,**kwargs) for j in (-1,1)]
        assert max(abs(x.q-y.q),abs(x.cb-y.cb),abs(x.f.w-y.f.w))<1e-10
    print('No-twist and equal-expansion sign controls checked')
    boxes,bands,twin=certify()
    for x,(box,_),(lo,hi) in zip(data,boxes,bands):
        assert float(lo)<x.ca<x.cb<float(hi)
        assert float(box[0])<DY/x.dt<float(box[1])
    print('Proper-time solver lies inside all six analytic window bounds')
    print('Twin proper-time evolution. Per case the rate is deliberately different.')
    print('beta rate q1 q2 measured_ratio analytic_lower analytic_upper')
    for j,(beta,interval) in enumerate(zip(BIAS,twin)):
        lam=(200000,2e6,1e5,300000,4e5,1e6)[j]
        sol=run(beta,rate=lam,twin=True)
        r1,r2=sol.yf[27:29]
        assert np.array_equal(sol.yf[27:29],sol.yb[27:29])
        assert all(.06<q<.75 for q in (1/(1+r1),1/(1+r2)))
        assert float(interval[0])<r1/r2<float(interval[1])
        print('% .8f %d %.9f %.9f %.9f %.9f %.9f'%
              (beta,lam,1/(1+r1),1/(1+r2),r1/r2,*interval))
if __name__=='__main__':main()

