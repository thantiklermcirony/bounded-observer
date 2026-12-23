"""Local valley order, four fields and actual finite bin curves. Python with NumPy."""
from fractions import Fraction
from math import (acos, acosh, atan2, comb, cos, cosh, exp, fsum, pi, prod,
                  sin, sinh, sqrt, tanh)
from pathlib import Path
from random import Random
import re

J = 65536
P, PG = .008, .0005
B = 1/1024
D, E = 1/73.5, 1/80.5
C = prod((64+n)/(64+n+.5) for n in range(10,17))
K, H = D*(1-C), D*(D/E*C*C-1)/2
RANGES = {1:(.686,.717), 0:(.534,.558), -1:(.434,.459), -2:(.364,.391)}

def plan(m,seed):
    # Coordinates x are unrolled. Inert tails carry no field copies.
    h = {x:abs(x)-18 for x in range(-m,m+1)}
    def clamped(x):
        low = x%2
        return min(max(h[x],low),max(low,18-abs(x)))
    rng = Random(seed)
    events = []
    for rank in range(1,m*m+1):
        valleys = [i for i in range(1-m,m) if h[i-1]==h[i]+1==h[i+1]]
        i = rng.choice(valleys)
        a = clamped(i)
        old = h[i]
        h[i] += 2
        if clamped(i)==a:
            continue
        assert a==old and clamped(i)==old+2
        n = old+1
        assert clamped(i-1)==clamped(i+1)==n
        events.append((rank,n,i))
    assert all(h[i]==2*m-18-abs(i) for i in h)
    wanted = {(n,i) for n in range(1,18) for i in range(n-17,18-n,2)}
    assert len(events)==len(wanted)==153 and {(n,i) for _,n,i in events}==wanted
    assert events[-1][1:]==(17,0)
    return events

def sharp(m):
    # The height at x is 2 times the number of plus signs in
    # the first m+x slots, minus (x+18).
    def committed(x):
        return Fraction(sum(comb(m+x,k)*comb(m-x,m-k) for k in range(18,m+1)),comb(2*m,m))
    written,read = committed(8),committed(0)
    assert 0<read<written<1
    assert 1-read==Fraction(sum(comb(m,k)**2 for k in range(18)),comb(2*m,m))
    if m==18:assert read==Fraction(1,comb(36,18))
    return 1-written,written-read,read

def point(q,u,phi):
    if q==0:s,c = u,1.
    elif q==1:s,c = sin(u),cos(u)
    else:
        a = sqrt(-q)
        s,c = sinh(a*u)/a,cosh(a*u)
    assert abs(c*c+q*s*s-1)<2e-14
    return (s*cos(phi),s*sin(phi),c)

def update(q,S,L,R,rho):
    M = tuple((l+r)/2 for l,r in zip(L,R))
    if q:
        def dot(a,b):
            return q*(a[0]*b[0]+a[1]*b[1])+a[2]*b[2]
        b = sqrt(dot(M,M))
        M = tuple(a/b for a in M)
        z = dot(M,S)
        k = sqrt(1-rho*rho*(1-z*z))+rho*z
    else:
        k = 1+rho
    return tuple(k*a-rho*b for a,b in zip(M,S))

def wave(q,S,L,d):
    dx,dy,dz = (a-b for a,b in zip(L,S))
    norm = dx*dx+dy*dy+(dz*dz/q if q else 0)
    assert -1e-12<norm<.0101
    return norm/(2*d*4096**2)

def symbol(x,period,signed=False):
    k = round(J*x/period)%J
    if signed and k>=J//2:k -= J
    assert abs(x-k*period/J)<=period/(2*J)+1e-15
    return k

def decode(gbin,abin):
    z = max(0,gbin*PG/J)
    early = 4*P*min(.25, 2*z/(K+sqrt(K*K+4*H*z)))
    ratio = abin*P/(J*early) if early else 0.
    ids = [q for q,(low,high) in RANGES.items() if low<=ratio<=high]
    return early,ratio,(ids[0] if len(ids)==1 else None)

def experiment(q,events,v=6.,alpha=1.):
    # Live vertex values only. A plus payload at i-1 meets a minus at i.
    V = {}
    X = point(q,.15,0.)
    for i in range(-18,19):
        if i%2:
            Y = point(q,.15+v/64.5,alpha/64 if i==15 else 0.)
            V[i] = (1,Y,1/64.5,B+.5/64.5+wave(q,X,Y,1/64.5))
        else:
            V[i] = (0,X,0.,0.)
    lanes = {i:('',0.) for i in range(-18,18)}
    for i,tag in [(-17,'read'),(-1,'write'),(16,'transport')]:
        lanes[i] = (tag,0.)
    first = receipt = None
    for rank,n,i in events:
        a,S,s,fs = V[i]
        b,L,l,fl = V[i-1]
        c,R,r,fr = V[i+1]
        assert (a,b,c)==(n-1,n,n)
        rm,rp = 1/(64+n-.5),1/(64+n+.5)
        rho = rp/rm
        N = update(q,S,L,R,rho)
        assert abs(N[2]**2+q*(N[0]**2+N[1]**2)-1)<1e-11
        t = (1+rho)*(l+r)/2-rho*s
        (u,f),(w,g) = lanes[i-1],lanes[i]
        def price(a,b,ta,tb,d,charge):
            return B+wave(q,a,b,d)+(tb-ta)**2/(2*d)+D*charge*(1-charge/2)
        assert abs(fl-fs-price(S,L,s,l,rm,f))<3e-13
        assert abs(fr-fs-price(S,R,s,r,rm,g))<3e-13
        oldcharge = (l+r-2*s)/rm+f+g
        if (u,w)==('write','transport'):
            assert first is None and (n,i)==(9,8) and f==g==0 and abs(l-r)<1e-14
            angle = atan2(S[1],S[0])
            j = symbol(angle,P)
            assert abs(angle-j*P/J)<1e-5
            first = angle,j
            f = g = j/(4*J)
            t -= D*f
        if (u,w)==('read','transport'):
            assert first is not None and receipt is None and (n,i)==(17,0)
            # Only the local geometry and the late turn enter the meter.
            late = atan2(S[1],S[0])
            G = fr-fl
            x = 2*tanh(G/2)
            assert abs(x-2*(exp(G)-1)/(exp(G)+1))<1e-15
            y,z = symbol(x,PG,True),symbol(late,P)
            receipt = G,x,late,y,z
        assert t>max(l,r)
        assert abs((2*t-l-r)/rp+f+g-oldcharge)<8e-13
        left = fl+price(L,N,l,t,rp,g)
        right = fr+price(R,N,r,t,rp,f)
        assert abs(left-right)<3e-13
        if (n,i)==(9,8):
            assert abs(left-(fl+B+rp/2+wave(q,L,N,rp)))<1e-14
        lanes[i-1],lanes[i] = (w,g),(u,f)
        V[i] = (n+1,N,t,left)
    assert V[0][0]==18 and all(V[i][0]==18-abs(i) for i in V)
    angle,j = first
    G,x,late,y,z = receipt
    early,ratio,label = decode(y,z)
    assert abs(y*PG/J-G)<5e-7 and abs(z*P/J-late)<1e-5
    assert label==q and decode(symbol(-x,PG,True),z)[2] is None
    f = j/(4*J)
    assert abs(G-f*(K+H*f))<2.5e-8
    assert abs(V[1][2]-V[-1][2]+D*C*f)<5e-14
    assert abs(early-angle)<3.8e-5 and abs(x-G)<1e-9
    for shift in (-2.4e-8,2.4e-8):
        noisy = symbol(x+shift,PG,True)
        assert abs(noisy*PG/J-G)<5e-7 and decode(noisy,z)[2]==q
    return (angle,j,G,x,late,y,z,early,ratio,label),V,lanes

# Responses up to a constant normalization. The R73 angular wave is
# D_8192^8. R74's calibrated comparison is R_8025 D_168.
def geom(t,m):
    return sin(m*t)/sin(t) if t else float(m)

def angular(t):
    return (geom(t,J//8)/(J//8))**16

beta = 1/cos(pi*4.75e-7/PG)
def differential(t):
    x = beta*cos(t)
    r = cosh(8025*acosh(x)) if x>1 else cos(8025*acos(x))
    return (r*geom(t,168))**2

def probability(signal,period,word,shape,norm):
    a = signal/period
    def response(k):
        return shape(pi*(((k/J-a+.5)%1)-.5))
    # Full mass must match the zero-input normalization by discrete orthogonality.
    mass = [response(k)/norm for k in range(J)]
    assert abs(fsum(mass)-1)<3e-8 and 0<mass[word]<1
    tol = 1e-5 if period==P else 4.75e-7
    outside = fsum(p for k,p in enumerate(mass) if abs(((k/J-a+.5)%1)-.5)*period>tol)
    assert 0<outside<1e-18
    return mass[word]

def reference():
    src = Path(__file__).resolve().parents[1]/'Baseline'/'Record'/'ring_results.txt'
    pat = r'q= *(-?\d+), v=6, alpha=1, true turns ([.0-9]+) ([.0-9]+), contrast ([.0-9]+)'
    out = {int(q):tuple(map(float,(first,late,g))) for q,first,late,g in re.findall(pat,src.read_text(encoding='utf-8-sig'))}
    assert set(out)==set(RANGES)
    return out

def moving(m):
    """Readiness in the undressed moving clock, using one-particle propagation."""
    import numpy as np
    j = np.arange(1,2*m)
    h = np.diag(np.sqrt(j*(2*m-j)),1)
    vals,V = np.linalg.eigh(h+h.T)
    def count(first):
        # Generating polynomial of the number in the first m+x positions.
        p = np.array([1.])
        for r in np.linalg.svd(first,compute_uv=False)**2:
            assert 0<=r<=1+1e-12
            r = min(1.,r)
            p = np.convolve(p,[1-r,r])
        assert abs(p.sum()-1)<1e-12
        return p
    if m==3:
        # Independent full balanced-string evolution on 20 states.
        words = [x for x in range(2**(2*m)) if x.bit_count()==m]
        Hfull = np.zeros((len(words),len(words)))
        for k,x in enumerate(words):
            for i in range(2*m-1):
                if (x>>i)&3 in (1,2):
                    Hfull[words.index(x^(3<<i)),k] = h[i,i+1]
        ev,Q = np.linalg.eigh(Hfull)
        start = words.index((2**m-1)<<m)
    for t in (0,.125,.1875,.25,.5,.875,.975,1.):
        theta = t*pi/2
        W = (V*np.exp(-1j*theta*vals))@V[m:,:].T
        if m==3:
            probs = abs((Q*np.exp(-1j*theta*ev))@Q[start])**2
            for r in range(m,2*m+1):
                f = np.bincount([(x&((1<<r)-1)).bit_count() for x in words],
                                weights=probs,minlength=m+1)
                assert np.max(abs(f-count(W[:r])))<2e-13
            continue
        read = count(W[:m])[18:].sum()
        write = count(W[:m+8])[18:].sum()
        assert read<=write+1e-12
        if m==18:assert abs(read-sin(theta)**(2*m*m))<1e-12
        if t==0:assert write<1e-12
        if t==1:assert read>1-1e-12
        if 0<t<1:
            print('  t/T=%.4f write %.7f ready %.7f'%(t,write,read))

def main():
    moving(3)
    print('Prefix counts match full 20-state quantum evolution at eight times.')
    refs = reference()
    orders = []
    for m in (18,96):
        events = plan(m,740000+m)
        orders.extend([events,plan(m,741000+m)])
        writes = [k for k,n,i in events if (n,i)==(9,8)]
        print('m=%d raises=%d active=153 inert=%d write rank=%d read rank=%d'%
              (m,m*m,m*m-153,writes[0],events[-1][0]))
        moving(m)
        before,middle,ready = sharp(m)
        ratio = lambda u: ('1 - %.8g'%(1-u) if u>Fraction(999,1000) else '%.8g'%u)
        print('  Uniform cut: before write %s, written only %s, ready %s'%
              (ratio(before),ratio(middle),ratio(ready)))
    norm_a,norm_g = [fsum(fun(pi*(k/J-.5)) for k in range(J)) for fun in (angular,differential)]
    for q in RANGES:
        baseline = experiment(q,orders[0])
        record = baseline[0]
        a,j,G,x,b,y,z,early,ratio,label = record
        ar,br,gr = refs[q]
        assert abs(a-ar)<5.01e-10 and abs(b-br)<5.01e-10 and abs(G-gr)<5.01e-13
        for v,amp in [(6.,1.),(5.94,.7),(5.94,1.3),(6.06,.7),(6.06,1.3)]:
            trial = baseline if (v,amp)==(6.,1.) else experiment(q,orders[0],v,amp)
            assert all(experiment(q,order,v,amp)==trial for order in orders[1:])
        branch = (probability(a,P,j,angular,norm_a)*probability(x,PG,y,differential,norm_g)
                  *probability(b,P,z,angular,norm_a))
        assert 0<branch<1
        print('q=%2d first=%.9f j=%d G=%+.12f x=%+.12f late=%.9f'%(q,a,j,G,x,b))
        print('  scale bin=%+d late bin=%d recovered=%.9f ratio=%.7f report=%+d triple mass=%.7f'%
              (y,z,early,ratio,label,branch))
    print('12 full 65536-bin curves: normalization and off-tolerance tails passed.')
    print('80 runs: matching final cuts, all R73 reference centers and all labels passed.')
    print('Both calibration endpoints passed. Reversing the two scale inputs gave invalid reports.')

if __name__=='__main__':
    main()
