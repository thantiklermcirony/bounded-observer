"""Finite return derivatives by integer arithmetic. Synthetic models only."""
from fractions import Fraction as F
from itertools import product
from math import comb

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def step(v,h,branch="base"):
    # h=(rest,p1,p2,p3). Indices 0..15 are subsets, 16 the extra state.
    w=[0]*17
    for j in range(16):
        for k,c in enumerate(h):
            sign=(-1)**((j%2**k).bit_count())
            w[j^2**k]+=sign*c*v[j]
    if branch=="edge":
        w[16]+=h[0]*v[15]
        w[15]+=h[0]*v[16]
    if branch=="shift":
        w[15]+=h[0]*v[15]
    return w

def prepare(n,branch="base"):
    # Unnormalized. Each pulse is a quarter-period of the reference doublet.
    v=[1]+[0]*16
    for i in range(n):
        v=step(v,[int(j==0 or j==i) for j in range(4)],branch)
    return v

def moments(v,direction,r,branch):
    # integer r corresponds to physical radius r/6
    h=[6]+[r*q for q in direction]
    w=v
    one=[]
    for _ in range(7):
        one.append(dot(v,w))
        w=step(w,h,branch)
    def gap(k):
        return F(sum((-1)**j*comb(k,j)*one[j]*one[k-j] for j in range(k+1)),
                 one[0]**2*6**k)
    return [gap(k) for k in (2,4,6)]

def mul(a,b):
    t=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            t[i+j]+=x*y
    return t

def lagrange(i):
    f=[1]
    for j in range(7):
        if j!=i:f=mul(f,[F(-j,i-j),F(6,i-j)])
    return f
basis=[lagrange(i) for i in range(7)]

def columns(v,n,branch):
    values=[moments(v,n,r,branch) for r in range(7)]
    pol=[[sum(q*b[k] for q,b in zip(column,basis)) for k in range(7)]
         for column in zip(*values)]
    assert [sum(t*F(-5,6)**i for i,t in enumerate(p)) for p in pol]==moments(v,n,-5,branch)
    return pol

def test(v,n,branch):
    f,g,h=columns(v,n,branch)
    a,b,c=f[2],g[4],h[6]
    assert a>0 and a*c==b*b and b>0
    l=b/a
    q0=h[4]-2*l*g[2]+l*l*f[0]
    q1=-2*g[3]+2*l*f[1]
    q2=a
    return l/4,-q1/(2*q2),q0-q1*q1/(4*q2)

def main():
    axes=[(1,0,0),(0,1,0),(0,0,1)]
    rays=axes+[tuple(a+s*b for a,b in zip(axes[i],axes[j]))
               for i in range(3) for j in range(i+1,3) for s in (1,-1)]
    for n in range(4):
        v=prepare(n)
        assert v==prepare(n,'edge')==prepare(n,'shift')
        for k in range(min(n,3)+1):
            assert all(not x or j.bit_count()<=k for j,x in enumerate(prepare(k)))
    for n in range(3):
        for ray,r in product(rays,range(7)):
            basic=moments(prepare(n),ray,r,"base")
            for tag in ("shift","edge"):
                assert basic==moments(prepare(n),ray,r,tag)
    print("All three models agree at depths 0,1,2 on 189 direction-radius checks.")
    v=prepare(3)
    print("Depth 3, support",[(j,x) for j,x in enumerate(v) if x],"norm squared",dot(v,v))
    print("Direction      g       minimum P: reference / shifted / attached")
    for ray in rays:
        values=[test(v,ray,branch) for branch in ['base','shift','edge']]
        assert all(g==dot(ray,ray) and cost>=0 for g,u,cost in values)
        assert values[0][1:]==(0,0)
        print("%-12s %3s        %s"%(' '.join(map(str,ray)),values[0][0],
                                     '  '.join(str(v[2]) for v in values)))
    assert all(test(v,axes[2],b)[2]>0 for b in ('shift','edge'))
    print("55 distinct nonnegative scan settings, additional negative-radius check per ray.")
    print("PASS. All polynomial coefficients and minima exact.")
if __name__=="__main__":main()
