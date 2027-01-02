"""Integer-only enclosure of worst-state success in the 256-edge travelling experiment.
See Travel.md for explicit error budgets. Runtime depends on Python bigint speed.
"""
from math import factorial,isqrt
from itertools import permutations
from fractions import Fraction as F

# pi0=pi to within 1e-25 by Machin's arctan identity and alternating series.
p=31415926535897932384626433
q=10**25
K=10**16
scale=10**230
N=1240
R=427

def atan_bounds(x):
    u=sum(F((-1)**i,(2*i+1)*x**(2*i+1)) for i in range(22))
    return u,u+F(1,45*x**45)

def check():
    a,b=atan_bounds(5)
    c,d=atan_bounds(239)
    assert F(p-1,q)<16*a-4*d<16*b-4*c<F(p+1,q)
    assert R**(N+1)*10**17<factorial(N+1)
    assert N*33*3**R*10**17<scale
    # Each approximated entry uses at most 129*pi plus a single flooring.
    assert (F(129,q)+F(1,K))*6<F(1,10**15)

def trunc_sqrt(num,den):
    return isqrt((K*p)**2*num//(q*q*den))

def endpoint(D):
    # The 0-edge case serves as the unmodulated free reference.
    assert D in (0,256)
    n=4*(D+1)
    w=trunc_sqrt(49,27)
    u=trunc_sqrt(98,27)
    hop=[trunc_sqrt(k*(D+1-k),4) for k in range(D+1)]
    links=[]
    for i in range(n):
        k,r=divmod(i,4)
        row=[(r0,u) for r0 in (i^1,i^2)]
        if r in (0,3):row.append((i,(2 if r==0 else -2)*w))
        for edge,other in ((k,i-4),(k+1,i+4)):
            if 0<edge<=D:
                flip=(edge in (4,28,73) and r&2) or (edge in (184,229,253) and r&1)
                row.append((other,-hop[edge] if flip else hop[edge]))
        assert sum(abs(v) for _,v in row)<=K*R
        links.append(row)
    assert all((i,w) in links[j] for i,row in enumerate(links) for j,w in row)
    def col(idx):
        term=[0]*n
        term[idx]=scale
        real=term[-4:]
        imag=[0]*4
        for ell in range(1,N+1):
            den=K*ell
            term=[sum(term[j]*w for j,w in row)//den for row in links]
            dest=real if ell%2==0 else imag
            sg=1 if ell%4 in (0,3) else -1
            for i in range(4):dest[i]+=sg*term[n-4+i]
        return [complex_int(x,y) for x,y in zip(real,imag)]
    return [col(i) for i in range(4)]

class complex_int:
    def __init__(self,a,b=0):self.a=a;self.b=b
    def bar(self):return complex_int(self.a,-self.b)
    def __add__(self,y):return complex_int(self.a+y.a,self.b+y.b)
    def __mul__(self,y):return complex_int(self.a*y.a-self.b*y.b,self.a*y.b+self.b*y.a)
    def __neg__(self):return complex_int(-self.a,-self.b)

def det(a,n):
    total=complex_int(0)
    for perm in permutations(range(n)):
        v=complex_int((-1)**sum(perm[j]>perm[k] for k in range(n) for j in range(k)))
        for i,j in enumerate(perm):v=v*a[i][j]
        total=total+v
    assert total.b==0
    return total.a

def main():
    check()
    print('Machin interval, row norms, rounding and Taylor inequalities verified')
    z=endpoint(0)
    w=endpoint(256)
    # (-i)^256=1. Rows in z and w denote input columns.
    L=[[sum((r.bar()*s for r,s in zip(x,y)),complex_int(0)) for y in w] for x in z]
    def signs(num):
        den=10**8
        H=[[complex_int((2*den-4*num)*scale*scale*(i==j))+
            complex_int(-den)*(L[i][j]+L[j][i].bar()) for j in range(4)] for i in range(4)]
        return [(u>0)-(u<0) for u in (det(H,k) for k in range(1,5))]
    lo,hi=99098159,99098161
    a,b=signs(lo),signs(hi)
    print('Leading minor signs at',lo,'/ 100000000',a)
    print('Leading minor signs at',hi,'/ 100000000',b)
    assert a==[1]*4 and b[-1]==-1
    print('Strict outward enclosure including all errors 0.99098158 < worst < 0.99098162')
    print('All inputs including entanglement with spectators. All signs by conjugation.')
if __name__=='__main__':main()
