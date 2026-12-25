"""Integer check of the five-site comparison. Uses just Python."""
from fractions import Fraction as F
from itertools import product
from math import lcm,exp

def ident(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]
def mult(A,B):
    return [[sum(x*y for x,y in zip(a,b)) for b in zip(*B)] for a in A]
def tick():
    n=5
    z=[12,1,1,1,12]
    moves=[]
    for i in range(4):
        R=ident(n)
        for a,b in product([i,i+1],repeat=2):
            # R'=Z^(-1/2) R Z^(1/2)
            R[a][b]=F(2*z[b],z[i]+z[i+1])-int(a==b)
        assert mult(R,R)==ident(n)
        moves.append(R)
    U=[[F(0) for _ in range(n*n)] for _ in range(n*n)]
    for mask in product([0,1],repeat=4):
        x=(0,)+mask+(0,)
        hit=[i for i in range(4) if x[i:i+3]==(0,1,0)]
        for coin in product([0,1],repeat=len(hit)):
            A=ident(n)
            for i,flag in zip(hit,coin):
                if flag:A=mult(moves[i],A)
            w=F(1,16*2**len(hit))
            for j,k in product(range(n*n),repeat=2):
                U[j][k]+=w*A[j//n][k//n]*A[j%n][k%n]
    return U

def exact(U,T,stream=False,*,pair=False):
    den=lcm(*(v.denominator for row in U for v in row))
    rows=[[(j,int(v*den)) for j,v in enumerate(row) if v] for row in U]
    x=[1]+[0]*(len(U)-1)
    q=1
    out=[]
    for t in range(1,max(T)+1):
        x=[sum(v*x[j] for j,v in row) for row in rows]
        q*=den
        if stream:out.append(divmod(x[-1]*10**15,q)[0])
        elif t in T:out.append((F(x[0],q),F(x[-1],q)) if pair else F(x[-1],q))
    return out
def enclosure(x):
    m=10**10
    return (x.numerator*m//x.denominator,-((-x.numerator*m)//x.denominator))

def run():
    U=tick()
    D=[r[::6] for r in U[::6]]
    z=[12,1,1,1,12]
    assert all(sum(x*F(z[i],z[j]) for j,x in enumerate(row))==1 for i,row in enumerate(D))
    back=sum(U[0][j]*U[j][0] for j in range(25))
    reset=sum(U[0][j]*U[j][0] for j in range(0,25,6))
    assert back==F(317,338) and reset==F(26605,28561) and back-reset==F(363,57122)
    print('Two-tick return contrast. Retained',back,'erased',reset,'difference',back-reset)
    T=[1,2,3,4,128,1024]
    C=exact(U,T)
    P=exact(D,T)
    assert C[:3]==[0]*3 and C[:4]==P[:4] and C[3]>0
    assert F(1,10)<P[4]-C[4] and F(3,50)<C[5]-P[5]
    print('Exact outward bounds in units 10^(-10) for the occupation contrast.')
    for t,c,p in zip(T,C,P):
        print(t,'retained',enclosure(c),'erased',enclosure(p))
    for i,T0 in [(4,F(11,20)),(5,F(123,200))]:
        a=(1+C[i])/2
        b=(1+P[i])/2
        assert min(a,b)<T0<max(a,b)
        gap=min(abs(a-T0),abs(b-T0))
        assert gap>=F(15,1000)
        print('At',T[i],'ticks, success test at',T0,'margin %.7f'%float(gap))
    assert 2*exp(-2*27000*.01**2)<.01
    a=exact(U,[1400],True)
    b=exact(D,[1400],True)
    assert all(x+1<y for x,y in zip(a[4:437],b[4:437]))
    assert all(x>y+1 for x,y in zip(a[437:],b[437:]))
    print('Exact enclosure. The curves first cross in favor of retention at tick 438.')
    u,v=exact(U,[1024],pair=True)[0]
    w,x=exact(D,[1024],pair=True)[0]
    lower=F(89,324)-(u-v)/2
    upper=(w+x)/2
    assert lower>upper and lower>F(26,100) and upper<F(201,1000)
    print('All ticks from 1024. Retained contrast > 0.26, erased < 0.201.')
    print('PASS. Exact finite rational propagation. Margins rounded.')
if __name__=='__main__':run()
