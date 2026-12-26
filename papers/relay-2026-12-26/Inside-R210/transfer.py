"""Four-momentum transfer between species without enforcing symmetry of opposite rays."""
import csv,math
from fractions import Fraction as F
from pathlib import Path
def load(name):
    with Path(__file__).with_name(name+'.csv').open(encoding='ascii') as f:
        return {(r['action'],tuple(int(r[k]) for k in ['n1','n2','n3'])):r for r in csv.DictReader(f)}
p=load('Table6');h=load('Transfer')
def energy(r,j=None,side=1):
    x=F(r['aE'])
    if j is None:return x
    return x+side*(j*F(r['aE_error'])+F(1,2*10**len(r['aE'].split('.')[1])))
def drift(m,a,b):
    return (4*a*a-3*m*m-b*b)/(4*(2*a-b))
def pred(m,a,b,r):
    u=drift(m,a,b)
    return float(u)+math.sqrt(float(r*r+(a-u)**2-m*m))
def lower(a0,ar,br,r0,rr,z):
    m,a,b,r,obs=[energy(v,z,w) for v,w in zip([a0,ar,br,r0,rr],[1,-1,1,-1,1])]
    assert 2*a>b and r>m
    assert (2*energy(ar,z,1)-energy(br,z,-1))**2<3*energy(a0,z,-1)**2
    u=drift(m,a,b)
    assert obs>u
    gap=r*r+(a-u)**2-m*m-(obs-u)**2
    return gap,pred(m,a,b,r),float(obs)
for s in ['KS','Naik']:
    a0=p[s,(0,0,0)]
    r0=h[s,(0,0,0)]
    for k in [(0,0,1),(0,1,1),(1,1,1)]:
        ar,br=p[s,k],p[s,tuple(2*x for x in k)]
        m,a,b,r=map(energy,[a0,ar,br,r0])
        u=drift(m,a,b)
        D=a*a-2*u*a-m*m
        assert D>0 and b*b-4*u*b-4*D==m*m
        print('%-4s'%s,k,'u %.6f  E(-k) %.6f  D %.6f'%(u,a-2*u,D))
        if (s,k) in h:
            args=(a0,ar,br,r0,h[s,k])
            print('  rho predicted %.6f  printed %.6f'%(pred(m,a,b,r),energy(args[-1])))
            flags=[]
            for j in (1,2,3):
                gap,low,high=lower(*args,j)
                print(' ',j,'x lower prediction %.6f vs upper printed %.6f'%(low,high), 'excluded' if gap>0 else 'no exclusion')
                flags.append(gap>0)
            if k==(0,1,1) and s=='KS':
                assert all(flags)
                outer=[('0','.536'),('.745','.750'),('1.082','1.103'),('1.220','2'),('1.258','1.338')]
                for v,(low,high) in zip(args,outer):
                    assert F(low)<=energy(v,3,-1)<=energy(v,3,1)<=F(high)
            if k==(0,1,1) and s=='Naik':assert flags[0]
