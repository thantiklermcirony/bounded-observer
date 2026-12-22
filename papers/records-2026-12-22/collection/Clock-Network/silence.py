"""Finite precursor bounds by Chebyshev extrapolation and a compact field pulse."""
from fractions import Fraction as Q
from math import factorial,exp,pi,sin,log10

def tight(b,c=Q(3,5),z=3,upto=192):
    # b=W*A, z=2*T/A-1, exact integers for z=3
    t0,t=1,z
    u0,u=0,1
    best=(Q(0),)
    den=4
    f=1
    for m in range(1,upto+1):
        # A^(m+1)*2^(-2m) * (z^2-1)*U_(m-1)(z)
        f*=m+1
        rem=Q(b**(m+1)*(z*z-1)*u,den*f)
        low=(c-rem)/t
        if low>best[0]:best=(low,m+1,((c-rem)/(2+2*t))**2,rem,t)
        den*=4
        t0,t=t,2*z*t-t0
        u0,u=u,2*z*u-u0
    return best

def jratio(x):
    x=abs(x)
    if x>=2:return 0
    return 1-5*x**2/4+5*x**3/8-x**5/32
def signal(t):
    return exp(-.5)*sin(pi/2*jratio(t-4))
def main():
    print('W*A  nodes  strict lower for early contrast  strict lower for tail probability if silent')
    for b in (1,2,3,4,5,6,8,10,12,16,20,32):
        q,n,p,r,t=tight(b)
        assert r+t*q==Q(3,5)
        def down(y):
            ex=int(log10(float(y))//1)
            n=int(y*Q(10)**(4-ex))-1
            assert 0<Q(n)*Q(10)**(ex-4)<y
            return str(n)+'e'+str(ex-4)
        print(b,n,down(q),down(p))
    # normalized ball convolution, variance and retarded commutator
    c=[1,-Q(3,4),0,Q(1,16)]
    moments=[sum(a*Q(2**(j+k+1),j+k+1) for j,a in enumerate(c)) for k in range(3)]
    assert moments==[Q(3,4),Q(2,5),Q(1,3)]
    assert jratio(Q(2))==0 and jratio(Q(1))==Q(11,32)
    assert sum((-Q(1,2))**j/factorial(j) for j in range(6))>Q(3,5)
    print('peak contrast %.10f energy times radius %.8f'%(signal(4),75*pi/2))
    for j in range(9):print(j,'%.9f'%signal(j))
    print('finite ceiling W*A=4')
    q,n,p,r,t=tight(4)
    print('nodes',n,'remainder',r,'gain',t,'early',q,'tail',p)
if __name__=='__main__':main()
