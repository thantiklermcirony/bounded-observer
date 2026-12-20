"""Frozen neutral principal symbols. All checks use rational arithmetic."""
from fractions import Fraction as F
from itertools import permutations, product

I = range(4)
S = range(3)
eta = (1, -1, -1, -1)
quad = list(product(I, repeat=4))
def eps(indices):
    if len(set(indices)) < len(indices):
        return 0
    return (-1)**sum(x > y for i,x in enumerate(indices) for y in indices[i+1:])

def two(E):
    a,b,c,d,e = E
    return [[a,e,d],[e,b,c],[d,c,-a-b]]

def riemann(E,B,K=0):
    # Weyl reconstructed from E,B plus constant curvature.
    R = {abcd:0 for abcd in quad}
    def pair(a,b,c,d,w):
        for x,y,z,t in ((a,b,c,d),(c,d,a,b)):
            R[x,y,z,t] = R[y,x,t,z] = w
            R[x,y,t,z] = R[y,x,z,t] = -w
    for i,j in product(S,repeat=2):
        x,y = (i+1)%3+1,(i+2)%3+1
        u,v = (j+1)%3+1,(j+2)%3+1
        pair(0,i+1,0,j+1,E[i][j])
        pair(x,y,0,j+1,B[i][j])
        pair(x,y,u,v,-E[i][j])
    for a,b,c,d in quad:
        R[a,b,c,d] += K*eta[a]*eta[b]*((a==c and b==d)-(a==d and b==c))
    assert all(R[a,b,c,d]+R[a,c,d,b]+R[a,d,b,c]==0 for a,b,c,d in quad)
    assert all(sum(eta[a]*R[a,b,a,d] for a in I)==3*K*eta[b]*(b==d)
               for b,d in product(I,repeat=2))
    return R

def kottler(m,r,K,h):
    # Compute all lower R_abcd from the metric jet on the equator,
    # then transfer to a static orthonormal frame.
    f = 1-2*m/r+K*r*r
    assert h*h==f
    fp = 2*m/r**2+2*K*r
    fpp = -4*m/r**3+2*K
    diag = [f,-1/f,-r*r,-r*r]
    p = [fp,fp/f**2,-2*r,-2*r]
    q = [fpp,fpp/f**2-2*fp**2/f**3,-2,-2]
    def dg(i,j,a):
        return p[i] if i==j and a==1 else 0
    def dd(i,j,a,b):
        if i==j and a==b==1:
            return q[i]
        return 2*r*r if i==j==3 and a==b==2 else 0
    def gamma(i,j,k):
        return F(1,2)*(dg(i,j,k)+dg(i,k,j)-dg(j,k,i))
    scale = [1/h,h,1/r,1/r]
    ans = {}
    for a,b,c,d in quad:
        v = F(1,2)*(dd(a,d,b,c)+dd(b,c,a,d)-dd(a,c,b,d)-dd(b,d,a,c))
        v += sum((gamma(i,a,d)*gamma(i,b,c)-gamma(i,a,c)*gamma(i,b,d))/diag[i]
                 for i in I)
        ans[a,b,c,d] = v*scale[a]*scale[b]*scale[c]*scale[d]
    return ans

duals = {(a,b):[(eps((a,b,i,j)),i,j) for i,j in permutations(I,2)
                 if eps((a,b,i,j))] for a,b in product(I,repeat=2)}
def check_dual(R):
    # D^{abcd} = -eps^{abij} eps^{cdkl} R_ijkl /4.
    for a,b,c,d in quad:
        v = sum(u*w*R[i,j,k,l] for u,i,j in duals[a,b] for w,k,l in duals[c,d])
        assert -v==4*eta[a]*eta[b]*eta[c]*eta[d]*R[a,b,c,d]

def symbol(R,Z,beta,s,n):
    # Principal matrix from the full covariant equation.
    k = [s,*n]
    assert sum(x*x for x in n)==1
    gk = [eta[a]*k[a] for a in I]
    M = [[Z*((s*s-1)*eta[a]*(a==b)-gk[a]*gk[b])
          -beta*sum(R[a,i,b,j]*k[i]*k[j] for i,j in product(I,repeat=2))
          for b in I] for a in I]
    assert all(sum(row[b]*k[b] for b in I)==0 for row in M)
    return [[-M[a+1][b+1] for b in S] for a in S]

def axis(i,h=1):
    return [h*(i==j) for j in S]

def det(A):
    return sum(eps((a,b,c))*A[0][a]*A[1][b]*A[2][c] for a,b,c in permutations(S))

def rank(rows):
    rows = [list(map(F,r)) for r in rows]
    i = 0
    for j in range(len(rows[0])):
        p = next((k for k in range(i,len(rows)) if rows[k][j]),None)
        if p is None:
            continue
        rows[i],rows[p] = rows[p],rows[i]
        rows[i] = [v/rows[i][j] for v in rows[i]]
        for k in range(i+1,len(rows)):
            rows[k] = [a-rows[k][j]*b for a,b in zip(rows[k],rows[i])]
        i += 1
    return i

zero = [0]*5
for K,h in [(0,F(1,2)),(F(5,1024),F(3,4))]:
    m,r = F(3),F(8)
    t = m/r**3
    R = kottler(m,r,K,h)
    assert R==riemann(two([2*t,-t,0,0,0]),two(zero),K)
    check_dual(R)
    for x in [F(-1,5),F(0),F(1,10)]:
        beta = x/t
        Z = 1+beta*K
        a,b = 1+2*x,1-x
        assert a>0 and b>0 and Z>0
        for s in [F(1,2),F(1),F(3,2)]:
            for h in [-1,1]:
                radial = symbol(R,Z,beta,s,axis(0,h))
                assert radial==[[a*s*s,0,0],[0,b*(s*s-1),0],[0,0,b*(s*s-1)]]
                side = symbol(R,Z,beta,s,axis(1,h))
                assert side==[[a*s*s-b,0,0],[0,b*s*s,0],[0,0,b*s*s-a]]
                for c,d in [(F(3,5),F(4,5)),(F(5,13),F(12,13))]:
                    A = symbol(R,Z,beta,s,[c,d,0])
                    assert det(A)==a*b*b*s*s*(s*s-c*c-a*d*d/b)*(s*s-c*c-b*d*d/a)
        if K==0:
            print('x =',x,'tangent squared speeds',b/a,a/b,'radial 1 1')
print('Two metric jets, both double duals and oblique characteristic polynomials passed.')

def axial(E,B,s):
    R = riemann(E,B)
    check_dual(R)
    trans,full = [],[]
    for i in S:
        j,k = (i+1)%3,(i+2)%3
        for h in [1,-1]:
            A = symbol(R,1,1,s,axis(i,h))
            D = A[j][j]-A[k][k]
            H = 2*A[j][k]
            assert D==(s*s+1)*(E[j][j]-E[k][k])+4*h*s*B[j][k]
            assert H==2*(s*s+1)*E[j][k]-2*h*s*(B[j][j]-B[k][k])
            assert A[j][j]+A[k][k]==(s*s-1)*(2-E[i][i])
            trans.extend((D,H))
            full.extend((D,H,A[i][j],A[i][k]))
    return trans,full

# Candidate Weyl tensors span all ten independent pointwise components.
for s in [F(1),F(101,100)]:
    cols = []
    for j in range(10):
        y = [int(j==k) for k in range(10)]
        cols.append(axial(two(y[:5]),two(y[5:]),s))
    screens = list(zip(*(x[0] for x in cols)))
    exact = list(zip(*(x[1] for x in cols)))
    screen_ranks = [rank(screens[:2*i]) for i in range(1,6)]
    assert screen_ranks==[2,4,6,8,10]
    if s==1:
        full_ranks = [rank(exact[:4*i]) for i in range(1,4)]
        assert full_ranks==[4,8,10]
        print('Exact ranks for +1, -1, +2:',*full_ranks)
    print('Screen ranks through five settings at s =',s,':',*screen_ranks)

# Purely magnetic component B12. The first four normals all miss the linear splitting.
for y in [F(1,10),F(1,100),F(1,1000)]:
    R = riemann(two(zero),two([0,0,0,0,y]))
    for s in [F(1,2),F(1),F(2),1+y*y]:
        for i,h in product(S,[1,-1]):
            A = symbol(R,1,1,s,axis(i,h))
            t = s*s-1
            if i<2:
                assert det(A)==s*s*t*(t-y*y)
            else:
                assert det(A)==s*s*(t*t-4*y*y*s*s)
    print('B12 =',y,'first four max squared speed excess',y*y,
          'fifth speed excess greater than',y)

def psd(A):
    return (min(A[i][i] for i in S)>=0 and det(A)>=0 and
            all(A[i][i]*A[j][j]>=A[i][j]**2 for i,j in permutations(S,2)))

# Test the entry bound directly on a finite data set, assuming only the
# necessary positivity at the trial speed, rather than the explicit eigenmodes.
def action(R,Z,beta,s,n,v):
    # Independent contraction in the action with F = k wedge potential.
    k = [s,*[-x for x in n]]
    a = [0,*[-x for x in v]]
    field = {(i,j):k[i]*a[j]-k[j]*a[i] for i,j in product(I,repeat=2)}
    f2 = sum(eta[i]*eta[j]*u*u for (i,j),u in field.items())
    mixed = sum(eta[i]*eta[j]*eta[l]*eta[t]*R[i,j,l,t]*field[i,j]*field[l,t]
                for i,j,l,t in quad)
    return -F(1,4)*Z*f2+F(1,8)*beta*mixed

pass3 = pass5 = 0
cases = set()
for j in range(90):
    y = tuple(F((j*(a+3)**2+5*a+2)%17-8,1000+j) for a in range(10))
    cases.add(y)
    E,B = two(y[:5]),two(y[5:])
    R = riemann(E,B)
    ts = F(101,100)
    n = [F(2,3),F(2,3),F(-1,3)]
    v = [F(-1,2),F(1,3),F(j,90)]
    A = symbol(R,1,1,ts,n)
    assert 2*action(R,1,1,ts,n,v)==sum(A[a][b]*v[a]*v[b] for a,b in product(S,repeat=2))
    size = max(abs(x) for M in [E,B] for row in M for x in row)
    for s in [F(1001,1000),F(101,100),F(51,50)]:
        stable = [psd(symbol(R,1,1,s,axis(i,h))) for i,h in
                  [(0,1),(0,-1),(1,1),(1,-1),(2,1)]]
        delta = s*s-1
        linear = 3*delta/(2*s)
        if all(stable[:3]):
            assert max(F(0),size-linear)**2<=4*delta
            pass3+=1
        if all(stable):
            assert size<=linear
            pass5+=1
assert len(cases)==90 and 0<pass5<=pass3<270
print('90 independent action contractions agree with the gauge-reduced symbol.')
print('Necessary positivity conditions at 270 trial pairs passed:',pass3,'(three),',pass5,'(five).')
s = F(1000001,1000000)
delta = s*s-1
linear = 3*delta/(2*s)
assert linear<F(3001,10**9)
assert (F(2832,10**6)-linear)**2>4*delta
print('At one part per million the bounds are below 0.002832 (three), 0.000003001 (five).')
print('Every passing pair satisfied its entry bound. No physical data used.')

def reflected(k,v):
    g = 2*(k[0]-sum(k[i+1]*v[i] for i in S))/(1-sum(t*t for t in v))
    return [g-k[0],*(g*v[i]-k[i+1] for i in S)]
def optical(k):
    t,x,y,z = k
    return (t*t-x*x-F(25,16)*(y*y+z*z))*(t*t-x*x-F(16,25)*(y*y+z*z))
k = [F(5,4),0,1,0]
new = reflected(k,[0,F(-1,5),0])
assert optical(k)==0 and optical(new)!=0 and -new[0]/new[2]==F(85,77)
for j in range(1,6):
    # Transfer to the same mode at triple wave number in the opposite direction.
    assert ((j-3)*k[0])**2 < (j+3)**2
for shift in product([-1,2],repeat=4):
    points = [optical([r*a+b for a,b in zip(new,shift)]) for r in range(1,6)]
    assert 2*max(map(abs,points))>=3*abs(optical(new))
    for _ in range(4):
        points = [b-a for a,b in zip(points,points[1:])]
    assert points==[24*optical(new)]
grid = sorted((n for n in product(range(9),repeat=3) if sum(n)<=8),key=sum)
assert len(grid)==165
for i,m in enumerate(grid):
    # A product of falling factorials at m is nonzero exactly if the
    # exponent lies coordinatewise below m.
    assert [a for a in grid[i:] if all(x<=y for x,y in zip(a,m))]==[m]
print('Tangent reversal 5/4 -> 85/77. Five spacelike transfers and 16 shifted quartics passed.')
print('Triangular interpolation at',len(grid),'matter velocities verified.')
