"""R335. Outward rational interval certificates for the tick classification."""
from fractions import Fraction as F
from angles import sqrt_bounds,circle

def snap(x,up):
    d=10**42
    return -F((-x*d)//1,d) if up else F((x*d)//1,d)

def feedback(u,p):
    return ((1+p*p)*u-2*p)/(1-2*p*u+p*p)

def update(lo,hi,k):
    # Increasing in u with p fixed, decreasing in p with u fixed.
    lowp=(k+lo)/(2*(1+k))
    highp=(k+hi)/(2*(1+k))
    assert -1<lo<=hi<0 and -1<lowp<=highp<1
    return snap(feedback(lo,highp),False),snap(feedback(hi,lowp),True)

def bound(u,k,up):
    # Exact enclosure for 2/pi atan h using the R334 arctan routines.
    s=(2*k-u)**2/(9*(1-u*u))
    assert s>0
    if s>1:
        a,b=sqrt_bounds(1/s)
        return 1-2*circle(a)[0] if up else 1-2*circle(b)[1]
    a,b=sqrt_bounds(s)
    return 2*circle(min(F(1),b))[1] if up else 2*circle(a)[0]

def middle(k,n):
    lo=hi=-F(1,2)
    for _ in range(n):
        lo,hi=update(lo,hi,k)
    # Readout decreases in u.
    a,b=bound(hi,k,False),bound(lo,k,True)
    d=10**13
    return F((a*d)//1,d),-F((-b*d)//1,d)

def pair(t,n):
    return middle(F(t,t+1),n),middle(F(1,t+1),n)

def region(t,n):
    z,v=pair(t,n)
    assert F(1,3)<z[0]<=z[1]<1 and 0<v[0]<=v[1]<F(1,4)
    c=z[0]-v[1]-F(2,3),z[1]-v[0]-F(2,3)
    f=lambda a:a*max(0,4*a-3)**2/3
    b=v[0]-f(z[1]),v[1]-f(z[0])
    a=2*z[0]-1-F(1,2)+v[1]-sqrt_bounds(3*v[1]*(1-v[1]))[1]
    d=2*z[1]-1-F(1,2)+v[0]-sqrt_bounds(3*v[0]*(1-v[0]))[0]
    return c,b,(a,d)

def show(x):
    d=10**9
    return '['+str((x[0]*d)//1)+','+str(-((-x[1]*d)//1))+']'

def print_row(t,n):
    c,b,q=region(t,n)
    print(t,n,' '.join(show(v) for v in (*pair(t,n),c,b,q)))

def main():
    print('Brackets in billionths. Columns t, tick, z, v, classical excess, Bell slack, cycle excess.')
    for t,n in [(1600,4),(1500,5),(1600,11),(1500,12),(1536,11),(1536,12),
                (512,4),(512,5),(512,12),(512,13),(512,14)]:
        print_row(t,n)
    assert region(1600,4)[0][1]<-F(5,1000)
    assert region(1500,5)[0][0]>F(16,1000)
    assert region(1600,11)[1][0]>F(9,10**6)
    assert region(1500,12)[2][0]>F(38,10**5)
    assert region(512,4)[0][1]<0<region(512,5)[0][0]
    assert region(512,12)[1][0]>0
    c,b,q=region(512,13)
    assert b[1]<0 and q[1]<0 and c[0]>0
    assert region(512,14)[2][0]>0
    for t,n in ((512,42),(512,43)):
        z,v=pair(t,n)
        w=((1+z[0]-v[1])/2,(1+z[1]-v[0])/2)
        print(t,n,'uniform win',show(w))
        assert w[1]<F(1073,1152) if n==42 else w[0]>F(1073,1152)
    print('Endpoint inequalities passed. Extension to every real ratio in [1500,1600] uses monotonicity.')
    print('At ratio 512 the two constructions and cycle test leave tick 13 undecided.')

if __name__=='__main__':
    main()
