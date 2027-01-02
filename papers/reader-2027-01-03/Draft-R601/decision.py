"""R601. Decision bounds with transverse harmonics and deterministic bounded error."""
from pathlib import Path
from fractions import Fraction as Q
from math import prod,comb
from itertools import combinations
import re
here=Path(__file__).resolve().parent
root=here.parent if (here.parent/'Draft-R600').is_dir() else here.parents[1]/'outputs'
bounds=[]
for z in (root/'Draft-R600/transverse.txt').read_text().splitlines()[2:8]:
 a,b,c,d=map(int,re.findall(r'-?\d+',z[z.index('['):]))
 bounds.append(tuple(Q(n,2*10**12) for n in [-b,-a,c,d]))
cal=Q(5,10000)
def cuts(cal,bounds,lo=False):
 h=1+cal;l=1-cal
 out=[]
 for i,(a,b) in enumerate(zip(bounds,bounds[1:])):
  p=a[int(not lo)]*h;s=a[2+int(lo)]*l
  P=b[int(lo)]*l;S=b[2+int(not lo)]*h
  x=(p+P)/(s+S)
  D=P-x*S
  out.append((D,x))
 return out
def weights(t):
 return [prod(Q(j*j,j*j-i*i) for j in t if j!=i) for i in t]
def product(t,L):
 return Q(prod(i*i for i in t)*8**(2*len(t)),L**(2*len(t)))
def ratio_bands(cal,bounds):
 h=1+cal;l=1-cal
 return [(a*l/(d*h),b*h/(c*l)) for a,b,c,d in bounds]
def ratio_cuts(B):
 return [(Q(c-b,2),Q(c+b,2)) for (_,b),(c,_) in zip(B,B[1:])]
def finite_table():
 data=here/'finite.txt'
 if not data.exists(): data=here.parent/'R601-finite'/'finite.txt'
 table={}
 for l in data.read_text(encoding='utf8').splitlines():
  u=l.split()
  if len(u)!=7 or u[1]!='512':continue
  b=Q(u[0]);i,j,p,s,h=map(int,u[2:])
  assert not j and p>0 and s>0
  table[b,i]=Q(p,10**14),Q(s,10**14)
 return table
def dot(a,b):
 return sum(x*y for x,y in zip(a,b))
def pilot(tol):
 table=finite_table()
 groups=sorted(set(t[0] for t in table))
 ratios=[]
 for b in groups:
  row=[]
  for k in (1,3,5):
   p,s=table[b,k]
   row.append(((p-tol)/(s+tol),(p+tol)/(s-tol)))
  ratios.append(row)
 return groups,ratios
def pair_test(j,k):
 # j,k are list of intervals; k/j ratio can be kept constant up to projective contraction.
 hi=max(y[0]/x[1] for x,y in zip(j,k))
 lo=min(y[1]/x[0] for x,y in zip(j,k))
 # Need hi/lo > (1+eta)^2/(1-eta)^2
 return hi/lo

from math import pi,cos,sin,isfinite
from cmath import exp
from collections import Counter

# In units after dividing out known readout windows. Complex gain still arbitrary.
W=(1-4/500)*sin(pi/250)/(pi/250)
c=cos(4*pi/500)
a=[(1+(-1)**j)/500 for j in range(500)]
v=[(cos(4*pi*j/500)+(-1)**j*c)/(500*W) for j in range(500)]
keep=[j for j in range(500) if j not in (1,249,251,499)]
def extract(row):
    return (sum(a[j]*row[j] for j in keep),sum(v[j]*row[j] for j in keep))

def admissible(row,eps):
    # Optional interval for the real calibrated ratio. Require valid noise units.
    P,T=extract(row)
    if T==0 or eps<0 or not all(map(isfinite,[abs(P),abs(T),eps])):return None
    y=P/T
    b=(eps/abs(T))**2-y.imag**2
    if b<0:return None
    lo=max(0,y.real-b**.5);hi=min(W,y.real+b**.5)
    return (lo,hi) if lo<=hi else None

def candidates(rows,errors,templates):
    # Finite lookup for a common unknown transfer factor in [1/2,2].
    if (not rows or len(rows)!=len(errors) or len(templates)!=6 or
        any(len(t)!=len(rows) for t in templates) or
        any(any(j not in r for j in keep) for r in rows)):return []
    bands=[admissible(r,e) for r,e in zip(rows,errors)]
    if None in bands:return []
    result=[]
    for j,template in enumerate(templates):
        lo=max([.5]+[t[0]/float(b[1]) for t,b in zip(bands,template)])
        hi=min([2.]+[t[1]/float(b[0]) for t,b in zip(bands,template)])
        if lo<=hi:result.append(j)
    return result

def sampling():
    assert len(keep)==496 and abs(sum(a)-1)<1e-14 and abs(sum(v))<1e-14
    assert max(abs(v[j]) for j in range(500) if j not in keep)<1e-16
    assert min(a[j]-W*v[j] for j in range(500))>=-1e-16
    # Alternating-sign adjusted cosine and sine weights have integer angle 248*j.
    idx=[(248*j)%500 for j in range(500)]
    pts=[(j%2,k) for j,k in enumerate(idx)]
    assert max(Counter(pts).values())==2
    assert max(Counter(idx).values())==4
    assert max(Counter((j%2,min(k,500-k)) for j,k in enumerate(idx)).values())==4
    assert [j for j,k in enumerate(idx) if not k]==[0,125,250,375]
    for n in range(-249,250):
        y=[exp(2j*pi*n*j/500) for j in range(500)]
        p,s=extract(y)
        assert abs(p-(n==0))<6e-14 and abs(s-(abs(n)==2)/(2*W))<6e-14
        for m in (-2,2):
            z=sum((exp(-2j*pi*m*j/500)-(-1)**j)*y[j]/500 for j in range(500) if j%125)
            assert abs(z-(m==n))<8e-14
    print('Rows. Full oriented phase 498. Cosine ratio 496. Half-turn phase 496.')
    print('499 Fourier columns checked on both 496-row masks. Contrast norm one.')

def finite():
    # Pilot assumes independent additive uncertainty on p and s at each tabulated point.
    for tol in [Q('0'),Q('1e-11'),Q('1e-9')]:
        groups,r=pilot(tol)
        assert groups==list(map(Q,['-1','-1/2','-1/3','0','1/2','1']))
        assert all(0<lo<hi+Q(1,1000)<Q('.1') and lo<=hi for row in r for lo,hi in row)
        print('Table radius',tol,' tone positions and sharp ppm brackets')
        for inds in [(0,1),(1,2),(0,2),(0,1,2)]:
            rows=[[R[k] for k in inds] for R in r]
            gaps=[(pair_test(x,y),i,j) for (i,x),(j,y) in combinations(enumerate(rows),2)]
            g,i,j=min(gaps)
            assert (i,j)==(1,2)
            lo=0;hi=1000000
            while lo+1<hi:
                m=(lo+hi)//2
                if g*(10**6-m)**2>(10**6+m)**2:lo=m
                else:hi=m
            assert g*(10**6-lo)**2>(10**6+lo)**2 and g*(10**6-hi)**2<(10**6+hi)**2
            if inds==(0,2):
                g02=g
                if tol==Q('1e-11'):assert lo==694
            if inds==(0,1,2):
                assert g==g02
                # Explicit common data with the two nearest gases and relative gains t.
                ratio=Q(10**6+hi,10**6-hi)
                x,y=rows[1:3]
                a=max(z[0]/v[1] for v,z in zip(x,y))/ratio
                b=min(z[1]/v[0] for v,z in zip(x,y))*ratio
                t=(a+b)/2
                assert Q(1,2)<a<t<b<2
                for v,z in zip(x,y):
                    lower=max(t*v[0],z[0])/(1+Q(hi,10**6))
                    upper=min(t*v[1],z[1])/(1-Q(hi,10**6))
                    assert lower<=upper
            print(' '.join(str(2*t+1) for t in inds),':',lo,hi)
    groups,r=pilot(Q('1e-11'))
    table=finite_table()
    count=0
    for k,b in enumerate(groups):
        for relative in (.5,.625,1.,1.125,1.99,2.):
            rows=[];errors=[]
            for m in (1,3,5):
                p,s=table[b,m]
                gain=(1+m**3)*exp(.71j*(m+1))
                noise=.00069*relative*float(p)
                # No nuisance-free assumption. The selected rows contain additional modes.
                y={j:gain*(relative*float(p)+2*W*float(s)*cos(4*pi*j/500)
                    +.01*exp(14j*pi*j/500)+noise*exp(.01j*j*m)) for j in keep}
                h,c0=extract(y)
                assert abs(noise*gain)<.000694*abs(h)
                rows.append(y);errors.append(.000694*abs(h))
            assert candidates(rows,errors,r)==[k]
            count+=1
    assert candidates(rows,errors[:-1],r)==[]
    assert candidates(rows[:-1],errors[:-1],r)==[]
    assert candidates(rows,[float('nan')]*3,r)==[]
    del rows[0][keep[0]]
    assert candidates(rows,errors,r)==[]
    print('Finite synthetic tests with unknown gains and row errors',count)

def design(L,rigid=False):
    # For every competitive design verify the positive boundary-kernel condition.
    ratio=ratio_bands(cal,bounds)
    R=ratio_cuts(ratio);A=cuts(cal,bounds)
    assert min(R)==R[1] and min(A)==A[1]
    D,q=A[1] if rigid else R[1]
    cost=(1+q) if rigid else Q(500)
    good=[];attempts=0
    for tones in combinations(range(1,(L-1)//8+1),3):
        attempts+=1
        if D.numerator*cost.denominator*L**6<=prod(tones)**2*8**6*D.denominator*cost.numerator:continue
        B=product(tones,L)
        assert prod(1+Q((8*i)**2,L**2) for i in tones)<=2
        H=sum(map(abs,weights(tones)))
        threshold=(D-cost*B)/H
        if rigid:
            assert threshold==min((d-(1+x)*B)/H for d,x in A)
            for d,x in A:
                for a,p,s,b in bounds:
                    assert 3*(cal*(p+x*b)+(1+x)*B+H*threshold)<x*s
        good.append((threshold,tones,B,H))
    v=max(good)
    print('Amplitude' if rigid else 'Ratio',L,attempts,len(good),v[1],
          'threshold floor in 1e-15',int(v[0]*10**15))
    return v

def interp(xs,ys,y):
    return sum(a*prod((y-r)/(x-r) for r in xs if r!=x) for a,x in zip(ys,xs))

def limits():
    D,q=ratio_cuts(ratio_bands(cal,bounds))[1]
    assert design(482)[0]<Q('3e-6')<design(484)[0]
    E,T,B,H=design(512)
    assert T==(1,3,5) and H==Q(178,128)
    assert Q('3.285e-6')<E<Q('3.286e-6')
    xs=[Q(i*i,4096) for i in T]
    w=weights(T)
    assert w==[Q(150,128),Q(-25,128),Q(3,128)]
    # Opposing constant tails and constant row shifts give identical measurements.
    for d in (-1,1):
        ys=[q+d*E*(1 if u>0 else -1) for u in w]
        assert min(ys)>0 and max(ys)<Q('.9')
        z=[y+d*500*x**3 for y,x in zip(ys,xs)]
        assert interp(xs,z,Q(0))==q+d*D
        assert all(interp(xs,z,x)-d*500*x**3==y for x,y in zip(xs,ys))
    assert E*H+500*B==D
    Ea,Ta,Ba,Ha=design(512,True)
    assert Ta==T and Q('7.267e-9')<Ea<Q('7.268e-9')
    print('Three-tone ambiguity at equality checked. B',B,'H',H)
    print('Five interior cuts of the six ratio bands, floor in 1e-12')
    print(*[int(x*10**12) for _,x in ratio_cuts(ratio_bands(cal,bounds))])
    table=finite_table()
    print('L512. Bias, raw P/T at 1 3 5 and ratio extrapolation, floor x1e12')
    print('Then signed distance to nominal midpoint, extrapolated ratio and amplitude ratio, x1e12')
    r=ratio_bands(cal,bounds)
    for i,b in enumerate(sorted(set(t[0] for t in table))):
        p,s=zip(*(table[b,m] for m in T))
        z=tuple(v/u for v,u in zip(p,s))
        a,c,u,v=bounds[i]
        ql,qh=a/v,c/u
        y=dot(w,z);x=dot(w,p)/dot(w,s)
        assert ql<x<qh
        assert all(t>Q('.006') for t in z)
        assert max(abs(y-ql),abs(y-qh))<Q('6.4e-9')
        verdicts=[j for j,(lo,hi) in enumerate(r) if lo-D<=y<=hi+D]
        assert verdicts==[i]
        print(b,*[int(t*10**12) for t in z+(y,)],int((y-(ql+qh)/2)*10**12),int((x-(ql+qh)/2)*10**12))
    print('Finite-table diagnostics only. No certification of physical remainder or detector error.')

if __name__=='__main__':
    sampling()
    finite()
    limits()
