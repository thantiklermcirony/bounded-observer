"""Finite-response examples for Echo.md. Python 3.12, standard library only."""
from fractions import Fraction as F
from itertools import combinations, product
from math import exp


def standard(n):
    assert n % 2 == 0
    return [[F((1 if i % 2 == 0 else -1) if j == (i ^ 1) else 0)
             for j in range(n)] for i in range(n)]


def jac(P, dP, i, j, k):
    """Jacobi coefficient on coordinate functions. dP[a][i][j] = partial_a P^ij."""
    return sum(P[u][a] * dP[a][v][w] for a in range(len(P))
               for u, v, w in ((i,j,k), (j,k,i), (k,i,j)))


def mixed_slope(P, dP, j, i, k):
    """Derivative of the pooled echo response at t=0, by differentiating the pulses.

    Echo kick: d/dt of [A^-1 X_i(Tx)]^j at t=0, A = DT.
    Echo read: d/dt of X_j (x^i composed with T) at t=0.
    """
    echo_kick = sum(P[a][k] * dP[a][j][i] - dP[a][j][k] * P[a][i]
                    for a in range(len(P)))
    echo_read = sum(P[a][j] * dP[a][i][k] for a in range(len(P)))
    return (echo_kick + echo_read) / 4


# Check signs and factors on a nonconstant skew response at one point.
n = 6
P = [[F(i-j,7) + standard(n)[i][j] for j in range(n)] for i in range(n)]
dP = [[[F((i-j)*(i+j+a+1)**2, 101) for j in range(n)]
       for i in range(n)] for a in range(n)]
for j, i, k in product(range(n), repeat=3):
    assert 4*mixed_slope(P,dP,j,i,k) == -jac(P,dP,j,i,k)
assert jac(P,dP,0,1,2)
print("Ordered response derivatives checked:", n**3)

# One undetected Jacobi failure for each omitted unordered triple.
for n in (4, 6, 8):
    P = standard(n)
    triples = list(combinations(range(n),3))
    for target in triples:
        i,j,k = target
        a = k ^ 1
        dP = [[[F(0) for y in range(n)] for x in range(n)] for b in range(n)]
        dP[a][i][j] = F(1)
        dP[a][j][i] = F(-1)
        bad = [t for t in triples if mixed_slope(P,dP,*t)]
        assert bad == [target]
    print("Dimension",n,"isolated triple failures:",len(triples))

# A positive, full rank example with variable within-cell calibrations.
# P^12=1+x^1 and P^34=1+2x^3. Each corresponding diagonal block
# is skew and depends only on that block. The fourth pulse moves x^3.
n = 4
P = standard(n)
P[0][1],P[1][0] = F(7,5),F(-7,5)
P[2][3],P[3][2] = F(2),F(-2)
dP = [[[F(0) for j in range(n)] for i in range(n)] for a in range(n)]
dP[0][0][1],dP[0][1][0]=F(1),F(-1)
dP[2][2][3],dP[2][3][2]=F(2),F(-2)
assert all(mixed_slope(P,dP,*t)==0 for t in product(range(n),repeat=3))
print("Two independent nonlinear calibration blocks: all triple tests pass.")

# Compact convex ball. Rotations supply a skew Poisson response of rank two.
n = 3
dP = [[[F(0) for j in range(n)] for i in range(n)] for a in range(n)]
for i,j,k in ((0,1,2),(1,2,0),(2,0,1)):
    dP[k][i][j],dP[k][j][i]=F(1),F(-1)
for r in product((F(-1,4),F(0),F(1,4)),repeat=3):
    P=[[sum(r[k]*dP[k][i][j] for k in range(n))
        for j in range(n)] for i in range(n)]
    assert all(sum(r[i]*P[i][j] for i in range(n))==0 for j in range(n))
    assert all(mixed_slope(P,dP,*t)==0 for t in product(range(n),repeat=3))
    assert any(P[i][j]**2>0 for i,j in combinations(range(n),2))==any(r)
print("Convex ball: rotations preserve squared radius and pass echoes at 27 points.")

# Unit square channels in two cells with either constant or cross-cell response.
def table(x, coupled):
    P = standard(4)
    slope = 1+2*x[0] if coupled else F(9,5)
    P[2][3], P[3][2] = slope,-slope
    return P


def pulse(x,i,t,coupled):
    # The i-th column does not change during its own pulse.
    P = table(x,coupled)
    y = tuple(v+t*P[j][i] for j,v in enumerate(x))
    assert all(0<v<1 for v in y)
    return y


def trial(x,t,u,coupled):
    # Indices in code start at zero. Pulse 3, then 2, then 4, undo 2.
    y = pulse(x,2,u/2,coupled)
    y = pulse(y,1,t,coupled)
    y = pulse(y,3,u/2,coupled)
    y = pulse(y,1,-t,coupled)
    assert y[:2]==x[:2]
    return (y[2]+y[3])/2


x = (F(2,5),F(1,2),F(1,2),F(1,2))
assert table(x,True)==table(x,False)
for coupled in (False,True):
    P = table(x,coupled)
    for i,j in product(range(4),repeat=2):
        assert P[i][i]==0 and P[i][j]+P[j][i]==0
    for t,u in product([F(1,5),F(-1,5),F(1,7),F(-1,7)],repeat=2):
        prob=trial(x,t,u,coupled)
        assert prob==F(1,2)+(t*u/2 if coupled else 0)
    pos=trial(x,F(1,5),F(1,5),coupled)
    neg=trial(x,F(-1,5),F(1,5),coupled)
    assert neg==1-pos
    print("Cross-cell sensitivity",coupled,"positive/negative echo probabilities",pos,neg)

N=24000
cut=12240
gap=F(cut,N)-F(1,2)
assert gap==F(1,100)==F(13,25)-F(cut,N)
bound=exp(-2*N*float(gap)**2)
assert bound<.0083
print("Independent Bernoulli trials",N,"threshold",cut,
      "upper error per model %.8f"%bound)
