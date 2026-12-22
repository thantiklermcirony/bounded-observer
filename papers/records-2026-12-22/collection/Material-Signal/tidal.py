"""Exact angular integrations and conservative arithmetic for Tidal.md."""
from fractions import Fraction as Q
from math import comb,factorial
from functools import lru_cache
weights=((Q(5,16),Q(30,16),Q(5,16)),(Q(5,4),0,-Q(5,4)),(Q(15,8),-Q(30,8),Q(15,8)),(0,0,0,Q(7)))
scale=Q(80,8**6)
@lru_cache(None)
def averaged(order,t,L):
    # B = density of sum of 16 boxes on [-1/8,1/8].
    p=15-order
    factor=Q(4**16,factorial(p))
    terms=[Q(0)]*4
    for j in range(17):
        b=t+2-Q(j,4)
        hi=b+L
        lo=max(Q(0),b-L)
        if hi<=0:continue
        integral=[(hi**(p+k+1)-lo**(p+k+1))/(p+k+1) for k in range(7)]
        for k in range(4):
            terms[k]+=(-1)**j*comb(16,j)*factor*sum(comb(2*k,i)*(-b)**(2*k-i)*integral[i] for i in range(2*k+1))/(2*L**(2*k+1))
    return [sum(x*y for x,y in zip(col,terms)) for col in weights]
def slope(L):
    return [scale*x for x in averaged(4,Q(0),L)]
def values(t,L):
    return [t*c-scale*v for c,v in zip(slope(L),averaged(3,t,L))]

def trace(t,L):
    # Last column is the local third spatial derivative model.
    return values(t,L)[:3]+[scale*(averaged(5,t,L)[3]-Q(2520)*t/L**7)]
def late(L):
    return slope(L)[:3]+[-Q(2520)*scale/L**7]

def check_scan():
    # Twice sin(pi*j/6) in Q(sqrt(3)).
    sine=[(0,0),(1,0),(0,1),(2,0),(0,1),(1,0),(0,0),(-1,0),(0,-1),(-2,0),(0,-1),(-1,0)]
    residual=[[Q(0),Q(0)] for _ in range(4)]
    for L,h in [(3,5),(6,128),(9,243)]:
        c=late(L)
        for i in range(3):assert c[i]==12*weights[i][2]*scale/L**5
        assert c[2]==6*c[0]
        for j in range(1,23):
            t=Q(j,2)
            y=trace(t,L)
            if t<=L-2:
                assert y==[0]*4
                assert values(t,L)[3]==-420*scale*t**3/L**7
            if t>=L+2:assert y==[t*v for v in c]
            for i in range(4):
                for k in range(2):
                    residual[i][k]+=h*(y[i]-t*c[i])*sine[j%12][k]/2
    for i in range(3):assert residual[i]==[0,0]
    a,b=residual[3]
    r1,r2=Q(173205,100000),Q(173206,100000)
    assert r1**2<3<r2**2
    assert Q(6414,10**6)<min(a+b*r1,a+b*r2)
    assert max(a+b*r1,a+b*r2)<Q(6415,10**6)
    print('three offsets, 22 delays. T, V, S all have exact zero residual.')
    print('local third derivative residual in (0.006414,0.006415)')
    print('nonlocal sixth-power example, early t=1, L=3:',values(Q(1),3)[3])
    print('t  M_tensor  M_scalar at L=3, times 1e6')
    for i in (1,2,3,4,5,6,8,10,12):
        y=trace(Q(i,2),3)
        print('%4.1f %15.8f %15.8f'%(i/2,float(y[0])*1e6,float(y[2])*1e6))
    print('tensor slope after arrival',str(late(3)[0]))
    print('scalar slope after arrival',str(late(3)[2]))

def pole_check():
    # Direct Riemann-coupled scalar oscillator in the z direction.
    h=Q(1,4)
    c=Q(1,2)
    def det(v):
        y=v*v
        return (1-y)*(c*c+h*h-(1-h*h)*y)-h*h
    assert det(Q(1))<0 and det(Q(104,100))<0<det(Q(105,100))
    print('bare oscillator fast speed in (1.04,1.05) for lambda=1/4 and c=1/2')

def estimate():
    piL=Q(31415,10000)
    # Instantaneous norms, both models
    def Z(a):
        return Q(80,1)/piL/8**a*(Q(1,6-a)+Q(1,10+a))
    assert Z(0)<8 and Z(1)<1 and 4*Z(2)<1 and 5*Z(3)<1
    V=Q(125,8)
    assert 1+26*(Q(5,4)/piL)**8*Q(6,5)<2
    assert Q(3,2)*5*2/V<1
    s=Q(1,4)
    assert V/(4*s*s)+4*Z(2)<65
    assert 2*16*s*s==2
    def energy(L):
        return (V/2+2*5)*(Q(L,2))**2+2*s**2*(1+2*5*2/V)
    # Difference of means and variance, using common calibrated local readout.
    def lower(x):
        # Gaussian mass from 0 to x.
        assert Q(398,1000)**2*(2*Q(22,7))<1 and 0<x<2
        return Q(398,1000)*(x-x**3/6)
    m=trace(Q(3),3)
    A=4096
    assert energy(A)<75000000
    z=[A*m[i] for i in (0,2)]
    assert z[0]<0 and z[1]>0
    assert z[0]**2>83*Q(87,100)**2 and z[1]**2>83*Q(72,1000)**2
    assert lower(Q(87,100))>Q(3,10) and lower(Q(72,1000))>Q(28,1000)
    risk=2*128*Q(16,100)**2
    assert sum(risk**k/factorial(k) for k in range(30))>500
    print('A=4096 t=3 mean T S','%.8f %.8f'%(float(z[0]),float(z[1])))
    print('variance <83. positive bit T <0.20 S >0.528. threshold 0.36, 128 trials, tails <0.002')
    print('initial energy <75000000 in inverse length units')
    A=2**20
    # Release at 5, interval 11..15
    assert energy(A)<5*10**12
    y=A*5*late(3)[0]
    assert y**2>(65+2*15**2)*Q(108,100)**2
    assert lower(Q(108,100))>Q(34,100)
    print('A=2^20, release at t=5. tensor memory mean',str(y))
    print('any t in [11,15], sign success >0.84. energy before release <5e12')

def det(m):
    x,y,z=m
    return sum(x[i]*(y[(i+1)%3]*z[(i+2)%3]-y[(i+2)%3]*z[(i+1)%3]) for i in range(3))
def inverse(m):
    return [[(m[(j+1)%3][(i+1)%3]*m[(j+2)%3][(i+2)%3]-m[(j+1)%3][(i+2)%3]*m[(j+2)%3][(i+1)%3])/det(m) for j in range(3)] for i in range(3)]
def compressed():
    for delay in (Q(1,4),Q(1,2),Q(1),Q(3,2)):
        acc=[Q(0)]*4
        for L,h in [(3,5),(6,-128),(9,243)]:
            delta=[x-y-delay*w/(L+2) for x,y,w in zip(trace(L+delay,L),trace(L-delay,L),trace(Q(L+2),L))]
            acc=[x+h*y for x,y in zip(acc,delta)]
        assert acc[:3]==[0,0,0] and acc[-1]<-Q(2,1000)
        if delay==1:
            print('9 readings at z=1, T V S exactly zero. local third derivative residual',acc[-1])
            assert acc[-1]<-Q(35,10000)
    for d in (Q(1,12),Q(2,12),Q(3,12)):
        for w,target in zip(weights[:3],trace(1+d,3)[:3]):
            rise=scale*4**16/6*sum(a*comb(2*i,j)*factorial(j)*d**(13+j)/(factorial(13+j)*3**j) for i,a in enumerate(w) for j in range(2*i+1))
            assert rise==target
    print('first polynomial interval identity at 3 delays, each T V S')
    for ts in [(Q(13,12),Q(14,12),Q(15,12)),(Q(5,2),Q(3),Q(7,2))]:
        mat=[trace(t,3)[:3] for t in ts]
        inv=inverse(mat)
        for i in range(3):
            for j in range(3):assert sum(inv[i][k]*mat[k][j] for k in range(3))==int(i==j)
        amp=max(sum(map(abs,r)) for r in inv)
        print('absolute inverse row sum %.8e'%float(amp))
        if ts[0]>2:assert amp<7612
        else:assert amp>2*10**22

if __name__=='__main__':
    compressed()
    check_scan()
    pole_check()
    estimate()

