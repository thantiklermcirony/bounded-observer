"""Small exact checks of the apparatus, local traces and nonlinear examples."""
from fractions import Fraction as F
from math import comb
from itertools import permutations
def dot(a,b):return sum(i*j for i,j in zip(a,b))
def det(M):
    return sum((-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p))) *
               prod([M[i][j] for i,j in enumerate(p)]) for p in permutations(range(len(M))))
def prod(xs):
    v=1
    for x in xs:v*=x
    return v
def mult(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c

def aperture():
    for choice,answer in enumerate([(-20283,22455,2738),(-20282,22455,2738),
                                    (-20283,22439,3010),(-20283,22455,2739)]):
        l,v,w=(int(choice==i) for i in [1,2,3])
        M=[[5,-1,0,0],[-1,8,-1,0],[0,-1,7,l],[0,0,l,4]]
        A=[[0]*4,[0,1,0,0],[0,0,2,v],[0,0,v,2]]
        B=[[0]*4,[0,11,0,0],[0,0,4 if v else 8,w],[0,0,w,4 if v else 10]]
        u=[[0]*4 for _ in range(5)]
        d=[[1,0,0,0]]+[[0]*4 for _ in range(4)]
        coeff=[u,d]
        for k in range(2,14):
            a=[[-dot(M[i],u[j])-(3*d[j][0] if i==0 else 0)
                +(2*dot(A[i],d[j-1]) if j>0 else 0)+(dot(B[i],u[j-2]) if j>1 else 0)
                for i in range(4)] for j in range(5)]
            u,d=d,a
            coeff.append(d)
        assert [coeff[j][0][0] for j in [1,2,3,5,7,9,11]]==[1,-3,4,-28,-62,666,1255]
        assert [coeff[j][1][0] for j in [6,10]]==[2,-268]
        assert [coeff[j][2][0] for j in [7,11]]==[15,-1768]
        assert tuple(d[j][0] for j in [0,2,4])==answer
    print('All four recorder cases. Shared leading entries and twelve order-13 values matched.')

def trace():
    a=[F(1,4),F(1,2),-F(1,3),F(2,3),-F(32,27)]
    b=mult(a,a)
    rows=[[-a[i],b[i],int(i==1),-a[i-1] if i else 0,int(i==2)] for i in range(5)]
    assert det(rows)==-F(1,81)
    assert [dot(row,[5,4,4,10,3]) for row in rows]==[-1,0,0,0,0]
    r=[F(1,2)]
    for i in range(1,5):r.append(a[i]-sum(r[k]*r[i-k] for k in range(1,i)))
    assert r[1:]==[F(1,2),-F(7,12),F(5,4),-F(1199,432)]
    print('Local trace determinant -1/81 and four dispersion coefficients matched.')

def test_bump():
    f=[0]*8+[(-1)**i*comb(8,i) for i in range(9)]
    g=[(i+1)*(i+2)*v for i,v in enumerate(f[2:])]
    integral=lambda a:sum(F(v,i+1) for i,v in enumerate(a))
    expect=[F(1,19835652870),-F(8,4508102925),F(112,630164925),
      F(1,1580132580471900),-F(16,556271163533475),F(16,8679408225345),-F(1792,24986175194175)]
    for d in [2,3]:
        for m in range(d+1):
            poly=[1]
            for j in range(d):poly=mult(poly,g if j<m else f)
            v=integral(poly)
            assert v==expect.pop(0)
            assert integral(mult(poly,poly))<16*v*v
        M=[[i**(2*j) for j in range(d+1)] for i in range(1,d+2)]
        norms=[]
        for j in range(d+1):
            norms.append(sum(abs(F(det([r[:j]+r[j+1:] for r in M[:i]+M[i+1:]]),det(M)))
                             for i in range(d+1)))
        assert max(norms)*max(map(sum,M))==[F(1001,5),F(406317,35)][d-2]
    print('Seven nonlinear pulse integrals, norm bounds and two condition numbers checked.')

def chain(n):
    # Track leading time monomials of each response coefficient.
    Z=[(F(1,2),2)]
    def wave(a,p):return a/((p+1)*(p+2)),p+2
    for j in range(1,n):
        a,p=Z[-1]
        Z.append(wave(a*a,2*p))
    a,p=Z.pop()
    a,p=wave(-2*a**3,3*p)
    for b,r in Z[::-1]:a,p=wave(2*a*b,p+r)
    return 2**(n+1)-1,p,a

if __name__=='__main__':
    aperture()
    trace()
    test_bump()
    for n,den in enumerate((224,181232640000,8345805577848686326579200000000),1):
        o,p,a=chain(n)
        assert (o,p,a)==(2**(n+1)-1,8*(2**n-1),-F(1,den))
        print('Depth',n,'first difference at drive order',o,'time power',p,'coefficient',a)
