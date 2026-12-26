"""Independent wave-mode checks of the return-time and energy bounds."""
from fractions import Fraction as F
from math import factorial, sqrt, fsum

def impulse(n,N=70):
    # Spatial zero mode. Unit launch on oscillator 0. Positive diagonal 3 with
    # nearest-neighbour links of magnitude one. Outgoing line impedance one.
    u=[0]*(n+1)
    v=[1]+[0]*n
    ans=[0,1]
    for r in range(2,N+1):
        w=[-3*x+(u[j-1] if j>0 else 0)+(u[j+1] if j<n else 0)
             for j,x in enumerate(u)]
        w[0]-=v[0]
        ans.append(w[0])
        u,v=v,w
    return ans

def data(n,N=70):
    return [F(a-b,factorial(i)) for i,(a,b) in enumerate(zip(impulse(n,N),impulse(n-1,N)))]

def coeffs(n,N=70):
    e=data(n,N)
    power=4*n+1
    assert all(v==0 for v in e[:power]) and e[power]==F(1,factorial(power))
    return e[power:]

def squared(n,N=70):
    a=coeffs(n,N)
    row=[F(0)]*(2*len(a)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(a):row[i+j]+=v*w
    return [r/(i+8*n+3) for i,r in enumerate(row)]

def bound(T,n):
    return T**(4*n+1.5)/(factorial(4*n+1)*sqrt(8*n+3))

def evaluate(T,n,row):
    return sqrt(fsum(float(v)*T**j for j,v in enumerate(row)))*T**(4*n+1.5)

if __name__=='__main__':
    for n in (1,2,3,4):
        row=squared(n)
        deep=squared(n,84)
        for j in range(1,101):
            T=j/100
            d=evaluate(T,n,row)
            assert 0<d<=bound(T,n)
            assert abs(d/evaluate(T,n,deep)-1)<1e-13
        print('depth',n,'first power',4*n+1,'first coefficient 1/'+str(factorial(4*n+1)))
        for T in (1,.5,.1,.01):
            d=evaluate(T,n,row)
            print('T=%4.2f  norm %.8e  fraction %.8f'%(T,d,d/bound(T,n)))
    print('400 time and depth comparisons. Unit launch, unit recording speed and gain.')
    print('Three links. Halving time multiplies necessary energy by',2**27)
