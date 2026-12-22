"""Polarized cofactor and solved constraint checks. Exact arithmetic throughout."""
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement
from random import Random

rng = Random(20261221)
indices = range(3)
slots = list(combinations_with_replacement(indices, 2))
def mat(f):
    return tuple(tuple(Q(f(i,j)) for j in indices) for i in indices)
def eye(d=1):
    return mat(lambda i,j: d if i==j else 0)
def mul(c,a):
    return mat(lambda i,j: c*a[i][j])
def add(*a):
    return mat(lambda i,j: sum(x[i][j] for x in a))
def sub(a,b):
    return add(a,mul(-1,b))
def dot(a,b):
    return sum(a[i][j]*b[j][i] for i,j in product(indices,repeat=2))
def tr(a):
    return sum(a[i][i] for i in indices)
def mm(a,b):
    return mat(lambda i,j:sum(a[i][k]*b[k][j] for k in indices))
def cross(a,b):
    return mul(Q(1,2),add(mm(a,b),mm(b,a),mul(-tr(a),b),mul(-tr(b),a),
                             eye(tr(a)*tr(b)-dot(a,b))))
def norm(x):
    return dot(x,x)-tr(x)**2/2
def sym():
    x=mat(lambda i,j:rng.randrange(-4,5))
    return mat(lambda i,j:x[min(i,j)][max(i,j)])
basis = [mat(lambda i,j: sorted((i,j))==[r,s]) for r,s in slots]
zero = eye(0)
def rank(a):
    rows = [list(map(Q,row)) for row in a]
    m=0
    for j in range(len(rows[0])):
        p=next((i for i in range(m,len(rows)) if rows[i][j]),None)
        if p is None:continue
        rows[m],rows[p]=rows[p],rows[m]
        piv=rows[m][j]
        rows[m]=[q/piv for q in rows[m]]
        for i in range(m+1,len(rows)):
            c=rows[i][j]
            if c:rows[i]=[x-c*y for x,y in zip(rows[i],rows[m])]
        m+=1
    return m
def vec(t):
    return [t[i][j] for i,j in slots]
def multiply(a,v):
    return tuple(sum(a[i][j]*v[j] for j in indices) for i in indices)
def outer(v):
    return mat(lambda i,j:v[i]*v[j])

for r in (1,2,3):
    a=mat(lambda i,j: (i+1)*(-1)**i if i==j and i<r else 0)
    assert rank([vec(cross(a,b)) for b in basis])==[3,4,6][r-1]
print("Cofactor ranks 3, 4, 6 at sample ranks 1, 2, 3.")

# Solve finite linear systems for the candidate maps on six-dimensional symmetric matrices.
# Tests G_Y(vv^T)n = 0 whenever v.n = 0.
equations=[]
for v in product((-1,0,1),repeat=3):
    if not any(v):continue
    for e in indices:
        n=[0]*3
        n[(e+1)%3]=v[(e+2)%3]
        n[(e+2)%3]=-v[(e+1)%3]
        w=vec(outer(v))
        for i in indices:
            equations.append([multiply(b,n)[i]*z for b in basis for z in w])
assert rank(equations)==35
# Test (Lu) x v = (Lv) x u for basis directions.
eq=[]
for i,j in combinations_with_replacement(range(6),2):
    if i==j:continue
    columns=[]
    for b in basis:
        for k in range(6):
            columns.append(vec(sub(cross(b if k==i else zero,basis[j]),
                                   cross(b if k==j else zero,basis[i]))))
    eq.extend(zip(*columns))
assert rank(eq)==35
print("Transverse curvature and cofactor intertwiner tests each leave 1 of 36 entries free.")

# Nonlinear clock representation f = L+L^3+h*L. Tests of (2) are distinct
# from the remaining material flux equation, which is not imposed here.
def sample(data,eps,c,sigma,shift,bad):
    x,y,h=data
    w=add(x,mul(sigma,y))
    L=-eps/c*norm(w)+shift*tr(w)+c*tr(y)
    rho=1+3*L*L+h
    a=add(mul(-2*eps/c,w),eye(eps/c*tr(w)+shift))
    b=add(mul(sigma,a),eye(c))
    return (add(mul(rho,a),mul(bad*h,x)),mul(rho,b),rho)
def derivative(data,tan,params):
    # Centered seven-point stencil, exact for these polynomials of degree <=5.
    parts=[[],[]]
    for m,d in zip((-3,-2,-1,1,2,3),(-1,9,-45,45,-9,1)):
        z=[add(data[i],mul(m,tan[i])) for i in (0,1)]+[data[2]+m*tan[2]]
        g=sample(z,*params)
        for i in (0,1):parts[i].append(mul(Q(d,60),g[i]))
    return [add(*v) for v in parts]
def current(data,tan,params):
    A,B,r=sample(data,*params)
    dA,dB=derivative(data,tan,params)
    return sub(cross(B,dA),cross(A,dB)),r
n=0
for eps,c in product((-1,1),(Q(-3),Q(2))):
    data=(sym(),sym(),Q(2))
    sigma=Q(2,3)
    params=(eps,c,sigma,Q(5,3),0)
    assert mm(data[0],data[1])!=mm(data[1],data[0])
    rem=[]
    for u,v,dh in [(u,zero,0) for u in basis]+[(zero,v,0) for v in basis]+[(zero,zero,1)]:
        obs,r=current(data,(u,v,dh),params)
        assert obs==mul(eps*r*r,add(u,mul(sigma,v)))
        if u!=zero:
            dA,_=derivative(data,(u,v,dh),params)
            Uu=add(mul(-2*eps/c,u),eye(eps/c*tr(u)))
            rem.append(vec(sub(dA,mul(r,Uu))))
        n+=1
    assert rank(rem)==1
    obs,_=current(data,(zero,zero,1),params[:-1]+(1,))
    assert obs!=zero
print(n,"matrix identities on noncommuting backgrounds. Four rank-one remainders.")
print("Adding h*tr(X^2)/2 breaks the material derivative identity in all four controls.")
