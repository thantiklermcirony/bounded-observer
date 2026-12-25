"""Exact overlap plateau and reconstruction. All coordinates real rational."""
from fractions import Fraction as Q
from itertools import product

def dot(u,v):
    return sum(a*b for a,b in zip(u,v))

def run(word,ops,x):
    for a in word:
        x = tuple(dot(row,x) for row in ops[a])
    return x

def inverse(g):
    n = len(g)
    a = [list(row)+[Q(i==j) for j in range(n)] for i,row in enumerate(g)]
    for i in range(n):
        p = next(k for k in range(i,n) if a[k][i])
        a[i],a[p] = a[p],a[i]
        a[i] = [u/a[i][i] for u in a[i]]
        for j in range(n):
            if i != j:
                a[j] = [v-a[j][i]*u for v,u in zip(a[j],a[i])]
    return [row[n:] for row in a]

def multiply(m,n):
    return [[dot(row,col) for col in zip(*n)] for row in m]

def rotation(i,j):
    a = [[Q(i==j) for j in range(3)] for i in range(3)]
    a[i][i] = a[j][j] = Q(3,5)
    a[i][j],a[j][i] = Q(4,5),-Q(4,5)
    return a

initial = (Q(1),Q(0),Q(0))
ops = [rotation(0,1),rotation(0,2)]
def data(left,right):
    assert max(len(left),len(right)) <= 2
    return dot(run(left,ops,initial),run(right,ops,initial))

basis = [(), (0,), (1,)]
g = [[data(h,k) for k in basis] for h in basis]
# Three invertible basis columns, every longer state already in R^3.
inv = inverse(g)
inferred = []
for a in range(2):
    b = [[data(h,k+(a,)) for k in basis] for h in basis]
    inferred.append(multiply(inv,b))

words = [w for j in range(11) for w in product(range(2), repeat=j)]
for w in words:
    coords = run(w,inferred,initial)
    assert [dot(row,coords) for row in g] == [
        dot(run(h,ops,initial),run(w,ops,initial)) for h in basis]
print("Nonorthogonal basis. Two operations known through length 2.")
print(len(words),"words reconstructed through length 10. All overlaps with basis matched.")
for d in range(1,41):
    def overlap(i,j,sign):
        return int(i%d == j%d)*sign**(i//d+j//d)
    assert all(overlap(i,j,1)==overlap(i,j,-1) for i in range(d) for j in range(d))
    assert overlap(0,d,1)==1 and overlap(0,d,-1)==-1
print("Opposite wrap signs. First disagreement at d for every d from 1 through 40.")
print("Discrete words only. Exact comparisons.")
