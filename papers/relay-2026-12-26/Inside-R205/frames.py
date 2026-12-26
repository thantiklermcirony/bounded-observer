"""Frame tangent spaces in homogeneous coordinates and normalized weight bounds."""
from fractions import Fraction as F
from itertools import product,combinations
def multiply(A,B):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def gen(i,t=()):
    # Column coordinates 0,1,2,3,4 in homogeneous convention.
    S=[[F(a==b) for b in range(5)] for a in range(5)]
    if i:
        S[i][i]=S[0][0]=F(5,4)
        S[0][i]=S[i][0]=F(3,4)
    I=[[x if a==b else -x for a,x in enumerate(r)] for b,r in enumerate(S)]
    if t:
        for a in range(4):
            S[a][4]=F(t[a])
            I[a][4]=-sum(I[a][b]*t[b] for b in range(4))
    assert all(x==(a==b) for a,r in enumerate(multiply(S,I)) for b,x in enumerate(r))
    rot=[(2,3),(3,1),(1,2)]
    for i,j in rot:
        J=[[F(0) for b in range(5)] for a in range(5)]
        J[j][i],J[i][j]=1,-1
        D=multiply(multiply(S,J),I)
        yield tuple(D[b][a] for a,b in rot)+tuple(D[0][j] for j in range(1,4))+tuple(D[j][4] for j in range(4))

def det(A):
    a=[list(row) for row in A];d=1
    for i in range(len(a)):
        for j in range(i,len(a)):
            if a[j][i]:break
        else:return 0
        if i!=j:a[i],a[j]=a[j],a[i];d=-d
        d*=a[i][i]
        for j in range(i+1,len(a)):
            c=a[j][i]/a[i][i]
            a[j]=[x-c*y for x,y in zip(a[j],a[i])]
    return d

units=[tuple(int(a==b) for a in range(4)) for b in range(4)]
rows=list(gen(0))+sum([list(gen(i+1,units[i])) for i in range(3)],[])
which=(0,1,2,4,5,6,8,9,10,11)
d=det([rows[i] for i in which])
assert d==F(243,512)
print("Ten rows",which)
for i in which:print(i,' '.join(map(str,rows[i])))
print('Minor',d,'of a ten-column matrix. Every product of only three rotation groups has dimension at most nine.')
for l in [0,4,16,64,256,1024]:
    z=F(1)
    for j in range(l):z*=F(2*j+3,2*j+6)
    next_z=z*F(2*l+3,2*l+6)
    assert 4*(1-next_z/z)==F(6,l+3)
    # Exact comparison for 8*tau^n/Z_l < 1/1000.
    n=1
    while 8000**2*F(5,9)**n>=z*z:n+=1
    assert 8000**2*F(5,9)**(n-1)>=z*z
    print('l=%4d Z=%.9f mean squared chord=%.9f walk length=%d'%(l,float(z),6/(l+3),n))
print('Walk lengths control only the discrete replacement term at unit coefficient budget.')
