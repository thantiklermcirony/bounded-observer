"""Rational interval and test bounds for the finite reader."""
from math import factorial,comb
from fractions import Fraction as Q
def tail(n,p,indices):
    return sum(comb(n,k)*p**k*(1-p)**(n-k) for k in indices)
def run():
    L=128;g=Q(1,8192)
    n=8
    u=Q(L,4)
    a=16*n/Q(3*L)
    h=2*L+2
    assert 2*u/(h+1)<Q(1,3)
    eps=3*(2*u)**h/factorial(h)
    b=eps+4*g*(u+1)
    assert eps<Q(1,10**6) and b<Q(1,60)
    print('earliest differing walk',h,'tail bound %.5g'%float(eps))
    print('averaging plus tail %.8f'%float(b))
    print('blank is scored as incorrect')
    for label,counts in [('regular',[*range(1,n+1),*range(n-1,0,-1)]),
                          ('sparse',[8]+[1]*8+[2]*24)]:
        assert sum(counts)==n*n
        peak=Q(sum(t*t for t in counts),n**3)
        loss=sum((a+t*Q(1,60))**2 for t in counts)/n**3
        lo=peak-loss
        print(label,'interval lower',lo,'%.8f'%float(lo),'ceiling',peak)
        if label=='regular':assert lo>Q(2,3)>Q(85,128)
    for k in range(1,150,2):
        r=tail(k,Q(2,3),range(k//2+1))
        s=tail(k,Q(21,64),range(k//2+1,k+1))
        if max(r,s)<Q(1,100):
            print('Odd trials',k,'regular from',k//2+1,'hits. Error bounds %.8f, %.8f.'%(float(r),float(s)))
            break
    # Includes imperfect release or calibration through a total variation bound of 1/25.
    for k in range(1,180,2):
        r=tail(k,Q(2,3)-Q(1,25),range(k//2+1))
        s=tail(k,Q(21,64)+Q(1,25),range(k//2+1,k+1))
        if max(r,s)<Q(1,100):
            print('At 0.04 systematic allowance',k,'trials, threshold',k//2+1,'errors %.8f, %.8f.'%(float(r),float(s)))
            break
if __name__=='__main__':run()
