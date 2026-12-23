"""A front that changes under refinement, and a second measurement."""
from flint import arb as A,arb_series as B,ctx
ctx.prec=160
ctx.cap=2
one=A(1)
u0=A(3)/20
qs=(1,0,-1,-2)
def sc(q,x):
    if q==0:return x,x*0+1
    if q==1:return x.sin_cos()
    b=A(-q).sqrt()
    return (b*x).sinh()/b,(b*x).cosh()
def finite(q,N,k,v,amp,dual=False,budget=False,z=one):
    gain=[one,one,A(8),A(2)]
    h=one/N
    u=u0
    ratio=one
    d=B([0]) if dual else A(0)
    y=h*amp
    for n in range(N//4):
        t=1+n*h
        r=z*h/(t+h/2)
        m=z**2*t/(t+h/2)*(one/2 if n==0 else 1)
        beta=one/2+k*h/(t+h/2)
        s,c=sc(q,u)
        a,cn=sc(q,u-d)
        rd=m*(d+c*a*2*(y/2).sin()**2)
        rl=m*s*a*y.sin()
        if budget:
            assert abs(d)<A('.001') and abs(y)<A('.025')
            assert u-d>A('.14') and u-d<A('1.54') and u>A('.14') and u<A('1.54')
            b=m/r
            aM=a.union(s)
            kM=cn.union(c)
            theta=(y).union(-y).union(A(0))
            X,Y,P0,L0=gain
            bp=P0+2*b*((2+(abs(q*s*aM)+abs(c*kM))*2*(theta/2).sin()**2)*X+2*abs(c*aM*theta.sin())*Y)
            bl=L0+2*b*((abs(c*aM)+abs(s*kM))*abs(theta.sin())*X+2*abs(s*aM)*Y)
            PP=v.union(v-rd/r)
            wm=u+beta*r*PP
            lm=abs(rl/r)
            assert abs(PP)<7 and lm<A("1.2"), (q,n,lm)
            assert wm>A(".14") and wm<A("1.54")
            aa,bb=sc(q,wm)
            bw=X+beta*r*bp
            bj=bp+r*(lm**2*(abs(q)/aa**2+3*bb**2/aa**4)*bw+2*lm*abs(bb)*bl/aa**3)
            bf=Y+r*(bl/aa**2+2*lm*abs(bb)*bw/aa**3)
            bu=bw+(1-beta)*r*bj
            assert abs(PP+r*lm**2*bb/aa**3)<7
            for w in (bp,bl,bw,bj,bf,bu):
                assert w.abs_upper()<10**15
            gain=[w.abs_upper() for w in (bu,bf,bj,bl)]
        w=u+beta*(r*v-rd)
        s1,c1=sc(q,w)
        d=rd-(1-beta)*rl**2*c1/s1**3
        if n>=N//8 and not dual:
            assert abs(y)<A('.03')
            ratio*=m*s*a*(one-y**2/6).union(one)/s1**2
        y=rl/s1**2
        assert beta>0 and beta<1
        W=w[0] if dual else w
        assert W>A('.1') and W<A('1.55')
        u+=r*v
        du=d[0] if dual else d
        assert u-du>A('.1') and u-du<A('1.55')
        if n+1==N//8:first=y
    return d/y**2,ratio,first,y
def cover(q,cells,kk,N=64,L=0,H=5):
    out=None
    for i in range(cells):
        v=A("5.94")+A(".12")*A(2*i+1,1)/(2*cells)
        for j in range(kk):
            k=A(L)+(H-L)*A(2*j+1,1)/(2*kk)
            z=one.union(1+one/2**136)
            x,r,a,b=finite(q,N,k,v,A(".7").union(A("1.3")),budget=True,z=z)
            a*=z
            b*=z
            # Where both turns are measured on the same ray, divide
            # analytically before taking intervals, preserving dependencies.
            assert a>A('.0001') and b>A('.0001') and a<A('.008') and b<A('.008'), (a,b)
            r=r*(one+A(0,'2e-8')/b)/(one+A(0,'2e-8')/a)
            if out is None:out=r
            else:out=out.union(r)
    return out

def collision():
    R,_,_,Y=finite(-1,64,A(0),A(6),one)
    def val(k,a):
        return finite(0,64,k,A(6),B([a,one]),True)
    for j in range(32):
        k=4+A(2*j+1,1)/64
        assert val(k,A('.9'))[3][0]<Y<val(k,A('1.05'))[3][0]
        assert val(k,A('.9').union(A('1.05')))[3][1]>0
    for j in range(64):
        a=A('.9')+A('.15')*A(2*j+1,1)/128
        assert val(A(4),a)[0][0]<R<val(A(5),a)[0][0]
    print("Same two readings by continuity. Target final lag %.6f, turn %.6f in millionths."%(float(10**6*R*Y**2),float(10**6*Y)))

def asymptotic(q,v,k,cells=8192):
    X=(one*5/4).log()
    s0,c0=sc(q,u0)
    s,c=sc(q,u0+v*X)
    R=c0/(2*s0)
    for j in range(cells):
        x=X*A(2*j+1,1)/(2*cells)
        a,b=sc(q,u0+v*x)
        f=b/a
        R+=X/cells*(-x/2).exp()*((1+4*k)*f+v*(q+3*f*f))/4
    return R*(X/2).exp()*s**2, (-X/2).exp()*s0/(2*s)
def readout():
    M=2**520
    sig=one*10**15/(2**260)
    N=2**26
    G=A.pi()*10**6/16384*(N-1)
    field=4160*2*M*10**20*A(60).sqrt()*sig**3
    phase=4*G*sig
    controls=13*2*A.pi()/2**136
    tail=A(N).sqrt()/((N//8)*(A.pi()*A('.02')/16384).sin())**8
    total=(2*tail+field+phase+controls)**2
    assert total<A('4e-16')
    print("Two quantum meters. Scaled spreads < 1e15, norm error %.6g, joint failure below 4e-16 (evaluation %.6g)."%(float(field+phase+controls),float(total)))
def main():
    collision()
    ranges=[('.675','.715'),('.497','.546'),('.383','.441'),('.306','.366')]
    asym=[('.715','.724'),('.545','.547'),('.433','.438'),('.356','.362')]
    print('Two-station ratios, left finite with tolerances and right limiting:')
    for i,q in enumerate(qs):
        r=cover(q,32,4)
        assert r>A(ranges[i][0]) and r<A(ranges[i][1])
        for j in range(512):
            v=A("5.94")+A(".12")*A(2*j+1,1)/1024
            s1=sc(q,u0+v*(one*9/8).log())[0]
            s2=sc(q,u0+v*(one*5/4).log())[0]
            x=(9*one/10).sqrt()*s1/s2
            assert x>A(asym[i][0]) and x<A(asym[i][1]),x
        print("q=%2d"%q,ranges[i],asym[i])
    readout()
    print("Single-station score at v=6. N=64,256,1024,4096,16384, limiting enclosure:")
    lim={}
    for q in qs:
        l,Y=asymptotic(q,A(6),A(0))
        lim[q]=(l,Y)
        row=[finite(q,N,A(0),A(6),one)[0] for N in (64,256,1024,4096,16384)]
        print('q=%2d'%q,' '.join('%.6f'%float(x) for x in row),'%.6f..%.6f'%(float(l.lower()),float(l.upper())))
    low=asymptotic(0,A(6),A(23))[0]
    high=asymptotic(0,A(6),A(24))[0]
    assert low<lim[-1][0]<high
    amp=lim[-1][1]/lim[0][1]
    assert amp>A('.7') and amp<A('1.3')
    print("Limiting leading coefficients both matched. Flat kappa between 23 and 24, amplitude %.7f."%float(amp))
main()
