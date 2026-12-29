"""R392. Initial rates and finite responses of the network selection model.

Natural logarithms. beta=1 in all time and energy displays. Standard library.
The rare angle is never passed to a trigonometric function at fixed physical
time. Its entire contribution is bounded by its probability.
"""
from math import comb, cos, cosh, exp, expm1, fsum, log, log1p, pi, sin


def weights(n):
    return [comb(n, k)/(1 << n) for k in range(n+1)]


def mean(p, f):
    return fsum(a*b for a, b in zip(p, f))


def rate_profile(n, G):
    # Solve for the log ratio d0, not the vanishing endpoint weight.
    p = weights(n-1)
    def gaps(d):
        r = exp(-d)
        u = -expm1(-d)
        return [d]+[log1p(u/(k*u+r)) for k in range(1, n)]
    lo, hi = 0., (1 << n)*G
    for _ in range(90):
        mid = (lo+hi)/2
        if mean(p, gaps(mid)) < 2*G:
            lo = mid
        else:
            hi = mid
    d = gaps((lo+hi)/2)
    r, u = exp(-d[0]), -expm1(-d[0])
    # Values smaller than machine range are immaterial in regular terms.
    # The exceptional endpoint energy is retained separately using d[0].
    h = [d[0]+log((2*r+n*u)/2)]
    h += [log((2*r+n*u)/(2*(r+k*u))) for k in range(1,n+1)]
    pn = weights(n)
    C = mean(pn, h)
    reg = mean(p[1:], d[1:])/2
    assert abs(mean(p,d)/2-G)<2e-13
    assert abs(mean(pn, [(1-2*k/n)*x for k,x in enumerate(h)])-G)<2e-13
    assert abs(mean(pn, [exp(-x) for x in h])-1)<2e-13
    assert reg<=2/n
    assert G-log1p(1/n)-2e-13 <= C <= G+2e-13
    assert abs((h[0]-h[-1])-d[0]-log(r+n*u)) < 1e-12*max(h[0],1)
    return C, h[0]-h[-1], reg, p, d


def finite_width(n, w, G):
    p = weights(n)
    m = [2*k/n-1 for k in range(n+1)]
    assert 0<G<w*mean(p,map(abs,m))/2
    C, width, _, _, _ = rate_profile(n,G)
    if width <= w:
        return C,width
    def candidate(lam):
        # The Gibbs weights, divided by uniform weights, have upper cap U.
        # The lower cap is U*exp(-w).
        def clipped(U):
            return [min(U,max(U*exp(-w),1+lam*x)) for x in m]
        lo,hi=1.,float(1<<n)
        for _ in range(80):
            mid=(lo+hi)/2
            if mean(p,clipped(mid))<1:
                lo=mid
            else:
                hi=mid
        q=clipped((lo+hi)/2)
        return mean(p,[x*log(a) for x,a in zip(m,q)]),q
    lo,hi=0.,1.
    while candidate(hi)[0]<G:
        hi*=2
        assert hi<1e9
    for _ in range(70):
        mid=(lo+hi)/2
        if candidate(mid)[0]<G:
            lo=mid
        else:
            hi=mid
    lam=(lo+hi)/2
    g,q=candidate(lam)
    assert abs(g-G)<1e-11 and abs(mean(p,q)-1)<1e-11
    f=[log(max(q)/a) for a in q]
    assert max(f)<=w+1e-10
    for x,a,z in zip(m,q,f):
        grad=1+lam*x-a
        if z<1e-9:
            assert grad>=-1e-9
        elif z>w-1e-9:
            assert grad<=1e-9
        else:
            assert abs(grad)<1e-9
    C=-mean(p,map(log,q))
    assert abs(C-(mean(p,f)+log(mean(p,[exp(-a) for a in f]))))<1e-10
    return C, max(f)


def I(x):
    if x==1:
        return log(2.)
    return ((1+x)*log1p(x)+(1-x)*log1p(-x))/2


def threshold(n, G, t):
    p=weights(n)
    end=int(n*(1-t)/2)
    mass=fsum(p[:end+1])
    c=mean(p[:end+1],[1-2*k/n for k in range(end+1)])
    w=G/c
    C=w*mass+log1p(mass*expm1(-w))
    assert mass<=exp(-n*I(t)+1e-10)
    assert abs(w*c-G)<1e-12
    return C,log(w)/n


def restored(n, G):
    # Integer multiples of d=2G. No rounding of huge angles.
    f=[-(k%4) for k in range(n+1)]
    f[0]+=4*sum(comb(n-1,k) for k in range(3,n,4))
    gaps=[f[k]-f[k+1] for k in range(n)]
    assert all(gap%4==1 for gap in gaps)
    assert sum(comb(n-1,k)*gap for k,gap in enumerate(gaps)) == 1<<(n-1)
    p=weights(n)
    z=mean(p,[exp(-2*G*x) for x in f])
    return 2*G*mean(p,f)+log(z)


def main():
    G=.25
    print("beta=1, g=1/4. Fixed-time signal excludes the rare term of magnitude at most p0.")
    print(" n     C          width        regular g   regular A(1)  p0")
    for n in (4,8,16,32,64,128,512):
        C,width,reg,p,d=rate_profile(n,G)
        A=mean(p[1:],map(sin,d[1:]))
        assert abs(A)<=2*reg+1e-12
        print("%3d %.9f  %.5e  %.9f  %.9f  %.3e"%(n,C,width,reg,A,p[0]))
        if n>=64:
            assert abs(n*(G-C)-.5)<.01
            assert abs(width/(1<<n)-G)<2/n
    print("n=8. Band-constrained minima, target g=1/4.")
    costs=[]
    for w in (2.,4.,8.,16.,32.):
        C,width=finite_width(8,w,G)
        print("cap %5.1f  attained width %11.7f  price %.9f"%(w,width,C))
        costs.append(C)
    assert all(x>y for x,y in zip(costs,costs[1:]))
    assert abs(costs[-1]-rate_profile(8,G)[0])<1e-10
    for t in (.25,.5,.75,1.):
        C,r=threshold(512,G,t)
        print("threshold %.2f  n=512 (C, log width/n) %.6f %.6f  limits %.6f %.6f"%
              (t,C,r,G/t,I(t)))
        assert abs(r-I(t))<.02 and abs(C-G/t)<.08
    # At the longer observation scale t=n*u/2 the regular rotation approaches u.
    n=512
    _,_,reg,p,d=rate_profile(n,G)
    t=n*pi/4
    a=mean(p[1:],[sin(t*x) for x in d[1:]])
    b=mean(p[1:],[cos(t*x) for x in d[1:]])
    assert abs(a-1)+abs(b)<.01
    print("n=512, t=n*pi/4. Regular A %.7f, B %.7f"%(a,b))
    for n in (1,2,3,4,5,8,16,64,128,512):
        c=restored(n,G)
    assert abs(c-(G+log(cosh(G))+log(cosh(2*G))))<1e-11
    print("Restored signal. Integer gap checks for ten sizes. n=512 cost %.9f." % c)
    # Analytic confidence bounds, not observations.
    assert 2**(-63)+4/64 < .063
    assert .5-.5**3/6>.47
    f=exp(-512*(.25-.063)**2/2)
    m=exp(-512*(.47-.25)**2/2)
    print("N=512. False flag below %.9f, miss below %.9f (rounded up)."%
          (f+1e-9,m+1e-9))
    assert f<.00013 and m<.0000042


if __name__=="__main__":
    main()
