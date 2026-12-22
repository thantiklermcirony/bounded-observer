"""Finite interval and scale check. Python 3.12, python-flint 0.9.0."""
from flint import arb as F,ctx
from functools import lru_cache
if not __debug__:
    raise RuntimeError('Run without -O')
ctx.prec=128
Q=F.pi()/2
def line(desc,*args):
    print(desc,*[a.str(11,radius=False) for a in args])
# Expand (1-z cos^2 a)^(-3/2), z=d/(1+d). The density decreases in t.
terms=96
coef=[F(1)]
for i in range(1,terms):
    coef.append(coef[-1]*(2*i+1)*(2*i-1)/(4*i*i))
cw=[c/(2*i+2) for i,c in enumerate(coef)]
@lru_cache(None)
def response(t0,x):
    t=F(t0)
    assert t-1>x>=0
    d=((t-1)**2-x**2)/(4*t)
    z=d/(1+d)
    a=(1-1/t)/2
    assert z>0 and z<F('.73') and a>0 and a<1
    h=F(0)
    for i in reversed(range(terms)):
        h=h*z+coef[i]-a*cw[i]
    scale=Q*t.sqrt()/(2*(1+d)*(1+d).sqrt())
    return scale*h,scale*(h+z**terms/(1-z))
def at(t):
    return [response(t,x)[i] for i,x in ((0,1),(1,2),(0,4),(1,5))]
def out(x,upper):
    v=x*10**6
    y=int((v.ceil() if upper else v.floor()).unique_fmpz())
    assert (F(y)/10**6>x if upper else F(y)/10**6<x)
    return '%d.%06d'%(y//10**6,y%10**6)
def display(t,v):
    print('row',t,*[out(x,i%2) for i,x in enumerate(v)])
p,q=response(4,1)[0],response(4,2)[1]
display(4,[p,q])
for t in (7,8,10,12):
    a,b,c,d=at(t)
    assert a<b<c<d
    display(t,[a,b,c,d,(c-b)**2,(d-a)**2,a*a+c*c,b*b+d*d,(a+c)**2,(b+d)**2])
# Outer hull over [7,8] from monotone density k and positive t.
count=256
def grid(tick):
    return '%d/256'%tick
def low(x,y):
    if x<y:return x
    if x>y:return y
    return x.union(y)
a,b,c,d=map(F,[9,0,9,0])
for tick in range(7*count,8*count):
    scale=F(tick+1)/tick
    left,right=at(grid(tick)),at(grid(tick+1))
    a=low(a,right[0]/scale)
    b=-low(-b,-left[1]*scale)
    c=low(c,right[2]/scale)
    d=-low(-d,-left[3]*scale)
line('interval memory, later',a,b,c,d)
assert a<b<c<d and p<q<c
line('frozen relative error, continuing relative error',1-p/d,1-a/d)
line('frozen relative squared error, continuing relative squared error',(1-p/d)**2,(1-a/d)**2)
line('correlation threshold endpoints',F(1)/2+a/(4*d),F(1)/2+b/(4*c))
powers=[(c-b)**2,(d-a)**2,c*c+a*a,d*d+b*b,(c+a)**2,(d+b)**2]
line('power ranges',*powers)
for i in (0,2,4):
    line('rate ratio 8/7', (F(7)/8)**(1+powers[i+1]),(F(7)/8)**(1+powers[i]))
assert (1-p/d)**2<F('.07') and (1-a/d)**2<F('.07')
assert (d-a)**2<F('.12') and c*c+a*a>2 and (c+a)**2>4
assert F(1)/2+b/(4*c)<F('.73')
assert (1-(p-F('.05'))/d)**2<F('.10') and q+F('.05')<c
print('All assertions passed.')
