"""Enclose residual energy in a unit radial support from boxed sources."""
import numpy as np
from envelope import B,box,exact,pi,choose,big,small,trig,step,root,join
def grid(left,right,n):
    return left+(right-left)*exact(np.arange(n+1))/n
def cells(a,b,c,n1,n2):
    return join(grid(box(a),box(b),n1)[:-1],grid(box(b),box(c),n2))
def interval(m,n=1):
    G=box(.135 if m==.5 else .095)
    m=box(m)
    beta=1/m**2
    t0=cells(0,.05,.25,160*n,96*n)
    ts=join(t0[:-1],.5-t0[::-1])
    t1=ts[:-1,None]
    t2=ts[1:,None]
    r=cells(0,.9,1,240*n,180*n)
    l,u=r[:-1],r[1:]
    def taper(t):return step(20*t)*step(20*(.5-t))/.45
    wl,wh=taper(t1),taper(t2)
    nl,nh=small(wl,wh),big(wl,wh)
    rl,rh=step(10*(1-u)),step(10*(1-l))
    norml=4*pi/3*(rl@(u**3-l**3))-1.e-10
    normh=4*pi/3*(rh@(u**3-l**3))+1.e-10
    f0=nl*rl/normh
    f1=nh*rh/norml
    Tstart=join(t1,t1+1)
    Tend=join(t2,t2+1)
    f0,f1=join(f0,f0),join(f1,f1)
    t,u2=Tstart,Tend
    def bessel(z):
        return 1-z/8+z*z/192-z**3/9216
    zmax=m*m*((3-t)**2-l*l)
    zmin=m*m*((3-u2)**2-u*u)
    vl=27*m*m*bessel(zmax)
    vh=27*m*m*(bessel(zmin)+zmin**4/737280+m*m/128+(.5625*m*m)**2/192)
    first=t.h<.75
    before=choose(first,u2,u2-1)
    after=.5-choose(first,t,t-1)
    # Delay integrated from current event to the end of its own window.
    same=.625*after**2/2
    # Source in second window from a first-window event.
    far=.625*(.625-.5*t)
    far=choose(first,small(.3125,far),0)
    # E = advanced g_i*u_j. Off-diagonal early u_2 and diagonal u_1.
    emain=choose(first,.134,.134)
    e=emain*G
    K=choose(first,.134+beta*.5475,.134+beta*.09125)
    D=vl-G*K
    gsum=f1/D
    err=e*gsum
    lo=(f0-err)/vh
    hi=(f1+err+beta*same*gsum**2)/vl
    # Main component known nonnegative. Early spill only.
    lo=big(0,lo)
    spill_lo=choose(first,-err/vl,0)
    spill_hi=choose(first,(err+beta*far*gsum**2)/vl,0)
    # Earlier energy estimates including propagation over the gap.
    Z=before**2/2+choose(first,0,.5*u2-.125)
    U=1/(1-Z*(beta+1.23*Z)*G**2)
    M=1.23*Z*G*U
    ph=1+Z*G*M
    pl=2-U
    # same probe has at most one short forcing window and the early spill
    spillmax=spill_hi.max()
    ch=U*1.23*(before**2*G/2+choose(first,0,(.5*u2-.125)*spillmax))
    # In its own window the direct massive cone has nonnegative source.
    cl=-U*((m*m*before**4/24)*G+choose(first,0,1.23*(.5*u2-.125)*spillmax))
    kh=U*1.23*(before**2*spillmax/2)
    A,B=lo*pl,hi*ph
    ac=choose(first,A,0)
    bc=choose(first,B,0)
    ad=choose(first,spill_lo*ph,A)
    bd=choose(first,spill_hi*ph,B)
    # J = g dot chi - beta times sum of squares times psi
    ja=hi*cl-spill_hi*kh-beta*(hi**2+spill_hi**2)*ph
    jb=hi*ch+spill_hi*kh-beta*lo**2*pl
    boxes=[(ac.l,bc.h),(ad.l,bd.h),(ja.l,jb.h)]
    vol=4*pi*(u**3-l**3)/3
    dt=(Tend-Tstart).ravel()
    il=dt@((beta/2*A**2-B*ch-spill_hi*ph*kh)@vol)
    iu=dt@((beta/2*(B**2+(spill_hi*ph)**2)-B*cl+spill_hi*ph*kh)@vol)
    return Tstart.ravel(),Tend.ravel(),l,u,boxes,il,iu
def enclose(m,n=1,modes=52):
    t,v,l,u,boxes,il,iu=interval(m,n)
    dt,mid=v-t,(t+v)/2
    k=exact(np.arange(1,modes+1)[:,None])*pi/3
    def anti(r):
        s,c=trig(k*r)
        return (s-k*r*c)/(k*k)
    P=root(8*pi/3)*(anti(u)-anti(l)).T
    vol=4*pi*(u**3-l**3)/3
    low=up=box(0)
    gap=exact(np.where((v.l<.51)&(v.h>.5-1.e-12),.5,0.))
    assert gap.l.sum()==.5 and np.allclose(dt.l.sum(),1.)
    print('Mass %.6f'%m)
    for i,(a,b) in enumerate(boxes):
        omega=root(k**2+box(m if i!=2 else 0.)**2)
        z=exact((a+b)/2)
        e=big(z-exact(a),exact(b)-z)
        assert np.all(a<=b)
        f=z@P
        norm2=z**2@vol
        err=(dt*root(e**2@vol)).cumulative()
        tail=(dt*root(norm2-(f**2@np.ones(modes)))).cumulative()
        s,c=trig(omega*mid)
        scale=2*trig(.5*omega*dt)[0]/omega
        re=(scale.T*c.T*f).cumulative()
        im=(scale.T*s.T*f).cumulative()
        cumul=root((re**2+im**2)@np.ones(modes))
        L=big(cumul[-1]-err[-1],0)**2/2
        H=(root(cumul[-1]**2+tail[-1]**2)+err[-1])**2/2
        print(i,'mode, tail, residual, energy',*(format(x,'.10f') for x in [cumul[-1].h,tail[-1].h,err[-1].h,L.l,H.h]))
        delta=dt*root(norm2)
        il=il+(dt+gap)@(.5*big(0.,cumul-delta-err)**2)
        iu=iu+(dt+gap)@(.5*(root((cumul+delta)**2+tail**2)+err)**2)
        low=low+L
        up=up+H
    print('E %.10f %.10f, I %.10f %.10f'%(low.l,up.h,il.l,iu.h))
    print('time bounds %.8f %.8f'%((il/up-1.5).l,(iu/low-1.5).h))
    if m==.5:
        assert low.l>.00648 and up.h<.00758 and il.l>.0696 and iu.h<.0792
    else:
        assert low.l>.00263 and up.h<.00282 and il.l>.0175 and iu.h<.0195
if __name__=='__main__':
    enclose(.5)
    enclose(2/3)
    print('Both joint envelopes passed. Bounds in Turning.md rounded outwards.')
