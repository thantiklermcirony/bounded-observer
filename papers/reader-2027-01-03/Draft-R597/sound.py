"""R597. Longitudinal pressure response on the fixed R595 backgrounds."""
from fractions import Fraction as Q
from pathlib import Path
from math import sqrt
import sys
import numpy as np
from scipy.integrate import solve_ivp
here=Path(__file__).resolve().parent
prev=here.parent/'Draft-R595'
if not prev.is_dir():prev=here.parents[1]/'outputs'/'Draft-R595'
sys.path.insert(0,str(prev))
from fluid import I,U,CUT,AVG,CASES,rhs,start,bounds,val
from spectrum import phases,witness,trig_mid

M=Q(999,1024)
Z2=Q(69,64)*Q(9,32)
T=Q(404,1000)
OMEGA=320_000_000
N1=10**6

def background(beta):
    def fields(t,y):
        return list(map(float,rhs(y.tolist(),beta,mean=AVG,cut=CUT)))
    def finish(t,y):return y[8]-.375
    finish.terminal=True
    z=solve_ivp(fields,(0,.5),start()+[0.],method='DOP853',rtol=4e-14,atol=2e-15,
                dense_output=True,events=finish)
    assert z.success and z.status==1
    assert abs(z.y[-1,-1]-float(phases()[CASES.index(beta)].mid()))<1e-14
    return z

def sound(z,k):
    k=np.asarray(k)
    n=k.size
    def system(t,v):
        u,u1,b,b1,r,p,l1,l2,chi,energy=v.reshape(10,n)
        d,h=z.sol(t)[8:10]
        g=2*d*(d-.375)
        A=(float(M)+((d-.375)**2+g)/16)/h**2
        B=(g+d*d)/8
        F=k*g
        e=-k*k*B
        return np.array([u1/A,e*u,b1/A,e*b,p/A,e*r+F,F*u,F*b,F*r,
                         F*p/A]).ravel()
    y=np.zeros((10,n));y[[0,3]]=1
    sol=solve_ivp(system,(0,z.t[-1]),y.ravel(),method='DOP853',
                  rtol=2e-13,atol=2e-15)
    assert sol.success
    u,u1,b,b1,r,p,l1,l2,chi,work=sol.y[:,-1].reshape(10,n)
    assert np.max(abs(u*b1-u1*b-1))<1e-11
    assert np.max(abs(r-b*l1+u*l2))<1e-11
    assert np.max(abs(p-b1*l1+u1*l2))<1e-11
    assert min(work)>0 and min(p)>0
    Z=k*sqrt(float(Z2))
    G=l1*l1/Z+Z*l2*l2
    kinetic=p*p*z.y[9,-1]**2/(2*float(M))
    return np.array([r,p,l1,l2,G,chi,work,kinetic])


def estimates():
    print('Fixed R595 metric. Unit source response at q=4 and coherence exponent')
    print('bias  Q P R1 R2 g chi work kinetic C(L=1) C(infinity) energy(L=1)')
    nu=.0006027861746
    for beta in CASES:
        z=background(beta)
        k=np.arange(1,5)
        m=sound(z,k)
        C=OMEGA/(2*N1)*sum(m[4]*np.sinc(k/100)**2)
        energy=2*nu/N1*sum(m[7]*np.sinc(k/100)**2)
        def estimate(n):
            t,w=np.polynomial.legendre.leggauss(n)
            k=2.5+1.5*t
            return OMEGA/(2*N1)*1.5*sum(w*sound(z,k)[4]*np.sinc(k/100)**2)
        limit=estimate(18)
        assert abs(limit-estimate(32))<1e-9
        print(beta,' '.join('%.9g'%v for v in [*m[:,-1],C,limit,energy]))
        assert 54.79<C<54.82 and 41.13<limit<41.15

def interval_pair():
    # Smooth continuation of the background through the last partial time slab.
    # Use a nonnegative extension of B after the source vanishes.
    dt=I(Q(1,128));a=list(map(I,start()+[0])); b=a[:]
    h=I(0,dt.b)
    def sup(x):return Q(max(-x.a,x.b),U)
    def key(u,v,i):return sup(val([x-y for x,y in zip(u[i],v[i])],h))
    def band(x):
        d=val(x[8],h); w=val(x[9],h)
        assert d.a>0 and w.a>0 and val(x[2],h).a>0
        return Q(d.b,U),Q(w.b,U)
    integ=[Q(0)]*5
    for j in range(52):
        u=bounds(a,CASES[1],dt,10,AVG,CUT,False)
        v=bounds(b,CASES[2],dt,10,AVG,CUT,False)
        a=[val(t,dt) for t in u];b=[val(t,dt) for t in v]
        d,w=map(max,zip(band(u),band(v)))
        assert d>CUT
        delta=key(u,v,8)
        dw=key(u,v,9)
        g=2*d*(d-CUT)
        dg=(4*d-2*CUT)*delta
        dB=AVG*(2*dg+4*d*delta)
        dA=(2*w*dw/M+w*w*AVG*(dg+2*(d-CUT)*delta)/(M*M))
        for i,x in enumerate([g,g*(j+1)/128,dg,dB,dA]):
            integ[i]+=x/128
    assert a[8].b*8<3*U and b[8].b*8<3*U
    print('Upper integral enclosures on the closest action pair')
    print('G, tG, |dG|, |dB|, |d(1/A)|',*(('%.10g'%v) for v in integ))
    return integ

def exact():
    import re
    text=(prev/'fluid.txt').read_text(encoding='utf8')
    ts=re.findall(r'(?m)^Fluid (\S+) \[(\d+),(\d+)\]',text)
    assert [Q(x) for x,_,_ in ts]==CASES
    assert all(Q(int(u),U)<T for _,_,u in ts)
    levels,p=witness()
    nu=sum(w*(t/320)**2 for w,t in zip(p,levels))
    m3=sum(w*(t/320)**3 for w,t in zip(p,levels))
    mX=max(levels)/320
    assert Q('.000602')<nu<Q('.000603') and m3<Q('.000022') and mX<Q('.055')
    gap=phases()[2]-phases()[1]
    b=sum(trig_mid(gap*(10**6*r))[0]*(r/320)*v for r,v in zip(levels,p))
    assert b.a>U*Q('.00789')
    print('Moment certificate',float(nu),float(m3),'nearest derivative numerator',b,'scale',U)
    # W=sinc(k/100) in the normalized NumPy convention.
    W=Q('.997')
    assert 1-(4*Q(22,7)/100)**2/6>W
    Zlo=Q('.550'); Zhi=Q('.551')
    assert Zlo**2<Z2<Zhi**2
    B=Q(9,32)
    free=1-16*B*T*T/(2*M)
    assert free>Q('.62')
    d0=Q(25,216)
    factor=Q(OMEGA,2*N1)
    C0=factor*W**2*Q(15,2)*(free*d0)**2/Zhi
    assert C0>11
    floor=2*nu*11/(1+11*4*mX**2)
    assert floor>Q('.0116')
    # Mean final kinetic energy per unit launch volume from coherent shifts only.
    Kmin=2*nu/N1*W**2*Q(15,2)*(free*d0)**2*CUT**2/(2*M)
    Kmax=2*nu/N1*64*(Q(5,4)*T)**2/(2*M)
    assert Kmin>Q('3e-12') and Kmax<Q('1.1e-8')
    print('All beta lower C and waveform loss',float(C0),float(floor))
    print('Driven mean kinetic energy lower, upper',float(Kmin),float(Kmax))

    G,H,dG,dB,dA=map(Q,('.143','.0145','.0000015','.00000034','.000027'))
    assert all(a<b for a,b in zip(interval_pair(),(G,H,dG,dB,dA)))
    Clow=factor*W**2*Q(15,2)*(d0-16*B*T*H/(2*M))**2/Zhi
    Chigh=factor*10*(G**2/Zlo+16*Zhi*(H/M)**2)
    assert d0>16*B*T*H/(2*M)
    assert Clow>22 and Chigh<63
    P=4*G
    R=P*T/M
    dR=dA*P+T/M*(4*dG+16*dB*R)
    dchi=4*(dG*R+G*dR)
    assert dchi<Q('.000015')
    # Also allow independent tangent homogeneous terms from R596.
    s=Q(OMEGA,N1)*4*dchi+Q(14,N1)
    var=2*(2*OMEGA**2*nu*4*dchi**2/N1+4*14**2*nu/N1)
    assert s+var/2<1 and 2*(Chigh+Q(504,N1))<127
    print('Closest pair bounds Cmin Cmax |dchi| |self| variance',*(float(z) for z in
          [Clow,Chigh,dchi,s,var]))
    def overlap(c):
        z=Q('.00789')-(c+1)*Q('.000022')
        assert z>0
        return 2*c*z*z
    err=min(overlap(44),overlap(127))/4
    assert err>Q('.001')
    assert Q('.0316')**2<Q('.001') and (Q('.0316')-Q('.008'))**2>Q('.00055')
    print('Pair decision lower bound',float(err),'with all other levels reported')
    print('Product-channel stress test with R596 nonlinear residual. Error > 0.00055')

if __name__=='__main__':
    estimates()
    exact()
