"""Exact static shell propagation up to rounding. No time evolution is assumed."""
from math import atanh,cosh,exp,hypot,log,pi,sinh,sqrt,tanh
from random import Random

def H(x):
    return x/(1-x*x)+atanh(x)

def invert(y):
    assert y>=0
    lo,hi=0.,1.
    for _ in range(72):
        x=(lo+hi)/2
        if x==1 or H(x)>y:hi=x
        else:lo=x
    return (lo+hi)/2

def ratio(rho,mb=.5,m=1.e-6):
    # rho=2M/B. B equals the proper distance to the centre at release.
    B=mb/m
    M=rho*B/2
    E=m*invert(1/rho)
    return 4*pi*E*(2*M+E)

def close(x,y,eps=1.e-9):
    assert abs(x-y)<eps*(1+abs(x)+abs(y)),(x,y)

def test_packets():
    c=invert(1)
    print("Test limit for 2M/B=1  x=%.10f  2 pi x=%.9f"%(c,2*pi*c))
    for rho in (1,4,12,40,400,4000):
        print("%5d   gain at mB=1/2  %.10f"%(rho,ratio(rho)))
    assert 3.109<ratio(4)<3.110<pi
    assert 2.727<ratio(1)<2.728
    for j in range(1500):
        u=10**(-6+j/250)
        x=invert(u)
        close(H(x),u,2e-8)
        assert x+1.e-15>=c*min(1,u)

# Between loads the tension T is constant, w=1-2T,
# a^2=w-C/r. s is proper distance from the original vacuum horizon.
def propagate(r,a,w,step):
    C=r*(w-a*a)
    assert C>0 and w>0 and step>0
    arg=H(a/sqrt(w))+step*w**1.5/C
    b=sqrt(w)*invert(arg)
    R=C/(w-b*b)
    return R,b

def v_of(a,w):
    return (a*a+w)/(2*a)

def check_local(s,r,a,w,c,m):
    v=v_of(a,w)
    z=r/v
    assert .75*s-1e-8<=z<=s+1e-8
    assert 2*r*a>=5*s/12-1e-8
    assert 0<=a<=c+1e-10 and c<=1+1e-10
    assert 4*m*c>=5*min(s,4*m)/12-1e-8
    # Independently exercise the optional sharpened inequalities too.
    assert 2*r*a>=.45*s-1e-8
    assert 4*m*c>=.45*min(s,4*m)-1e-8
    assert z*(1+.27/v**2)>=s-1e-8
    close(c*c,1-2*m/r)

def anchor(r,a,w):
    # Extend with pure strings to slope b, solve the outer DEC shell using g=5.
    bmin=(1+sqrt(1-w))/sqrt(5)
    b=(max(a,bmin)+sqrt(w))/2
    assert a<b<sqrt(w)
    R=r*(w-a*a)/(w-b*b)
    k=w/b+5*b
    d=(k+sqrt(k*k-20))/10
    assert 0<d<b and R>r
    close(w,b/d-5*b*(b-d))
    close((1-w)/2,(1+5*b*b)/2-(b/d)*(1+5*d*d)/2)
    return R,b,d

def batch(M,steps):
    r=2*M
    a=s=0.
    w=1.
    m=M
    charge=total=0.
    for length,part in steps:
        s+=length
        r,a=propagate(r,a,w,length)
        v=v_of(a,w)
        c=sqrt(1-2*m/r)
        check_local(s,r,a,w,c,m)
        # Choose the next tension via the new slope.
        W=w-part*(w-5/9)
        assert w>W>5/9
        A=W/(v+sqrt(v*v-W))
        j=r*(a-A)
        assert j>0
        for f in range(9):
            h=f/8*j
            y=a-h/r
            wb=2*v*y-y*y
            check_local(s,r,y,wb,c-h/r,m+h*(c-h/(2*r)))
        m+=j*(c-j/(2*r))
        charge+=j*min(s,4*M)
        total+=j
        close(v,v_of(A,W))
        close(r/2*(a*a-A*A),j*(a-j/(2*r)))
        a,w=A,W
    R,b,d=anchor(r,a,w)
    D=4*(m-M)*(m+M)
    assert D>=2*.45*charge-1e-8
    assert r*r-(2*M)**2>=9/40*s*s-1e-8
    assert D<=4*((r*(1-a*a)/2)**2-M*M)+1e-7
    return [w,charge,total,D/2/charge,R/M]
def main():
    test_packets()
    for n in (1,3,8):
        w,b,j,g,R=batch(10,[(2,.36)]*n)
        print("Loads %d  outer w %.7f  first moment %.7f  proper mass %.7f  price ratio %.7f  anchor R/M %.6f"%(n,w,b,j,g,R))
    rng=Random(260)
    m=0
    ratios=[]
    for _ in range(240):
        n=rng.randrange(1,12)
        M=rng.uniform(2.,40.)
        steps=[(M*rng.uniform(.01,1.),rng.uniform(.02,.48)) for _ in range(n)]
        w,charge,total,g,R=batch(M,steps)
        ratios.append(g)
        m+=n
    print("240 staggered stacks with %d dust shells, both masses, 9 points per jump. Min sampled price ratio %.7f."%(m,min(ratios)))
    valid=0
    for i in range(1,101):
        b=i/100
        for j in range(1,i+1):
            d=j/100
            for g in (1,2,3,4,5):
                w=b/d-g*b*(b-d)
                if b*b-1e-13<=w<=1+1e-13:
                    valid+=1
                    assert w>=5/9-1e-13
    print("Grid of anchor junctions, valid cases",valid)
    for k in (1e-2,1e-4,1e-6):
        b=sqrt(5)/3-k
        d=1/sqrt(5)
        w=b/d-5*b*(b-d)
        assert b*b<w<1 and abs(w-5/9)<4*k
    # An over-stressed anchor is a negative control for the tension ceiling.
    g=13
    b=.50
    d=1/sqrt(g)
    w=b/d-g*b*(b-d)
    assert 0<b*b<w<5/9
    print("Hoop beyond dominant energy bound, w=%.7f. It fails the anchor margin."%w)

if __name__=='__main__':main()
