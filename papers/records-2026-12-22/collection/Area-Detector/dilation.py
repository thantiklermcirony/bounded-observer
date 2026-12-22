"""Outward arithmetic for Dilation.md. No nonlinear threshold is computed."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Material-Signal'))
from pulse import pair,clock

def ex(x):
    assert 0 <= x <= 3
    y=sum(x**i/factorial(i) for i in range(25))
    return y,y+2*x**25/factorial(25)

def close():
    cap=1-Q(19,32)**2
    assert cap>Q(64,100)
    a5=pair(5)[0][0]
    assert pair(6)[0][1]<Q(26,10)**2
    assert cap*Q(5)/Q(26,10)>Q(6,5)
    assert Q(25,50)*(1+1/a5**2)<1
    print('Uniform fraction outside enlarged source cutoff > 0.64')
    print('Normalized limiting clock after eta=5 > 1.2 at every location')
    t=Q(5,2)
    a2=pair(t)[0]
    W=Q(1,50)*(1-1/a2[0]**2)
    assert W>Q(15,1000)
    assert a2[1]<3
    assert pair(t)[1][0]>clock(1)[1] and ex(Q(1))[0]>2
    assert pair(Q(33,8))[1][1]<clock(Q(22,10))[0] and ex(Q(22,10))[1]<10
    assert pair(Q(31,8))[0][0]>Q(34,10)
    assert Q(1,50)*(1-1/Q(34,10)**2)>Q(18,1000)
    assert 2*Q(1,500)*Q(26,10)**2*Q(1,2)<W
    assert 2*Q(1,500)*3*Q(11,10)<Q(2,100)
    u=Q(3,500*10*88)
    early=u*Q(1,8)**2/2
    drive=u*Q(1,4)*4*Q(1,8)**3
    tail=drive*Q(18,1000)/(8*Q(22,7))
    late=drive*Q(18,10)*Q(88,100)/4096
    assert pair(Q(33,8))[1][1]<clock(Q(220,100))[0]
    assert 1>clock(Q(311,100))[1]
    for name,a,b in [('early',early,Q(5,10**8)),('tail',tail,Q(9,10**12)),('constant',late,Q(5,10**12))]:
        assert a>b
        print('Comparison lower',name,str(a),'above',str(b))

def quantum():
    T=Q(601,100)
    eps=Q(101,100)
    mass=Q(21,1000)
    assert eps**2*(Q(8,3)+T*T)/2<Q(45,10)**2
    assert Q(45,10)/(1-mass*eps*T*T/2)<8
    print('Uniform spatial-test standard deviation below 8 times L2 norm')
    # A pair of width w box profiles inside the indicated interval.
    for label,width,sd,mean,ratio in [('early',Q(1,8),32,Q(25,10**9),8*10**9),
                                      ('tail',Q(1,2),10,Q(45,10**13),14*10**12)]:
        w=width*Q(3,8)
        m=Q(16,3)/w
        n=int(m)
        bound=(Q(1,2)*(1+T*T)+208*(Q(n*(n+1),2)+m**4/(2*n*n)))/4096
        correction=8*mass*T
        # Use upper limits 1 and 2 on the spatial kernel norms plus slack.
        r=2 if label=='early' else 1
        assert 1/(12*w)<r*r
        assert bound<(sd-correction*r)**2
        assert mean*ratio>6*sd
        print(label,'flat free variance < %.4f, total sd < %s, threshold %s'%
              (float(bound),sd,ratio))
    # Phi(-6) < exp(-18)/(6 sqrt(2 pi)) < 1e-8.
    assert ex(Q(3))[0]**6*6*2>10**8
    print('Each conditional error below 1e-8 under its scale condition')
    assert 4*8**2*2==512
    assert 4*Q(22,7)/3<Q(42,10)
    assert (Q(25,10**9)/32)**2/Q(42,10)>Q(1,10**19)
    assert (Q(45,10**13)/10)**2/Q(42,10)>Q(4,10**26)
    print('Error exponent factors: global upper 512, local lower 1e-19 or 4e-26')
    print('No bound on the onset of the nonlinear large-L regime')

if __name__=='__main__':
    close()
    quantum()
