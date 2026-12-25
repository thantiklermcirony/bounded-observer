"""Exact finite reciprocity checks and one secondary Doppler calculation."""
from fractions import Fraction as F
from itertools import product
from math import sqrt

def mirror(a):
    k,p,t,x=a
    return k,-p,t,-x
def read(a,b):
    k,p,t,x=a
    return t*(b[0]-k)-x*(b[1]-p)
def rest(a):
    k,p,t,x=a
    return (1+t)*k-x*p
def pair(a,b):
    return read(a,b)-read(b,a)+rest(a)-rest(b)
def shell(u,M):
    d=F(u)
    t,x=(1/d+d)/2,(1/d-d)/2
    return M*(t-1),M*x,t,x
def flat(p,M):
    return p*p/(2*M),p,F(1),p/M
def compact(u,M):
    t,x=(1-u*u)/(1+u*u),2*u/(1+u*u)
    return M*(1-t),M*x,t,x
M=F(7,2)
rows=[shell(F(i,12),M) for i in range(4,25)]
a=shell(F(1,2),M)
K,P,T,X=a
for build,sign in [(shell,1),(flat,0),(compact,-1)]:
    table=[build(F(i,21),M) for i in range(1,9)]
    for u,v in product(table,repeat=2):
        k,p,t,x=u
        assert rest(u)==0 and read(u,v)==read(v,u)
        assert read(u,mirror(u))==4*k+sign*2*k*k/M
        assert 2*M*k+sign*k*k==p*p
        if sign!=1:assert t*t-x*x!=1
    print(build.__name__,len(table)**2,'symmetries passed. Mirror #1 ratio %.6f'%(read(table[0],mirror(table[0]))/table[0][0]))
for b in rows:
    k,p,t,x=b
    for dk,dp in product([F(-1,100),F(0),F(1,100)],repeat=2):
        z=(k+dk,p+dp,t,x)
        u,v=pair(a,z),pair(mirror(a),z)
        assert (u+v)/2==(T-1)*dk and (v-u)/2==X*dp
        assert max(abs(u),abs(v))==abs((T-1)*dk)+abs(X*dp)
    for z in rows:
        assert read(b,z)==M*(t*z[2]-x*z[3]-1)
# Dropping the mirrored comparison. A nonrelativistic alternative row rests
# consistently and passes the forward anchor alone.
t=F(1)
x=F(1,3)
# pair(a,b) = (T-1)*k-X*p+x*P = 0, k=x*p/2
p=x*P/(X-(T-1)*x/2)
b=(x*p/2,p,t,x)
assert rest(b)==pair(a,b)==0
assert pair(mirror(a),b)!=0
print('Missing mirror example. Pair discrepancies',pair(a,b),pair(mirror(a),b))
# Condition on a fixed mass scale. Relative rounding boxes are separate
# for K and opposite cost. Worst case for C>4K sets C low and K high.
for u in [F(999,1000),F(9,10),F(1,2)]:
    a=shell(u,M)
    r=read(a,mirror(a))/a[0]
    f=(r-4)/(r+4)
    assert r*(1-f)==4*(1+f)
    print('d',u,'identical independent relative widths must be below %.8f'%f)

# Published MHz inputs from Botermann et al., arXiv:1409.7951, Table I.
central=list(map(F,['546455143.0','546474960.7','777210326.98','384225534.98']))
width=list(map(F,['0.43','0.43','1.25','1.6']))
def data(a,b,p,q):
    d,l=a/p,b/q
    return d,l,d*l-1,2+d+l
d,l,error,r=data(*central)
L=[data(*(a+z*b for a,b,z in zip(central,width,signs))) for signs in product([-1,1],repeat=4)]
print('Two laser resonance ratios %.11f %.11f'%(d,l))
print('Product minus one %+.6f ppb. Input box [%+.6f,%+.6f] ppb'%(error*10**9,min(x[2] for x in L)*10**9,max(x[2] for x in L)*10**9))
print('Published convention sqrt(inverse product)-1: %+.6f ppb'%((sqrt(1/(d*l))-1)*1e9))
print('Predicted opposite cost / K %.10f. Frequency box [%.10f,%.10f]'%(r,min(x[3] for x in L),max(x[3] for x in L)))
print('Excess above 4, relative to 4: %.6f percent'%((r/4-1)*100))
print('Relative width threshold %.6f percent'%((r-4)/(r+4)*100))
assert min(x[2] for x in L)<0<max(x[2] for x in L) and min(x[3] for x in L)>4
print('No opposite kinetic cost was measured in this study.')
