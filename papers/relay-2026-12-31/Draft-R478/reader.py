"""Integer readout of two alternative finite experiments.
Input is ONE signed sum per group. No input time or source is used.
"""
from band import (I,Z,U,phase,mod,weak,spectrum,energy,attenuation,Q)
from math import factorial


def design(prod=False):
    # number of successive ages, dimension, threshold, grid scale
    return (768,16,48,128) if prod else (384,4,26,64)


def unit(k):
    p=Z(I(1))
    for j,v in enumerate(k):
        if v:
            assert abs(v)==1
            p=p*Z(phase[j].r,v*phase[j].i)
    return p


def columns(prod=False):
    n,d,_,scale=design(prod)
    t=spectrum(prod)
    low=weak(t,d)
    keys=[k for k in t if k not in low and next(j for j in k if j)>0]
    assert 2*len(keys)==d
    def quant(a):
        y=(2*a.a*scale+U)//(2*U)
        assert 2*a.b*scale<=(2*y+1)*U and abs(y)<=scale
        return y
    out=[]
    for k in keys:
        u=unit(k)
        z=Z(I(1))
        cs,ss=[],[]
        for j in range(n):
            cs.append(quant(z.r))
            ss.append(quant(z.i))
            z=z*u
        out.extend([cs,ss])
    return out


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def decide(totals,m,prod=False):
    n,d,h,_=design(prod)
    assert len(totals)==n and isinstance(m,int) and m>0
    assert all(type(y) is int and abs(y)<=m and (y-m)%2==0 for y in totals)
    C=columns(prod)
    # Strip the last column from an augmented Gram matrix
    # by exact Gaussian elimination. The Schur complement is
    # m*h minus the squared norm of the projection of the sums.
    B=[[Q(dot(a,b)) for b in C+[totals]] for a in C+[totals]]
    B[d][d]=Q(m*h)
    for j in range(d):
        assert B[j][j]>0
        for i in range(j+1,d+1):
            a=B[i][j]/B[j][j]
            for k in range(j,d+1):
                B[i][k]-=a*B[j][k]
    return 1 if B[d][d]<=0 else -1


def difference(t,lag,n):
    # Negative shifts have the same translated energy bound.
    # Expand |f(j+lag)-f(j)|^2 using complex Fourier coefficients.
    a={k:(powz(unit(k),lag)+Z(I(-1)))*v for k,v in t.items()}
    row={}
    for k,u in a.items():
        for l,v in a.items():
            j=tuple(b-c for b,c in zip(k,l))
            row[j]=row.get(j,Z(I(0)))+u*Z(v.r,-v.i)
    mean=row.pop((0,)*6)
    assert mean.i.a<=0<=mean.i.b
    return mean.r+sum((v.mass().root()*attenuation(k,n) for k,v in row.items()),I(0))


def powz(z,n):
    out=Z(I(1))
    for _ in range(n):
        out=out*z
    return out


def projected(prod,err):
    n,d,h,scale=design(prod)
    t=spectrum(prod)
    low=weak(t,d)
    total=energy(t,prod)[1](n)[0]
    residual=energy(low,prod)[1](n)[1].root()
    # Each complex unit differs from its integer grid approximation
    # by at most sqrt(2)/(2 scale) < 1/scale.
    quant=sum((mod(v) for k,v in t.items() if k not in low),I(0))/scale
    floor=total-(residual+quant)*(residual+quant)
    loss=2*sum((difference(t,k,n) for k in range(1,err+1)),I(0))
    if err:
        y=floor.root()-loss.root()
        return y*y if y.a>0 else I(0)
    return floor


def exp_floor(t):
    return sum((Q(t**i,factorial(i)) for i in range(80)),Q(0))


def certify(prod,err,m):
    n,d,h,scale=design(prod)
    v=projected(prod,err)
    assert decide([0]*n,2,prod)==-1
    vec=columns(prod)[0]
    assert decide([1 if x>=0 else -1 for x in vec],1,prod)==1
    # P0 <= exp(-(h-d)/2)*(h/d)^(d/2).
    null=Q(h,d)**(d//2)/exp_floor((h-d)//2)
    assert h>d and h%2==d%2==0 and null<Q(1,1000)
    loss=(n*m*v).root()-I(h).root()
    assert loss.a>0
    half=(loss*loss)/2
    assert half.a>7*U and exp_floor(7)>1000
    print("product" if prod else "correlated","jitter",err,"ages",n,
          "per age",m,"copies",n*m,"threshold",h)
    print("signal floor /10^9",v.a*10**9//U,"null error below /10^6",
          int(10**6*null)+1,"other exponent above /100",half.a*100//U)


if __name__=='__main__':
    for args in [(True,0,28),(False,0,8),(False,1,20),(False,2,96)]:
        certify(*args)
    assert projected(False,3).a==0
    print("The same triangle estimate is vacuous for radius 3.")
