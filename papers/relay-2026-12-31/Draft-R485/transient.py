"""Exact finite certificates for Transient.md. Standard Python only."""
from fractions import Fraction as F
from itertools import product

def matmul(a, b):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]

def trace(a):
    return sum(a[i][i] for i in range(len(a)))

def scale(a, c):
    return [[c*x for x in row] for row in a]

def plus(a, b):
    return [[x+y for x,y in zip(v,w)] for v,w in zip(a,b)]

def comm(a,b):
    return plus(matmul(a,b),scale(matmul(b,a),-1))

def det2(a):
    return a[0][0]*a[1][1]-a[0][1]*a[1][0]

def direction_test(buttons):
    P=[[1,0,0],[0,1,0],[0,0,0]]
    W=scale([[sum(w[i][j] for w in buttons) for j in range(3)]
             for i in range(3)],F(1,len(buttons)))
    def drain(Y):
        A=plus([r[:2] for r in Y[:2]],
               scale([r[:2] for r in W[:2]],Y[2][2]/(1-W[2][2])))
        return scale(A,1/trace(A))
    raw=[scale(plus(P,w),F(1,3)) for w in buttons]
    states=[drain([[F(int(i==j)) for j in range(3)] for i in range(3)])]
    states.extend(drain(r) for r in raw)
    for i,x in enumerate(raw):
        for y in raw[i:]:
            z=scale(plus(x,y),F(1,2))
            states.append(drain(plus(z,matmul(z,z))))
    G=[[2*trace(matmul(x,y))-1 for y in states] for x in states]
    if not any(G[i][i] for i in range(len(G))):
        return 3
    if any(G[i][i]*G[j][j]>G[i][j]**2 for i in range(len(G)) for j in range(i)):
        return 1
    return 2

def text2(a):
    return ' '.join('['+', '.join(str(x) for x in row)+']' for row in a)

def axes():
    # W = |0><0|/2 + |s><s|/2, s=(1,1,1)/sqrt(3)
    W = scale([[4,1,1],[1,1,1],[1,1,1]],F(1,6))
    P = [[1,0,0],[0,1,0],[0,0,0]]
    def drain(Y):
        return plus([r[:2] for r in Y[:2]],scale([r[:2] for r in W[:2]],Y[2][2]/(1-W[2][2])))
    rho = scale(plus(P,W),F(1,3))
    Z = plus(rho,matmul(rho,rho))
    rho2 = scale(Z,1/trace(Z))
    A,B = drain(rho),drain(rho2)
    assert trace(A)==trace(B)==1 and det2(A)>0 and det2(B)>0
    C=comm(A,B)
    assert det2(C)>0
    print('Single coherent button, two limiting states')
    print(text2(A))
    print(text2(B))
    print('Commutator',text2(C))
    scalar=scale([[1,0,0],[0,1,0],[0,0,0]],F(1,2))
    axis=[[1,0,0],[0,0,0],[0,0,0]]
    # Diagonal emission blocks. Only the mixed pair exposes the second axis.
    B0=scale([[1,0,1],[0,1,0],[1,0,1]],F(1,3))
    B1=scale([[1,0,0],[0,1,1],[0,1,1]],F(1,3))
    rows=[direction_test(b) for b in [[scalar],[axis],[W],[B0],[B1],[B0,B1]]]
    assert rows==[3,2,1,2,2,1]
    print('Gram test travel counts for six families',rows)

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def two_carriers():
    # Prepare |0011>, retain four parity outcomes.
    bits=list(product([0,1],repeat=4))
    def swap(v,a,b):
        return [v[bits.index(t[:a]+(t[b],)+t[a+1:b]+(t[a],)+t[b+1:])] for t in bits]
    def Z(v,i):
        return [x*(1-2*t[i]) for x,t in zip(v,bits)]
    v=[int(t==(0,0,1,1)) for t in bits]
    seq=[(0,2,-1),(1,2,1),(1,3,1),(0,3,1)]
    for a,b,s in seq:
        v=[x+s*y for x,y in zip(v,swap(v,a,b))]
    q=dot(v,v)
    assert [x for x,t in zip(v,bits) if sum(t)==2]==[1,0,2,-4,1,0]
    w=F(q,4**len(seq))
    assert w==F(11,128)
    E=[F(dot(a,b),q) for a in (swap(v,0,1),Z(v,0)) for b in (swap(v,2,3),Z(v,2))]
    chsh=-E[0]-E[1]+E[2]-E[3]
    assert chsh==F(49,22)
    print('Single axis, two carriers at each end, pure reference limit')
    print('Success',w,'| raw correlations',', '.join(map(str,E)),'| CHSH',chsh)

def split_measurement():
    # All positive outcomes in the one-excitation subspace.
    for h in range(1,9):
        n=2**h
        v=[F(1)]+[F(0)]*(n-1)
        for l in range(h):
            m=2**l
            for j in range(m):
                v[j]=v[m+j]=(v[j]+v[m+j])/2
        assert dot(v,v)==F(1,n)
    # Direct classical mixture of program strings through depth three.
    for h in range(1,4):
        n=2**h
        a,b=F(2,3),F(1,3)
        u=v=1
        for j in range(h):
            u,v=u*(a*u+b*v/2),v*(b*v+a*u/2)
        for s,z in enumerate((u,v)):
            total=F(0)
            for t in product([0,1],repeat=n-1):
                prob=b**sum(t)*a**(len(t)-sum(t))
                amp={s+sum(y<<(j+1) for j,y in enumerate(t)):F(1)}
                for l in range(h):
                    m=2**l
                    for j in range(m):
                        updated={}
                        for i,x in amp.items():
                            mask=(1<<j)|(1<<(j+m))
                            w=i^mask if (i&mask) not in [0,mask] else i
                            updated[i]=updated.get(i,0)+x/2
                            updated[w]=updated.get(w,0)+x/2
                        amp=updated
                total+=prob*sum(x*x for x in amp.values())
            assert total==z
    print('Pure program trees through 256 slots and mixed trees through 8 slots verified.')

# Outward rounding of rational intervals is solely to limit numerator growth.
L=10**14
def lo(x):
    return F((x*L)//1,L)
def hi(x):
    return -lo(-x)

def distill(r,levels,h):
    l=u=r
    V=F(0)
    for _ in range(levels):
        p=(3+l*l)/4
        q=(3+u*u)/4
        # Upper bound on relative variance, using both ends for safety.
        V=hi(q*V/2+1-p)
        l,u=lo(l/p),hi(u/q)
    n=2**h-1
    mean=n*2**levels*u/r
    var=V/n
    a,b=(1+l)/2,(1-u)/2
    c,d=(1+u)/2,(1-l)/2
    # Each update polynomial has nonnegative coefficients.
    x=y=X=Y=F(1)
    for _ in range(h):
        x,y=x*(a*x+b*y/2),y*(b*y+a*x/2)
        X,Y=X*(c*X+d*Y/2),Y*(d*Y+c*X/2)
    bias=(lo(x+y-1),hi(X+Y-1))
    width=(lo(x-Y),hi(X-y))
    assert bias[0]<=bias[1] and 0<width[0]<=width[1]
    print('Input',r,'| rounds',levels,'| mean raw count <=',hi(mean),
          '| relative variance <=',hi(var))
    print('  Bias in',*(str(z) for z in bias),'| contrast in',*(str(z) for z in width))
    return bias,width,mean,var

def one_carrier():
    print('Two axes, one carrier at each end, finite tree')
    a,p,m,v=distill(F(1,3),12,4)
    b,q,n,w=distill(F(1,6),11,4)
    assert max(m,n)<=184320 and max(v,w)<F(1,200)
    assert 0<a[0] and b[1]<0
    # E00, E01, E10 and E11 with the minus coefficient already applied to E00.
    contributions=[p[0]**2-a[1]**2,p[0]*q[0]/2-a[0]*b[1],
                   a[0]**2+p[0]**2/2,p[0]*q[0]/2-a[0]*b[1]]
    assert min(contributions)>0
    S=sum(contributions)
    lower=F(199,200)**2*S
    assert S>F(2099,1000)
    assert lower>F(2078,1000)
    print('CHSH before cap >=',lo(S))
    print('CHSH after 368640 cap and fair-coin fallback >=',lo(lower))
    print('Source herald probability',F(2,9))

if __name__=='__main__':
    axes()
    two_carriers()
    split_measurement()
    one_carrier()
