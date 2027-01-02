"""Check the crossed echo construction in an unknown display. Python standard library only."""
from math import log,exp,cosh,sinh,acosh,sqrt
from fractions import Fraction as F
from itertools import permutations

def main():
    mat=[[1,1,F(1,4)],[1,5,2],[4,1,5]]
    det=sum((-1)**sum(perm[j]>perm[k] for k in range(3) for j in range(k))*
            mat[0][perm[0]]*mat[1][perm[1]]*mat[2][perm[2]] for perm in permutations(range(3)))
    assert det==F(85,4)
    print('Exact norm of 4y^2+y+1 =',det)
    l,h=1.,1.5
    for _ in range(60):
        m=(l+h)/2
        if 4*m**3-4*m-1>0:h=m
        else:l=m
    y=(l+h)/2
    r=2*acosh(y)
    z=acosh(y+.5)
    print('y %.10f r %.10f z %.10f'%(y,r,z))
    rays=[(1.,0.,0.),(cosh(r),sinh(r),0.),(cosh(r),-sinh(r),0.),
          (cosh(r),0.,sinh(r)),(cosh(r/2),0.,sinh(r/2))]
    # Direct null flights, not log-distance computations
    def leg(i,j,t):
        base,a,b=rays[i]
        c,x,y=rays[j]
        def margin(u):
            return u*c-t*base-sqrt((u*x-t*a)**2+(u*y-t*b)**2)
        lo,hi=t*base/c,20*t
        assert margin(lo)<0<margin(hi)
        for _ in range(58):
            mid=(lo+hi)/2
            if margin(mid)>0:hi=mid
            else:lo=mid
        return (lo+hi)/2
    def echo(i,j,t=1.):return leg(j,i,leg(i,j,t))
    O,A,B,C,E=range(5)
    P,Q=2*r,2*z
    assert abs(log(echo(A,O))-P)<1e-12 and abs(log(echo(A,E))-Q)<1e-12
    for i,j,n,k,m in [(O,A,1,B,1),(O,A,1,C,1),(A,B,1,O,2),(A,C,2,O,3),
                        (B,C,2,O,3),(O,E,2,A,1),(E,A,1,B,1)]:
        def laps(j,n):
            s=1.
            for _ in range(n):s=echo(i,j,s)
            return s
        assert abs(log(laps(j,n)/laps(k,m)))<1e-12
    print('Seven echo ties from direct null flights in 2+1 dimensions')
    print('A clock interval end/start %.8f, single return multipliers %.8f and %.8f'%(
        exp(P+Q),exp(P),exp(Q)))
    def display(u):return u**.71+1.3*log(u)+.2*sin_small(u)
    def sin_small(u):return u/(1.+u)
    start=1.
    for N in [8,16,32,64,128,256,512,1024]:
        points=[(0.,display(start)),(P+Q,display(start*exp(P+Q)))]
        x=0.
        for _ in range(N-1):
            s=display(exp(x))
            x=x+P if s < display(exp(Q)) else x-Q
            assert 0<=x<P+Q
            points.append((x,display(exp(x))))
        points.sort(key=lambda a:a[1])
        gaps=[b[0]-a[0] for a,b in zip(points,points[1:])]
        assert min(gaps)>0
        print('%4d intervals  largest ratio bracket %.9f  log gap %.9f'%(N,exp(max(gaps)),max(gaps)))
    # A monotone display commuting with P alone can visibly violate Q.
    from math import sin,pi
    def warp(t):return t*exp(.1*sin(2*pi*log(t)/P))
    assert .1*2*pi/P<1
    assert abs(warp(exp(P))/warp(1)-exp(P))<1e-12
    print('Wrong clock preserving P, relative mismatch on Q %.7f'%(warp(exp(Q))/warp(1)/exp(Q)-1))

if __name__=='__main__':main()
