"""Finite positive witness and surviving alternatives to Frame.joined."""
from fractions import Fraction as F
from itertools import product

def energy(m,d):
    t,x=(1/d+d)/2,(1/d-d)/2
    return m*(t-1),m*x,t,x
def read(a,b):
    k,p,t,x=a
    return t*(b[0]-k)-x*(b[1]-p)
A,B=F(10),F(19)
q=2*A-B
assert q==1
# Two stationary A become one stationary B plus two opposite rays q/2.
# In a moving frame the right ray scales by d, left by 1/d.
ds=[F(1),F(1,2),F(2),F(2,3),F(3,2),F(5,7),F(7,5)]
for m in [A,B]:
    table=[energy(m,d) for d in ds]
    assert all(read(i,j)==read(j,i) for i,j in product(table,repeat=2))
    a=table[1]
    assert a[0]/(a[2]-1)==m
    assert a[2]**2-a[3]**2==1 and a[0]>0 and a[3]!=0
    for k,p,t,x in table:
        assert (k+m)**2-p*p==m*m
        assert (k+m)*t-p*x==m
for d in ds:
    _,_,t,x=energy(1,d)
    initial=2*A*t,-2*A*x
    final=B*t+q*(d+1/d)/2,-B*x+q*(d-1/d)/2
    assert final==initial
print('Two massive species. Seven frames per species. Two rays account for the release.')
print('98 ordered reciprocity checks, all phase pairings and transformed totals passed.')
# Energy offsets are m-M in Frame. They have the opposite sign to d in Charge.
hits=[]
for u,v in product(range(-4,5),repeat=2):
    if 2*u!=v:continue
    if (A+u)/A==(B+v)/B:hits.append((u,v))
assert hits==[(0,0)]
print('Mass-coupled force and nonzero defect leave only zero offsets on the test grid.')
for w in (F(-1),F(1),F(2)):
    assert 2*(A+w)-(B+2*w)==q
    assert (A+w)/A!=(B+2*w)/B
    assert (A+w)/A==(2*A+2*w)/(2*A)  # zero binding
print('Inertia-coupled force permits nonzero offsets. So does zero binding.')
# |o|<=e, |m_i/M_i-z|<=f implies |z-1|<= (e+f*(2A+B))/q
e,f=F(1,1000),F(1,10000)
for o,u,v in product([-e,0,e],[-f,0,f],[-f,0,f]):
    z=1+(o-2*A*u+B*v)/q
    ma,mb=A*(z+u),B*(z+v)
    assert (2*ma-mb)-q==o
    assert abs(z-1)<=(e+(2*A+B)*f)/q
print('Measured offset errors and differential fall errors checked on 27 combinations.')
print('Illustrative uniform relative bound %.6f'%(f+(e+(2*A+B)*f)/q))
