"""Einstein dust + two null streams + four signed gates in one periodic space.
8 pi G = c = 1. Independent variable is the material proper time.
Run directly. No files, data feeds or random seeds are needed.
"""
from math import pi,exp,log,sqrt,comb
from functools import lru_cache
import numpy as np

period=5.
A,B=0.,.5
src=-.3
sw=.08
bw=.11
power=7
norm=(2*power+1)*comb(2*power,power)/(2*4**power)

def bump(t,width):
    y=((t+period/2)%period-period/2)/width
    return np.maximum(1.-y*y,0.)**power*norm/width

def station(t):
    # Uniform coupling on the controlling station's support, smooth turn-off
    # outside. The controlling density is a separate normalized bump.
    y=np.abs(((t+period/2)%period-period/2))/sw
    return np.where(y<1,1.,np.where(y>1.5,0.,np.cos(pi*(y-1))**2))

def evolve(n=500,end=2.64,Ubar=.05,md=.0075,E=.001,lamb=0.,zback=1.9,
           sign=1.,gain=pi/2,mode='full',stride=0,alpha=0.,offset=0.,rate=1.):
    dx=period/n
    z=np.arange(n)*dx-period/2
    h0=n//2
    h1=h0+int(round(.5/dx))
    assert abs(z[h1]-B)<1.e-9
    # Centered first derivative, periodic fourth order.
    def D(f):
        return (np.roll(f,2)-np.roll(f,-2)+8*(np.roll(f,-1)-np.roll(f,1)))/(12*dx)
    # Initial constraint via the zero-mean periodic primitive.
    def prim(f):
        fs=np.fft.rfft(f)
        wave=2*pi*np.arange(len(fs))/period
        assert abs(fs[0]/n)<1.e-8
        fs[0]=fs[-1]=0.
        fs[1:]/=(1j*wave[1:])
        return np.fft.irfft(fs,n=n)
    ba=bump(z,sw)
    bb=bump(z-B,sw)
    wa=station(z)
    wb=station(z-B)
    # Label sets are narrow and disjoint until the first return.
    plus0=bump(z-src,bw)
    minus0=bump(z-zback,bw)
    ma,mb=sum(plus0)*dx,sum(minus0)*dx
    # Exact discrete cancellation of the net radial momentum.
    ep,em=E/ma,E/mb
    J=ep*plus0-em*minus0
    Q=ep*plus0+em*minus0
    # a,H,r,U,V, Z+ - z,Z- - z, forward phase,B memory,return phase,A memory
    s=np.zeros((11,n))
    s[0]=s[2]=1.
    # Use the same integration constant in the momentum primitive.
    target=2*Ubar+(4./3)*alpha*Ubar**3+prim(J)
    s[3]=Ubar
    for _ in range(8):
        s[3]-=(2*s[3]+4*alpha*s[3]**3/3-target)/(2+4*alpha*s[3]**2)
    def gravity(r,U,V):
        x=(U*U-V*V)/r**2
        m=x+alpha*x**2-lamb/3
        den=1+2*alpha*x
        if np.min(den)<=0:raise ValueError('Mass derivative lost positivity')
        h=.5/den
        hp=-alpha/den**2
        f=3*m*h-x
        fx=.5+3*m*hp
        return x,h,hp,f,fx
    x,h,hp,f,fx=gravity(s[2],s[3],s[4])
    s[1]=(h*(md+Q)-f)/s[3]
    assert min(s[3])>0
    def fields(s):
        a,H,r,U,V,dp,dm=s[:7]
        wp=(1+D(dp))/a
        wm=(1+D(dm))/a
        fp=bump(z+dp-src,bw)
        fm=bump(z+dm-zback,bw)
        pp=(wp/r)**2*ep*fp
        pm=(wm/r)**2*em*fm
        return md/(a*r*r),pp+pm,pp-pm,wp,wm,fp,fm
    def rhs(s,t):
        a,H,r,U,V,dp,dm,right,mem,left,answer=s
        dust,Q,J,wp,wm,fp,fm=fields(s)
        x,h,hp,f,fx=gravity(r,U,V)
        p=np.empty_like(s)
        p[0]=a*H
        mixed=-2*h*hp*((dust+Q)*Q-J**2)
        p[1]=-f+2*(x+f)*fx-2*h*fx*dust-H**2+(0 if mode=='omit_mixed' else mixed)
        p[2]=U
        p[3]=-r*(f+h*(0 if mode=='omit_pressure' else Q))
        p[4]=r*h*J
        p[5]=-wp
        p[6]=wm
        p[7]=(-D(right)+gain*ba*sign)/a
        # The clock coordinate is exactly offset + rate*t on the transparent branch.
        phase=(abs(offset+rate*t-.81)-.27)/.09
        gate=1. if phase<=0 else (0. if phase>=1 else np.cos(.5*pi*phase)**4*(1+2*np.sin(.5*pi*phase)**2))
        p[8]=gate*gain*wb*fp*wp*np.sin(right)
        p[9]=(D(left)+gain*bb*np.sin(mem))/a
        p[10]=gain*wa*fm*wm*np.sin(left)
        return p
    def defects(s):
        a,H,r,U,V=s[:5]
        dust,Q,J,*rest=fields(s)
        e=D(r)/a-V
        x,h,hp,f,fx=gravity(r,U,V)
        c=D(U)/a-H*V-r*h*J
        b=D(V)/a-H*U-r*(f-h*(dust+Q))
        return np.array([np.max(abs(f)) for f in (e,c,b)])
    steps=int(np.ceil(end/(.44*dx)))
    dt=end/steps
    worst=defects(s)
    mina=minr=minw=1.
    events=[None]*4
    # Root of B(t,z)-B_0 at fixed material worldline, for each central ray.
    def errs(s):
        return np.array([A+s[5,h0]-src,B+s[5,h1]-src,
                         zback-B-s[6,h1],zback-A-s[6,h0]])
    prev=errs(s)
    timeline=[]
    for i in range(steps):
        k1=rhs(s,i*dt)
        k2=rhs(s+.5*dt*k1,(i+.5)*dt)
        k3=rhs(s+.5*dt*k2,(i+.5)*dt)
        k4=rhs(s+dt*k3,(i+1)*dt)
        s+=dt/6*(k1+2*k2+2*k3+k4)
        values=errs(s)
        for j in range(4):
            if values[j]<=0 and events[j] is None:
                events[j]=dt*(i+prev[j]/(prev[j]-values[j]))
        prev=values
        if i%5==0 or i+1==steps:
            worst=np.maximum(worst,defects(s))
            mina=min(mina,min(s[0]))
            minr=min(minr,min(s[2]))
            minw=min(minw,min(fields(s)[3]),min(fields(s)[4]))
            assert mina>.8 and minr>.8 and minw>.3
        if stride and ((i+1)%stride==0 or i+1==steps):
            P=fields(s)
            timeline.append(((i+1)*dt,s[8,h1],s[10,h0],s[0,h0],s[2,h0],P[1][h0],P[1][h1]))
    return dict(s=s,events=np.array([np.nan if q is None else q for q in events]),defects=worst,
                mins=(mina,minr,minw),angles=s[[8,10],[h1,h0]],trace=np.array(timeline))

def report(label,w):
    vals=[*w["events"],*np.sin(w["angles"]),*w["defects"]]
    print(label,' '.join('%.7f'%x for x in vals[:6]),' '.join('%.2e'%x for x in vals[6:]))

if __name__=="__main__":
    print('N, law   launch  receive  relay  return   signB   signA   worst constraints E C D')
    ready={}
    for law in (0,50):
        for n in (250,500,1000):
            y=evolve(n=n,alpha=law,stride=75 if n==500 else 0)
            report('%4d %2d'%(n,law),y)
            if n>250:
                assert max(y['defects'])<max(old['defects'])/6
                assert max(abs(y['events']-old['events']))<.00006
            old=y
            if n==500:ready[law]=y
        assert max(y['defects'])<2.e-6
        assert max(abs(y['angles']-pi/2))<1.e-6
    direct=ready[0]
    print('Sampled minima a, r, label frequency',' '.join('%.6f'%x for x in direct['mins']))
    for label,kws in [
       ('negative',dict(sign=-1)),('early',dict(zback=.95)),('overlap',dict(zback=1.25)),
       ('clock offset',dict(offset=.8)),('clock cost',dict(rate=1.5,md=.006+.0015*1.5**2)),
       ('gate off',dict(gain=0)),('Lambda',dict(lamb=.01)),('brighter',dict(E=.003)),
       ('no pressure',dict(mode='omit_pressure')),('no mixed',dict(mode='omit_mixed',alpha=50,n=1000))]:
        w=evolve(**kws)
        report(label,w)
        if label in ('negative','clock offset','gate off'):
            assert np.array_equal(w['s'][:7],direct['s'][:7])
        if label=='negative':assert np.max(abs(w['s'][7:]+direct['s'][7:]))<1.e-12
        if label in ('clock offset','gate off'):assert max(abs(w['angles']))<1.e-6
        if label=='overlap':assert 0.4<w['angles'][1]<.8
        if label=='early':assert abs(w['angles'][1])<1.e-6
        if label=='no pressure':assert max(w['defects'])>.01
        if label=='no mixed':assert w['defects'][2]>4.e-5
    print('Proper time, B angle, A return angle, A longitudinal and transverse scales, Q at A and B')
    for row in direct['trace']:print(' '.join('%.7f'%v for v in row))
    print('Both signs, clock, overlap, failed-law controls and refinement passed.')
