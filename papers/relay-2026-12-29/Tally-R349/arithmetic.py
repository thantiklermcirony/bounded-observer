"""Pure integer tests of the two labelled networks. No floating matrices."""
from fractions import Fraction as F
from itertools import combinations
from random import Random
if not __debug__:raise RuntimeError("Enable assertions.")

def block(triangle):
    edges=list(combinations(range(4),2))
    if triangle:edges[2],edges[3]=edges[3],edges[2]
    B=[[int(k==i)-int(k==j) for k in range(4)] for i,j in edges]
    def dot(a,b):return sum(x*y for x,y in zip(a,b))
    BT=list(zip(*B))
    # State order is six bonds then four sites. Site amplitude = -i sqrt(3) y.
    return [[8*(i==j)-dot(a,b) for j,b in enumerate(B)]+[-6*x for x in a]
               for i,a in enumerate(B)]+[
             [2*x for x in a]+[8*(i==j)-dot(a,b) for j,b in enumerate(BT)]
               for i,a in enumerate(BT)]

S,T=block(0),block(1)
D=(1,-1,1,1,-1,1)
for i in range(6):
    for j in range(6):
        assert T[i][j]+D[i]*D[j]*S[i][j]==12*(i==j)

def step(M,x,gates):
    y=[[sum(v*z for v,z in zip(row,part)) for row in M] for part in x]
    for j,k in enumerate(gates):
        for _ in range(k%4):y[0][j],y[1][j]=-y[1][j],y[0][j]
    return y

def norm(x):
    return sum(sum(i*i for i in p[:6])+3*sum(i*i for i in p[6:]) for p in x)
def read(x):return x[0][0]**2+x[1][0]**2

def walk(program):
    a=b=[[1]+[0]*9,[0]*10]
    for t,gates in enumerate(program,1):
        a,b=step(S,a,gates),step(T,b,gates)
        for u,v in zip(a,b):
            assert all((v[j]-(-1)**t*D[j]*u[j])%3==0 for j in range(6))
        assert norm(a)==norm(b)==64**t
        assert (read(a)-read(b))%3==0
    return F(read(a),64**t),F(read(b),64**t)

def pulse(a,b,c,f,g):
    return [()]*(a-1)+[(0,2*(f==1),2*(f==2))]+[()]*(b-1)+[(0,2*(g==1),2*(g==2))]+[()]*c
def sign(p):
    return p[:-1]+[(2,)]
W=pulse(2,2,3,1,2)
B=pulse(3,4,4,2,1)
assert walk(W)==(0,F(81,256))
rng=Random(34954)
for _ in range(100):
    walk([tuple(rng.randrange(4) for j in range(6)) for t in range(25)])
print("Exact matrix identity. 2500 random prefixes checked on six marked coordinates.")
# Odd multiples of theta. sin(3 theta) =(3-4 q) sin theta.
x,y=F(9,16),F(9,16)*(3-4*F(81,256))
for k in range(1,36):
    if k in (1,6,14,35):
        star,triangle=walk((sign(W)+sign(B))*k+W)
        assert not star and 0<triangle==y*y<1
        print(k,'rounds,',18*k+7,'ticks, triangle miss %.10f'%float(1-triangle))
    x,y=y,F(47,64)*y-x
