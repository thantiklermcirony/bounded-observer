"""R88 Room. All asserted bounds use rational comparisons, including square roots.
The inherited R86 constants are hypotheses. This checks the added wall and truncation costs.
"""
from fractions import Fraction as F
from math import factorial as fac

# Spectral and momentum ranges shared by all six R86 Spacing rows.
# Positive writer sectors have k >= 2.8, single links have lambda=0 or 2.
pi_upper=F(22,7)
rmin=F(192,5)*100000
kmin=F(27,100)
kmax=F(16,5)
pair_dmax=F(6,100)
assert F(1,3)-pair_dmax>kmin
assert (1+kmin+pair_dmax)**2 < 2
assert F(14,5)*rmin>2*12
assert 2*pi_upper*100+4+1<640
assert F(9,5)<F(135,100)**2
for i in range(5):
    assert i==0 or 2*fac(i)<=4**i
    # p=e^(+-ikr)*(1+-i lambda/(2kr)). Spatial derivative taken first.
    inverse=6*fac(i)/(rmin*kmin**(i+1))
    assert (1 if i==0 else 0)+inverse<4
    assert (kmax+6/rmin if i==0 else int(i==1))+inverse/rmin<4
    # Kinetic equation for the corrected plane wave uses lambda*(2-lambda).
for lam in [F(0),F(1),F(2),F(5),F(12)]:
    assert abs(lam*(2-lam))<=120
    for k in [kmin,F(14,5),kmax]:
        # Homogeneous 1/r^2 coefficient cancels, 1/r^3 coefficient remains.
        a=lam/(2*k)
        assert 2*k*a-lam==0 and (2-lam)*a==lam*(2-lam)/(2*k)
coef=[1]
for n in range(4):
    coef=[(coef[i] if i<=n else 0)+((n+i)*coef[i-1] if i else 0)
          for i in range(n+2)]
assert coef==[1,10,45,105,105]
both=2*F(2,5)*6*sum(c*640**(4-j)*2**(4+j) for j,c in enumerate(coef))
rem=F(2,5)*F(135,100)*120/F(14,5)
assert max(rem,rem/F(14,5))+both/rmin**2<25
print("PASS corrected waves, four integrations by parts, strips for L >= 100000")
print("Bounds on r^2 times amplitudes (also derivatives)",
      "planes %.9f, remainder %.9f, sum < 25"%(float(both/rmin**2),float(rem)))

def wall2(L):
    # Squared Duhamel error from all 7 wall commutators over 9L/2.
    r0=F(192,5)*L
    delta=F(3,5)*L
    assert r0+delta==39*L and 3*kmax*4*L==r0
    assert 4*L*kmax<=r0/2
    by=7*F(9,2)*L*(F(3,2)/delta+3/delta**2)
    return (25*by)**2/(3*r0**3)
for L in (100000,200000,500000,1000000,2000000,10000000):
    print("L=%8d   extra state error %.10e"%(L,float(wall2(L))**.5))
L=10**6
wall=F(478,10**11)
assert wall2(L)<wall**2
R,O,W=F(97,10**6),F(1,10**9),F(46,10**6)
prop=6*R+4*O+wall
base=prop+W
assert base < F(62801,10**8)
print("PASS R86 conservative envelopes plus wall < %.12f"%float(base))
# The physical input taper intertwines the free spectral band and the box.
lo,hi=F(1414,1000),F(1415,1000)
assert lo*lo<2<hi*hi
norm=1-R-O
rho=F(7,10)
for sign in (1,-1):
    lower=[1,1,lo+sign,3,F(1,3),3,3]
    upper=[1,1,hi+sign,3,F(1,3),3,3]
    dist=[1,1,3,5,5,7,7]
    band=0
    defect=0
    for j in range(7):
        d=F(1,50) if j<5 else F(1,5)
        sigma=F(dist[j]*L,2)
        kap=lower[j]-d
        Kmin=lower[j]+d
        Kmax=upper[j]+d
        assert kap>kmin and Kmax<=kmax
        band+=Kmax**2/2
        inner=(1-rho)*kap*sigma/2
        outer=Kmin*sigma
        face=rho*kap*sigma
        c1=F(3,2)*(1/inner+1/outer)
        c2=6/inner**2+6/outer**2+F(9,2)/(inner*outer)
        defect+=Kmax*c1+c2/2+6/face**2
        assert 3*Kmax*sigma<=F(192,5)*L
    assert band<19 and defect<F(74,10**6)
    print("PASS free energy upper %.8f, taper defect upper %.10e"%(float(band),float(defect)))
cut=64
eps=F(74,10**6)/((cut-19)*norm)
assert eps<F(165,10**8)
rank=256*(1+39*L*12//3)**7
assert 12**2>2*cut and rank<10**60
total=base+F(165,10**8)
assert total < F(63,100000)
print("PASS invariant box energy <= 64, rank under 10^60, encoding error below 1.65e-6")
print("PASS normalized spectral encoding plus box, error < %.12f"%float(total))
for sign in (1,-1):
    # 1/sqrt(2) bounded by rational endpoints.
    a,b=F(70710678,10**8),F(70710679,10**8)
    assert 2*a*a<1<2*b*b
    centers=[(1+F(-7-24*sign,25)*q)/2 for q in [a,b]]
    low,high=min(centers)-total,max(centers)+total
    left,right=([F(6096,100000),F(6223,100000)] if sign==1
                else [F(73978,100000),F(74105,100000)])
    assert left<low<high<right
    print("PASS", "+" if sign==1 else "-", "rate in (%.5f,%.5f)"%(float(left),float(right)))
assert 2*F(1415,1000)*total<F(18,10000)
print("PASS propagated quadratures below 0.0018. Display decimals are rounded.")
