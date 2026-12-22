"""Integer interval replay of light_e.py. See Exact.md."""
import numpy as np
from fixed import Q,S,fmt,raw,box,pi,choose,big,small,trig,step,root,join

def grid(left,right,n):
    return left+(right-left)*box(np.arange(n+1,dtype=np.int64))/n

def cells(a,b,c,n1,n2):
    return join(grid(box(a),box(b),n1)[:-1],grid(box(b),box(c),n2))

def interval(m,n=1):
    G=box(Q(".135") if m==Q(".5") else Q(".095"))
    m=box(m)
    beta=1/m**2
    t0=cells(0,Q(".05"),Q(".25"),250*n,100*n)
    ts=join(t0[:-1],Q(".5")-t0[::-1])
    assert np.array_equal(ts.l,ts.h) and np.all(ts.l[1:]>ts.l[:-1])
    t1=ts[:-1,None]
    t2=ts[1:,None]
    r=cells(0,Q(".9"),1,300*n,250*n)
    assert np.array_equal(r.l,r.h) and np.all(r.l[1:]>r.l[:-1])
    l,u=r[:-1],r[1:]
    def taper(t):return step(20*t)*step(20*(Q(".5")-t))/Q(".45")
    wl,wh=taper(t1),taper(t2)
    nl,nh=small(wl,wh),big(wl,wh)
    rl,rh=step(10*(1-u)),step(10*(1-l))
    norml=4*pi/3*(rl@(u**3-l**3))
    normh=4*pi/3*(rh@(u**3-l**3))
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
    vh=27*m*m*(bessel(zmin)+zmin**4/737280+m*m/128+(Q(".5625")*m*m)**2/192)
    first=t.h<3*S//4
    before=choose(first,u2,u2-1)
    after=Q(".5")-choose(first,t,t-1)
    # Delay integrated from current event to the end of its own window.
    same=Q(".625")*after**2/2
    # Source in second window from a first-window event.
    far=Q(".625")*(Q(".625")-Q(".5")*t)
    far=choose(first,small(Q(".3125"),far),0)
    # E = advanced g_i*u_j. Off-diagonal early u_2 and diagonal u_1.
    e=Q(".134")*G
    K=choose(first,Q(".134")+beta*Q(".5475"),Q(".134")+beta*Q(".09125"))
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
    Z=before**2/2+choose(first,0,Q(".5")*u2-Q(".125"))
    U=1/(1-Z*(beta+Q("1.23")*Z)*G**2)
    M=Q("1.23")*Z*G*U
    ph=1+Z*G*M
    pl=2-U
    # same probe has at most one short forcing window and the early spill
    spillmax=spill_hi.max()
    ch=U*Q("1.23")*(before**2*G/2+choose(first,0,(Q(".5")*u2-Q(".125"))*spillmax))
    # In its own window the direct massive cone has nonnegative source.
    cl=-U*((m*m*before**4/24)*G+choose(first,0,Q("1.23")*(Q(".5")*u2-Q(".125"))*spillmax))
    kh=U*Q("1.23")*(before**2*spillmax/2)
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
    k=box(np.arange(1,modes+1,dtype=np.int64)[:,None])*pi/3
    # Scale template, projections, and residual together for finer rounding.
    gain=8
    def anti(r):
        s,c=trig(k*r)
        return (s*gain/k-r*gain*c)/k
    P=root(8*pi/3)*(anti(u)-anti(l)).T
    vol=4*pi*(u**3-l**3)/3
    low=up=box(0)
    gap=np.zeros(len(v.l),dtype=np.int64)
    j=len(gap)//2-1
    assert v.l[j]==v.h[j]==S//2
    gap[j]=S//2
    gap=raw(gap)
    ones=box(np.ones(modes,dtype=np.int64))
    print('Mass',m)
    for i,(a,b) in enumerate(boxes):
        omega=2*root((k/2)**2+box(m if i!=2 else 0)**2/4)
        assert max(int(abs(a).max()),int(abs(b).max()))<=S
        z=raw((a+b)//2)
        e=big(z-raw(a),raw(b)-z)
        assert np.all(a<=b)
        f=z@P
        norm2=(gain*z)**2@vol
        err=(dt*root((gain*e)**2@vol)).cumulative()
        tail=(dt*root(norm2-(f**2@ones))).cumulative()
        s,c=trig(omega*mid)
        scale=2*trig(Q(".5")*omega*dt)[0]/omega
        re=(scale.T*c.T*f).cumulative()
        im=(scale.T*s.T*f).cumulative()
        cumul=root((re**2+im**2)@ones)
        cumul,tail,err=cumul/gain,tail/gain,err/gain
        L=big(cumul[-1]-err[-1],0)**2/2
        H=(root(cumul[-1]**2+tail[-1]**2)+err[-1])**2/2
        print(i,'mode, tail, residual, energy',*(fmt(x) for x in [cumul[-1].h,tail[-1].h,err[-1].h,L.l,H.h]))
        delta=dt*root(norm2)/gain
        il=il+(dt+gap)@(Q(".5")*big(0,cumul-delta-err)**2)
        iu=iu+(dt+gap)@(Q(".5")*(root((cumul+delta)**2+tail**2)+err)**2)
        low=low+L
        up=up+H
    print('E',fmt(low.l),fmt(up.h),'I',fmt(il.l),fmt(iu.h))
    print('time bounds',fmt((il/up-Q(3,2)).l),fmt((iu/low-Q(3,2)).h))
    if m==Q(1,2):
        assert low.l>648000 and up.h<758000 and il.l>6960000 and iu.h<7920000
        margin=il-9*up
    else:
        assert m==Q(2,3)
        assert low.l>263000 and up.h<282000 and il.l>1750000 and iu.h<1950000
        margin=8*low-iu
    assert margin.l>160000
    print('Minimum absolute margin at least',fmt(margin.l))

if __name__=='__main__':
    enclose(Q(1,2))
    enclose(Q(2,3))
