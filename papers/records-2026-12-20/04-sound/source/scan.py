"""Frozen acoustic diagnostics on the earlier simulated star. G=c=g=K=1.
Evaluate the formal continuum principal symbol, not a finite-grid spectrum.
"""
import csv
import math
import numpy as np
from star_motion import equilibrium,initial_kick,step


def acoustic(n,u,g,eta):
    z=n/(1+2*n)
    c=2*z
    t=-eta*u*(c*(1-z)*u*u/g+3*z*g)
    d=c*(eta*(1+2*z)*u*u-1)
    disc=t*t-4*d
    gap=np.sqrt(np.maximum(0.,disc))
    return t,d,disc,(t-gap)/2,(t+gap)/2


def fields(y,b):
    R,U,G,M=y
    V=4*np.pi/3*np.diff(R**3,prepend=0.)
    n=b*(G+np.r_[1.,G[:-1]])/(2*V)
    a=b*(1+2*n)/2
    p=(a[1:]*n[:-1]**2+a[:-1]*n[1:]**2)/(a[:-1]+a[1:])
    return np.sqrt(p),U[:-1],G[:-1]


def scan(J,eta,flags):
    y,b=equilibrium(J)
    y=initial_kick(y,b)
    nt=math.ceil(.2*5*J/y[0,-1])
    dt=.2/nt
    records=[]
    peak=-1
    turning=0
    stats=np.zeros(3,dtype=int)
    first_bad=None
    before=None
    lowest=np.inf
    for i in range(8*nt+1):
        n,u,g=fields(y,b)
        t,d,disc,l,r=acoustic(n,u,g,eta)
        assert np.isfinite(disc).all() and min(n)>0
        fast=np.maximum(abs(l),abs(r))
        fast[disc<0]=0
        stats+=np.array([np.count_nonzero(disc<0),np.count_nonzero(fast>1),
                         np.count_nonzero((disc>=0)&(d>=0))])
        if first_bad is None and max(stats)>0:
            first_bad=i*dt
        for k in np.flatnonzero((disc<0)|(fast>1)|(d>=0)):
            flags.append(dict(J=J,eta=eta,t=i*dt,label=(k+1)/J,n=n[k],U=u[k],Gamma=g[k],
                              left=l[k] if disc[k]>=0 else None,right=r[k] if disc[k]>=0 else None,
                              drift=t[k],det=d[k],disc=disc[k]))
        j=np.argmax(fast)
        if fast[j]>peak:
            peak=fast[j]
            where=i*dt,(j+1)/J
        turning+=int(np.count_nonzero(u>0))
        lowest=min(lowest,min(disc))
        if i==6*nt: before=(peak,stats.copy(),lowest)
        if i in (0,2*nt,6*nt,8*nt):
            selected=[J//4-1,J//2-1,3*J//4-1]
            for j in selected:
                records.append(dict(J=J,eta=eta,t=i*dt,label=(j+1)/J,n=n[j],U=u[j],Gamma=g[j],
                                    left=l[j],right=r[j],drift=t[j],det=d[j],disc=disc[j]))
        if i<8*nt:
            y=step(y,b,dt,eta=eta)
    print(f"J={J} eta={eta} probes={(J-1)*(8*nt+1)} peak={peak:.10f} at {where}, outward samples={turning}, min discriminant={lowest:.7g}")
    print('  nonreal, outside cone, same sign',stats,'first flag',first_bad,'through t=1.2',before)
    if eta==0: assert max(stats)==0
    return records


def off_track():
    for n,u,g,e in [(.20,-.08,.9,0.),(.20,-.08,.9,8.),(.20,.01,.95,300.),(.001,.08,.95,300.)]:
        t,d,disc,l,r=acoustic(n,u,g,e)
        print(f"n={n} U={u} Gamma={g} eta={e} trace={t:.10g} det={d:.10g} disc={disc:.10g}",
              (f"speeds={l:.11g} {r:.11g}" if disc>0 else 'no real speeds'))
        if e==8: assert -1<l<0<r<1 and t>.2
        if e==300 and n==.20: assert l < -1
        if e==300 and n==.001: assert disc<0


if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable assertions")
    off_track()
    out=[]
    flags=[]
    for J in (64,128,256):
        for eta in (0.,300.):
            out+=scan(J,eta,flags)
    with open('flags.csv','w',newline='') as f:
        w=csv.DictWriter(f,list(out[0]))
        w.writeheader()
        w.writerows(flags)
    with open('scans.csv','w',newline='') as f:
        w=csv.DictWriter(f, list(out[0]))
        w.writeheader()
        w.writerows(out)
    print("Scan finished. Flagged states are reported, no general causality guarantee.")
