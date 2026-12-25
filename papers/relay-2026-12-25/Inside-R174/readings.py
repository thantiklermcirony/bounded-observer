"""Three material labels and four choices of unit rate. Arithmetic on rational jets."""
from fractions import Fraction as Q
from random import Random

rng=Random(174)
def draw():
    return Q(rng.randint(-10,10),rng.randint(1,6))
def det(a):
    (x,y,z),(p,q,r),(i,j,k)=a
    return x*(q*k-r*j)-y*(p*k-r*i)+z*(p*j-q*i)
def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))
def add(x,y):
    return [a+b for a,b in zip(x,y,strict=True)]
def scale(a,x):
    return [a*z for z in x]
def lograte(b,db,x,dx,r,dr):
    speed=b+x*r
    lapse=1/speed
    ds=add(db,add(scale(r,dx),scale(x,dr)))
    dn=scale(-1/speed**2,ds)
    assert all(t==0 for t in add(scale(speed,dn),scale(lapse,ds)))
    return scale(1/lapse,dn)
def trial(x,dx,db,b,rs,drs):
    base=scale(-1/b,db)
    return [add(lograte(b,db,y,z,r,g),scale(-1,base))
            for y,z,r,g in zip(x,dx,rs,drs,strict=True)]
def vec():
    return [draw() for _ in range(3)]
n=0
while n<500:
    v,db=vec(),vec()
    k,dr=[vec() for _ in range(3)],[vec() for _ in range(3)]
    b=draw()
    if not det(k) or not b or 0 in v: continue
    rows=trial([0]*3,k,db,b,v,dr)
    assert rows==[scale(-r/b,g) for g,r in zip(k,v,strict=True)]
    assert det(rows)==-det(k)*v[0]*v[1]*v[2]/b**3
    J=vec()
    assert (not any(dot(g,J) for g in rows)) == (J==[0]*3)
    n+=1
print('500 full-rank preparations. Three readout differences agree with both derivative and determinant formulas.')
k=[[Q(i==j) for j in range(3)] for i in range(3)]
dr=[[0,1,2],[1,0,3],[2,3,0]]
def test(k,v):
    return trial([0]*3,k,[Q(5),Q(7),Q(9)],Q(2),list(map(Q,v)),dr)
a=test(k,[2,3,4])
b=test(k,[2,3,0])
c=test([k[0],k[1],k[0]],[2,3,4])
assert (det(a),det(b),det(c))==(-3,0,0)
assert all(dot(g,[0,0,1])==0 for g in b+c)
print('Example determinants (full, zero response, repeated label):',det(a),det(b),det(c))
print('The latter two controls miss a current in direction three.')
print('PASS')
