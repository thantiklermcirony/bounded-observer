"""Truncated jets over rationals. Second argument derivative, third argument second derivative."""
from fractions import Fraction as Q
from itertools import permutations, product
class Jet:
    def __init__(self,x,u=0,h=0):
        self.x,self.u,self.h=map(Q,(x,u,h))
    def __add__(self,s):
        s=j(s)
        return Jet(self.x+s.x,self.u+s.u,self.h+s.h)
    __radd__=__add__
    def __neg__(self):
        return Jet(-self.x,-self.u,-self.h)
    def __sub__(self,s):
        return self+(-s)
    def __rsub__(self,s):
        return s+(-self)
    def __mul__(self,s):
        s=j(s)
        return Jet(self.x*s.x,self.u*s.x+self.x*s.u,self.x*s.h+2*self.u*s.u+self.h*s.x)
    __rmul__=__mul__
    def __pow__(self,e):
        if not e:return Jet(1)
        if e==1:return self
        return Jet(self.x**e,e*self.x**(e-1)*self.u,
                   e*(self.x**(e-1)*self.h+(e-1)*self.x**(e-2)*self.u**2))
    def __truediv__(self,s):
        return self*j(s)**(-1)
    def __rtruediv__(self,s):
        return s*self**(-1)
def j(s):
    return s if isinstance(s,Jet) else Jet(s)
def det(M):
    y=0
    for perm in permutations(range(len(M))):
        t=1
        for i,k in enumerate(perm):
            t*=M[i][k]*(-1)**sum(j>k for j in perm[:i])
        y+=t
    return y

def calc(b0,D,F,*steps):
    A=[[Jet(b0*int(k==i),steps.count((i,k))) for k in range(4)] for i in range(4)]
    B=[[sum(v[k]*w[k]*(1 if k>0 else -1) for k in range(4)) for v in A[1:]] for w in A[1:]]
    detB=det(B)
    assert detB.x==b0**6
    e=detB/b0**6-1
    b=b0*(1+e/6-5*e**2/72)
    y=det(A)/b**3
    space=sum(A[0][k]**2 for k in range(1,4))-A[0][0]**2+y**2
    dev=sum(t**2 for row in B for t in row)-sum(B[i][i] for i in range(3))**2/3
    W=D*b**3+Q(4,3)*F*b**4
    K=W/b**2
    T=K*Q(5,12)-F*b**2/3
    return -D*b**3-F*b**4+K/2*(y-b)**2-K/4*space-T*dev/(4*b**2)

n=0
for b,D,F in product([Q(1,10),Q(1),Q(7,4)], [0,1,8], [0,1,9]):
    if not D+F: continue
    W=D*b**3+Q(4,3)*F*b**4
    K=W/b**2
    def fn(*args):return calc(b,D,F,*args)
    def mix(a,c):return (fn(a,c).h-fn(a).h-fn(c).h)/2
    assert fn((0,0)).u==0
    assert fn((1,1)).u==-W/b
    assert fn((0,0)).h==K and fn((1,0)).h==K/2
    assert -fn((0,1)).h==K/2 and -fn((1,1)).h==4*K/9
    assert mix((0,0),(1,1))+mix((0,1),(1,0))==K/6
    T=-fn((1,2)).h
    ca=4*F*b**4/(9*W)
    assert T==K*(Q(5,12)-3*ca/4)
    assert Q(1,3)<=2*T/K<=Q(5,6)
    assert ca+4*T/(3*K)==Q(5,9)
    n+=1
print(n,'exact covariant density Hessians. K:G:R:L:M = 1:1/2:1/2:4/9:1/6')
print('Speed^2 transverse within [1/3,5/6]. Elastic combination 5/9')
for s in [Q(1),Q(4,9)]:
    assert (s-Q(1,2))*(s-Q(8,9))==s/18
assert (1-Q(8,9))/(1-Q(4,9))==Q(1,5)
print('Longitudinal speeds 1 and 2/3. Clock residues 1/5 and 4/5.')

# A separate unit-curvature background witness with no positive b^2 term.
import runpy
from pathlib import Path
sky=runpy.run_path(str(Path(__file__).parents[1]/'Sky'/'check.py'))
A=Q('.00080692')
C=Q('.00034151')
r=Q('.001')
assert A+C-r*r>Q(1,1000) and 3*C>2*r*r and 4*r*r*Q('3.33')**2<6*A
def at(i):
    n=4096
    step=sky['Z'][i]/n
    low=high=Q(0)
    for k in range(n+1):
        y=1+k*step
        l,h=sky['sqrt_box'](1/(A-r*r*y*y+C*y**3))
        t=1 if k in (0,n) else 2
        low+=t*l
        high+=t*h
    err=320*sky['Z'][i]**3/(12*n*n)
    a,b=sky['transverse_box'](step*low/2-err,step*high/2+err,r)
    return l,h,a,b
boxes=[None]*13
l,h,p,q=at(0)
boxes[0]=sky['cube_box'](sky['Z'][0]*l*p*p)[0],sky['cube_box'](sky['Z'][0]*h*q*q)[1]
for i,jj in zip(sky['H'],sky['M']):
    l,h,p,q=at(i)
    boxes[i],boxes[jj]=(l,h),(p,q)
score=sky['correlated_upper'](boxes)
assert score<Q('10.297')
print('Dust-shaped density with closed curvature. Conditional 13-row score <=',sky['fmt'](score,upper=True))
