"""Finite clock bounds for Drive.md. Exact rational calculations, T=hbar=1."""
from fractions import Fraction as Q
from math import isqrt

if not __debug__:
    raise SystemExit("Enable assertions.")


def moment(p2):
    # Six spherical averages, radius 1/120. Twice the power of omega is p2.
    d=6+p2
    x=Q(120**d,960*3)*(Q(1,d)+Q(1,12-d))
    n=isqrt(x.numerator//x.denominator)
    assert n*n<=x<(n+1)**2
    return n+1


def budget(delta):
    L=6
    h,g,j=[moment(i) for i in (-1,0,1)]
    B=g+2*h*L*2*j
    # M=1/delta^2. Initial clock momentum deviation pi/(sqrt(3)*delta).
    assert Q(22,7)**2<12
    width=(1+2*L)*delta
    speed=2*delta+2*L*B*delta**2
    state=2*L*2*width*B
    work=L*B*(2*speed+4*state+4*width)
    residual=2*B*(2*state+2*width)
    return (h,g,j),B,state,work,residual


def phases():
    # Delay of A. Test directional cross terms with discrete impulses.
    trials=0
    for frequency in [1,2,5]:
        for u in (-2,1,4):
            for v in (-3,0,2):
                A=[(1,u,2),(5,3,v)]
                B=[(2,-1,u),(4,v,3)]
                cross=da=db=0
                for ta,x,y in A:
                    for tb,j,k in B:
                        term=frequency*(x*j+y*k)
                        cross+=term
                        if ta>tb:
                            da+=2*term
                        else:
                            db-=2*term
                assert da-db==2*cross
                slope=Q(da+db,2)
                assert 2*(cross+slope)==2*da
                assert 2*(cross-slope)==-2*db
                trials+=1
    print(trials,"ordered-kick checks of the two work signs.")


if __name__=="__main__":
    phases()
    for p in (26,32):
        delta=Q(1,10**p)
        bounds,B,state,work,residual=budget(delta)
        print("clock half-width 1e-"+str(p)+", inertia 1e+"+str(2*p))
        print("one-particle norm ceilings",bounds,"field bound",B)
        print("vector %.5g, work per lab %.5g, residual %.5g, radiation %.5g"
              % (state,work,residual,2*work+residual))
    assert state<Q(1,10**15) and work<Q(1,10**5)
    assert 2*work+residual<Q(1,10**3)
    assert 2*Q(1414,1000)*Q(986,1000)*Q(998,1000)-6*state>Q(278,100)
    lower=Q(923,15360)/2-2*work
    assert lower>Q(3,100)
    print("For the second choice, score > 2.78 and per-lab parity work > 0.03.")
