"""A collision rule with two different propagation laws.
The incidence matrix is solved before assigning any energies or flows.
"""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Rank'))
from check import profiles

# A0 inside a symmetric pair of patches. H and U are the two possible centres.
states='r0 l0 r+ l+ r- l- A0 A+ A- H+ H- U+ U-'.split()
def reflect(z):
    return {'r':'l','l':'r'}.get(z[0],z[0])+{'+':'-','-':'+','0':'0'}[z[1]]
rows=[('A0','r0','l0')]
half=['A+ r+ l+','H+ r+ l0','H+ A0 r0','H+ A+ l+',
      'U+ r0 l+','A0 U+ l+','A+ U+ r0']
rows+=[tuple(r.split()) for r in half]
rows+=[tuple(map(reflect,r.split())) for r in half]
# Recover all additive records from the reactions and two normalization readings.
v,n=profiles(states,rows)
assert n==2
(a,b),(c,d)=v['r0'],v['l0']
def recover(r,l):
    m=(d*r-b*l)/(a*d-b*c)
    k=(a*l-c*r)/(a*d-b*c)
    return {s:m*x+k*y for s,(x,y) in v.items()}
E=recover(2,2)
P=recover(2,-2)
for s in states:
    assert E[s]>0 and E[reflect(s)]==E[s] and P[reflect(s)]==-P[s]
    assert all((E[s],P[s])!=(E[t],P[t]) for t in states if t!=s)
# Ring shifts. Work in slots with no more than one particle of each type per site.
speed={s:15*P[s]/E[s] for s in states}
assert all(v.denominator==1 for v in speed.values())
slow=dict(speed)
slow.update({'A+':F(6),'A-':F(-6)})
print(len(states),'labels,',len(rows),'reactions. Dimension',n)
print('label   E   P   speed   alternative')
for s in states:
    print(s,*[str(x).rjust(4) for x in (E[s],P[s],speed[s],slow[s])])
blocks={}
for p,x,y in rows:
    blocks.setdefault(p,[(p,)]).append(tuple(sorted((x,y))))
sectors=[b for group in blocks.values() for b in group]
assert len(sectors)==len(set(sectors))
def total(row,read):
    return sum(read[s] for s in row)
def invariant(groups,read):
    return all(len({total(k,read) for k in group})==1 for group in groups)
def drift(v):
    return {s:v[s]*E[s] for s in states}
# At every site V=I+(i-1)|u><u| on each block with u uniform.
# All other occupancy subsets are unchanged.
for group in blocks.values():
    n=len(group)
    V=[[int(i==j)+(1j-1)/n for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):
            assert V[i][j]!=0
            assert abs(sum(V[i][k]*V[j][k].conjugate() for k in range(n))-int(i==j))<1e-12
assert all(invariant(blocks.values(),r) for r in (E,P,drift(speed)))
assert not invariant(blocks.values(),drift(slow))
assert all(slow[reflect(s)]==-slow[s] for s in states)
print('Site blocks:',len(blocks), 'active subsets:',len(sectors),'untouched:',2**len(states)-len(sectors))
# A concrete one-tick test from a parent at one site, far from the seam.
anchor=40
length=97
for label,vel in [('calibrated',speed),('alternative',slow)]:
    for s in states:
        assert len({(x+vel[s])%length for x in range(length)})==length
    group=blocks['H+']
    print(label,'outputs for H+ and energy-centre advances in sites')
    dist=[]
    for m,row in enumerate(group):
        n=len(group)
        # probability from input |H+> under the phase reflection.
        w=F((n-1)**2+1 if m==0 else 2,n*n)
        pos=[(anchor+vel[s])%length for s in row]
        dx=sum(E[s]*(x-anchor) for s,x in zip(row,pos))/total(row,E)
        dist.append((w,dx))
        print(' & '.join(row),w,dx)
    assert sum(p for p,_ in dist)==1
    mean=sum(p*d for p,d in dist)
    print('mean advance',mean)
    assert (mean==5)==(label=='calibrated')
    errors=[p+' -> '+a+' '+b for p,a,b in rows if drift(vel)[p]!=drift(vel)[a]+drift(vel)[b]]
    print('current violations',len(errors))
# Conditional phase readout for the two centre levels.
for s in ['+','-']:
    L,H='U'+s,'H'+s
    assert E[H]==2*E[L] and P[H]==2*P[L]
    e,p=E[H]-E[L],P[H]-P[L]
    rate=e-speed[H]*p/15
    assert rate*e==e*e-p*p
    print(s,'clock gap squared',e*e-p*p,'phase rate',rate,'beat speed',15*(E['A'+s]-E['A0'])/(P['A'+s]-P['A0']))

# For each full reaction block, compare expected transport against all inputs.
def average(group,read):
    n=len(group)
    j=[total(r,read) for r in group]
    p=lambda i,k:F((n-1)**2+1 if i==k else 2,n*n)
    d=[x-sum(p(i,k)*y for k,y in enumerate(j)) for i,x in enumerate(j)]
    lhs=sum(p(i,k)*(x-y)**2 for i,x in enumerate(j) for k,y in enumerate(j))
    rhs=2*sum(x*t for x,t in zip(j,d))
    assert lhs==rhs
    assert (max(map(abs,d))==0)==(min(j)==max(j))
    # Check the small-bias cut inequality on every pair.
    for i,x in enumerate(j):
        for k,y in enumerate(j):
            assert p(i,k)*abs(x-y)<=n//2*max(map(abs,d))
    return max(map(abs,d))
for vel in [speed,slow]:
    print('max mean current change by collision block',
          *(average(blocks[s],drift(vel)) for s in sorted(blocks)))
