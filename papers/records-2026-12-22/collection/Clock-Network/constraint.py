"""Independent retarded response and clock checks. Run with Python 3.10+."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, pi, cos, sin, exp
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'Local-Clock'))
from curvature import phase, point, atan, norm_integral, decay, sine


def bracket(x):
    y = x * 10**10
    return str(y // 1) + " " + str(-((-y) // 1))


def dot(v, w):
    return sum(a*b for a,b in zip(v,w))


def contract(f, g):
    return sum(dot(u,v) for u,v in zip(f,g))


def trace(f):
    return sum(row[i] for i,row in enumerate(f))


def mv(f,k):
    return [dot(row,k) for row in f]


def mul(f,g):
    cols = list(zip(*g))
    return [[dot(row,v) for v in cols] for row in f]


def tensor_check():
    labels = range(3)
    basis = [[[int((i,j) in [(a,b),(b,a)]) for j in labels] for i in labels]
             for a in labels for b in range(a,3)]
    cases=0
    for k,w in product(((1,0,0), (0,0,1), (1,2,-1), (3,-4,0), (2,2,1)),(0,1,3,5,7)):
        K=dot(k,k)
        P=[[int(i==j)-Q(k[i]*k[j],K) for j in labels] for i in labels]
        def stress(f):
            v=mv(f,k)
            return [[dot(v,k), *[w*x for x in v]],
                    *[[w*x, *[w*w*s for s in row]] for x,row in zip(v,f)]]
        for f,g in product(basis,repeat=2):
            T,U=stress(f),stress(g)
            assert mv(T,[-w,*k])==[0]*4
            Ut=[[x*(-1 if (i==0)!=(j==0) else 1) for j,x in enumerate(row)]
                for i,row in enumerate(U)]
            cov=contract(T,Ut)-Q(1,2)*(trace(T)-2*T[0][0])*(trace(U)-2*U[0][0])
            tt=contract(f,mul(P,mul(g,P)))-Q(1,2)*contract(f,P)*contract(g,P)
            a=dot(k,mv(f,k))
            b=dot(k,mv(g,k))
            d=dot(mv(f,k),mv(g,k))
            c=contract(f,g)-Q(1,2)*trace(f)*trace(g)
            t=Q(1,2)*(a*trace(g)+b*trace(f))
            local=2*d-t-(K+w*w)*c
            assert cov==K*K*tt+(K-w*w)*local
            # Scalar and vector constraints plus shift of the radiative tensor.
            sv=Q(a*b,2*K)+Q(w*w,K)*(t+Q(a*b,2*K)-2*d)
            assert sv-(K+w*w)*tt==local
            cases+=1
    print('conservation, retarded polynomial and gauge reduction',cases,'basis cases')


def spline(m, step, degree, x):
    """Derivative of m normalized uniform boxes of width step, centred at zero."""
    p=m-1-degree
    return sum((-1)**j*comb(m,j)*max(Q(0),x+(Q(m,2)-j)*step)**p
               for j in range(m+1))/(step**m * factorial(p))


def quad(receiver_order,time_order):
    # Direct, rational integration by degree-18 interpolation on each interval.
    # A forward-difference grid and integral of the falling factorial basis.
    order=18
    total=Q(0)
    for i in range(4):
        values=[spline(16,Q(2),receiver_order,Q(i*order+j,4*order))*
                spline(8,Q(1,4),time_order,Q(i*order+j,4*order))
                for j in range(order+1)]
        poly=[Q(1)]
        for m in range(order+1):
            area=sum(c*Q(order**r,r+1) for r,c in enumerate(poly))/4
            total+=values[0]*area
            values=[b-a for a,b in zip(values,values[1:])]
            poly=[(a-m*b)/(m+1) for a,b in zip([Q(0)]+poly,poly+[Q(0)])]
    return total


def check_phase():
    w2,w4=[spline(16,Q(2),r,0) for r in [2,4]]
    t0,t2=[spline(8,Q(1,4),r,0) for r in [0,2]]
    print('spatial derivatives',w2,w4,'time derivatives',t0,t2)
    contact=-200*(w4*t0/3+w2*t2)
    assert contact==-Q(189842041,714420)
    rad=-80*quad(5,0)
    assert rad==phase()
    full=200*(-quad(5,0)/15+2*quad(3,2)/3-quad(1,4))
    assert full==rad+contact
    print('contact phase',contact)
    print('outward integer brackets, multiply by 1e-10')
    print('radiation phase',bracket(rad))
    print('contact phase',bracket(contact))
    print('full phase, independent retarded integral',bracket(full))
    piL=16*atan(5,30)-4*atan(239,31)
    piH=16*atan(5,31)-4*atan(239,30)
    assert -piL<contact+84*piL<contact+84*piH<-piH/2
    l,h=norm_integral()
    nu0,nu1=80*l/piH,80*h/piL
    c0=Q((nu0*10**15)//1,10**15)
    c1=Q(-((-nu1*10**15)//1),10**15)
    assert 1<c0<c1<Q(12,10)
    theta=-80*point(Q(3,2),5)
    rlo,rhi=decay(c1/2,24),decay(c0/2,25)
    assert rhi<Q(57,100)
    qhi=(1-4*rlo*sine(theta,16))/18
    qlo=(1-4*rhi*sine(theta,17))/18
    print('single calibrated q',bracket(qlo).split()[0],bracket(qhi).split()[1])
    assert qhi<-Q(527,10000)
    assert (3-4*rhi)/18>Q(4,100)
    # The phase-sign inequality above is rational. This line is only illustrative.
    r=exp(-float(c0+c1)/4)
    delta=float(contact)+84*pi
    q=(3-2*cos(delta)-2*r*(sin(float(theta))+sin(float(theta)+delta)))/18
    print('uncorrected q > 0.04, numerical illustration %.9f'%q)
    print('two exposures q',bracket(qlo/6).split()[0],bracket(qhi/6).split()[1])
    return qhi


def pair_check(qhi):
    # Time-translated states have vanishing cross commutators.
    assert all(point(Q(64)+s,5)==0 for s in [0,Q(3,2),-Q(3,2)])
    # Rows A=(+,2), B=(-,0), C=(-,1) of the partially transposed matrix.
    pairs=[(0,1),(1,0),(2,1)]
    rows=[(1,2),(-1,0),(-1,1)]
    # displacement encoded in multiples of a/2,b/2
    v=[(0,0),(2,0),(0,2)]
    def diff(i,j):
        s,k=rows[i]
        t,l=rows[j]
        return v[k][0]-v[l][0], v[k][1]-v[l][1]+t-s
    for i,j in product(range(3),repeat=2):
        u,vv=pairs[i],pairs[j]
        assert sum(rows[m][1]!=0 for m in u)==1
        assert (0,0) in [diff(a,b) for a,b in zip(u,vv)]
    print('two-exposure block, common phase cancels, one zero displacement in each entry')
    mean=126000//6
    lower=Q((mean-20000)**2,2*mean)
    assert lower>23
    assert Q(1,2)+(Q(1,3)-qhi)/Q(161,100)>Q(738,1000)
    assert Q(708,1000)**2>Q(1,2)
    assert Q(1415,1000)**2>2 and (2+2*Q(1415,1000))/3==Q(161,100)
    h=2*20000*Q(15,1000)**2
    assert h==9
    assert sum(h**i/factorial(i) for i in range(40))>8000
    assert sum(lower**i/factorial(i) for i in range(40))>1000000
    assert Q(1,8000)+Q(1,1000000)<Q(1,7000)
    print('126000 ideal pairs, 20000 accepted, threshold 0.723, each tail < 1/7000')


def support_check():
    assert 36*42*128<2**18
    density=10*2**18
    mass=36*density*Q(4,3)*Q(22,7)*51**3
    metric=4*45*density*2*Q(22,7)*102**2
    assert mass<53*10**12 and metric<31*10**12
    print('extended static support, upper mass x sqrt(G)',int(mass)+1)
    print('upper trace-reversed amplitude x length / sqrt(G)',int(metric)+1)


if __name__=='__main__':
    tensor_check()
    pair_check(check_phase())
    support_check()
