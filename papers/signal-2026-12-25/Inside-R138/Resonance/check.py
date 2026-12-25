"""Solve the collision and spectral equations without eigenvector assignments."""
from fractions import Fraction as Q
from itertools import product
from math import sqrt

def inverse(A):
    n=len(A)
    M=[[Q(x) for x in row]+[Q(i==j) for j in range(n)] for i,row in enumerate(A)]
    for i in range(n):
        j=next(j for j in range(i,n) if M[j][i])
        M[j],M[i]=M[i],M[j]
        a=M[i][i]
        M[i]=[x/a for x in M[i]]
        for j in range(n):
            if j==i:continue
            M[j]=[x-M[j][i]*y for x,y in zip(M[j],M[i])]
    return [row[n:] for row in M]

def dot(v,w):return sum(a*b for a,b in zip(v,w))
def solve(A,b):return [dot(v,b) for v in inverse(A)]

tags='r0 l0 r1 l1 r2 l2 a0 a1 a2 h0 h1'.split()
# Each triple is parent and the two daughters.
rows=[('a'+str(i),'r'+str(i),'l'+str(i)) for i in range(3)]
for j in range(2):
    i,k=str(j),str(j+1)
    rows.extend([('h'+i,'r'+k,'l'+i),('h'+i,'a'+i,'r'+i),('h'+i,'a'+k,'l'+k)])
I=[[int(p==s)-int(u==s)-int(v==s) for s in tags] for p,u,v in rows]
I.extend([[int(t==s) for s in tags] for t in tags[:2]])
W,K=[dict(zip(tags,solve(I,[0]*9+[1,t]))) for t in (1,-1)]
sites={s:(W[s]**2-K[s]**2,K[s]**2) for s in tags}
print('state, frequency, wave number, frequency squared less wave number squared')
for s in tags:print(s,W[s],K[s],sites[s][0])
# Monic cubic. Order a,b,c,d,e,f,g,h,i. Two checks set aside.
def coeff(s,y):
    return [s*s,y*s*s,s,y*s,y*y*s,Q(1),y,y*y,y**3]
use='r0 r1 r2 l1 a0 a1 a2 h0 h1'.split()
A=[coeff(*sites[k]) for k in use]
b=[-sites[k][0]**3 for k in use]
C=solve(A,b)
assert C==[-12,0,32,0,0,0,0,0,0]
print('Cubic coefficients',*C)
def D(s,y):return s**3+dot(C,coeff(s,y))
assert all(D(*sites[t])==0 for t in tags)
print('Extra included observations l0 and l2 pass. One has a repeated squared momentum.')
for g in (Q(1,5),Q(7,3),Q(8),Q(1,100)):
    u,v=g+1/g,g-1/g
    assert D(u*u-v*v,v*v)==0 and D(Q(8),v*v)==0
# A single tile leaves the speed of h arbitrary within positivity limits.
D1=lambda s,y:s*(s-4)*(s-7-y)
assert all(D1(*sites[k])==0 for k in 'r0 l0 r1 l1 a0 a1 h0'.split())
assert D1(*sites['h1'])!=0
print('One-tile alternative h1 squared-frequency error',7+2*K['h1']**2-W['h1']**2)
# A hidden fourth branch can mimic the measured h0,h1 with two
# different slopes. The pair have the same target defect at just one y each.
def D4(s,y):return s*(s-4)*(s-7-y)*(s-Q(15,8)-y/2)
assert all(D4(*sites[t])==0 for t in tags)
next_y=(Q(8)-Q(1,4))**2
assert D4(Q(8),next_y)!=0
print('A fourth branch can fake both h samples. Test a third h at k=31/4.')
# Extra high-spatial-derivative alternative on a alone with fixed species identification.
def bend(y):return y*(y-Q(9,4))*(y-Q(225,16))
assert all(bend(sites['a'+str(j)][1])==0 for j in range(3))
print('Higher spatial derivatives: next a squared frequency shift',bend((8-Q(1,8))**2)/1000)
# Sharp calibration of coefficient bounds for independently bounded determinant residuals.
U=inverse(A)
B,E=[sum(map(abs,U[j])) for j in [1,4]]
for u,limit in [(U[1],B),(U[4],E)]:
    assert max(dot(u,s) for s in product((-1,1),repeat=9))==limit
print('b and e absolute row sums',B,E)
for d in [Q(1,10000),Q(1,1000000)]:
    print('residual %g implies Frobenius deviation at most %.8f'%(d,sqrt((B*d)**2+2*E*d)))
# Unseen off-diagonal mixing of the first two fields is second order in the determinant.
def err(theta,s,y):
    return -theta*theta*y*y*(s-8)
u=Q(1,1000)
r=max(abs(err(u,*sites[j])) for j in use)
assert max(abs(err(u/2,*sites[j])) for j in use)==r/4
print('Max determinant residual for mixing 1/1000 and 1/2000:',r,r/4)
