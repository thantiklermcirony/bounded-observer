"""R55. Two-component stress and total error for the ordered-guide variant."""
from fractions import Fraction as Q
from math import comb
if not __debug__:raise RuntimeError('Enable assertions')

# Real matrices [[a,b],[c,d]] with factors of i cancelled from commutators.
def mul(m,n):
    a,b,c,d=m
    e,f,g,h=n
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def scale(q,m):
    return tuple(q*a for a in m)
def add(m,n):
    return tuple(a+b for a,b in zip(m,n))
def sub(m,n):
    return add(m,scale(-1,n))
I=(1,0,0,1)
X=(0,1,1,0)
Z=(1,0,0,-1)
assert add(mul(X,Z),mul(Z,X))==(0,0,0,0)
assert mul(X,X)==mul(Z,Z)==I
count=0
for b in [Q(1),Q(4,3),Q(2),Q(7,3)]:
    H=lambda p:add(scale(p/b,X),Z)
    for i in range(-13,14):
        for j in range(-13,14):
            p,q=Q(i,10),Q(j,10)
            k=p-q
            u=(p+q)/2
            e,mom,pr=H(u),scale(u,I),scale(u/b,X)
            assert sub(mul(H(q),e),mul(e,H(p)))==scale(-k/b**2,mom)
            assert sub(mul(H(q),mom),mul(mom,H(p)))==scale(-k,pr)
            assert mul(e,e)==scale(1+(u/b)**2,I)
            assert 1+(u/b)**2<4
            count+=1
print(count,'exact ordered-guide matrix checks including zero and reversed momentum')
# Positive launch, finite flight and stored-bit projection
M=10**13
A=10**60
root=10**30
E=10**5*M
N=4913
assert 7*(N-1)==34384 and 2*(34384+3)<10**5
assert A==root**2
r=Q(E,root)
route=Q('1.74e-8')
load=197000*r
mixed=5*r*(3503*Q('23.5')+Q(14000000,200000))/32
selfcost=Q(2*E**2,A)*(49000000+1)
pi=Q(22,7)
ports=4*(3*(N-1)+1)
assert ports<60000
gcross=Q(E,A)*121*10**6*pi*ports/2
gdrive=2*(1+2*7000)*4*pi*Q(59,4000)*6*10**9*ports/root
gself=pi**2*(49000000+5*3*10**15)*ports**2*3*8/(4*A)
delta=route+load+mixed+selfcost+gcross+gdrive+gself
assert delta<Q('2.28e-7')
assert Q('.000475')<Q('.021795')**2
bound=1-(Q('.021795')+delta)**2
assert bound>Q('.9995249')
print('Launch + flight, load, mixed, self, control terms')
print(*[float(x) for x in [route,load,mixed,selfcost,gcross,gdrive,gself]])
print('Total vector error below',float(delta),'success above',float(bound))
print('34,384 orbitals, 29,472 useful and 4,912 blank crossings, no timed SWAP generator.')
