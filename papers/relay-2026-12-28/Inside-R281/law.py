"""R281. Exact arithmetic on energy-only filters and the least missing mass.
Rows are unnormalized populations with K half the AB concurrence.
"""
from fractions import Fraction as F
from itertools import product
from math import log,sqrt
def forbidden(k,a,c,left):
    return k*k>(a+c)*left
def tail(k,a,c):
    if not k:return F(0),F(0)
    if not a+c:return None
    return k*k*a/(a+c)**2,k*k*c/(a+c)**2
def trial(k,a,c,b,d):
    return sqrt(a*b)+sqrt(c*d)+2e-14>=k
def powers():
    for n in [10,13,14,20,24,40]:
        M=round(2*n*log(2))
        D=[round(2**(n*(1-i/M)**2)) for i in range(M+1)]
        for i,q in enumerate(D):
            target=1 << (n*(M-i)**2+M**2)
            assert (2*q-1)**(M**2)<target<(2*q+1)**(M**2)
        if n==13:
            assert D[10:19:2]==[6,3,2,1,1]
            print('Six-mode energies 10 to 18 by twos, n=13:',D[10:19:2])
        defects=[]
        for r in [2,4]:
            for i in range(r,M-r+1):
                gain=D[i]**2/(D[i-r]*D[i+r])
                # The unrounded profile has a constant log curvature.
                z=lambda t:n*(1-t/M)**2*log(2)
                assert abs(z(i)-(z(i-r)+z(i+r))/2+n*log(2)*(r/M)**2)<1e-12
                if D[i]**2>D[i-r]*D[i+r]:defects.append((gain,i,r))
        print("capacity",n,"levels",M+1,"rounded interior failures",len(defects),
              "largest ratio %.6f"%(sqrt(max(defects)[0]) if defects else 1.))
    # Explicit counterexample to identifying a rounded profile with its analytic limit.
    print("Count ratios use the actual integers. The unrounded law passes every interior comparison.")
def main():
    m=0
    for q in product(range(4),repeat=5):
        c,a,r,b,d=q
        good=(r*r<=a*b and r*r<=c*d)
        # Two pure Gaussian controls: determinant allocated entirely
        # to the AA,BB pair or to vacuum and full.
        samples=[(1,1,0,0),(0,0,1,1)]
        assert all(trial(r/4,a*x/4,c*w/4,b*y/4,d*z/4) for x,y,w,z in samples)==good
        for u in range(9):
            x=u/8
            assert not good or trial(r/4,a*x/4,c*(1-x)/4,b*x/4,d*(1-x)/4)
        m+=1
    print(m,"filter grids, both necessity controls and 9 splits each.")
    n=0
    for a,c,k in product(range(11),repeat=3):
        a,c,k=F(a,40),F(c,40),F(k,40)
        r=2*k
        t=tail(k,a,c)
        if t is None:
            assert forbidden(k,a,c,1-r-a-c)
            continue
        b,d=t
        assert (a+c)*(b+d)==k*k
        assert not forbidden(k,a,c,b+d)
        assert (r+a+c+b+d>1)==forbidden(k,a,c,1-r-a-c)
        if k:
            assert forbidden(k,a,c,(b+d)*F(99,100))
            # Split the two pure-component products in the optimal ratio.
            assert (a*k/(a+c))**2==a*b and (c*k/(a+c))**2==c*d
        n+=1
    print(n,"exact feasible completions before imposing a total budget and 10 zero-lower obstructions.")
    powers()
if __name__=='__main__':main()
