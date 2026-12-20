"""Balanced pressure and annular receiver checks, exact rational operations."""
from fractions import Fraction as Q
from itertools import product

def shell(a,b):
    a,b=Q(a,100),Q(b,100)
    return 3*(b*b-a*a)/(2*(b**3-a**3)),4*(b**3-a**3)/3

(v1,a1),(v2,a2),(v3,a3)=[shell(*x) for x in [(96,104),(164,172),(396,404)]]
w=(v1-v3)/(v2-v3)
assert 1<w<Q(24,10) and 1-w+(w-1)==0
assert v1-w*v2+(w-1)*v3==0
plo=Q(314,100)
norm2=(1/a1+w*w/a2+(w-1)**2/a3)/plo
assert norm2 < Q(7,2)
newton=Q(14,10)**2/(4*plo*Q(96,100))
assert newton < Q(17,100) and norm2*newton/4<Q(39,100)**2
assert Q(71,100)*(1-Q(78,10000))>Q(7,10)
assert norm2/200 < Q(175,10000)
print('Inverse-radius means',*(round(float(x),8) for x in (v1,v2,v3)))
print('Shell weights',*(round(float(x),8) for x in (1,-w,w-1)))
print('Zero total and zero interior potential. Norm squared < 3.5.')
print('Variance < 0.39. Signed mean > 0.70. Mean read energy < 0.0175.')
# Derivative symbols stand for commuting real formal variables.
for t,x,y,z in product(range(-2,3),repeat=4):
    k=(x,y,z)
    ds=x*x+y*y+z*z
    L=t*t-ds
    S=[[ds*(i==j)-k[i]*k[j] for j in range(3)] for i in range(3)]
    assert sum(S[i][i] for i in range(3))==2*ds
    for i in range(3):
        assert sum(k[j]*S[i][j] for j in range(3))==0
    # Apply L to compact representative + gauge, compare trace reversal.
    p=(t,x,y,z)
    xi=(t,-x,-y,-z)
    for i,j in product(range(4),repeat=2):
        actual=-L*(i==j==0)+Q(p[i]*xi[j]+p[j]*xi[i],2)
        target=(S[i-1][j-1] if i*j else 0)-(i==j)*(1 if i else -1)*ds
        assert actual==target
print('625 evaluations of degree-two identities on a Cartesian grid passed.')
