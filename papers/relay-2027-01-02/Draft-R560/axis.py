"""Single spin along one axis. Integer Bareiss elimination and exact interpolation."""
from fractions import Fraction as Q
if not __debug__:raise RuntimeError("Enable assertions")
def determinant(a):
    n=len(a)
    prev=sign=1
    for k in range(n-1):
        if not a[k][k]:
            j=next((i for i in range(k+1,n) if a[i][k]),None)
            if j is None:return 0
            a[k],a[j]=a[j],a[k]
            sign=-sign
        piv=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                t=a[i][j]*piv-a[i][k]*a[k][j]
                assert t%prev==0
                a[i][j]=t//prev
        prev=piv
    return sign*a[-1][-1]

def value(L,z):
    a=[[0]*(4*L) for i in range(4*L)]
    for j in range(L):
        for h in (0,1):
            i=4*j+2*h
            k=4*j+2*(1-h)
            a[i][i]=a[i+1][i+1]=11*z
            a[i][i+1]=-2*z*(4+z)
            a[i+1][i]=-2*(4*z+1)
            a[i][k+1]=2*z*(z-1)
            a[i+1][k]=2*(z-1)
            t=i+4*(2*h-1)
            if 0<=t<4*L:
                a[i][t]=a[i+1][t+1]=-2*z
    return Q(determinant(a),z**(4*L))

def poly(L):
    def times(p,c):return [s-c*t for s,t in zip([0]+p,p+[0])]
    pts=[(Q((j-1)**2,j),value(L,j)) for j in range(1,L+2)]
    coeff=[0]*(L+1)
    for x,y in pts:
        b=[y]
        for u,_ in pts:
            if u!=x:b=[v/(x-u) for v in times(b,u)]
        coeff=[s+t for s,t in zip(coeff,b)]
    assert all(x.denominator==1 for x in coeff)
    return list(map(int,coeff))

def at(p,x):
    v=0
    for a in reversed(p):v=a+x*v
    return v

# For each positive root x, enclose 0<rho<1 with x=(1-rho)^2/rho.
S=10**20
def isolate(p):
    def sign(k):
        # Clear the (S*k)^L denominator.
        a,b=(S-k)**2,S*k
        t,v=1,p[-1]
        for c in reversed(p[:-1]):
            t*=b
            v=v*a+c*t
        assert v
        return 1 if v>0 else -1
    out=[]
    a=0
    for j in range(1,2001):
        b=S*j//2000
        if sign(a)!=sign(b):
            l,h=a,b
            while h-l>1:
                m=(l+h)//2
                if sign(m)==sign(l):l=m
                else:h=m
            out.append((l,h))
        a=b
    assert len(out)==len(p)-1
    return out

def mul(x,y):
    return x[0]*y[0]//S,-(-x[1]*y[1]//S)

def power(x,n):
    r=(S,S)
    while n:
        if n%2:r=mul(r,x)
        x=mul(x,x)
        n//=2
    return r

def bounds(roots,n):
    weights=[power(x,n) for x in roots]
    # n times Fourier coefficient = -2+4 sum rho^n
    return tuple(-2*S+4*sum(x[k] for x in weights) for k in (0,1))

def crossing(roots):
    lo,hi=0,1
    while bounds(roots,hi)[0]>0:
        lo,hi=hi,2*hi
    assert bounds(roots,hi)[1]<0
    while hi-lo>1:
        m=(hi+lo)//2
        x,y=bounds(roots,m)
        if x>0:lo=m
        else:
            assert y<0
            hi=m
    return hi

if __name__=='__main__':
    print('One-angle slice only. All intervals in units of 10^-20.')
    print('L   first negative n   largest rho lower endpoint   width 1')
    for L in [*range(1,13),14,16]:
        p=poly(L)
        assert p[0]==21**(2*L)
        j=L+2
        assert at(p,Q((j-1)**2,j))==value(L,j)
        roots=isolate(p)
        n=crossing(roots)
        assert bounds(roots,n-1)[0]>0 and bounds(roots,n)[1]<0
        print(L,n,roots[-1][0])
        if L==8:
            print('P8, constant first',*p)
            print('All root intervals',roots)
            print('n times coefficient at',n-1,bounds(roots,n-1))
            print('n times coefficient at',n,bounds(roots,n))
            assert n==237
