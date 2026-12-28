"""A seven-site three-sphere. Integer residual certificate for the absolute energy."""
from math import isqrt
import numpy as np

# Complex numbers on a 10^-16 grid. int multiplication and division round down.
D=10**16
z=(0,0)
o=(D,0)
ii=(0,D)


def add(x,y):
    return (x[0]+y[0],x[1]+y[1])


def star(x):
    return (x[0],-x[1])


def neg(x):
    return (-x[0],-x[1])


def mul(x,y):
    a,b=x
    c,d=y
    return ((a*c-b*d)//D,(a*d+b*c)//D)


def div(x,s):
    return (x[0]//s,x[1]//s)


def dot(a,b):
    return [[add(mul(a[i][0],b[0][k]),mul(a[i][1],b[1][k])) for k in range(2)] for i in range(2)]


def adj(m):
    return [[star(m[j][i]) for j in range(2)] for i in range(2)]


def rz(p):
    return [[star(p),z],[z,p]]


def matrix():
    c=isqrt(2*D*D)//2
    p=[o,(D//2,isqrt(3*D*D)//2),(-D//2,isqrt(3*D*D)//2)]
    q=[o,(c,c),ii,(-c,c)]
    lift=[[(0,-c),(-c,0)],[(c,0),(0,c)]]
    a=[[z for j in range(28)] for i in range(28)]
    for i in range(28):
        a[i][i]=(D//2 if i%4<2 else -D//2,0)

    def insert(i,j,t,U,n):
        V=dot(n,adj(U))
        for r in range(4):
            for k in range(4):
                if r//2==k//2:
                    s=div(star(U[k%2][r%2]),2)
                    if r<2:
                        s=neg(s)
                else:
                    s=mul(neg(ii),V[r%2][k%2])
                a[4*i+r][4*j+k]=mul(t,s)
                a[4*j+k][4*i+r]=star(mul(t,s))
    # Same-ring links have q=b, c=2*b. The transport changes sign at the seam.
    for base,l in [(0,3),(3,4)]:
        for i in range(l):
            insert(base+i,base+(i+1)%l,(D//6,0),rz(o if i+1<l else neg(o)),[[o,z],[z,neg(o)]])
    for i in range(3):
        for j in range(4):
            U=dot(dot(rz(p[i]),lift),adj(rz(q[j])))
            e=mul(q[j],q[j])
            insert(i,3+j,(isqrt(3*D*D)//9,0),U,[[z,star(e)],[e,z]])
    return a


def product(a,b):
    # Exact output numerator, no rescaling.
    out=[]
    for row in a:
        line=[]
        for col in zip(*b):
            re=im=0
            for (x,y),(u,v) in zip(row,col):
                re+=x*u-y*v
                im+=x*v+y*u
            line.append((re,im))
        out.append(line)
    return out


def main():
    a=matrix()
    assert all(a[i][j]==star(a[j][i]) for i in range(28) for j in range(28))
    numeric=np.array([[complex(x/D,y/D) for x,y in row] for row in a])
    # Only to propose a factor. Every following claim is checked on integers.
    e,u=np.linalg.eigh(numeric)
    R=(u*np.sqrt(abs(e))) @ u.conj().T
    b=[[(int(round(float(x.real)*D)),int(round(float(x.imag)*D))) for x in row] for row in R]
    c=product(b,[[star(x) for x in col] for col in zip(*b)])
    rhs=product(a,a)
    lhs=product(c,c)
    diff=sum((x-D**2*u)**2+(y-D**2*v)**2 for r,s in zip(lhs,rhs) for (x,y),(u,v) in zip(r,s))
    assert diff*10**20 < D**8
    # Bounds for the two class averages before the 0.0001 absolute error allowance.
    def average(ids,lo,hi):
        s=sum(c[i][i][0] for i in ids)
        assert lo*D**2*len(ids)<s*1000000<hi*D**2*len(ids)
        return s/(D**2*len(ids))
    hi=average(range(12),708748,708749)
    lo=average(range(12,28),676055,676056)
    assert (708648-676156)*7*1000 > 47*(3*708849+4*676156)
    assert (708849-675955)*7*1000 < 48*(3*708648+4*675955)
    print(f"Degree 6: {hi:.8f}, degree 5: {lo:.8f}, relative slope {(hi-lo)*7/(3*hi+4*lo):.8f}")
    print("Integer squared-matrix residual below 1e-10 in Frobenius norm.")
    print("Including the error allowance, relative slope strictly between 4.7 and 4.8 percent.")


if __name__=='__main__':
    main()
