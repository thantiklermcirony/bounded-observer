"""Assemble finite overlapping reaction tables, then reconstruct from anchors.
No gain, inertia, speed, or dispersion is used in the row generation.
"""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Rank'))
from check import profiles
from itertools import product

def cell(i,low):
    x,y,z,w,a,c,b=(k+str(n) for k,n in (
        ('x',i),('y',i),('x',i+1),('y',i+1),('a',i),('a',i+1),('b',i)))
    if low:return [(b,x,w),(a,b,w),(c,b,x)]
    return [(b,z,y),(b,a,x),(b,c,w)]

def recover(t,i,r,l):
    (a,b),(c,d)=t['x'+str(i)],t['y'+str(i)]
    h=(d*r-b*l)/(a*d-b*c)
    k=(a*l-c*r)/(a*d-b*c)
    return {s:u*h+v*k for s,(u,v) in t.items()}

def run(choices):
    n=len(choices)
    rows=[('a'+str(i),'x'+str(i),'y'+str(i)) for i in range(n+1)]
    for i,low in enumerate(choices):rows+=cell(i,low)
    states=sorted(set(sum(rows,())))
    v,k=profiles(states,rows)
    assert len(states)==4*n+3 and len(rows)==4*n+1 and k==2
    m=[]
    for i in range(n+1):
        energy=recover(v,i,F(i+1),F(i+1))
        momentum=recover(v,i,F(i+1),F(-i-1))
        assert min(energy.values())>0
        E=[energy['a'+str(j)] for j in range(n+1)]
        P=[momentum['a'+str(j)] for j in range(n+1)]
        m.append([e/E[i] for e in E])
        assert all(e**2-p**2==E[i]**2 for e,p in zip(E,P))
        for j,low in enumerate(choices):
            b='b'+str(j)
            assert energy[b]**2-momentum[b]**2==E[i]**2*(F(1,2) if low else 2)
            assert 4*E[j+1]==5*E[j]+3*P[j] and 4*P[j+1]==3*E[j]+5*P[j]
    for i,j in product(range(n+1),repeat=2):
        assert m[i][j]==m[j][i]
        if i>=1 and j==i+1:
            assert 2*(m[i-1][j]-1)==9*(m[i][j]-1)
    return m

for n in range(1,7):
    results=[run(choice) for choice in product((0,1),repeat=n)]
    assert all(a==results[0] for a in results)
    print(n,'connections,',len(results),'patterns. Dimension two, identical ratios.')
print('Rows are different readers. Entries in each reader rest units.')
for row in run([0,1,0,1]):print(*row)
# Each of the five reactions of the upper cell is essential.
rows=['Axy','Czw','Bzy','BAx','BCw']
for i in range(5):
    assert profiles('xyzwACB',rows[:i]+rows[i+1:])[1]==3
print('Remove any one upper reaction: dimension three.')
hidden=dict(x=2,y=2,z=5,w=1,A=4,C=6,B=7,S=1)
off=rows.copy()
off[3]='BAxS'
assert all(hidden[p]==sum(hidden[i] for i in terms) for p,*terms in off)
assert profiles('xyzwACBS',off)[1]==3
print('Hidden extra input on BAx, z/x =',F(hidden['z'],hidden['x']),'C/A =',F(hidden['C'],hidden['A']))
# Tight residual identities on arbitrary charges. r7 and r8 are held out.
def residual(e):
    a,c,z,y,b,u,x,w=e
    return a-x-y,c-z-w,b-z-y,b-a-x,b-c-w,u-x-w,a-u-w,c-u-x
for i in range(8):
    r,s,t,g,h,m,j,k=residual([int(l==i) for l in range(8)])
    assert j==r+s+h-t-m and k==r+s+g-t-m and j-k==h-g
print('Two held-out linear identities verified on a basis.')
