"""Ball checks for the noisy dimension exclusion and the synthetic four returns."""
from flint import arb as R,ctx
ctx.prec=100
A=R('.008')
B=R('.001')
C=R('.000125')
P=R('1.001')
M=R('.999')
high=(A*P/(B*M)).root(4)
low=(C*P/(B*M)).root(4)
assert (high-1)/(1-low)<R('1.70')
assert R('.099')/R('.051')>R('1.94')
assert ((1-R('.499').sqrt())/R('.118'))**2/R('.499')<13
assert (((B*M).sqrt()-(C*P).sqrt())/R('.051'))**2>R('.16')
assert R('.16')-13*B*P>R('.146')
ratio=((A*M).sqrt()-(B*P).sqrt())/((B*P).sqrt()-(C*M).sqrt())
assert ratio*(R('.146')/(R('.146')+13*A*P)).sqrt()>R('2.15')
assert R('.101')/R('.049')<R('2.07')
print('Observed interval ratio inside (1.94,2.07). d>=4 gives <1.70. d=2 gives >2.15.')
def interval(n):
    # Strictly decreasing integrand. Rigorous monotone endpoint enclosure.
    x=n.root(3)
    steps=16384
    h=(1-x)/steps
    total=R(0)
    for j in range(1,steps):
        y=x+j*h
        total+=1/(1+y**3+2*y**4).sqrt()
    return ((total+R('.5'))*h,(total+1/(1+x**3+2*x**4).sqrt())*h)
for n,ts in [(R('.5'),'.119100'),(A,'.636496'),(B,'.736248'),(C,'.786234')]:
    assert interval(n*P)[1]<R(ts)<interval(n*M)[0]
    print('Density at',ts,'within 0.1 percent of',float(n))
