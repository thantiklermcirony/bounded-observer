"""R332 triangle response and refinement checks. No geometry library required."""
from itertools import permutations,combinations
from math import sqrt,atan,pi,exp,isclose
from random import Random


def rho(a,b,c):
    return sqrt(a*b*c/(a+b+c))


def share(x):
    r = rho(*x)
    return [2*atan(r/t)/pi for t in x]


def center(x):
    a,b,c = [1/t for t in x]
    return 1/(a+b+c+2*sqrt(a*b+a*c+b*c))


def star(x,d):
    m = [rho(x[(i+1)%3],x[(i+2)%3],d) for i in range(3)]
    return [(m[(i+1)%3]+m[(i+2)%3])/(d+x[i]) for i in range(3)]


def effective(x,d):
    lam = star(x,d)
    return [rho(x[i],x[j],d)/(x[i]+x[j])+lam[i]*lam[j]/sum(lam)
            for i,j in combinations(range(3),2)]


def recover(x,d,mass,p,q):
    lam = star(x,d)
    total = sum(lam)
    assert p!=q and 0<p<total/mass and 0<q<total/mass
    def measurement(i,j,z):
        w = rho(x[i],x[j],d)/(x[i]+x[j])
        return -w-lam[i]*lam[j]/(total-z*mass)
    def delta(i,j,z):
        return (measurement(i,j,0)-measurement(i,j,z))/z
    ratio = delta(0,1,p)/delta(0,1,q)
    z0 = (q-ratio*p)/(1-ratio)
    A,B,C = [delta(i,j,p)*(z0-p) for i,j in combinations(range(3),2)]
    v = [sqrt(A*B/C),sqrt(A*C/B),sqrt(B*C/A)]
    return [t*sum(v) for t in v], sum(v)**2/z0


def loop(a,b,c,d,wt):
    def J(x,y,z):
        Z = 1/x+1/y+1/z
        return wt*rho(x,y,z)/(pi*(x+y))+(1-wt)/(Z**2*x*y)
    def ratio(x,y):
        return J(a,x,y)/J(a,y,x)
    return ratio(b,c)*ratio(c,d)*ratio(d,b)


def check():
    rng = Random(332)
    for _ in range(500):
        x = [exp(rng.uniform(-2.5,2.5)) for _ in range(3)]
        assert isclose(sum(share(x)),1,abs_tol=1e-13)
        for a,b,c in permutations(x):
            h = 1e-4
            num = (share([a,b*exp(h),c])[0]-share([a,b*exp(-h),c])[0])/(2*h)
            assert isclose(num,rho(a,b,c)/(pi*(a+b)),abs_tol=2e-10)
        d = center(x)
        old = [rho(*x)/(x[i]+x[j]) for i,j in combinations(range(3),2)]
        assert max(abs(a-b) for a,b in zip(effective(x,d),old))<1e-12
        lo = effective(x,.8*d)
        hi = effective(x,.5*(d+min(x)))
        assert all(a<b<c for a,b,c in zip(lo,old,hi))
        b = star(x,d)
        z = sum(b)/.7
        guess,m = recover(x,d,.7,.2*z,.6*z)
        assert isclose(m,.7,rel_tol=1e-9)
        assert all(isclose(a,c,rel_tol=1e-9) for a,c in zip(b,guess))
    print('500 triples, 3000 cross derivatives, 500 neutral insertions and response recoveries passed.')
    x = [1,2,4]
    d = center(x)
    print('readings 1 2 4, shares',*(round(a,8) for a in share(x)))
    print('neutral inserted reading %.9f'%d)
    for scale in (.8,1,1.2):
        print('scale %.1f effective weights'%scale,*(round(a,8) for a in effective(x,d*scale)))
    print('loop a,b,c,d = 1, 0.02, 2, 80')
    for wt in (1,.5,0):
        val = loop(1,.02,2,80,wt)
        print('triangle fraction %.1f ratio %.7f'%(wt,val))
        assert (abs(val-1)<1e-12)==(wt in (0,1))
    x = [1]*3
    lam = star(x,center(x))
    print('equal originals, inserted %.8f, spoke %.8f, static pair %.8f'%(
        center(x),lam[0],effective(x,center(x))[0]))


if __name__=='__main__':
    check()
