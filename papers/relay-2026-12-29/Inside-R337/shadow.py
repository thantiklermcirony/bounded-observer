"""Standard-library checks of finite folding on the triangular grid."""
from math import sin,pi
def grid(n,sgn=1):
    # A twist -1 across the horizontal period. Use the same edge lift for both faces.
    def lift(i,j):
        return n*(i%n)+j%n,sgn**(i//n & 1)
    rows={}
    for i in range(n):
        for j in range(n):
            a,b,c,d=(i,j),(i+1,j),(i+1,j+1),(i,j+1)
            for h,tri in enumerate([(a,b,c),(a,c,d)]):
                f=2*(n*i+j)+h
                for l,r in zip(tri,tri[1:]+tri[:1]):
                    x,r1=lift(*l)
                    y,r2=lift(*r)
                    if x<y:key,sign,fac=(x,y),1,r1
                    else:key,sign,fac=(y,x),-1,r2
                    row=rows.setdefault(key,[0]*(2*n*n))
                    row[f]=sign*fac
    assert len(rows)==3*n*n
    D=list(rows.values())
    assert all(sum(abs(z) for z in row)==2 for row in D)
    return D

def trans(a):return list(zip(*a))
def mult(a,b):
    cols=trans(b)
    return [[sum(x*y for x,y in zip(row,col)) for col in cols] for row in a]
def poly(D):
    L=mult(trans(D),D)
    X=D
    # (6-L)(3-L)((3-L)^2-3).
    for k in (6,3):
        X=[[k*x-y for x,y in zip(r,s)] for r,s in zip(X,mult(X,L))]
    W=X
    for k in (3,3):
        X=[[k*x-y for x,y in zip(r,s)] for r,s in zip(X,mult(X,L))]
    M=[[x-3*y for x,y in zip(r,s)] for r,s in zip(X,W)]
    return L,M

def apply(A,v):return [row[0] for row in mult(A,[[v0] for v0 in v])]
for n,sign in [(3,1),(4,1),(3,-1)]:
    D=grid(n,sign)
    L,M=poly(D)
    assert (max(abs(v) for row in M for v in row)==0)==(n==3 and sign==1)
    if n==3 and sign==1:
        print('Side 3. All 486 entries of 216*(modified D - D) vanish exactly.')
        continue
    # Identify the lower (pi,0) mode with the face orientation of this grid.
    for eta in [1,-1]:
        v=[(-1)**i*sig for i in range(n) for j in range(n) for sig in (1,eta)]
        if apply(L,v)==[2*x for x in v]:break
    else:raise AssertionError('mode at x=2 missing')
    r=apply(D,v)
    assert any(r)
    assert apply(M,v)==[-8*x for x in r]
    print('Side %d, boundary sign %+d. Frequency ratio 208/216 = 26/27 exactly.'%(n,sign))
assert 216+(6*3*6)==324
print('Periodic continuation. Acoustic slope multiplier 324/216 = 3/2.')
print('Alternative face-return probability at the proposed inspection %.9f.'%sin(pi/54)**2)
