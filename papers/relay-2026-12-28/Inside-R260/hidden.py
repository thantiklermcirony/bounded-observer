"""Two signs per interior dust cell at fixed exterior. NumPy only."""
import math
from itertools import product
import numpy as np
from math import sqrt,pi,asin
L=8.
delta=.25

def slope(n):
    lo,hi=0.,1/60
    for _ in range(72):
        e=(lo+hi)/2
        if e*(1-e*e)*L*n<1:lo=e
        else:hi=e
    return (lo+hi)/2

def cell(e,i,x,sign):
    p=2*pi*x
    F=np.sin(p)/(2*pi)-np.sin(2*p)/(4*pi)
    f=np.cos(p)-np.cos(2*p)
    df=-2*pi*np.sin(p)+4*pi*np.sin(2*p)
    r=10/(1-e*e)+e*L*(i+x+sign*delta*F)
    a=e*(1+sign*delta*f)
    da=e*sign*delta*df/L
    M=.5*r*(1-a*a)
    density=.5*(1-a*a)-r*da
    return r,a,da,M,density

def fall(r,a,da,t):
    # Solve eta + sin eta = 2 t sqrt(1-a^2)/r.
    b=np.sqrt(1-a*a)
    u=2*t*b/r
    th=u/2
    for _ in range(14):
        th=th-(th+np.sin(th)-u)/(1+np.cos(th))
    th_s=-u*(a/r+a*da/(1-a*a))/(1+np.cos(th))
    R=r*np.cos(th/2)**2
    R_s=a*np.cos(th/2)**2-r*np.sin(th)*th_s/2
    R_t=-b*np.tan(th/2)
    assert np.max(abs(R_t**2-(1-a*a)*(r/R-1)))<1.e-10
    assert np.min(R_s)>0
    return R,R_s

def test(n):
    e=slope(n)
    assert abs(e*(1-e*e)*L*n-1)<1.e-14 and 0<e<1/60
    R1=11/(1-e*e)
    horizon_time=R1*(asin(e)/sqrt(1-e*e)+e)
    assert horizon_time<.5
    assert abs(fall(np.array([R1]),np.array([e]),np.array([0.]),horizon_time)[0][0]-11)<1.e-11
    mu=L/2*(1-(1-delta*delta)*e*e)
    gap=e*L*delta/pi
    assert R1**2-100<5/24*(n*L)**2
    x,wt=np.polynomial.legendre.leggauss(48)
    x=(x+1)/2
    S=[0,1,n//2,n-1]
    for i in S:
        for sign in (-1,1):
            r,a,da,M,den=cell(e,i,x,sign)
            assert np.min(den)>.37 and np.min(1+r*da/(1-a*a))>.8
            assert abs(L/2*(wt@den)-mu)<1.e-11
            assert abs(L**2/2*(wt@(x*den))-mu*L/2)<1.e-10
            assert abs(L/2*(wt@(a*den))-.5/n)<1.e-12
            assert abs(cell(e,i,0,sign)[3]-(5+i/(2*n)))<1e-12
            assert abs(cell(e,i,1,sign)[3]-(5+(i+1)/(2*n)))<1e-12
            for t in [0.,horizon_time,1.,8.,15.]:
                _,Rs=fall(r,a,da,t)
                if t<=horizon_time:assert max(a/Rs)<2.
        assert abs(cell(e,i,.25,1)[0]-cell(e,i,.25,-1)[0]-gap)<1.e-12
        mid=[cell(e,i,.5,d) for d in (-1,1)]
        assert abs(mid[0][0]-mid[1][0])<1e-12
        assert abs(2*(mid[1][4]-mid[0][4])-2*e**2)<1e-13
    # An outgoing ray starting just on the backwards horizon at the
    # outer surface stays in the common last cell. Integrate backwards.
    def flow(t,y):
        r,a,da,_,_=cell(e,n-1,y/L,1)
        return a/fall(r,a,da,t)[1]
    def depth(k):
        t=horizon_time
        h=-t/k
        y=L
        for _ in range(k):
            k1=flow(t,y)
            k2=flow(t+h/2,y+h*k1/2)
            k3=flow(t+h/2,y+h*k2/2)
            k4=flow(t+h,y+h*k3)
            y+=h*(k1+2*k2+2*k3+k4)/6
            t+=h
        return L-y
    d1,d2=depth(32),depth(64)
    assert abs(d1-d2)<1e-9 and d2<2*horizon_time
    print("%4d  %.10f  %.7f  %.8f  %.9f  %.9f"%(n,e,mu,horizon_time,d2,gap))
    if n<=12:
        seen=set()
        for word in product((-1,1),repeat=n-1):
            decoded=[]
            for i,b in enumerate(word):
                v=cell(e,i,.25,b)[0]
                ref=cell(e,i,.25,0)[0]
                decoded.append(1 if v>ref else -1)
            assert tuple(decoded)==word
            # Local Ricci reading at the marked midpoint, scaled by r_mid^2.
            vals=[2*cell(e,i,.5,b)[4] for i,b in enumerate(word)]
            assert tuple(1 if a>1-1.25*e*e else -1 for a in vals)==word
            seen.add(tuple(decoded))
        assert len(seen)==2**(n-1)
        print("  All",len(seen),"words decoded by radius and by midpoint density. Common last cell fixed.")
if __name__=='__main__':
    print("Cells  base slope  rest/cell  time to crossing  initial null depth  full radius gap")
    for n in (8,12,32,128,1024,4096):test(n)
    print("Quadrature and collapse checks on both signs of four cells per size.")
    print("Exterior mass 5.5, inner mass 5, room difference divided by pi = 21.")
    print("The decoding uses ideal local data. No joint exterior decoding or quantum rank is asserted.")
