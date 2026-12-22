"""Rigorous upper certificate for the heavy reader. Standard library, rational bounds."""
from fractions import Fraction as Q
from math import isqrt, factorial

if not __debug__:
    raise RuntimeError("Assertions required.")


def floor(x):
    return Q((x*10**14)//1,10**14)


def ceil(x):
    return -floor(-x)


def root(x):
    p = isqrt((x*10**28)//1)
    return Q(p+1,10**14)


def step(k,n):
    # Rational brackets at k/n. Complement for the upper half.
    if k*2>n:
        lo,hi=step(n-k,n)
        return 1-hi,1-lo
    if k==0:
        return Q(0),Q(0)
    z=Q(n,k)-Q(n,n-k)
    if z>=36:
        assert sum(Q(36**j,factorial(j)) for j in range(61))>10**14
        return Q(0),Q(1,10**14)
    # Exponentiate z/64, then raise the bracket to the power 64.
    term=s=Q(1)
    for j in range(1,15):
        term*=z/(64*j)
        s+=term
    a=floor(s)
    b=ceil(s+term*z/(64*15)*2)
    for j in range(6):
        a,b=floor(a*a),ceil(b*b)
    return floor(1/(1+b)),ceil(1/(1+a))


def integration(n):
    # Integrate the radial taper and the first three moments of its square.
    values=[step(j,n) for j in range(n+1)]
    def moment(p,power,upper):
        a=Q(9,10)
        v=a**(p+1)
        for j in range(n):
            b=a+Q(1,10*n)
            w=values[n-j][1] if upper else values[n-j-1][0]
            v+=(b**(p+1)-a**(p+1))*w**power
            a=b
        return v/(p+1)
    plo,phi=Q("3.14159"),Q("3.14160")
    v0=floor(4*plo*moment(2,1,False))
    v1=ceil(4*phi*moment(2,1,True))
    m0=ceil(4*phi*moment(2,2,True)/v0**2)
    m1=floor(4*plo*moment(4,2,False)/v1**2)
    m2=ceil(4*phi*moment(6,2,True)/v0**2)
    assert 0<m1<m0<Q(".528")**2
    return values,v0,v1,m0,m1,m2


def bessel(z,upper):
    s=term=Q(12)
    for j in range(1,7 if upper else 6):
        term*= -z/(4*j*(j+1))
        s+=term
    return s


def certify(n):
    # n subintervals per ramp, ten such lengths per time window.
    steps,v0,v1,m0,m1,m2=integration(n)
    G=Q(".095")
    beta=Q(9,4)
    m2kg=1/beta
    K=Q(".134")+beta*Q(".5475")
    U=1/(1-Q(".75")*(beta+Q("1.23")*Q(".75"))*G**2)
    M=Q("1.23")*Q(".75")*G*U
    P=1+Q(".75")*M**2/(4*beta*(2-U))
    assert 1<U<2 and 1<P<Q("1.001")
    dt=Q(1,20*n)
    probe=[Q(0),Q(0)]
    free=target=force=square=cross=Q(0)
    low=[]
    neg=Q(".002")
    # Negative part of a principal probe. The massive kernel differs from
    # the wave kernel by an interior tail bounded by m^2/(8 pi).
    bad=(m2kg*Q(".5")**4/24+Q("1.23")*Q(".625")*Q(".02"))*G*P
    assert bad/(2-U)<Q(".002") and M/(2-U)<Q(".095")
    for i in (0,1):
        vmin=bessel(m2kg*(3-i)**2,False)
        vmax=bessel(m2kg*((Q(5,2)-i)**2-Q(25,16)),True)
        ratio=G*K/(vmin-G*K) if i==0 else Q(0)
        assert vmin>Q("6.9")
        assert ratio<Q(".02") and G*Q(".134")/(vmin-G*Q(".134"))<neg
        minsignal=2-U
        low.append(floor(minsignal*(1-Q(".134")*G/(vmin-G*K))/vmax))
        for j in range(10*n):
            t=i+j*dt
            w=steps[min(j+1,n,10*n-j)][1]/Q(".45")
            z=m2kg*(3-t)**2
            v=bessel(z,False)
            # |g_i| v <= f_i + |g_i|*(1+r)G*(beta u_i + tail error).
            tail=(Q(3,2) if i else Q(1,2))-t
            selfgain=G*(1+ratio)*Q(".625")*(beta*tail**2/2+Q("1.18")*tail**4/24)
            d=v-selfgain
            # Lower bound on -m^2 times the derivative of the Bessel polynomial.
            slope=12*m2kg*(Q(1,8)-z/96)
            r=slope/d
            spatial=ceil((m0-2*r*m1+3*r*r*m2)/d**2)
            amp=ceil(P*w*root(spatial))
            probe[i]+=amp*dt
            if i==0:
                probe[1]+=ratio*amp*dt
                cross+=ratio*amp*dt
            glim=min(G,w/(d*v0))
            acc=ceil(amp*(max(Q(".095"),Q(".002")+beta*glim)+ratio*(Q(".095")+beta*G*ratio)))
            force+=acc*dt
            square+=ceil(amp**2*(1+ratio**2))*dt
            free+=ceil((probe[0]**2+probe[1]**2)/2)*dt
            target+=ceil(force**2/2)*dt
        if i==0:
            free+=(probe[0]**2+probe[1]**2)/4
            target+=force**2/4
    # Flat massless sphere bounds for the same-window sine terms.
    overlap=4*Q("3.14159")*Q(".9")**3/(3*v1**2)
    loss=Q(".075")-Q(".018")*Q(3,4)/Q(".9")
    sine=sum(y*y for y in low)*overlap*loss
    # Replace the massive sine by the wave sine in both principal terms.
    serror=m2kg*Q(".5")**3/12*(probe[0]**2+probe[1]**2)
    spill=(Q("1.5")*neg*probe[0]+m2kg*Q("1.5")**3*cross/6)*probe[1]+cross**2/4
    cost=beta*square/2
    upper=cost+free+target-sine+serror+spill
    # Optional improvement exploiting wave separation in the first window.
    v=Q("6.9")
    own=G*Q("1.02")*Q(".625")*(beta/8+Q("1.18")/384)
    assert P*(v+Q(".35"))/(v-own)<Q("1.08")
    assert (2-U)*(1-Q(".134")*G/(v-G*K))*(v+Q(".35"))/(v+Q(".71"))>Q(".92")
    assert v1<Q("3.62") and Q(".041")**2>Q(".1")**2/6
    assert Q("3.14159")*(Q("1.8")**2-Q(".25"))/(2*v1)>Q("1.28")
    assert 2*(1-Q(".081")**2/2)**2<2*(1-Q(".08")**2)
    assert Q(".7")*(Q("1.28")-m2kg/4)>Q(".81")
    loss2=Q(".7")*Q("1.28")*Q(".041")+Q(7,6)*Q(".162")**2
    assert loss2<Q(".068")
    separation=Q(".81")*Q(".45")
    saving=low[0]**2*3/(4*Q("3.14160"))*separation*(1-Q(".068")/separation)**3/6
    def show(name,*vals):
        print(name,*("%.10f"%float(q) for q in vals))
    print("Ramp cells",n)
    show("volume endpoints and moments",v0,v1,m0,m1,m2)
    show("massive source bounds, early spill, signal",probe[0],probe[1],cross,force)
    show("square, probe energy, signal energy",cost,free,target)
    show("sine subtraction, mass allowance, spill allowance",sine,serror,spill)
    show("integral upper before wave separation",upper)
    show("separation saving and improved upper",saving,upper-saving)
    return upper,upper-saving


for size in (32,128,512):
    upper,improved=certify(size)
assert upper<Q(".019724") and improved<Q(".01965")
print("Certified heavy energy integral below 0.01965.")
