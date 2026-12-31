"""Equal-label spin contrast of R478. Exact lagged moments.
The field operations use a pair of rationals for a + b sqrt(L).
"""
from fractions import Fraction as Q
from itertools import product

W=(0,2,-2)
L={w:6-Q(14*w,3)+w*w for w in W}
P={0:Q(1,2),2:Q(1,4),-2:Q(1,4)}


def paired(w,d):
    # Constant parts average over the two signs of lambda.
    l=L[w]
    def mul(x,y):
        a,b=x
        c,e=y
        return a*c+b*e*l,a*e+b*c
    def add(x,y):
        return x[0]+y[0], x[1]+y[1]
    def advance(x,y):
        a=mul((Q(1),Q(1,8)),x)  # 2 cos theta
        return a[0]-y[0],a[1]-y[1]
    c0,c1=(Q(1),Q(0)),(Q(1,2),Q(1,16))
    b0,b1=(Q(0),Q(0)),(Q(1),Q(0))
    for _ in range(d):
        c0,c1=c1,advance(c1,c0)
        b0,b1=b1,advance(b1,b0)
    # a^2=4(8-lambda)/(24+lambda)
    sq=mul((32,-4),(Q(24)/(576-l),-Q(1)/(576-l)))
    ac=mul(sq,c0)
    ub=mul((Q(1),-Q(1,8)),b0)
    return c0[0],ac[0],ub[0],c0[1],ub[1]


def covariance(d):
    h={w:paired(w,abs(d)) for w in W}
    out=Q(0)
    for i,j in product(W,repeat=2):
        if i!=j:
            k=Q(5,36)*(P[i]*P[j]*(i-j))**2/(L[i]*L[j])
            out+=k*(h[i][0]*h[j][1]+h[i][2]*h[j][2])
    return out


def exact(t):
    h={w:paired(w,t) for w in W}
    # D(t) divided by sqrt(5). The signed sums with 1/lambda
    # select twice the coefficient of lambda.
    return sum(Q(2,3)*P[i]*P[j]*(i-j)*h[i][3]*h[j][4]
               for i,j in product(W,repeat=2))


if __name__=='__main__':
    assert exact(3)==Q(-7,4608)
    assert all(exact(d)==0 for d in [0,1,2,4])
    r=covariance(0)
    assert r==Q(61481285,7623424416)
    print("D(3)/sqrt(5)",exact(3))
    print("mean square",r)
    print("pair accuracy",Q(1,2)+r/4)
    print("lag   covariance     equal-prior success for the unchanged rule")
    for d in list(range(17))+[20,21,32,64,256]:
        c=covariance(d)
        print("%3d   % .10f   %.10f"%(d,float(c),float(Q(1,2)+c/4)))
        if d<8:
            assert c>0
        if 8<=d<=20:
            assert c<0
    for l in [2,4,8,16,32,64]:
        a=(l*r+2*sum((l-d)*covariance(d) for d in range(1,l)))/l**2
        assert 0<a<=r
        print("independent jitter, width",l,"mean square %.10f"%a)
