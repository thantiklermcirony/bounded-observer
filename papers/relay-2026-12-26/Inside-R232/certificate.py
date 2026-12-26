"""Exact outer boxes for the four gate theorem. Python standard library."""
from fractions import Fraction as F
from math import isqrt
from itertools import product
marks=(1,10,100,2000)
D=576
delta=F(1,32)
Y=lambda x:x*(1+x/D)
def bounds(x):
    return x*(1-delta), x*(1+delta)
def fourth(x,upper=False):
    scale=10000
    n=isqrt(isqrt(int(x*scale**4)))
    assert F(n,scale)**4<=x<F(n+1,scale)**4
    return F(n+int(upper),scale)
def box(x):
    l,r=bounds(x)
    zm=fourth(Y(l)**3/(1+delta)**6)
    zp=fourth(Y(r)**3/(1-delta)**6,True)
    fm=fourth(F(4,3)**4/r)
    fp=fourth(F(4,3)**4/l,True)
    return l,r,zm,zp,fm,fp
boxes=list(map(box,marks))
def residuals(rows=boxes):
    a,b,c,d=rows
    addmax=lambda t:t[3]+t[5]
    addmin=lambda t:t[2]+t[4]
    submax=lambda t:t[3]-t[4]
    submin=lambda t:t[2]-t[5]
    assert addmax(a)<addmax(c) and submin(b)<submin(d)
    assert all(i[0]<i[1]<j[0] for i,j in zip(rows,rows[1:]))
    p=(b[1]-a[0])/(c[0]-a[0])
    q=(c[0]-b[1])/(d[1]-b[1])
    low=addmin(b)-(1-p)*addmax(a)-p*addmax(c)
    high=(1-q)*submin(b)+q*submin(d)-submax(c)
    return p,q,low,high
def check():
    L=bounds(marks[0])[0]
    R=bounds(marks[-1])[1]
    assert R**2 < (256*F(2,3))**3
    assert (F(1,256)/F(1,250))**3 < L
    assert (6*800)**3*R < 256**6
    assert F(9,10)-1/(12*L)-F(1,250)-F(1,800)>F(4,5)
    for b in (F(1,40),F(1)):
        assert (1+8*b)**5 < (90*b*F(5,12))**4*4
    assert F(5,12)*F(2,31)**2/8 < F(1,20)*L
    assert F(2,25)**3>F(3,20)**4 and F(1,25)**3<F(1,10)**4
    print("marks; x-, x+, z-, z+, f-, f+ (outward rational boxes)")
    for m,row in zip(marks,boxes):
        print(m,*row)
    p,q,low,high=residuals()
    assert low>F(2,25) and high>F(9,5)
    print("low upper weight, high lower weight:",p,q)
    print("strict chord violations >=",low,high)
    print("decimal approximations",f"{float(low):.8f}",f"{float(high):.8f}")
    for selection in product(*[list(product(t[:2],t[2:4],t[4:])) for t in boxes]):
        for i,sgn,limit in ((0,1,low),(1,-1,high)):
            (x,u,a),(y,v,b),(z,w,c)=selection[i:i+3]
            t=(y-x)/(z-x)
            assert sgn*(v+sgn*b-(1-t)*(u+sgn*a)-t*(w+sgn*c))>=limit
    print("4096 vertex checks passed for both triples.")
if __name__=="__main__":check()
