"""R75 independent receiver replay on the 64-edge ring. Requires NumPy."""
from cmath import phase, rect
from math import ceil, floor, cosh, sinh, cos, sin, sqrt, prod, tanh, pi
import numpy as np

EDGES=range(-32,32)
NU=1e-8
J=65536
P=.008
PG=.0005
TA=1e-5
TG=4.75e-7
BASE=1/1024
D=1/73.5
E=1/80.5
C=prod((2*i)/(2*i+1) for i in range(74,81))
K,H=D*(1-C), D*(D*C*C/E-1)/2
BANDS={1:(.686,.717),0:(.534,.558),-1:(.434,.459),-2:(.364,.391)}
CASES=[(6.,1.),(5.94,.7),(5.94,1.3),(6.06,.7),(6.06,1.3)]

def right(i):
    return i+1 if i<31 else -32

def basis(sign):
    n={i:sign*(1 if -17<=i<=16 and i not in (-1,0) else -1) for i in EDGES}
    offset={-32:0}
    for i in EDGES:
        offset[i+1]=offset[i]+n[i]
    assert offset[32]==0 and offset[1]-offset[-1]==-2*sign
    return n,offset

def schedule(direction):
    h={i:abs(i)-18 for i in range(-18,19)}
    def live(i):
        return max(i%2,min(h[i],18-abs(i)))
    events=[]
    for rank in range(1,325):
        positions=[i for i in range(-17,18) if h[i-1]==h[i]+1==h[i+1]]
        # Opposite priorities, without random generators.
        i=min(positions,key=lambda i:direction*i)
        d=live(i)
        h[i]+=2
        if live(i)==d: continue
        assert live(i)==d+2 and live(i-1)==d+1==live(i+1)
        events.append((rank,d+1,i))
    assert len(events)==153 and events[-1]==(324,17,0)
    assert {i:live(i) for i in h}=={i:18-abs(i) for i in h}
    return events

def point(q,r,angle):
    if not q: a,c=r,1
    elif q>0: a,c=sin(r),cos(r)
    else:
        k=sqrt(-q)
        a,c=sinh(k*r)/k,cosh(k*r)
    return rect(a,angle),c

def dot(q,x,y):
    return q*(x[0].conjugate()*y[0]).real+x[1]*y[1]

def north(q,s,l,r,rho):
    pair=(l[0]+r[0],l[1]+r[1])
    k=sqrt(dot(q,pair,pair))
    mid=(pair[0]/k,pair[1]/k)
    w=dot(q,mid,s)
    perp=(s[0]-w*mid[0],s[1]-w*mid[1])
    c=sqrt(1-rho**2*dot(q,perp,perp))
    t=(c*mid[0]-rho*perp[0],c*mid[1]-rho*perp[1])
    assert abs(dot(q,t,t)-1)<2e-11
    return t

def wave(q,a,b,k):
    sq=abs(a[0]-b[0])**2+((a[1]-b[1])**2/q if q else 0)
    assert -1e-14<sq<.0101
    return k*sq/(2*4096**2)

def replay(q,v,amp,events,sign):
    n,offset=basis(sign)
    d={i:i%2 for i in EDGES}
    U={i:point(q,.15+v*d[i]/64.5,amp/64 if i==15 else 0.) for i in EDGES}
    T={i:d[i]/64.5 for i in EDGES}
    F={i:NU*offset[i]+(BASE+T[i]/2+wave(q,U[i-1],U[i],64.5) if d[i] else 0.) for i in EDGES}
    lanes={i:("",0.) for i in EDGES}
    lanes[-17]=("read",0.)
    lanes[-1]=("write",0.)
    lanes[16]=("transport",0.)
    V=[]
    def edge(i):
        j=right(i)
        z=d[j]-d[i]
        assert abs(z)==1
        # For sign=0 use the unperturbed R74 price.
        shift=NU*((n[i]+z/2)**2-1.25) if sign else 0.
        assert shift==NU*n[i]*z
        k=64+(d[i]+d[j])/2
        f=lanes[i][1]
        assert z*(T[j]-T[i])>0
        price=BASE+wave(q,U[i],U[j],k)+k*(T[j]-T[i])**2/2+D*(f-f*f/2)+shift
        assert abs(F[j]-F[i]-z*price)<2e-13
        return z,price
    def ring():
        data=[edge(i) for i in EDGES]
        assert abs(sum(z*p for z,p in data))<2e-12
        V.append(sum(n[i]*z for i,(z,_) in zip(EDGES,data)))
    ring()
    read=None
    first=None
    for rank,b,i in events:
        l,r=i-1,i+1
        assert d[l]==d[r]==b and d[i]==b-1
        a,c=63.5+b,64.5+b
        (lt,f),(rt,g)=lanes[l],lanes[i]
        old=a*(T[l]+T[r]-2*T[i])+f+g
        t=(T[l]+T[r])/2+(a/c)*((T[l]+T[r])/2-T[i])
        if (lt,rt)==("write","transport"):
            assert (b,i)==(9,8) and first is None and f==g==0
            first=phase(U[i][0])
            j=round(first*J/P)
            f=g=j/(4*J)
            t-=D*f
        if (lt,rt)==("read","transport"):
            assert (b,i)==(17,0) and read is None and first is not None
            assert g==j/(4*J) and f==0
            read=(phase(U[i][0]),F[r]-F[l],
                  wave(q,U[i],U[r],a)-wave(q,U[i],U[l],a))
        assert abs(c*(2*t-T[l]-T[r])+f+g-old)<1e-12
        U[i]=north(q,U[i],U[l],U[r],a/c)
        T[i],d[i]=t,b+1
        lanes[l],lanes[i]=(rt,g),(lt,f)
        # Rebuild the scale at the top from its left parent, then verify
        # the other route and every live edge independently.
        shift=NU*((n[l]+.5)**2-1.25) if sign else 0.
        F[i]=F[l]+BASE+wave(q,U[l],U[i],c)+c*(t-T[l])**2/2+D*(g-g*g/2)+shift
        ring()
    assert d[0]==18 and d[-1]==d[1]==17
    assert d[-2]==16==d[2]  # neither side slot has an allowed exchange
    assert V[0]==V[-1]==0
    late,G,zeta=read
    charge=j/(4*J)
    assert abs(G-(zeta+K*charge+H*charge**2-2*sign*NU))<3e-14
    return (first,j,late,G,zeta), (min(V),max(V)), (U,T,F,lanes)

def ratio(gbin,latebin):
    val=gbin*PG/J
    if val<=0: return 0.
    x=4*P*min(.25,2*val/(K+sqrt(K*K+4*H*val)))
    return latebin*P/(J*x)

def classify(r):
    return next((q for q,(lo,hi) in BANDS.items() if lo<=r<=hi),None)

def centers(q,data):
    first,j,late,G,_=data
    x=2*tanh(G/2)
    k=round(x*J/PG)
    a=round(late*J/P)
    assert 0<j<J and 0<k<J//2 and 0<a<J
    r=ratio(k,a)
    assert classify(r)==q and classify(ratio(-k,a)) is None
    for shift in (-2.4e-8,2.4e-8):
        assert classify(ratio(round((x+shift)*J/PG),a))==q
    return x,k,a,r


def bins(x,period,tol):
    # Outward enlargement by 1e-12 in signal units for floating-point checks.
    a=ceil((x-tol-1e-12)*J/period)
    b=floor((x+tol+1e-12)*J/period)
    assert 0<a<=b<J and (period!=PG or b<J//2)
    return a,b

def good_words(q,signal,sign):
    # Charge transfer gives exact branch dependence for all first words.
    first,j0,late,G,zeta=signal
    j_min,j_max=bins(first,P,TA)
    a_min,a_max=bins(late,P,TA)
    count=0
    lower,upper=1.,0.
    for j in range(j_min,j_max+1):
        f=j/(4*J)
        g=zeta+K*f+H*f*f-2*sign*NU
        if j==j0: assert abs(g-G)<3e-14
        x=2*tanh(g/2)
        k_min,k_max=bins(x,PG,TG+2.4e-8)
        # Ratio decreases with the scale bin and increases with the late bin.
        lower=min(lower,ratio(k_max,a_min))
        upper=max(upper,ratio(k_min,a_max))
        count+=(k_max-k_min+1)*(a_max-a_min+1)
    assert classify(lower)==q==classify(upper)
    return lower,upper,count

grid=np.arange(J,dtype=float)/J
def shape(value,period):
    t=((grid-value/period+.5)%1)-.5
    if period==P:
        y=(np.sinc((J//8)*t)/np.sinc(t))**16
    else:
        u=np.cos(pi*t)/cos(pi*TG/PG)
        w=np.cos(8025*np.arccos(np.minimum(1.,u)))
        keep=u>1
        w[keep]=np.cosh(8025*np.arccosh(u[keep]))
        y=(w*np.sinc(168*t)/np.sinc(t))**2
    return t,y

def distribution(value,period,index,norm):
    t,raw=shape(value,period)
    mass=raw/norm
    assert abs(mass.sum()-1)<4e-8
    tail=mass[abs(t)*period>(TA if period==P else TG)].sum()
    assert 0<tail<1e-18 and 0<mass[index]<1
    return mass[index],tail


def combined_budget():
    # Rational check using the comparison tail ceiling from R74 Meter.
    from fractions import Fraction as Q
    d,e=Q(2,147),Q(2,161)
    c=prod(Q(2*i,2*i+1) for i in range(74,81))
    k,h=d*(1-c),d*(d*c*c/e-1)/2
    assert k>Q(".000603") and h>0
    bound=k/4+h/16+Q("2.5e-8")+Q("2e-8")
    assert bound<Q(".00016") and bound**3/12<Q("1e-9")
    deltaG=Q("4.75e-7")+Q("2.4e-8")+Q("2e-8")+Q("1e-9")
    early=Q("9e-6")+Q(".032")*(deltaG+Q("2.5e-8"))/k
    assert early<Q("3.8e-5")
    def tail(t):
        # pi>3.14, increasing sine in this interval.
        a=Q("3.14")*t/Q(".008")
        return Q(256)/(8192*(a-a**3/6))**8
    assert Q("5.54e-10")**2>Q("3.068e-19")
    err=(tail(Q("9e-6"))+tail(Q("1e-5"))+Q("5.54e-10"))**2
    assert err<Q("1.70e-18")
    print("Combined tolerance check. Early angle <3.8e-5, meter failure <1.70e-18 given the R74 assumptions.")

def main():
    combined_budget()
    reference={1:(37679,11367,26419),0:(34494,10406,18826),
               -1:(31763,9582,14180),-2:(29398,8868,11091)}
    orders=[schedule(d) for d in (1,-1)]
    for d,events in zip((1,-1),orders):
        w=next(rank for rank,n,i in events if (n,i)==(9,8))
        print("priority=%+d  raises=324  live=153  write=%d  read=324"%(d,w))
    normA=shape(0.,P)[1].sum()
    normG=shape(0.,PG)[1].sum()
    tail=0.
    total=0
    for q in BANDS:
        lo,hi=1.,0.
        for v,amp in CASES:
            baseline=replay(q,v,amp,orders[0],0)
            assert baseline==replay(q,v,amp,orders[1],0)
            first,j,late,G0,_=baseline[0]
            _,k0,a0,_=centers(q,baseline[0])
            if (v,amp)==(6.,1.): assert (j,k0,a0)==reference[q]
            pa,t1=distribution(first,P,j,normA)
            pb,t2=distribution(late,P,a0,normA)
            for sign in (1,-1):
                rec,v0,cut=replay(q,v,amp,orders[0],sign)
                rec2,v1,cut2=replay(q,v,amp,orders[1],sign)
                assert rec==rec2 and cut==cut2
                assert sorted((v0,v1))==[(-4,0),(0,4)]
                n,offset=basis(sign)
                assert (first,j,late)==rec[:3]
                assert cut[:2]==baseline[2][:2] and cut[3]==baseline[2][3]
                for i in EDGES:
                    assert abs(cut[2][i]-baseline[2][2][i]-NU*offset[i])<1e-13
                err=abs(rec[3]-G0-NU*(n[-1]+n[0]))
                assert err<1e-13
                x,k,a,r=centers(q,rec)
                assert a==a0 and (k-k0)*sign in (-3,-2)
                pg,t3=distribution(x,PG,k,normG)
                tail=max(tail,t1,t2,t3)
                l,u,counts=good_words(q,rec,sign)
                lo,hi=min(l,lo),max(u,hi)
                total+=counts
                if (v,amp)==(6.,1.):
                    print("q=%+2d s=%+2d early=%5d G=%+.12f scale=%5d late=%5d ratio=%.8f report=%+2d mass=%.7f"%
                          (q,sign,j,rec[3],k,a,r,classify(r),pa*pb*pg))
        print("  All good-bin ratios including launch corners: [%.8f, %.8f]"%(lo,hi))
    print("40 controls and 80 shifted traversals, all 64 edges checked on every active cut.")
    print("Both priorities span the sampled diagonal potentials [-4,4] in units of nu.")
    print("Max contrast difference error below 1e-13. Intended shift magnitude 2e-8.")
    print("Nearest-bin endpoints and reversed-port rejection passed for both metric patterns.")
    print("80 normalized distributions of 65536 bins. Maximum numerical tail %.6g."%tail)
    print("Ratio monotonicity checks cover %d good-bin triples on shifted runs."%total)

if __name__=="__main__":
    main()
