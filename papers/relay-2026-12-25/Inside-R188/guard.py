"""R188. Controlled energy intervals and independent two-probe calculations."""
from math import sqrt, cos, sin, pi, ceil, factorial
from cmath import exp
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError('Run with assertions enabled.')

def clog2(x):
    return (x-1).bit_length()

def apparatus(r):
    # Autonomy.md with target vector error delta = 1/r.
    j=25600
    m=clog2((24*1024*r)**2)
    g=4+(m+2)//3
    b=12*j*g
    n=clog2(96*b*r)
    k=32*j*sum(F(1,i) for i in range(1,n+1))
    d=ceil(2*k*(j*g+2*n))
    c=d+4*j*g//3+int(4*j*g%3!=0)+1
    # R >= twice 6*pi*C. Choose 38*C using pi < 22/7.
    return 38*c, 2*b, d, j, n

def design(inv):
    order=clog2(4096*inv)
    r=inv
    while True:
        R, norm, cutoff, j, n=apparatus(r)
        if r>=2*inv*R:
            break
        r*=2
    A=64*R
    assert R>=max(600,192*order) and 16*F(22,7)*A*2/3 < R*R
    assert 96*order*2<=R
    assert F(R,6*r)+512*F(1,2**order)<F(1,inv)
    assert F(R,6*4*r)+256*F(1,2**order)<F(1,inv)
    assert F(R,6*r)+F(R,24*r)+768*F(1,2**order) < F(1,inv)
    assert F(1,2*r)<F(1,inv)
    print('target 1/%d    inner 1/%d    filter order %d' % (inv,r,order))
    print('clock cutoff %d    R %d    A %d    source exposure <= %d' %
          (cutoff,R,A,norm))
    # Weighted momentum spread for the two sizes of the unobserved apparatus.
    harmonic=sum(F(1,i) for i in range(1,n+1))
    var=12*harmonic*(16*j)**2/F('0.999999')**2
    sigma2=F('1.51')**2*F(22,7)*2*var/(3*A)
    assert sigma2 < F('0.042')**2
    print('packet order',n,'rms phase below 0.042')
    # d > sqrt(2 A), and f'(h) >= 32/33 throughout.
    assert (F(22,7)*33/64)**2 < 2*A*F(1,10**16)
    return R

def delta(h,d,A):
    return 3*d/(sqrt(1+2*(h+d)/A)+sqrt(1+2*h/A))

def check(R):
    T=1.5
    A=64*R
    d=sqrt(pi*A/T)
    scores=[]
    for j in range(31):
        h=(R-2*d)*j/30
        a=delta(h,d,A)
        ap=delta(h+d,d,A)
        # Evaluate each component and reconstruct the two quadratures.
        state=[.5,.5*exp(-1j*a),.5*exp(-1j*a),.5*exp(-1j*(a+ap))]
        for delta_a in (-.05,0.,.05):
            angle=a+delta_a
            values=[]
            for i in (1,2):
                # i identifies the sign bit flipped by X or Y.
                w=sum((1 if j==0 else -1)*state[j].conjugate()*state[j+i]
                      for j in range(4) if j&i==0)
                values.append(2*(cos(angle)*w.real-sin(angle)*w.imag))
            witness=sum(values)/2
            assert abs(witness-(cos(delta_a)-cos(delta_a+a-ap))/2)<2e-9
            assert witness > (.989 if delta_a else .994)
            scores.append(witness)
    print('independent 93-state / angle check, R=%d minimum %.7f' % (R,min(scores)))

if __name__=='__main__':
    # Exact comparisons. No sampled phase enters the proof.
    assert F(3,2)**2*F(64,59) < F(19,12)**2
    assert 4*F(22,7)*64*F(2,3) < 600
    assert F(3,64)*F(22,7)<F(15,100)
    assert 1-(F(1,20)**2+F(1,5)**2)/4>F('0.989')
    assert F('0.989')-F('0.03')-F('0.75')>F('0.20')
    assert F('0.75')-F('0.03')-F(1,2)>F('0.20')
    assert sum(F(8**j,factorial(j)) for j in range(30))*F('0.00034')>1
    assert F('1.51')**2*F(64,59)<F(19,12)**2
    assert F(22,7)*(1-F(149*61,150*64))<F('0.17')
    assert 1-F('0.127')**2/2-F('0.002')>F('0.989')
    assert 2*F('0.14')**2<F('0.20')**2
    assert F('0.00023')*sum(F('9.8')**j/factorial(j) for j in range(40))>4
    for inv in (1000,10**6):
        design(inv)
    for R in (600,3000,10**6):
        check(R)
    print('PASS')
