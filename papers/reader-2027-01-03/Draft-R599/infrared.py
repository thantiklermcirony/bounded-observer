"""R599. Check the common bounds, dense alias floor, and an illustrative prefix decoder."""
from transfer import here,Q,CASES,I,U
from spectrum import NODES,HIGH,witness
import numpy as np
import math

step=HIGH/3200000
Omega=320000000
def summaries(name):
    s=(here/(name+'.txt')).read_text(encoding='utf8').splitlines()
    rows=[r.split()[1:] for r in s if r.startswith('summary ')]
    assert [Q(r[0]) for r in rows]==list(CASES)
    return [list(map(int,r[1:])) for r in rows]

def parameters():
    for count,c,h,k,a,b in summaries('cover'):
        assert count==506 and c>=40000 and h<265000000 and k<102000000
        assert a<24000 and b<358000
    for p,q,t,u,f,g in summaries('transfer'):
        assert -19510000<p<q<-18410000 and f>1109000000
        assert max(abs(t+99932700),abs(u+99932700))<2100
    print('3036 intervals. 0.04 <= l^2 C, |Lambda| < 102000000. [2,500] H < .024, B < .358.')
    pi=Q('3.141593')
    gamma=Q('7e-18')
    assert step**2*Q('.04')*(2/pi)**2*Q(4,1000)**2>gamma
    logn=math.log10(124)+math.pi**2/(2*float(gamma)*math.log(10))
    print('gamma = 7e-18. Diagnostic log10(124/a^2) = %.6e'%logn)
    assert 3.06e17<logn<3.07e17
    _,w=witness()
    p=[(0,w[0])]+[(sign*n,r/2) for n,r in zip(NODES[1:],w[1:]) for sign in (1,-1)]
    assert len(set(n for n,r in p))==31 and sum(r for n,r in p)==1
    mass=sum(r*r for n,r in p)
    print('Limiting optimum loss, lower and upper in trillionths',int((1-mass)*10**12),1+int((1-mass)*10**12))
    var=sum(n*n*r for n,r in p)
    assert 20000000<var<20200000
    coeff=1109000000*2*var*step**2
    print('Four-site codes. Limiting lower coefficient from 250 alone exceeds',int(coeff))
    assert coeff>1330000
    assert 4*80**2*var<5.18*10**11
    # R598 homogeneous correction in root loss, N >= 4*10^8
    assert 1008*var*step**2+(HIGH/320)**4*Q(51041**2,400000000)<1
    assert (160*4495+6)**2<520000000000 and 4495**2>var
    W=4+Q(45,64)
    assert Q(5549,576)==9+(1+W)/9
    assert Q(1137,576)==Q(9,16)+W/9+Q(8,9)
    print('N, lower dense loss times 10^12, isotropic rms in millionths (lower, upper)')
    for N in (10**6,224000000000,10**13):
        loss=Q(0)
        for n,r in p:
            for m,t in p:
                d=Q(1109000000,N)*((n-m)*step)**2
                z=(1+I(d)*Q(1,65536)).inv()
                for _ in range(16):z=z*z
                loss+=r*t*(1-Q(z.b,U))
        # harmonic sum of inverse squares > pi^2/6 - 2/N
        tot=lambda h2:I((Q(5549*N,576*10**6)*h2+Q(1137,1152))/(2*Omega)).sqrt()
        lo=tot(Q('3.14159265')**2/6-Q(2,N))
        hi=tot(Q('3.14159266')**2/6)
        print(N,int(loss*10**12),lo.a*10**6//U,hi.b*10**6//U+1)

def toy():
    rng=np.random.default_rng(599)
    for N in (127,256,1024):
        i=np.arange(N)
        for n in range(-15,16):
            w=rng.integers(-8,9,N)
            w[-1]+=n-w.sum()
            b=np.cumsum(w)-w-i*n/N
            z=b-b.mean()
            assert np.max(abs(np.roll(z,-1)-z-w+n/N))<1e-10
            power=abs(np.fft.fft(w)[1:])**2
            res=np.sum(power/(2*np.sin(np.pi*i[1:]/N))**2)/N
            assert abs(res-z@z)<1e-11*res
            y=z+rng.normal(0,.15,N)
            score=abs(np.fft.ifft(np.exp(2j*np.pi*y)))
            assert np.argmax(score)==n%N
    print('93 synthetic integer words. Prefix, Parseval and wrapped noisy bin checks passed.')
    print('Demonstration noise sd 0.15 only. No simulation of the asymptotic threshold.')

if __name__=='__main__':
    parameters()
    toy()
