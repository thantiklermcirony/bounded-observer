"""Autonomous record, finite chain. One tagged bond advances a charge around a loop.
After the exact two-channel reduction the hopping phase is absorbed on the right.
Crank-Nicolson, reflecting ends. Units gamma = 1, J = 1/2, hbar = 1.
"""
from math import exp, sin, pi, sqrt

def mark(q,t,J=.5):
    gap=q*q-1
    w=sqrt(J*J+(gap/2)**2)
    return (J*sin(w*t)/w)**2

def chain(q,dt=.125,size=180,cut=80,stop=120):
    j=.5
    off=-j
    z=[exp(-((a-30)/12)**2)*(1j)**a if a<cut else 0j for a in range(size)]
    norm=lambda u:sum(abs(v)**2 for v in u)
    z=[v/sqrt(norm(z)) for v in z]
    diag=[2*j+(q*q-1)*(a>=cut) for a in range(size)]
    def energy(y):
        return (sum(d*abs(v)**2 for d,v in zip(diag,y))+
                2*off*sum((v.conjugate()*w).real for v,w in zip(y,y[1:])))
    e0=energy(z)
    assert abs(e0-1)<1e-12
    # LU of I + i H dt/2. Advance via 2 (I+i H dt/2)^(-1) - I.
    h=dt*.5j*off
    inv=[]
    for d in diag:
        inv.append(1/(1+dt*.5j*d-(h*h*inv[-1] if inv else 0)))
    readings={}
    peak=0
    for step in range(1,round(stop/dt)+1):
        y=[inv[0]*z[0]]
        for a in range(1,size):
            y.append(inv[a]*(z[a]-h*y[a-1]))
        for a in range(size-2,-1,-1):
            y[a]-=inv[a]*h*y[a+1]
        z=[2*b-a for a,b in zip(z,y)]
        mass=norm(z[cut:])
        peak=max(mass,peak)
        if step*dt in [25,50,75,100,120]:
            readings[int(step*dt)]=mass
            assert abs(norm(z)-1)<2e-11 and abs(energy(z)-e0)<2e-11
    return readings,peak

if __name__=='__main__':
    print("Two sites. q, maximum, probability at pi")
    for q in (1,-5,7,-11,13):
        print("%d %.9f %.9f"%(q,1/(1+(q*q-1)**2),mark(q,pi)))
    print("180 sites. q, dt, right-side record at t=25 50 75 100 120, peak through t=120")
    for q in (1,-5,7):
        for dt in (.125,.0625,.03125):
            r,b=chain(q,dt)
            print("%d %.5f"%(q,dt),*(("%.9f"%x) for x in (*r.values(),b)))
            if abs(q)==1:assert r[100]>.9999
            else:assert b<=1/(q*q-1) and r[100]<.0001
