"""R479. Certificate for the source gap and the three-sign experiment.
Uses R478 integer intervals. The proof calculations are deterministic.
"""
from itertools import product
from fractions import Fraction as Q
from math import factorial
from triple import C, U, mul, averages

# Launch multiplier c-i*s on the second flip branch. Unit modulus exactly.
LAUNCH = [(153,-104,185), (99,-20,101), (4,3,5)]
CENTERS = [0,22530,33375,13788,28864,42126,18174]
WIDTH = 524288
TRIALS = 6000000


def spectrum(spin,source):
    h = spin*C(6).root()/8
    x = (1+h)/2
    p = (1-x*x).root()
    leaves = []
    for d in [1,-1]:
        if source == 1:
            mag=(C(10)-C(28)*d/3).root()
            for v in [1,-1]:
                weight=(1+spin*v*(C(6).root()-C(14)*d/(3*C(6).root()))/mag)/4
                leaves.append((v*mag,weight))
        else:
            leaves.append((spin*C(6).root()-2*d,C(1)/2))
    a,b,z={},{},{}
    for j,(lam,w) in enumerate(leaves):
        g=lam/8
        y=(1+g)/2
        q=(1-y*y).root()
        for e,v in product([-1,1],repeat=2):
            # Pad inactive leaf entries to match the five-coordinate geometric sum.
            k=(-e,)+tuple(v if j==l else 0 for l in range(4))
            a[k]=w*(C(1)/4+e*v*(C(5)/2-h-g-h*g)/(16*p*q))
            b[k]=w*(e*(1-h)/(8*p)+v*(1-g)/(8*q))
            z[k]=mul((x,-e*p),(y,v*q))
    return a,b,z


def source_gap():
    for sig in [1,-1]:
        a,b,z=spectrum(1,sig)
        assert all(v.lo>0 for v in a.values())
        s=sum(x*x for x in a.values())
        if sig==1:
            assert max(v.hi for v in a.values())*1000<221*U
            assert s.hi*1000<174*U
            assert sum(v.lo*1000>220*U for v in a.values())>=2
        else:
            assert sum(v.lo*1000>221*U for v in a.values())>=4
        print("u source",sig,"second moment / 10^12",s.digits())
        for m in (2,3,4,5,8):
            A=sum(power(v,m) for v in a.values())
            B=sum(power(a[k],m-2)*b[k]*b[k] for k in z)
            print(m,"S and Q / 10^12",A.digits(),B.digits())
    assert 4*221**2-174000>21000


def power(x,n):
    value=C(1)
    for _ in range(n):
        value*=x
    return value


def choose(total,count=TRIALS):
    # Total of the triple products over all trials, without the individual signs.
    assert abs(total)<=count and (count+total)%2==0
    return min(range(len(CENTERS)),key=lambda j:abs(CENTERS[j]*count-1000000*total))


def certify(sig):
    a,b,z=spectrum(-1,sig)
    A=sum(v*v*v for v in a.values())
    B=sum(a[k]*b[k]*b[k] for k in z)
    c=[C(x)/r for x,y,r in LAUNCH]
    s=[C(y)/r for x,y,r in LAUNCH]
    assert all(x*x+y*y==r*r for x,y,r in LAUNCH)
    # L1 majorant of each Fourier coefficient suffices for remainder bounds.
    m=[{k:(c[i]*a[k]).size()+(s[i]*b[k]).size() for k in z} for i in range(3)]
    ind=C(1)
    for row in m:
        ind*=sum(row[k]*2/(WIDTH*(2-2*z[k][0]).root()) for k in z)
    assert ind.hi*10**6<U
    print("w source",sig,"independent absolute bound / 10^12",ind.digits()[1])
    avg=averages(z,-WIDTH)
    for j in range(3):
        i,l=(j+1)%3,(j+2)%3
        ideal=A*c[i]*c[l]*c[j]+B*(s[i]*c[l]*s[j]+c[i]*s[l]*s[j]-s[i]*s[l]*c[j])
        _,err=avg(m[i],m[l],m[j])
        h=j+1+(3 if sig==-1 else 0)
        deviation=(ideal-C(CENTERS[h])/10**6).size()+err
        print(h,"asymptotic / 10^12",ideal.digits(),"finite deviation / 10^12",deviation.digits()[1])
        assert deviation.hi*10**6<150*U
    return a,b,z


def sampling():
    assert min(abs(x-y) for x,y in product(CENTERS,repeat=2) if x!=y)>4300
    assert len(set(CENTERS))==7
    assert sum(Q(12**i,factorial(i)) for i in range(18))>100000
    assert TRIALS*Q(2,1000)**2/2==12
    print("Decision radius 0.002, error < 1/50000,",3*TRIALS,"individual signs.")


if __name__=="__main__":
    source_gap()
    for sig in [1,-1]:
        certify(sig)
    sampling()
