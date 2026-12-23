"""Strict 16-step instrument. Leading-edge enclosures, quantum error budgets, and independent site updates."""
from flint import arb as A,ctx
import numpy as np
ctx.prec=160
one=A(1)
h=one/64
start=A(3)/20
qs=(1,0,-1,-2)
def sc(q,x):
    if q==0:return x,one
    if q==1:return x.sin(),x.cos()
    b=A(-q).sqrt()
    return (b*x).sinh()/b,(b*x).cosh()

def sites(q,v,blank=0,noise=False,amp=1.):
    # one full ring, a twisted seam far from site 0
    i=np.arange(-32,32)
    # a flat interval of radius blank at the receiver
    phi=amp*np.maximum(0,i-blank)/64.
    twist=amp*(32-blank)/64.
    x=np.full(64,.15)
    p=np.full(64,float(v))
    l=np.zeros(64)
    if noise:
        o=abs(i)>16
        rng=np.random.default_rng(2222)
        phi[o]=rng.uniform(-.5,.5,sum(o))
        p[o]=rng.uniform(-.5,.5,sum(o))
    def coeff(x):
        xx=np.where(x<.1,.1+.05*np.tanh(20*(x-.1)),np.where(x>1.55,1.55+.05*np.tanh(20*(x-1.55)),x))
        g=np.where((x>=.1)&(x<=1.55),1.,1-np.tanh(20*(x-np.clip(x,.1,1.55)))**2)
        if q==-2 or q==-1:
            z=np.sqrt(-q)
            return np.sinh(z*xx)/z,g*np.cosh(z*xx)
        elif q==1:return np.sin(xx),g*np.cos(xx)
        else:return xx,g
    arr=[]
    for n in range(17):
        t=1+n/64.
        c=.5 if n==0 or n==16 else 1.
        A0,G=coeff(x)
        dif=np.roll(phi,-1)-phi
        dif[-1]+=twist
        ff=np.sin(dif)*A0*np.roll(A0,-1)
        wr=1-np.cos(dif)
        arr.append((x[32],phi[32]))
        p-=c*64*t*(2*x-np.roll(x,1)-np.roll(x,-1)+G*(np.roll(A0,-1)*wr+np.roll(A0,1)*np.roll(wr,1)))
        l-=c*64*t*(np.roll(ff,1)-ff)
        if n<16:
            r=1/(64*t+.5)
            x+=.5*r*p
            a,g=coeff(x)
            phi+=r*l/a**2
            p+=r*l**2*g/a**3
            x+=.5*r*p
    return np.array(arr)

# Exact unsquared front recurrence. Track the moving point's defect relative
# to its undisturbed neighbour to avoid subtracting two large intervals.
def front(q,v,z,depth=15,amplitude=one,raw=False):
    u=start
    lag=A(0)
    angle=h
    W=amplitude**2
    trace=[]
    gain=[A(1),A(1),A(8),A(2)]
    top=A(8)
    for n in range(depth+1):
        t=1+n*h
        b=z*t/h*(one/2 if n==0 else one)
        r=z*h/(t+h/2)
        s,c=sc(q,u)
        a,k=sc(q,u-W*lag)
        assert u>A(".14") and u<A("1.54") and u-W*lag>A(".14") and u-W*lag<A("1.54")
        assert abs(W*lag)<A(".001") and abs(amplitude*angle)<A(".025")
        yy=W*angle**2
        dp=b*(lag+c*a*angle**2/2*(one-yy/12).union(one))
        L=b*s*a*angle*(one-yy/6).union(one)
        # Bound the tangent map for every interior, one-sided and final site.
        # Each input is covered by free OR moving-neighbour intervals.
        aM=a.union(s)
        kM=k.union(c)
        theta=(amplitude*angle).union(-amplitude*angle).union(A(0))
        X,Y,P0,L0=gain
        bp=P0+2*b*((2+(abs(q*s*aM)+abs(c*kM))*2*(theta/2).sin()**2)*X+2*abs(c*aM*theta.sin())*Y)
        bl=L0+2*b*((abs(c*aM)+abs(s*kM))*abs(theta.sin())*X+2*abs(s*aM)*Y)
        PP=v.union(v-W*dp)
        wm=u+r*PP/2
        lm=abs(amplitude*L)
        assert abs(PP)<7 and lm<A("1.2"), (q,n,lm)
        assert wm>A(".14") and wm<A("1.54")
        aa,bb=sc(q,wm)
        bw=X+r*bp/2
        bj=bp+r*(lm**2*(abs(q)/aa**2+3*bb**2/aa**4)*bw+2*lm*abs(bb)*bl/aa**3)
        bf=Y+r*(bl/aa**2+2*lm*abs(bb)*bw/aa**3)
        bu=bw+r*bj/2
        for w in (bp,bl,bw,bj,bf,bu):
            if w.abs_upper()>top:top=w.abs_upper()
        gain=[w.abs_upper() for w in (bu,bf,bj,bl)]
        w=u+r*(v-W*dp)/2
        a1,c1=sc(q,w)
        assert abs(v-W*dp+r*W*L**2*c1/a1**3)<7
        lag=r*dp-r**2*L**2*c1/(2*a1**3)
        angle=r*L/a1**2
        if n:
            # D and angle in micro units. Ratios retain the common amplitude.
            dx=10**6*z*W*lag
            dy=10**6*z*amplitude*angle
            assert dx>A(".5") and dx<30 and dy>50 and dy<7000,(n,dx.lower(),dx.upper(),dy.lower(),dy.upper())
            rho=lag/(z*angle**2)
            tr=rho*(one+A(0,".0005")/dx)/(one+A(0,".02")/dy)**2
            trace.append((dx,dy) if raw else tr)
        u+=r*v
        assert u<A("1.54") and u-W*lag>A(".14") and u-W*lag<A("1.54")
    return trace,top
def certify(cells):
    z=one.union(1+one/2**136)
    box={}
    maxgain=A(8)
    for q in qs:
        for i in range(cells):
            v=A("5.94")+A(".12")*(A(2*i+1,1))/(2*cells)
            tr,g=front(q,v,z,15,A('.7').union(A('1.3')))
            if g>maxgain:maxgain=g
            if i==0:box[q]=tr
            else:box[q]=[x.union(y) for x,y in zip(box[q],tr)]
    return box,maxgain

def budgets():
    M=2**520
    sig=one*10**14/(2**260)
    delta=one/2**136
    N=2**26
    G=A.pi()*10**6/64*(N-1)
    field=4160*2*M*10**20*A(60).sqrt()*sig**3
    phase=2*15*33*G*sig
    # 30 preparations, one local reversible output, and eight SWAPs.
    controls=39*2*A.pi()*delta
    m=N//8
    assert 8*(m-1)<N
    tails=[]
    for P,eps in ((64,A('.0005')),(16384,A('.02'))):
        t=A(N).sqrt()/(m*(A.pi()*eps/P).sin())**8
        tails.append(t)
    err=field+phase+controls
    total=15*(sum(tails)+err)**2+2*controls
    assert total<A('1e-15')
    assert 15*33*4*G+39*2*A.pi()<7*10**15
    print('Field norm %.6g, sensing %.6g, control %.6g'%(float(field),float(phase),float(controls)))
    print('Fourier tail amplitudes %.6g and %.6g. Joint probability bound %.6g'%(float(tails[0]),float(tails[1]),float(total)))
    print('Auxiliary positive actions < 7e15. 15 query pairs, 61 valid reports including silence, plus invalid.')
def demo():
    box,g=certify(128)
    assert g<10**14
    print('Max scaled spread bound %.7g (rounded). Endpoints checked OUTWARD.'%float(g))
    print('radius b: first measurable ratio for q=+1,0,-1,-2 including instrument errors')
    for i in range(15):
        segments=[]
        for q in qs:
            x=box[q][i]
            left=int(10000*float(x.lower()))-1
            right=int(10000*float(x.upper()))+2
            assert left<10000*x and 10000*x<right and left>0
            if segments:assert left-segments[-1][-1]>80
            segments.append((left,right))
        print('%2d'% (i+1), '  '.join('[%.4f, %.4f]'%(l/10000,r/10000) for l,r in segments))
    for q in qs:
        for v in (5.94,6.,6.06):
            flat=sites(q,v,16)
            for amp in (.7,1.,1.3):
                tr=front(q,A(str(v)),one,15,A(str(amp)),True)[0]
                for b,(x,y) in enumerate(tr,1):
                    hist=sites(q,v,b,amp=amp)
                    assert np.array_equal(hist[:b+1],flat[:b+1])
                    assert np.array_equal(hist,sites(q,v,b,True,amp))
                    n=b+1
                    ratio=sum(64.5/(64.5+k) for k in range(n))
                    dx=1e6*(hist[0,0]+ratio*(hist[1,0]-hist[0,0])-hist[n,0])
                    dy=1e6*hist[n,1]
                    assert x+A(0,'3e-8')>0
                    assert (x+A(0,'3e-8')).contains(A(dx)) and (y+A(0,'3e-8')).contains(A(dy))
                    assert box[q][b-1].contains(A(dx*1e6/dy**2))
    print('540 full ring checks. Early means match silence. Exterior changes beyond 16 give identical traces.')
    def signal(q,amp):
        return front(q,A(6),one,1,A(str(amp)),True)[0][0][0]
    target=signal(1,1)
    low,high=signal(-2,.96),signal(-2,1)
    assert low<target and target<high
    print('Radial counterfeit at b=1. q=+1 %.6f bracketed by q=-2 %.6f..%.6f for multipliers 0.96..1 (midpoints).'%(float(target),float(low),float(high)))
    budgets()
demo()
