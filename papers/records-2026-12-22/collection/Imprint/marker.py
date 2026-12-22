"""Marker.md: propagation inequalities, Galerkin bound and angular data test.

Python 3, standard library for the bounds. NumPy and SciPy for the survey.
"""
from fractions import Fraction as Q
from math import factorial, isqrt
from pathlib import Path
import sys

A, C, Y = Q('.00080594'), Q('.00034124'), 10600
lo, hi = Q('1.5'), Q('1.75')
w, de = Q('1e-7'), Q('.000016')
e0 = Q('.00003')
hl, rmax, rmin = Q('.029'), Q('19'), Q('12.9')
bmin, bmax, rad = Q('2.5'), Q('9.6'), Q('1.5')
vel = Q('.578')
eps = Q('.00046')
yref = Q('1.61')
cs = Q('194')


def root(x, up=True):
    n = 10**10
    return Q(isqrt((x*n*n)//1)+int(up),n)


def exp_up(x):
    assert 0 <= x < 2
    return sum(x**i/factorial(i) for i in range(11)) + x**11/factorial(11)/(1-x/12)


def F(s):
    d2=4*s*s+9*s**4
    return (root(d2)+root(4+d2))/2


def envelope():
    assert 1/(1-e0)<(1+de)**2 and 1/(1+e0)>(1-de)**2
    assert sum(Q(10)**i/factorial(i) for i in range(12))>Y
    assert Q('18.4')>A/(7*C*root(C,False))
    assert Q('.00174')>2*de/root(C,False)
    assert Q('.4')/root(C*(1-e0)*lo,False)<Q('17.7')
    assert (hi/Y)**2<Q('3e-8')
    assert hl**2 < w*92**2
    assert Y*root(A+C*yref**3)/yref**2<cs
    # Ruler distances in the z=0.50 ... 0.75 shell.
    n=100
    left=sum((hi-1)/root(A+C*(1-e0)*(1+i*(hi-1)/n)**3,False)/n for i in range(n))
    right=sum((lo-1)/root(A+C*(1+e0)*(1+i*(lo-1)/n)**3)/n for i in range(1,n+1))
    assert left<rmax and right>rmin
    assert Q('.299')**2>Q(4,45)
    assert Q('.448')**2>Q(1,5)
    assert Q('.19')**2>Q(1,28) and vel**2>Q(1,3)
    # Window example, sin(pi*(r-13.2)/4.8) on [13.2,18].
    a, d= Q('13.2'), Q('4.8')
    right2=sum((hi-1)/root(A+C*(1+e0)*(1+i*(hi-1)/n)**3)/n for i in range(1,n+1))
    left2=sum((lo-1)/root(A+C*(1-e0)*(1+i*(lo-1)/n)**3,False)/n for i in range(n))
    assert left2<a<a+d<right2
    assert Q(22,7)/d*(a+d)/a < rad
    # Dust invariant: T' = T_s below. Check at five rational ratios.
    mat=lambda a,b,c,d: ((a,b),(c,d))
    def add(U,V):
        return tuple(tuple(a+b for a,b in zip(u,v)) for u,v in zip(U,V))
    def mul(U,V):
        return tuple(tuple(sum(a*b for a,b in zip(u,v)) for v in zip(*V)) for u in U)
    def scale(c,U):
        return tuple(tuple(c*a for a in u) for u in U)
    O=mat(0,1,-1,0)
    D=mat(1,0,0,-1)
    for s in map(Q,('0','.1','.9','1','3')):
        T=mat(1-3*s*s,-s,3*s,1)
        inv=mat(1,s,-3*s,1-3*s*s)
        Tp=mat(-6*s,-1,3,0)
        assert mul(T,inv)==mat(1,0,0,1)
        assert add(mul(T,add(O,scale(2*s,D))),scale(-s*s,Tp))==mul(O,T)
        J=mul(add(mul(T,D),scale(-s/2,Tp)),inv)
        assert J==mat(1-Q(9,2)*s*s,(5*s-9*s**3)/2,Q(9,2)*s,Q(9,2)*s*s-1)
    print("Distances, window, background and transformed wave identities passed.")


def transfer(b,y):
    si=root(C*Y)/(2*b)
    sy=root(C*y)/(2*b)
    sx=root(C*hi)/(2*b)
    err=sum(c*(10*de*si**p+A*sy**p/(C*y**3*(6-p)))
            for p,c in enumerate([1,Q('3.5'),Q('4.5'),Q('2.25')]))
    return F(si)*F(sx)*exp_up(err)


def optics(b):
    E=transfer(b,1)*hi/Y
    g=2*E/root(5*(b*b/w-3),False)
    Qs=2*vel*E+108*g
    X=Q('.0071')
    B=(g*X/2+Qs*X*X/6)/(1-X*X/6)
    z=g*X
    count=2*B+3*g/92+2*z
    return z,count


def short():
    print("b floor   growth over y/Y   redshift G    counts G   counts M band   inverse-k M")
    for b in map(Q,('1','1.25','2','2.5','5','10','30','100')):
        a=transfer(b,lo)
        z,g=optics(b)
        E=a*hi/Y
        M=g+E*(1+vel+vel*(rad+bmax)/hl)
        inv=cs*(g/bmin+E*((1+vel)/bmin+vel*(1+rad/bmin)/hl))
        print('%7.2f   %14.7g   %10.4g   %9.4g    %10.6f    %10.6f'
              %tuple(map(float,(b,a,z,g,M,inv))))
        if b>=Q('2.5'):
            assert a<Q('1.74') and z<Q('4e-10') and g<Q('1e-8')
            assert M<Q('.065') and inv<Q('1.83')
        if b>=Q('1.25'):
            assert M<Q('.115') and inv<Q('3.22')
    assert cs*eps/bmin<Q('.036')


def low_one(a,b):
    # outward over [a,b]; F and s decrease with b. At a=0 use contraction.
    energy=Q(1)
    if a:
        fi=F(root(C*Y)/(2*a))
        for y in [hi,Q(2),Q('2.5'),Q(3),Q(4),Q(6),Q(8),Q(12),Q(16),Q(24),Q(32)]:
            fy=F(root(C*y)/(2*a))
            diff=b*(Q('18.4')/y**3+Q('.00174'))/root(y,False)
            energy=min(energy,y*fi*fy/Y+diff)
    K=b/hl
    z=rmax*b
    m=min(1,Q('.224')*z*z)
    v0=min(Q('.448')*z,Q('.299')*z+Q('.19')*z*z)
    v=min(vel,v0)
    cv=min((2+2/(rmin*hl))*vel,(2+2/(rmax*hl))*v0)
    a0=m+K*v
    a1=K*min(Q('.448'),Q('.299')+m/3)+cv
    zlim=Q('17.7')*b+Q('3e-8')
    return eps+min(energy*root(a0*a0+a1*a1),energy*a0+a1*zlim)


def low():
    print("Long waves, including metric and both initial quadratures.")
    edges=list(map(Q,('0','.02','.04','.08','.16','.32','.64','1.25','2.5')))
    for a,b in zip(edges,edges[1:]):
        n=128
        mx=max(low_one(a+(b-a)*i/n,a+(b-a)*(i+1)/n) for i in range(n))
        print('%.3f .. %.3f   %0.7f'%(float(a),float(b),float(mx)))
        assert mx<Q('1.4')


def angular():
    # Witness coefficients rounded to 1e-4. Optimizer is not needed for replay.
    sys.dont_write_bytecode=True
    sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Origin'))
    from power import survey, sample, SCALE, UNIT, H2
    import numpy as np
    coeff={
        'ngc': ([98,67,127,147,193,198,208,219],[3,-12,3,-23,-2,-40,49,14]),
        'sgc': ([1,23,63,76,142,155,191,127],[2,-34,13,25,-16,-53,19,5])
    }
    print("Replayed BOSS norm lower bounds, conditional on the angular response.")
    print("cap   noise     q     total rms   inverse-k rms of addition to isotropic counts")
    for cap in survey.CAPS:
        raw=survey.unpack(survey.read(cap),'linear')
        aa,bb=np.array(coeff[cap])*1.e-4
        z=5*np.abs(aa)+9*np.abs(bb)
        assert z.max()<.15
        loss=(5*aa**2+9*bb**2)/(1-z)
        # sufficient completion of the square
        assert np.all(loss>=(5*aa**2+9*bb**2)/(1+loss-z))
        for noise in (0.,-.2,.2):
            k,d,c=sample(raw,noise=noise)
            assert len(k)==8 and k[0]*SCALE>float(bmin) and k[-1]*SCALE<float(bmax)
            dk=np.diff(k)
            gram=(np.diag(2*(np.r_[0.,dk]+np.r_[dk,0.]))+
                  np.diag(dk,-1)+np.diag(dk,1))/6
            scaling=Y*np.sqrt(H2)/float(yref)**2
            assert scaling<float(cs)
            ell=(np.kron(np.eye(3),gram)@np.r_[-loss,aa,bb]
                 *UNIT*(scaling/SCALE)**2/(2*np.pi**2))
            # Two point Gauss integrates k^2 times both linear interpolation weights exactly.
            w=np.zeros_like(d)
            for u in (.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)):
                qk=k[:-1]+u*dk
                w[:7]+=dk*qk**2*(1-u)/2
                w[1:8]+=dk*qk**2*u/2
            w*=UNIT/(2*np.pi**2)
            assert np.isclose(w.sum(),UNIT*(k[-1]**3-k[0]**3)/(6*np.pi**2))
            for q in ([24,36,48] if not noise else [36]):
                def lower(f):
                    return np.sqrt(max(0,f@d-np.sqrt(q*(f@c@f))))
                rms,extra=lower(w),lower(ell)
                print('%s  %+.1f    %2d     %.7f     %.7f'%(cap,noise,q,rms,extra))
                if q==36 and not noise:
                    assert rms>(.60 if cap=='ngc' else .58)
                    assert extra>(.80 if cap=='ngc' else .56)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit("Enable Python assertions.")
    envelope()
    short()
    low()
    angular()
    print('All checks passed.')
