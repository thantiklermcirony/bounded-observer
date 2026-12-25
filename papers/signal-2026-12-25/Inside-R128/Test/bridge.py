"""A deterministic forward-to-inverse stress test. Python standard library."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from math import factorial, log, ceil
from functools import lru_cache
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'Ladder'))
from check import enclosure

def ataninv(n):
    s=sum(F((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(16))
    return s,s+F(1,33*n**33)
a,b=ataninv(5)
c,d=ataninv(239)
# Machin's identity and alternating remainders
pi=F(3141592653589793238,10**18)
assert pi<16*a-4*d<16*b-4*c<pi+F(1,10**18)

@lru_cache(None)
def cosroot(x):
    assert 0<=x<=400
    # cos(sqrt(x)), polynomial through degree 96, Lagrange bound
    total=term=F(1)
    for j in range(1,49):
        term*=-x/((2*j-1)*2*j)
        total+=term
    err=F(20**97,factorial(97))
    assert err<F(1,10**23)
    return total-err,total+err

def angle_box(lo,hi):
    # Strict bracketing of acos(x)/2, rounding out to microradians
    from math import acos
    m=10**6
    left=F(int(acos(float(hi))*m/2)-1,m)
    right=F(int(acos(float(lo))*m/2)+2,m)
    assert 0<left<right<pi/2
    assert cosroot(4*left**2)[0]>hi>=lo>cosroot(4*right**2)[1]
    return left,right

def row(i,altered,e=201,depth=25):
    u=1+F(i,2)
    phase2=F(36,25)/u**3
    if altered and i==4:
        phase2=F(243,1000)**2
    return read_phase(u,phase2,e,depth)

def read_phase(u,phase2,e,depth):
    # sin^4(pi/(2 sqrt(u))) times sin^2(n theta)
    l,h=cosroot(pi*pi/u)
    g0=((1-h-F(1,10**18))/2)**2
    g1=((1-l+F(1,10**18))/2)**2
    readings=[]
    for n in range(9):
        l,h=cosroot(4*n*n*phase2)
        low,high=g0*(1-h)/2,g1*(1-l)/2
        r=round(low*10**6)
        assert 0<=r<=10**6 and F(r-1,10**6)<=low<=high<=F(r+1,10**6)
        readings.append(r)
    (outer,),inner=enclosure(readings,e=e,depth=depth)
    interval=angle_box(*outer)
    assert interval[0]**2<=phase2<=interval[1]**2
    if e==201: print(str(u).rjust(3),*readings,'->',*(int(v*10**6) for v in interval))
    return interval

@lru_cache(None)
def power(r,x):
    # Rational root enclosure of width 1e-10
    unit=10**10
    n,m=x.numerator,x.denominator
    a=int(unit*float(r)**float(x))
    den=r.denominator**n
    num=unit**m*r.numerator**n
    assert a**m*den<=num<(a+1)**m*den
    return F(a,unit),F(a+1,unit)

def main():
    print('Synthetic rows in millionths, outer angle in microradians')
    data=[row(i,False) for i in range(4)]
    # Predict the fifth before using it by extrapolating rows 0 and 3.
    # Feasible transformed values at t=4 span at most [lo,hi].
    def bounds(i):return power(1/data[i][1],F(2,3))[0],power(1/data[i][0],F(2,3))[1]
    lo=(4*bounds(3)[0]-bounds(0)[1])/3
    hi=(4*bounds(3)[1]-bounds(0)[0])/3
    lower=power(1/hi,F(3,2))[0]
    upper=power(1/lo,F(3,2))[1]
    print('Fifth phase prediction (rad, rounded outward)',int(lower*10**6)/10**6,ceil(upper*10**6)/10**6)
    data.append(row(4,False))
    moved=data[:-1]+[row(4,True)]

    def fit(data,x,drift=F(1)):
        a=[(power(1/(h*drift),x),power(drift/l,x)) for l,h in data]
        fail=set()
        for i,j,k in combinations(range(len(a)),3):
            def residual(s,t,step):
                return (k-j)*a[i][s][step]+(j-i)*a[k][s][step]-(k-i)*a[j][t][1-step]
            if residual(1,0,1)<0:
                fail.add('below')
            elif residual(0,1,0)>0:
                fail.add('above')
            else:
                assert residual(0,1,1)<0<residual(1,0,0)
        return ''.join(sorted(fail)) or 'fits'

    print('x / original / altered')
    for x in [F(1,2),F(3,5),F(63,100),F(65,100),F(2,3),F(68,100),F(7,10),F(3,4),F(4,5),F(9,10)]:
        print(x,fit(data,x),fit(moved,x))
    print('Log drift',[(i,fit(data,F(1,2),F(i,1000))) for i in range(1000,1051,5)])

    assert fit(data,F(2,3))=='fits'
    assert fit(data,F(65,100))=='below' and fit(data,F(68,100))=='above'
    assert fit(moved,F(68,100))=='abovebelow'
    assert fit(data,F(1,2),F(1025,1000))=='below'
    assert lower<moved[4][0] and upper<moved[4][0]
    assert lower**2*27<=F(36,25)<=upper**2*27
    # Exact log counterfeit with mild drift. Square the positive ratios.
    D=F(1029,1000)
    for i in range(5):
        # true divided by candidate
        ratio2=(1+F(32,100)*i)**4/(F(973,1000)**2*(1+F(i,2))**3)
        assert 1/D**2<=ratio2<=D**2
    print('Exact countermodel within 1/1.029 to 1.029 gain multiplier')
    coarse=[row(i,False,10001,15) for i in range(5)]
    assert fit(coarse,F(1,2))=='below' and fit(coarse,F(2,3))=='fits'
    # Counts for an independent Bernoulli design. Rounded comparison in display only.
    for budget in [0.0001,0.005]:
        trials=ceil(log(2*45/0.05)/(2*(budget-1e-5)**2))
        print('Budget %.5f   trials per cell %d   total %d'%(budget,trials,45*trials))
    print('PASS')

if __name__=='__main__': main()
