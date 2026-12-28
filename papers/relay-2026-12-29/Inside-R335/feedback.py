"""R335 feedback. Driver computes no target angles. No experimental data."""
from cmath import exp
from math import atan,atan2,pi,sqrt,log
from itertools import permutations,product
from random import Random

def gains(ports):
    return [(x+ports[(i+1)%3])/(2*sum(ports)) for i,x in enumerate(ports)]

def launch():
    return [1+0j,complex(-.5,sqrt(3)/2),complex(-.5,-sqrt(3)/2)]

def signal(z,l):
    return sum(w*s for w,s in zip(l,z))

def tick(z,P):
    p=P/2
    t=[(x-p)/(1-p.conjugate()*x) for x in z]
    return [x/abs(x) for x in t]

def read(z,l):
    f=[x*y for x,y in zip(z,l)]
    return [(f[i-1]-f[i])/3 for i in range(3)]

def energy(z,l):
    return sum((1-2*l[(i+1)%3])*log(abs(z[i]-z[i-1])/2) for i in range(3))

def solve(u,seed=None,tol=1e-11,limit=200000):
    l=gains(u)
    z=launch() if seed is None else seed
    h=energy(z,l)
    h0=h
    P=signal(z,l)
    if seed is None:
        inferred=[1-2*(1+2*(P*z[(i+1)%3].conjugate()).real)/3 for i in range(3)]
        assert max(abs(x-y/sum(u)) for x,y in zip(inferred,u))<1e-13
    for n in range(limit+1):
        assert (n+1)*abs(P)**2<=-2*h0+1e-10
        if abs(P)<tol:return n,z,read(z,l),abs(P)
        q=tick(z,P)
        new=signal(q,l)
        Q=sum(v*x*y for v,x,y in zip(l,z,q))
        assert abs(2*new-P-P.conjugate()*Q)<1e-13
        if seed is None and n==0:
            R=abs(P)**2
            assert abs(new-((.5-R/4)*P+(.75-R/8)*P.conjugate()**2)/(1-P.conjugate()**3/8))<1e-13
        assert abs(new)<=abs(P)+1e-14
        h1=energy(q,l)
        assert h1-h>=abs(P)**2/2-1e-11
        z,P,h=q,new,h1
    raise AssertionError(('limit exceeded',u,abs(P)))

def law(u):
    # Only used after simulation.
    a,b,c=u
    return [2*atan(sqrt(b*c/(a*(a+b+c))))/pi for a,b,c in ((a,b,c),(b,c,a),(c,a,b))]

def orientations(r):
    # Measure each order directly by partitioning the readout circle.
    splits=[0,2*pi]
    for i in range(3):
        d=r[i]-r[i-1]
        assert abs(d)>1e-14
        t=(pi/2-atan2(d.imag,d.real))%pi
        splits.extend([t,t+pi])
    splits.sort()
    prob={k:0 for k in permutations(range(3))}
    for x,y in zip(splits,splits[1:]):
        if y-x<1e-15:continue
        ph=exp(.5j*(x+y))
        k=tuple(sorted(range(3),key=lambda i:(ph*r[i]).real))
        prob[k]+=(y-x)/(2*pi)
    return prob

def verify(u,seed=None):
    n,z,r,res=solve(u,seed)
    p=law(u)
    hist=orientations(r)
    e=res*sum(u)/min(u)
    assert e<1
    bound=log((1+e)/(1-e))/pi
    assert max(abs(2*v-p[k[1]]) for k,v in hist.items())<bound+1e-11
    rho=[abs(r[i]-r[i-1]) for i in range(3)]
    recovered=[sum(rho)/2-rho[(i+2)%3] for i in range(3)]
    assert max(abs(x-y/(2*sum(u))) for x,y in zip(recovered,u))<res/2+1e-14
    assert abs(sum(hist.values())-1)<1e-12
    return n,[sum(v for k,v in hist.items() if k[1]==i) for i in range(3)],bound

def transient(x,y):
    from math import sin,tan
    k=x/(x+y)
    l=gains((x,x,y))
    z=launch()
    last=[]
    final=law((x,x,y))[2]
    for n in range(30000):
        u=z[1].real
        P=signal(z,l)
        obs=sum(v for key,v in orientations(read(z,l)).items() if key[1]==2)
        assert abs(tan(pi*obs/2)-(2*k-u)/(3*sqrt(1-u*u)))<1e-10
        if not n:
            assert abs(3*sqrt(3)*tan(pi*obs/2)-1-4*sin(pi*final/2))<1e-13
        if n:assert abs(obs-final)<=abs(last[-1]-final)+1e-13
        last.append(obs)
        if abs(obs-final)<1e-7 and n>=3:break
        z=tick(z,P)
    ratio=(last[-1]-last[-2])/(last[-2]-last[-3])
    assert abs(ratio-k)<2e-4,(x,y,ratio,k,n)
    print('%3d %3d   %.9f  %.9f  %.9f  %.9f  %.9f  %d'%(
          x,y,last[0],last[1],final,ratio,k,n))
    return ratio

def main():
    print('Residual threshold 1e-11. Cyclic gains, uniform readout, equal-spaced initial phases.')
    print('a b c | ticks | middle A B C | residual-based upper bound on middle error')
    for u in [(1,1,1),(1,3,7),(2,5,11),(2,3,5),(1,37,37),(37,1,1),(1,512,512),(512,1,1)]:
        steps,prob,b=verify(u)
        print(*u,'|',steps,'|',' '.join('%.10f'%v for v in prob),'| %.2g'%b)
    rng=Random(335)
    cases=0
    for u in product((1,2,7,25),repeat=3):
        for j in range(3):
            seed=[exp(2j*pi*rng.random()) for _ in range(3)]
            verify(u,seed)
            cases+=1
    print(cases,'asymmetric launch tests passed for all six ranks.')
    print('x   y     U0           U1           U_limit      late ratio   prediction   tick')
    for y in (2,3,7,25,64):
        assert abs(transient(1,y)+transient(y,1)-1)<3e-4
    z=[1+0j,-1+0j,-1+0j]
    l=gains((1,1,1))
    assert tick(z,signal(z,l))==z and abs(signal(z,l))>.3
    print('Negative control: coincident antipodal launch stays stuck with nonzero residual.')
    print('These are simulations, not physical readings.')

if __name__=='__main__':
    main()
