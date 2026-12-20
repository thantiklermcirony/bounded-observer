"""Exact reversal tests. The finite kick simulation uses decimal square roots."""
from fractions import Fraction as F
from decimal import Decimal as D, localcontext

def dot(p,q):
    return p[0]*q[0]-p[1]*q[1]-p[2]*q[2]

def times(x,p):
    return tuple(x*y for y in p)

def add(*ps):
    return tuple(map(sum,zip(*ps)))

def flip(p,n):
    return add(times(2*dot(n,p)/dot(n,n),n),times(-1,p))

def boost(p):
    t,x,y=p
    return ((5*t+3*x)/4,(3*t+5*x)/4,y)

def load(p,charge):
    t,x,y=p
    return (t+2*x-3*charge,2*y+charge,x-2*t)

def collision(m,n,x,axis):
    a,b=axis
    return (m,x*a,x*b),(n,-x*a,-x*b)

units=[(F(1),F(0)),(F(0),F(1)),(F(3,5),F(4,5)),(F(-5,13),F(12,13))]
normals=[(F(1),F(0),F(0)),(F(5,4),F(3,4),F(0)),(F(13,12),F(0),F(5,12))]
count=0
for n in normals:
    assert dot(n,n)==1 and flip(n,n)==n
    for a in units:
        for b in units:
            sides=[]
            for axis in (a,b):
                # Two masses, 3 and 15/2, with opposite spatial momenta of magnitude 4.
                pair=tuple(map(boost,collision(F(5),F(17,2),F(4),axis)))
                rev=tuple(flip(p,n) for p in pair)
                for p,r,m in zip(pair,rev,(3,F(15,2))):
                    assert dot(p,p)==dot(r,r)==m*m and r[0]>0 and flip(r,n)==p
                    t=add(p,times(-dot(p,n),n))
                    assert flip(t,n)==times(-1,t)
                sides.append((add(*pair),add(*rev),add(load(pair[0],1),load(pair[1],-2))))
            assert sides[0]==sides[1]
            count+=1
print(count,'two-species elastic comparisons, reversals and loaded balances passed.')

# z axis is time, with the positive time sign. Direct test of the mixed phase.
def phase(p,c):
    return dot(p,load(p,c))
for a in units:
    p,q=collision(F(5),F(17,2),F(4),a)
    for x,y in ((p,q),(boost(p),boost(q))):
        # Diagonals minus sides, with the neutral load alone.
        assert phase(add(x,y,y),0)+phase(x,0)==2*phase(add(x,y),0)+2*phase(y,0)
        for c in (-2,1,3):
            def extra(v):
                return phase(v,c)-phase(v,0)
            assert extra(add(x,y))==extra(x)+extra(y)
print('Neutral paths and charged triangles cancel at frozen order.')

def cubic(A,B,C,T):
    # i=2, j=1 at p=(3/4,0), H_ij=0.
    return 3*A*B*C-A*A*T

x=F(3,4)
r=F(5,4)
a,b,c,t=1/r,1/r**3,-x/r**3,-3*x/r**5
assert cubic(a,b,c,t)==0
other=F(7,16)
b+=other
t-=3*other*x
z=cubic(a,b,c,t)
assert z!=0
print('Rival Z_21 =',z,'for the preferred rest example, zero for the common shell.')

# One two-sided cubic difference per direction. Use algebraic bounds, no fitted errors.
def read(x,y,rival):
    return (1+x*x+y*y).sqrt()+((D(7)/16+x*x).sqrt() if rival else 0)

with localcontext() as ctx:
    ctx.prec=60
    for rival in (False,True):
        step=D('0.001')
        def est(dx,dy):
            def u(i):
                return read(D(3)/4+i*step*dx,i*step*dy,rival)
            return ((u(1)-2*u(0)+u(-1))/step**2,
                    (u(2)-2*u(1)+2*u(-1)-u(-2))/(2*step**3))
        B,T=est(1,0)
        A,_=est(0,1)
        C=(est(1,1)[1]+est(1,-1)[1]-2*T)/6
        Z=cubic(A,B,C,T)
        actual=D(z.numerator)/z.denominator if rival else D(0)
        assert abs(Z-actual)<D('0.0001')
        print('Synthetic finite kick, rival',rival,'Z_21 =',round(Z,8))
print('Model checks only. No scattering data used.')
