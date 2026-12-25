"""Balanced exchange with deterministic copies. No physical observations."""
from fractions import Fraction as Q
from itertools import product
from math import exp, log, sqrt
if not __debug__:raise RuntimeError('Assertions required')
def h(x):
    return Q(1,2)+x/(2*(4+abs(x)))
def sign(x):return (x>0)-(x<0)
def exchange(B,f,incoming,outgoing):
    assert len(incoming)==len(outgoing)
    A=sum(f(i)+B-f(j) for i,j in zip(incoming,outgoing))
    C=sum(f(j)+B-f(i) for i,j in zip(incoming,outgoing))
    assert A+C==2*B*len(incoming)
    return A-len(incoming)*B
n=0
for a,l,g,b in product([20,50,1000],range(-8,9),[1,2,5],range(11)):
    z=Q(b*g,35)
    f=lambda j:a+l*j+g*j*j+z*(j%2)
    B=2000
    assert all(0<=f(j)<=B for j in range(-2,3))
    x=exchange(B,f,[-1]*7,[-2]*2+[0]*5)
    y=exchange(B,f,[2]*2+[0]*5,[1]*7)
    assert x-y==14*z-2*g
    assert sign(h(x)-h(y))==sign(z-Q(g,7))
    assert exchange(B,f,[-1,1],[0]*2)-exchange(B,f,[0,2],[1]*2)==4*z
    p=exchange(B,f,[-2,0,0,0],[-1]*4)
    q=exchange(B,f,[1]*4,[0,0,0,2])
    assert p-q==f(-2)-4*f(-1)+6*f(0)-4*f(1)+f(2)
    n+=1
print("Two, four and seven pairs per box, exact tests",n)
# q<0 and 5q+o>0 imply |q| < 2m/5. This enumeration contains all possible flips.
for m in range(1,8):
    hits=[(q,o) for q in range(-2*m,0) for o in range(-2*m,2*m+1)
          if q%2==0 and q%4==o%4 and 5*q+o>0]
    assert hits==([] if m<7 else [(-2,14)])
    print("Width",m,"permitted reversing residues",hits)
s=Q(1,4)
assert (1-(1-Q(4,7)*s)**2)-s==Q(3,196)
for z in [Q(0),Q(1,5)]:
    x=-1+7*z
    y=1-7*z
    print("Odd bonus",z,"charges added, short and wide",1+z,Q(8,7),
          "clicks L,R,gap",h(x),h(y),h(x)-h(y))
    assert h(x)-h(y)==(Q(-1,5) if not z else Q(1,11))
assert Q(8,81)*16-Q(8,9)==Q(56,81)
error=2*exp(-8192*(1/11-.02)**2/2)
assert error<2.4e-9
print('Wrong order bound for specified synthetic responses',format(error,'.6g'))
print('Call threshold at alpha=0.01, drift 0.01, n=8192',format(2*(.01+sqrt(log(400)/16384)),'.7f'))
print('A different response in each arm hides either hypothesis.')
