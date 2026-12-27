"""Finite instrument costs with retained classical branch labels."""
from fractions import Fraction as F
from itertools import product
from math import prod
import numpy as np
from scipy.optimize import linprog
from gentle import J, orbit

def gauge(menu):
    # Minimize sum of setting caps for an exact decomposition of the
    # identity Choi matrix. Each outcome has one real coefficient.
    n=sum(len(s) for s in menu)
    b=len(menu)
    m=int(round(np.sqrt(len(menu[0][0]))))
    target=J([np.eye(m)])
    def real(A):
        return np.r_[A.real.flatten(),A.imag.flatten()]
    A=np.array([real(X) for s in menu for X in s]).T
    cap=np.zeros((n,b))
    k=0
    for j,s in enumerate(menu):
        cap[k:k+len(s),j]=1
        k+=len(s)
    fit=linprog(np.r_[np.zeros(n),np.ones(b)],
        A_ub=np.vstack([np.c_[np.eye(n),-cap],np.c_[-np.eye(n),-cap]]),
        b_ub=np.zeros(2*n),A_eq=np.c_[A,np.zeros((len(A),b))],b_eq=real(target),
        bounds=[(None,None)]*n+[(0,None)]*b,method='highs')
    if fit.status==2:return None
    assert fit.success and np.max(np.abs(A@fit.x[:n]-real(target)))<1.e-9
    return fit.fun

def sharp(m,r):
    s=np.eye(m)
    menu=[]
    for j in range(m):
        P=np.diag(np.roll(np.arange(m)<r,j).astype(float))
        menu.append([J([P]),J([s-P])])
    return menu

def weak(a,group):
    return [[J([U.conj().T@np.diag(np.sqrt(p))@U]) for p in ([a,1-a],[1-a,a])] for U in group]

if __name__=='__main__':
    for m in range(2,8):
        for r in range(1,m//2+1):
            c=gauge(sharp(m,r))
            if 2*r==m:assert c is None
            else:assert abs(c-m/(m-2*r))<1.e-9
    group=orbit()
    a,b=weak(.2,group),weak(.1,group)
    assert gauge(a) is None and gauge(b) is None
    for menu in (a+b,[a[0],b[0]]):
        assert abs(gauge(menu)-3)<1.e-8
    print("12 cyclic schedules passed. A single strength fails even with 24 orientations.")
    print("Two strengths give cost three, with or without changes of basis in this example.")
    # Diagonal positive Kraus operators leave the diagonal entries unchanged
    # after summing the flags. Their off-diagonal multipliers are 4/5 and 3/5.
    assert 2*F(4,5)-F(3,5)==1
    for depth in range(1,9):
        eta=F(1,3)**depth
        x=F(3,17)**depth
        for settings in product((F(9,10),F(4,5)),repeat=depth):
            assert abs(prod(3*t-17*(1-t) for t in settings))==1
            assert abs(x*prod((3*t-17*(1-t))/3 for t in settings))==eta*x
        assert x*(F(17,3)**depth)==1
    print("Exact upper and dual coefficients checked for two strengths through depth eight.")
