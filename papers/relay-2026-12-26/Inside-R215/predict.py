"""One scalar observation on an initially flat patch. Exact rational residuals."""
from fractions import Fraction as F
from math import factorial

def plus(*args):
    p=[F(0)]*max(map(len,args))
    for a in args:
        for j,x in enumerate(a):p[j]+=x
    return p

def mul(a,b):
    p=[F(0)]*(len(a)+len(b)-1)
    for j,x in enumerate(a):
        if x:
            for k,y in enumerate(b):
                if y:p[j+k]+=x*y
    return p

def scale(a,c):
    return [c*x for x in a]

def coeffs(u,v,g):
    x,y=mul(u,u),mul(v,v)
    d=plus([1],x,y)
    force=scale(mul(mul(u,y),plus([1],y)),2*g)
    return mul(d,d),force

def residual(u,v,g):
    d,f=coeffs(u,v,g)
    dd=[i*(i-1)*x for i,x in enumerate(u) if i>=2]
    return plus(mul(plus(dd,scale(u,2),scale(v,-1)),d),scale(f,-1))

def enclosure(g):
    u,v=[F(1)],[F(0)]
    for j in range(0,40,2):
        a,b=residual(u,v,g),residual(v,u,g)
        d=(j+1)*(j+2)*4
        u.extend([0,-a[j]/d])
        v.extend([0,-b[j]/d])
    assert u[2]*2==-2 and u[4]*24==5 and u[6]*factorial(6)==-14+4*g
    vals=residual(u,v,g),residual(v,u,g)
    assert all(all(x==0 for x in p[:40]) for p in vals)
    error=max(sum(abs(z)/2**j for j,z in enumerate(p)) for p in vals)
    val=sum(x/F(2**j) for j,x in enumerate(u))
    print('gamma %.2f  endpoint %.12f   unrounded polynomial error below %.2g'%(g,val,2*float(error)))
    return val-error,val+error

if __name__=='__main__':
    low,mid,high=[enclosure(g) for g in (F(1,5),F(1,4),F(3,10))]
    margin=min(mid[0]-low[1],high[0]-mid[1])
    print('smaller separation %.8g'%float(margin))
    print('sufficient absolute sample error less than',int(margin*10**9/2),'times 1e-9')
    assert margin>F(1,10**6)
    for (left,right),displayed in zip((low,mid,high),(762738222329,762742558414,762746902060)):
        assert max(abs(endpoint-F(displayed,10**12)) for endpoint in (left,right))<F(1,10**12)
    # Worst-case limits in the bracket 1/5..3/10 after dividing energies by 4*pi.
    q=F(537536000,9009)
    cost=F(25000,77)+q/400
    gap=F(40**3,45)-cost
    assert gap>900 and 2*q-gap<119000
    a=F(1,2)-F(3,40)
    assert F(11,5)**2 > 2/a
    assert 4*F(3,10)*F(11,5)*119000**2/(a*900) < 10000**2
    assert 450/q>F(75,10000)
    print('Worst-case guarantee in [0.20, 0.30]. Radius 10000. Sign tolerance 0.0075 Q0.')
