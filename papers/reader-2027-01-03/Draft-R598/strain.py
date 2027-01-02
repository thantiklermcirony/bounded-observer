"""R598 launch energy, conjugate-noise and strain bounds, exact rationals."""
from fractions import Fraction as F
from math import factorial

mu=F(69,64)
K=F(9,32)
c_lo,c_hi=F('0.51075'),F('0.51076')
assert c_lo*c_lo<K/mu<c_hi*c_hi
pi_hi=F('3.142')
Omega=320000000

def coslo(x):
    # Degree 15, even coefficients. The degree 16 Lagrange
    # remainder is not sign-definite, so subtract its magnitude.
    return sum((-1)**j*x**(2*j)/factorial(2*j)
               for j in range(8))-x**16/factorial(16)

def band():
    # Integer r>=1. 600 bins of 10r modes apiece. Bounds below per r.
    responses=(F('.75'),F('.96'),F('1.13'))
    w=1-(pi_hi*12/1000)**2/6
    m=F('1.039')
    assert m*m>mu
    def phi(lo,hi):
        t=pi_hi*max(abs(10-lo),abs(10-hi))/10
        assert t<pi_hi/2 and 2*t<3
        return max(F(0),1+2*coslo(t)+2*coslo(2*t))
    a=b=F(0)
    for i in range(600):
        r1=6+F(i,100)
        r2=r1+F(1,100)
        u=10*responses[i//200]*w/m
        a+=u
        b+=u*phi(r1,r2)
    # sum omega / r. Mean wave number 9 - 1/(2000r).
    B_lo=6000*c_lo*(9-F(1,2000))
    B_hi=6000*c_hi*9
    # Upper via integral of increasing l^2, with 1000 nodes/unit/r.
    t_iso=(6000/mu+1000*K*(12**3-6**3)/3)/(2*B_lo)
    t=F('2.7')
    s=F('5.21')
    assert t_iso<t and s>t and (s-t)**2>t*t-1
    # A single selected reader quadrature can be squeezed at a known site.
    t_selected=1+12*30000/(4*6000*(9-F(1,2000)))
    assert t_selected<F('2.67')
    print('Launch band [6,12), sum omega/r in (%.9f,%.9f)'%(B_lo,B_hi))
    print('Launch band isotropic to minimum ratio upper (rounded) %.9f'%t_iso)
    for name,v,ground,budget in [('single',a,172000,33000),
                                  ('five',b,2240000,430000)]:
        d=F(Omega,2*10**6)*v*v/B_hi
        print('%s  commutator/h/r, D at ground, D at t=2.7 lower (rounded) %.9f %.9f %.9f'%
              (name,v,d,d/s))
        assert d>ground and d/s>budget
        print('  floor stationary or worst / at least half of placements',budget,budget//2)

def modes(qmax):
    h=F(1,Omega*10**6)
    n=qmax*1000-1
    s1=F(n*(n+1),2*1000)
    s2=F(n*(n+1)*(2*n+1),6*1000**2)
    sig2=h*s2
    e_iso=h*(n/mu+K*s2)/2
    e_vac_lo=h*c_lo*s1
    return n,s1,s2,sig2,e_iso,e_vac_lo

def expminus(x):
    assert x>0
    return 1/sum(x**k/factorial(k) for k in range(180))

def launch():
    n,s1,s2,sig2,energy,vac=modes(500)
    h=F(1,Omega*10**6)
    assert F('.01141')**2<sig2<F('.01142')**2
    assert modes(457)[3]<F('.01')**2<modes(458)[3]
    assert modes(11195)[5]>F('1e-4')
    print('All positive modes below 500 at N=10^6')
    print('RMS strain %.12f  isotropic energy %.12g  minimum energy lower (rounded) %.12g'%
          (float(sig2)**.5,energy,vac))
    print('RMS strain at cutoff 457 and 458: %.10f %.10f'%
          tuple(float(modes(l)[3])**.5 for l in [457,458]))
    # M=128n equidistant samples. Bernstein via Cauchy with e < 2.72.
    M=128*n
    at_grid=1-pi_hi*F('2.72')/128
    inner,outer=F(3,20),F(1,5)
    threshold=at_grid*inner
    prob=2*M*expminus(threshold**2/(2*sig2))
    print('Upper Gaussian tail estimate %.9g  grid size %d'%(prob,M))
    assert prob<F('1e-24')
    # sqrt(E_new) <= (sqrt(E_old)+err)/sqrt(1-prob).
    err2=h*h*s2*prob/(mu*(outer-inner)**2)
    assert err2<F('1e-36')
    assert (1+F('1e-18')/F('1e-6'))**2/(1-prob)<F('1.000000001')
    assert F('1e-12')<h*6000*c_lo*(9-F(1,2000))
    # Zero velocity, baseline population. Rest-frame density and pressure.
    dmax=1/(1-outer)
    c=F(3,8)
    a=F(1,16)
    assert (4*dmax*(dmax-c)+2*dmax**2)/8<F(999,1024)
    x=outer**2
    extra=a*(2*(1-c)/(1-x)+3/(1-x)**2)
    correction=3*extra*sig2**2/(1-prob)
    assert correction<F('1.5e-8')
    # Taylor bound on pressure in L^2 via absolute second derivative.
    factor=a*(12*dmax**5-6*c*dmax**4)
    residual2=3*factor**2*sig2**2/(1-prob)
    assert residual2<F('0.00045')**2
    print('Static compression excess over quadratic upper %.9g'%correction)
    print('Static pressure, linear RMS before restriction %.9g, restricted RMS remainder upper %.9g'%
          (float(K*K*sig2)**.5,float(residual2)**.5))


def broad():
    from pathlib import Path
    here=Path(__file__).resolve().parent
    path=here/'broad.txt'
    if not path.is_file(): path=here.parent/'R598-broad'/'broad.txt'
    rows={}
    for line in path.read_text(encoding='utf8').splitlines():
        parts=line.split()
        if len(parts)<4 or not parts[0][0] in '-012':continue
        beta=F(parts[0])
        a,b,l=map(int,parts[1:4])
        assert beta not in rows.setdefault((a,b),{})
        rows[a,b][beta]=F(l,10**6)
    assert rows and sorted(rows)[0][0]==4 and sorted(rows)[-1][-1]==32
    for left,required in [(6,F('.75')),(8,F('.96')),(10,F('1.13'))]:
        assert min(rows[left,left+2].values())>=required
    point=4
    w=1-(pi_hi*32/1000)**2/6
    m=F('1.039')
    assert m*m>mu
    small=6*(pi_hi*F('.005')/10+F('.001'))
    def approx(t):
        return sum((-1)**j*t**(2*j)/factorial(2*j) for j in range(17))
    def lower(t):
        value=abs(1+2*approx(t)+2*approx(2*t))
        err=2*(abs(t)**34+abs(2*t)**34)/factorial(34)
        return max(F(0),value-err-small)
    shape={}
    a=b=F(0)
    for left,right in sorted(rows):
        assert left==point and right>left
        point=right
        vals=rows[left,right]
        assert set(vals)=={F(z) for z in ['-1','-1/2','-1/3','0','1/2','1']}
        v=min(vals.values())
        assert v>0
        for i in range(100*left,100*right):
            # Angle distance from l=10 modulo 20.
            k=abs((i%2000)-F(1999,2))
            if k not in shape:shape[k]=lower(pi_hi*k/1000)
            a+=10*w*v/m
            b+=10*w*v/m*shape[k]
    B_lo=28000*c_lo*(18-F(1,2000))
    B_hi=28000*c_hi*18
    t_iso=(28000/mu+1000*K*(32**3-4**3)/3)/(2*B_lo)
    assert t_iso<F('6.05')
    print('Broad band [4,32), t_iso upper (rounded) %.9f'%t_iso)
    for name,value,base,cap in [('single',a,538000,44000),('five',b,1710000,140000)]:
        d=160*value*value/B_hi
        assert d>base and d/F('12.1')>cap
        print('%s  commutator/h/r, D at ground, D at t=6.05 lower (rounded) %.9f %.9f %.9f'%
              (name,value,d,d/F('12.1')))
        print('  floor stationary or worst / at least half of placements',cap,cap//2)

if __name__=='__main__':
    band()
    broad()
    launch()
