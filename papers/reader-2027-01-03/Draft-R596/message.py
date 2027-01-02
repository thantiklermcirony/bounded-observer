"""Size of a classical side message. All comparisons via rational numbers."""
from fractions import Fraction as F
from math import factorial
from bounds import witness,I,U
def cap(nu,err):
    rms=F(I(err).sqrt().b,U) if err else F(0)
    return 2*504*nu+4*nu**2*(7+51034*rms)**2
def main():
    r,p=witness()
    x=[a/320 for a in r]
    v=sum(w*t**2 for w,t in zip(p,x))
    m4=sum(w*t**4 for w,t in zip(p,x))
    assert m4<3*v**2 and max(x)**2<5*v
    # 16 levels of standardised spectator sum. Periodic squared error plus tail.
    h=F('.36');pi_lo=F('3.14');pi_hi=F('3.142')
    assert (2*pi_hi*36/h)**2*5< F('1.5')**2*999999
    assert (2*pi_lo/h)**2/3>100
    a=F(15,2)*h
    clip=945*4**8/(5**10*a**8)
    periodic=h*h/12+h*h/(pi_lo**2)*(F(2,2**100)+F(1,36))
    err=clip+periodic
    print('16 symbols. Periodic, clipping and combined MSE bounds %.12g %.12g %.12g'%(periodic,clip,err))
    assert err<F('.01342')
    # Squared phase of the retained cell is corrected using the same level coefficient.
    lead=cap(v,err)+7**2*m4/10**6
    tot=(F(I(lead).sqrt().b,U)+8+F('.03'))**2
    print('N * worst failure upper bound %.10g'%tot)
    assert tot<232
    # Rectify the small imperfections in the nominal weights by the R595 spectral theorem.
    delta=F('.002145')
    lo,hi=v-delta*sum(t*t for t in x),v+delta*sum(t*t for t in x)
    e=delta*sum(x)
    assert lo>0 and hi<F('.000632')
    assert m4+delta*sum(t**4 for t in x)<3*lo**2
    nums=[b*F(I(v).sqrt().a,U)-e for b in (F('.32196'),F('.33795'))]
    assert min(nums)>0
    floor=(2*51027*lo)**2*sum(t*t for t in nums)/hi
    assert floor>569
    print('Exact code variance %.12g %.12g, unassisted coefficient lower bound %.12g'%(lo,hi,floor))
    # Standard normal approximation only in the limit. Thresholds -1, 0, 1.
    normal0=F(I(2*pi_hi).sqrt().inv().a,U)
    normal1=normal0*sum(F((-1)**j,2**j*factorial(j)) for j in range(10))
    tail=F(1,2)-normal0*sum(F((-1)**j,2**j*factorial(j)*(2*j+1)) for j in range(10))
    mse=F(5,4)+4*tail-2*normal0-4*normal1
    print('Four symbols. Limiting MSE upper bound %.12g, coefficient %.12g'%(mse,cap(hi,mse)))
    assert mse<F('.12') and cap(hi,mse)<501
    assert cap(hi,F(0))<F('.64')
    print('Exact sum. Limiting coefficient below 0.64')
if __name__=='__main__':main()
