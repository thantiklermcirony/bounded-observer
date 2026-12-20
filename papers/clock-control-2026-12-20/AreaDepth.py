"""Depth, sign and endpoint checks for AreaDepth.md. No quantum hardware."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt

def circuit(n):
    # Site i on the left is -i, its partner on the right is i.
    schedule=[[] for _ in range(2*n-1)]
    for j in range(1,n+1):
        ready=2*j-2
        schedule[ready].append(('pair',-1,1))
        for i in range(1,n-j+1):
            for side in (-1,1):
                schedule[ready+i].append(('swap',side*i,side*(i+1)))
    return schedule

def routing(n):
    occupied={}
    for layer in circuit(n):
        used=set()
        for op,i,j in layer:
            assert not {i,j} & used
            used.update([i,j])
            if op=='pair':
                assert (i,j)==(-1,1) and i not in occupied and j not in occupied
                occupied[i]=occupied[j]=len(occupied)//2+1
            else:
                assert i in occupied and j not in occupied
                assert i*j>0 and abs(i-j)==1
                occupied[j]=occupied.pop(i)
    assert all(occupied[-i]==occupied[i]==n-i+1 for i in range(1,n+1))

def state(n):
    # Apply each unitary to every logical-basis amplitude, ignoring the
    # common normalization 2^{-n}. Swaps permute coefficients, CZ changes sign.
    idx=lambda j: n+j-(j>0)
    for word in product((0,1),repeat=2*n):
        target=(-1)**sum(word[idx(i)]*word[idx(-i)] for i in range(1,n+1))
        u=list(word)
        amp=1
        for layer in reversed(circuit(n)):
            for gate,i,j in layer:
                a,b=idx(i),idx(j)
                if gate=='pair':
                    amp*=(-1)**(u[a]*u[b])
                else:u[a],u[b]=u[b],u[a]
        assert amp==target

# Sharp endpoint bound: overlap with the target is at most
# min(A^2,1/2)+min((1-A)^2,1/2), 0<=A<=1. Square roots bounded by integers.
for n in range(1,129): routing(n)
for n in range(1,7): state(n)
print('Disjoint nearest-neighbour schedule through 128 pairs. Logical coefficients through six pairs.')
for n in [1,2,4,8,16,64]:
    print('Pairs',n,'lower depth',n,'constructed depth',len(circuit(n)))
# Check Z on the left and X on the right with a common 1/sqrt(2) X basis.
p=[sum((-1)**(a*b+b*k) for b in (0,1))**2 for a,k in product((0,1),repeat=2)]
assert p==[4,0,0,4]
print('Z,X joint probabilities',p,'/ 8')
L=128
def loss(i,j):
    return L**2-min(i*j,L**2//2)-min((L-i)*(L-j),L**2//2)
q=min(loss(i,j) for i in range(L+1) for j in range(L+1))
assert (L*L+q)**2 >= 2*L**4
print('Best independent endpoint TV error on grid of step 1/128:',Q(q,L**2))
s=10**10
lo=isqrt(2*s*s)
assert lo**2<2*s*s<(lo+1)**2
print('Sharp floor between',format((lo-s)/s,'.10f'),'and',format((lo+1-s)/s,'.10f'))
print('Tests use local product initial conditions. No inference from link counts alone.')

# For spectra with denominator 24, test the branch of the quadratic by
# integer arithmetic. Compare the entropy functions separately in floats.
from math import log2,sqrt
def partitions(m, slots, top):
    if m==0:
        yield ()
    elif slots:
        for k in range(min(top,m),0,-1):
            for tail in partitions(m-k,slots-1,k):
                yield (k,)+tail
def entropy(xs):
    return -sum(x*log2(x) for x in xs if x>0)
def upper(x,d):
    return entropy([x,1-x])+x*log2(d-1)
total=two=0
D=24
for weights in partitions(D,6,D):
    deficit=D*D-sum(k*k for k in weights)
    if deficit*2>D*D:
        continue
    tail=D-weights[0]
    assert D*tail<=deficit<=D*D//2 and 2*tail*(D-tail)<=deficit
    e=deficit/(D*D)
    q=e/(1+sqrt(1-2*e))
    d=max(len(weights),2)
    actual=entropy([k/D for k in weights])
    assert actual<=upper(q,d)+1e-12<=upper(e,d)+2e-12
    if d==2:
        assert 2*tail*(D-tail)==deficit and abs(actual-upper(q,d))<1e-12
        two+=1
    total+=1
print('Small-deficit spectra checked:',total,'including binary or pure:',two)
