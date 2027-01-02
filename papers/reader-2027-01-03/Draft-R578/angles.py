"""Independent measurement-design audit. No hardware or network."""
import numpy as np
from math import comb
from fractions import Fraction as F
from decimal import Decimal, getcontext
getcontext().prec=70
null=F(21,250)
K=Decimal
peak=(3+2*K(2).sqrt())/8
def bin_tail(n,k,p):
    return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k,n+1))
def cutoff(n):
    return next(k for k in range(n+2) if bin_tail(n,k,null)<=F(1,100))
def randomized(n,k):
    a=bin_tail(n,k,null)
    b=bin_tail(n,k-1,null)-a
    q=(F(1,100)-a)/b
    hit=bin_tail(n,k,peak)
    return hit+K(q.numerator)/K(q.denominator)*(bin_tail(n,k-1,peak)-hit)
for n in range(1,40):
    k=cutoff(n)
    if randomized(n,k)>=K('.99'):
        print("First size with power >=99% allowing boundary randomization:",n)
        break
for n in range(1,40):
    k=cutoff(n)
    if bin_tail(n,k,peak)>=K('.99'):
        print("First fixed unrandomized upper tail with power >=99%: n =",n,"k =",k)
        print("P(false) <= %.10f  P(catch) >= %.10f"%(bin_tail(n,k,null),bin_tail(n,k,peak)))
        print("Previous size, best randomized power %.10f"%randomized(n-1,cutoff(n-1)))
        print("Gate calibration: minimum conditional p for this power",end=" ")
        low,high=K(0),K(1)
        for _ in range(90):
            mid=(low+high)/2
            if bin_tail(n,k,mid)<K('.99'):low=mid
            else:high=mid
        print("%.10f"%high)
        break
# Exact threshold for the 40-alternative sequential likelihood ratio.
# q_j = (4056 + 886 j)/39000, p0 = 3276/39000.
Q=[4056+886*j for j in range(40)]
def cross(t,k):
    return sum(p**k*(39000-p)**(t-k) for p in Q)>=4000*3276**k*35724**(t-k)
threshold=[0]
for t in range(1,101):
    lo=-1
    hi=t+1
    while hi>lo+1:
        k=(lo+hi)//2
        if cross(t,k):hi=k
        else:lo=k
    threshold.append(hi)
def dp(p):
    cur=np.array([1.])
    mean=0
    for t in range(1,101):
        mean+=sum(cur)
        new=np.zeros(t+1)
        new[:-1]+=(1-p)*cur
        new[1:]+=p*cur
        new[threshold[t]:]=0
        cur=new
    return mean,sum(cur)
print("Worst null by 100, conditional hit cap .084: %.9f"%(1-dp(.084)[1]))
print("N  uniform-p    uniform-catch   mix-p       capped-mean   miss@100")
def profile(n):
    y=np.arange(512)*2*np.pi/512
    X=np.array([[0.,1.],[1.,0.]])
    Y=np.array([[0.,-1j],[1j,0.]])
    def unitary(A):return np.cos(4*y)[:,None,None]*np.eye(2)+1j*np.sin(4*y)[:,None,None]*A
    rot=unitary(X)
    a=np.pi/2**(n-1)
    D=rot@unitary(-np.cos(a)*X-np.sin(a)*Y)
    for i in range(1,n):D=rot@D@rot.conj().transpose(0,2,1)@D.conj().transpose(0,2,1)
    p=np.abs(.5*(1-np.trace(D,axis1=1,axis2=2)/2)*np.sin(y)**2)**2
    assert 2*8*(2**n-1)+4<512
    assert abs(p[np.array([3,5,11,13])*32]-float(peak)).max()<1e-11
    return p.mean()
for n in range(1,4):
    p=profile(n)
    q=.5*(p+float(peak))
    m,miss=dp(q)
    assert miss>0 and miss<.001
    print("%d  %.9f  %.9f     %.9f  %.6f     %.9g"%(n,p,1-dp(p)[1],q,m,miss))
def zero(t):
    den=(1-.084)**t
    return 1/den,(1+np.mean((1-np.linspace(1e-6,.083,30))**t))/(2*den)
print("zero-hit point and mixed evidence at 53: %.6f %.6f"%zero(53))
print("first zero-hit crossing, point and mixed:",*[next(n for n in range(100) if zero(n)[j]>=100) for j in range(2)])
# Paired sign control with a cap on total rounds.
for n in range(7,40):
    if bin_tail(n,7,peak)>=K(".99"):
        print("first seven discordant pairs, max pairs",n,"null upper",1/128,"ideal catch %.10f"%bin_tail(n,7,peak))
        break
# Big discrepancy missed at every odd-eighth calibration.
y=7*np.pi/16
assert np.isclose(np.cos(16*y),-1)
print("Extra-range example at 7pi/16: %.10f"%np.sin(y)**4)
