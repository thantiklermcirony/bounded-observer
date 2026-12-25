"""Exact rational checks of selected order margins under varying per-trip delays."""
from fractions import Fraction as F


def poly(p, x):
    return sum(c*x**i for i, c in enumerate(p))


def S(a, n):
    return sum(a**i for i in range(n))


def constants(x):
    a, b = 1+x, 1+5*x/3
    return a, b, a**4, a**5, b**3, S(a, 4), S(a, 5), S(b, 3)


def envelope(x):
    a, b, d, j, l, u, v, t = constants(x)
    return 27*((4+2*l)*j+d-l), 54*((t+u)*j+v*(l-d))


def high(y):
    a, b, d, j, l, u, v, t = constants(y+F(1, 4))
    return 3+3*(d+j)-l-F(6, 7)*(t+u+v)


def optimum():
    n = [162,1053,3357,6803,9287,8512,5020,1700,250]
    h = [378,2754,8286,13574,13360,8032,2720,400]
    large = [F(24001,27648),F(54871,2304),F(113609,2016),
             F(11069,216),F(585,28),F(3)]
    # Identities between polynomials of degree <= 8. Nine distinct points suffice.
    for i in range(9):
        x = F(i, 13)
        assert envelope(x) == (poly(n,x),poly(h,x))
        assert high(x) == poly(large,x)
        a,b,d,j,l,u,v,t = constants(x)
        assert l-d == x+7*x**2/3+17*x**3/27-x**4
    assert min(large)>0
    derivative = [sum(ni*hj*(i-j) for i,ni in enumerate(n)
                      for j,hj in enumerate(h) if i+j==k+1) for k in range(15)]
    assert max(derivative[:2]) < 0 < min(derivative[2:])
    # Divide by x^2. Every nonconstant term increases on x>0.
    lo,hi = F(0),F(1,4)
    for _ in range(72):
        mid = (lo+hi)/2
        if poly(derivative,mid)<0:
            lo = mid
        else:
            hi = mid
    assert poly(derivative,lo) < 0 < poly(derivative,hi)
    low,high_bound = poly(n,lo)/poly(h,hi), poly(n,hi)/poly(h,lo)
    assert F('0.4104360505') < low < high_bound < F('0.4104360507') < F(3,7)
    assert F('0.1213') < lo < hi < F('0.1215')
    # Rational endpoint bounds guarantee a physically forward construction at the root.
    al,bl,dl,jl,ll,ul,vl,tl = constants(lo)
    ah,bh,dh,jh,lh,uh,vh,th = constants(hi)
    f0_min = (1+2*low*vl)/jh
    f4_min = dl*f0_min-2*high_bound*uh
    fast_min = (1+f4_min)/dh
    assert f0_min>3 and f4_min>1
    assert fast_min > 2*high_bound and fast_min*ul-1-lh > 0
    print("Positive derivative root x in (0.1213,0.1215).")
    print("Minimum lies strictly between 0.4104360505 and 0.4104360507.")
    print("Derivative sign pattern -- followed by 13 positive coefficients.")
    return low,high_bound


def witness(x):
    a,b,d,j,l,u,v,t = constants(x)
    num,den = envelope(x)
    e = num/den
    f0 = (1+2*e*v)/j
    f4 = d*f0-2*e*u
    c = (1+f4)/d-e
    k = ((c+e)*u-1-l)/t+e
    assert f0>3 and f4>1 and c>e and k>e
    # Three actual signal speeds and constant recession in the candidate chart.
    L,C,R = F(-1),F(3,7),F(1)
    sender = (1-a)/(1+a)
    separation = F(1,100)
    assert (1/C-1/L)/(1/R-1/L)==F(5,3)
    def path(x0,speed,stretch,offset,count):
        delay = (1+sender)*offset-separation*(1+1/speed)
        assert delay>0
        times = [x0]
        for _ in range(count):
            t0 = times[-1]
            meeting = t0+(separation-sender*t0)/speed
            reply = meeting+delay
            home = (separation-L*reply)/(sender-L)
            assert t0<meeting<reply<home and home==stretch*t0+offset
            times.append(home)
        return times
    a0,b0 = path(0,R,a,c+e,5),path(f0,R,a,c-e,5)
    x0,y0 = path(1,C,b,k-e,3),path(f0-1,C,b,k+e,3)
    launches = [a0[0],x0[0],y0[0],b0[0]]
    finals = [x0[3],a0[4],b0[4],a0[5],b0[5],y0[3]]
    assert b0[5]-a0[5]==1
    for marks in (launches,finals):
        assert min(y-x for x,y in zip(marks,marks[1:]))==1
    print("Adversarial A=1.1214, r=5/3, error %.12f" % float(e))
    print("Launch marks:",*(f"{float(z):.6f}" for z in launches))
    print("Output marks:",*(f"{float(z):.6f}" for z in finals))
    return e


def stationary():
    # At error 1/8 the upper bracket endpoint can pass the selected test.
    for e in (F(1,8), F(1,8)+F(1,1000000)):
        f=F(10)
        c=5*f/3+(16*e-2)/6
        assert 3*c-4*f>=2
        assert 5*f-3*c+16*e>=2
        assert (c/f>F(5,3))==(e>F(1,8))
    print("Stationary upper endpoint at 1/8 and failure above it checked.")


def nominal():
    launch = [0,F(1,2),F(51,2),26]
    def walk(x,a,c,n):
        return x*a**n+c*S(a,n)
    a,x,y,b = launch
    end = [walk(x,4,27,3),walk(a,2,41,4),walk(b,2,41,4),
           walk(a,2,41,5),walk(b,2,41,5),walk(y,4,27,3)]
    assert end==[599,615,1031,1271,2103,2199]
    assert min(v-u for u,v in zip(launch,launch[1:]))==F(1,2)
    assert min(v-u for u,v in zip(end,end[1:]))==16
    print("R150 launch spacing minimum 1/2 and completion spacing minimum 16.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    nominal()
    stationary()
    low,high_bound = optimum()
    e = witness(F('0.1214'))
    assert 0 < e-low < F(1,10**9)
    print("PASS")
