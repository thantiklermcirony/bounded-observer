"""R601. Decision and control checks. Inputs are simulated first variations."""
from pathlib import Path
from itertools import product
from cmath import exp
import math
from fractions import Fraction as Q
here=Path(__file__).resolve().parent
def read(name,L):
    data={}
    for line in (here/name).read_text(encoding='utf8').splitlines():
        row=line.split()
        if len(row)==7 and row[1]==str(L):
            b,l,i,j,p,s,u=row
            data.setdefault(Q(b),[]).append(tuple(map(int,(i,j,p,s,u))))
    assert sorted(data)==list(map(Q,['-1','-1/2','-1/3','0','1/2','1']))
    assert all(len(x)==6 for x in data.values())
    return data

def sense(p):
    if p(3):
        if p(4):return 0 if p(5) else 1
        return 2
    if p(2):return 3
    return 4 if p(1) else 5

def coeff(k,n):
    if k==1:
        yield (n,)
        if n:yield (-n,)
    else:
        for i in range(-n,n+1):
            for t in coeff(k-1,n-abs(i)):yield (i,)+t

def relations(tones,L):
    for n in range(2,15):
        for t in coeff(6,n):
            x=sum(a*u for (a,b),u in zip(tones,t))
            y=sum(b*u for (a,b),u in zip(tones,t))
            if x%L==y%L==0:return n,t,x,y
    raise ArithmeticError

def sweep(name,L):
    d=read(name,L)
    pts=[x[:2] for x in d[Q(0)]]
    print('Room',L,'reference then five comparison tones',pts)
    rays=0;flips=0
    jets=(here/'jets.txt').read_text(encoding='utf8').splitlines()
    nodes=[float(s.split('r=')[1].split()[0]) for s in jets if 'estimated node' in s]
    assert len(nodes)==6 and all(nodes[i]>nodes[i+1] for i in range(5))
    for k,b in enumerate(sorted(d)):
        row=d[b]
        assert [x[:2] for x in row]==pts
        sig=[s>0 for _,_,_,s,_ in row]
        assert sig==[j+k<=5 for j in range(6)]
        assert all(p>0 and u>0 for i,j,p,s,u in row)
        assert min(abs(s) for _,_,_,s,_ in row)>86000000
        assert min(p for _,_,p,_,_ in row)>2700000000
        assert row[0][3]>200000000000
        assert all((2*math.pi*math.hypot(i,j)/L<nodes[k])==sig[l]
                   for l,(i,j,p,s,u) in enumerate(row))
        print(b,''.join('+' if x else '-' for x in sig[1:]),min(abs(s) for _,_,_,s,_ in row))
        # Multiply by arbitrary complex gains per launch and per frequency.
        for phi,z0 in product([-.974,0.,1.8],[-1.1,.22]):
            col=[.427*exp(1j*phi),2.6*exp(4j*z0)]
            data=[]
            for j,(i,h,p,s,u) in enumerate(row):
                gain=(3+j)*exp(1j*(phi*j+z0*(3*i-h)))
                rot=(i+1j*h)**2/(i*i+h*h)
                data.append((col[0]*gain*p,col[1]*gain*s/rot,rot))
            def compare(j,err=(1,1,1,1)):
                p,s,r=data[j];a,t,v=data[0]
                h=(r*s*err[0]*a*err[1])/(v*t*err[2]*p*err[3])
                return h.real>0
            assert sense(compare)==k
            angle=math.asin(3/8)
            edge=[math.cos(angle)*exp(j*1j*angle) for j in (-1,1)]
            for j in range(1,6):
                for noise in product(edge,repeat=4):
                    assert compare(j,noise)==sig[j]
                    rays+=1
                if compare(j,(-1,1,1,1))!=sig[j]:flips+=1
    assert rays==2880 and flips==180
    n,t,x,y=relations(pts,L)
    assert n==(9 if L==268 else 14)
    if L==346:assert all(i%2 for i,j in pts)
    print('First nontrivial relation modulo L, length',n,t,'->',x,y)
    print(rays,'tangent-error tests passed.',flips,'untracked phase changes flipped a bit.')
    assert math.asin(8e-7/8.6e-7)+3*math.asin(8e-7/2.7e-5)<math.pi/2
    for j in range(1,6):
        u=5-j
        assert all((i+u<=5)==(i+u+1<=5) for i in range(1,6) if i!=j)

if __name__=='__main__':
    sweep('finite.txt',268)
    sweep('odd.txt',346)
    print('Numerical sign schedule only. The propagation error has no certified enclosure.')
