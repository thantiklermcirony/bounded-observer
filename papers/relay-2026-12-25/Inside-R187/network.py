"""Finite response and packet dimensions for the R186 central phase pair."""
from fractions import Fraction as F
from math import factorial,pi
from cmath import exp

lam=768768
eta=F(1,256)
def B(k):return F(4**(3*k)*factorial(3*k)**2,factorial(6*k+1))
assert lam*eta**2*B(2)==4
assert (1-eta)**3*F('1.006')**2>1
assert (1-eta)**7*F('1.02')**2>1
assert 1/(1+F(22,7)**2/64)>F('0.866')
assert 8*F('1.006')/2<6
assert 8*F('1.006')/4<3

c=F(1)
terms=[]
for j in range(1,17):
    c*=F(3-2*j,2*j)
    if j%2==0:terms.append(-2*lam*c*eta**j*B(j))
def angle(m,n):
    return n*sum(t*F(m,n)**(2*j) for j,t in enumerate(terms,1))
def tail(n):return 2*n*lam*eta**17/(1-eta)
def show(x):
    k=x*10**9//1
    def fmt(t):return str(t//10**9)+'.'+str(t%10**9).zfill(9)
    return '('+fmt(k)+','+fmt(k+1)+')'
x=angle(26,64)-angle(24,64)
assert F('1.5625')<x-tail(64)<x+tail(64)<F('1.56251')
assert F(22,7)/2-F('1.5625')<F('0.009')
assert 1-F('0.009')**2/2>F('0.99995')
print("One receiving bit, 25 senders, 38 balanced. Half-angle",show(x))
print("Remote distance >0.99995. Worst-case causal error before contact >0.499975.")
for n in (4,8,16,32,64,128,256):
    a=n//2
    q=[angle(2*k-n,n) for k in range(n+1)]
    steps=[v-u for u,v in zip(q,q[1:])]
    assert all(r-l-4*tail(n)>0 for l,r in zip(steps,steps[1:]))
    assert max(steps[:a+1])-min(steps[:a+1])+4*tail(n)<6
    print("N",n,"left counts",a+1,"min one-step gap",show(min(r-l for l,r in zip(steps,steps[1:]))))
for n in (64,128,256,512):
    a=n//2
    phases=[exp(1j*float(angle(2*k-n,n))) for k in range(n+1)]
    labels=range(0,n//4+1,8)
    m=len(labels)
    frob=0
    for i in labels:
        for j in labels:
            inner=sum(phases[i+l]*phases[j+l].conjugate() for l in range(a+1))/(a+1)
            if i!=j:assert abs(inner)<=pi/(2*abs(i-j))
            frob+=abs(inner)**2
    assert m/frob>.866
    print("messages",m,"N",n,"Gram success lower estimate %.6f"%(m/frob))
print("PASS")
