"""Certified finite search with python-flint. No floating-point decisions."""
from flint import arb,ctx
from math import comb

ctx.prec=92
n=450
bits=arb(2).log()
X=[(arb(n-2*k)/n,arb(comb(n,k)*(1 if 2*k==n else 2))/2**n) for k in range(n//2+1)]

def enclose(a,order=0):
    # Sum only nonnegative means, including their multiplicity.
    rows=[]
    for x,b in X:
        v=a*x
        c=v.cosh()
        w=b*c**n
        t=v.tanh()
        u=n*x*t
        g=2*n*c.log()-a*u
        if order:
            j=n*x*x*(1-t*t)
            l=-2*j*x*t
            h=u-a*j
            rows.append((w,g,u,j,l,h))
        else:rows.append((w,g))
    z=sum(t[0] for t in rows)
    eg=sum(t[0]*t[1] for t in rows)/z
    if order==0:return z.log(),eg,rows[0][0]/z
    eu=sum(s[0]*s[2] for s in rows)/z
    eb=sum(s[0]*s[3] for s in rows)/z
    d=a*eb-sum(w*(g-eg)*(u-eu) for w,g,u,b,l,h in rows)/z
    sec=eb+sum(w*(a*l+(a*b-h)*(u-eu)-(g-eg)*(b-eb)-(g-eg)*(u-eu)**2)
               for w,g,u,b,l,h in rows)/z
    return d,sec

def num(n,d=10**9):
    return arb(n)/d

if __name__=='__main__':
    left=num(1043122862)
    right=num(1043122864)
    assert enclose(left,1)[0]>0 and enclose(right,1)[0]<0
    z,g,_=enclose((left+right)/2)
    bound=z-g
    assert bound>num(2423394683)*bits
    # 1.04 through 1.046 inclusive, by adaptive rational bisection.
    count=0
    def negative(lo,hi):
        global count
        mid=(lo+hi)/2
        q=arb(mid,(hi-lo).upper())
        if enclose(q,1)[1]<0:
            count+=1
        else:
            assert hi-lo>num(10)
            negative(lo,mid)
            negative(mid,hi)
    negative(num(104,100),num(1046,1000))
    print('intervals proving strict concavity on [1.040,1.046]',count,flush=True)
    # Enclose score at the maximum by its small distance to the midpoint.
    slope,_=enclose(arb((left+right)/2,num(3)),1)
    assert (bound+abs(slope)*num(3))<num(2423394685)*bits
    print('maximum inside (1.043122862,1.043122864), bits in (2.423394683,2.423394685)',flush=True)
    count=0
    def discard(lo,hi,glo,zhi):
        global count
        if zhi-glo<bound:
            count+=1
            return
        assert hi-lo>num(1)
        mid=(lo+hi)/2
        zm,gm,_=enclose(mid)
        discard(lo,mid,glo,zm)
        discard(mid,hi,gm,zhi)
    for lo,hi in [(arb(0),num(104,100)),(num(1046,1000),arb(5))]:
        discard(lo,hi,enclose(lo)[1],enclose(hi)[0])
    print('intervals excluded by monotonic terms on [0,1.040] and [1.046,5]',count,flush=True)
    tail=1-enclose(arb(5))[2]
    assert tail<num(3,100)
    t=num(3,100)
    upper=bits-t*t.log()-(1-t)*(1-t).log()+t*arb(n+1).log()
    assert upper<2*bits<bound
    print('tail above 5 excluded by the count entropy bound')
