"""Predict one reciprocal threshold product from the other fourteen.
Standard library, exact arithmetic. The predictor has no access to beam vectors.
"""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
import argparse, csv
from pathlib import Path

class Band:
    def __init__(self,a,b=None):
        self.l=Q(a)
        self.h=self.l if b is None else Q(b)
        if self.l>self.h: raise ValueError("Reversed interval")
    def __add__(self,v):return Band(self.l+v.l,self.h+v.h)
    def __sub__(self,v):return Band(self.l-v.h,self.h-v.l)
    def __mul__(self,v):
        a=[x*y for x,y in product((self.l,self.h),(v.l,v.h))]
        return Band(min(a),max(a))
    def inv(self):
        if self.l<=0:raise ValueError("Positive lower bound needed. Recheck reference geometry or precision.")
        return Band(1/self.h,1/self.l)
    def __truediv__(self,v):return self*v.inv()
    def contains(self,q):return self.l<=q<=self.h

def key(i,j):return min(i,j),max(i,j)
required=set(combinations(range(6),2))-{(4,5)}
def read(path):
    data={}
    with open(path,encoding='utf-8-sig',newline='') as f:
        rows=csv.DictReader(f)
        if rows.fieldnames!=['i','j','low','high']:raise ValueError('Expected i,j,low,high')
        for row in rows:
            i,j=int(row['i']),int(row['j'])
            k=key(i,j)
            if k in data or k not in required:raise ValueError('Duplicate, excluded or invalid pair')
            d=Band(row['low'],row['high'])
            if d.l<=0:raise ValueError('Positive reciprocal products required')
            data[k]=d
    if data.keys()!=required:raise ValueError('All 14 distinct training pairs required')
    return data

def predict(data):
    if data.keys()!=required:raise ValueError('Use only 14 training pairs')
    def D(i,j):return data[key(i,j)] if i!=j else Band(0)
    def base(i,j):return (D(0,i)*D(1,j)+D(1,i)*D(0,j))/D(0,1)
    def J(i,j):return base(i,j)-D(i,j)
    a,b,d=J(2,2),J(2,3),J(3,3)
    det=a*d-b*b
    def mix(i,j):
        m,n=J(2,i),J(3,i)
        r,s=J(2,j),J(3,j)
        return (d*m*r-b*(m*s+n*r)+a*n*s)/det
    for i in (4,5):
        if not (J(i,i)-mix(i,i)).contains(0):
            raise ValueError('Reference and diagonal constraints incompatible with the model')
    return base(4,5)-mix(4,5)

def report(x):
    print('Reciprocal product enclosure, exact:', x.l, x.h)
    print('Reciprocal product, rounded: [%.9f, %.9f]'%(x.l,x.h))
    if x.l>0:
        y=x.inv()
        print('Threshold product, rounded: [%.9f, %.9f]'%(y.l,y.h))
    else:print('Upper product unbounded by this calculation')

def certificate(data,signed):
    # Nominal null vectors fixed in advance. Include the observed last pair.
    a=([-9,-9,0,-32,20,20] if signed>0 else [-3,27,-24,0,20,-20])
    b=[1,1,0,0,0,0]
    def value(u,v):
        x=Band(0)
        for (i,j),d in data.items():
            x=x+Band(u[i]*v[j]+u[j]*v[i])*d
        return x
    aa,ab,bb=value(a,a),value(a,b),value(b,b)
    return aa.l*bb.l-max(abs(ab.l),abs(ab.h))**2

def any_dimension(data):
    if data.keys()!=required:raise ValueError('Need the 14 training entries')
    z={**data,(4,5):Band(0)}
    denom=1600*data[0,1].l
    lower=max(Q(0),certificate(z,-1)/denom)
    upper=-certificate(z,1)/denom
    return Band(lower,upper)

def test():
    data=read(Path(__file__).with_name('fourteen.csv'))
    expect=Q(369,200)
    z=predict(data)
    assert z.l==z.h==expect
    report(z)
    exact=any_dimension(data)
    assert exact.l==exact.h==expect
    beams=[(1,1,0,0),(1,-1,0,0),(1,0,1,0),(1,0,0,1),
           (Q(5,4),Q(3,4),Q(3,5),Q(4,5)),(Q(5,4),Q(-3,4),Q(-3,5),Q(4,5))]
    def dot(i,j):
        t,x,y,z=beams[i];u,a,b,c=beams[j]
        return t*u-x*a-y*b-z*c
    assert all(dot(i,i)==0 for i in range(6))
    assert all(d.l==d.h==dot(i,j) for (i,j),d in data.items())
    assert expect==dot(4,5)
    for ppm in (1,100,500,1000,2500,5000):
        error=Q(ppm,10**6)
        bounds=predict({k:Band(v.l*(1-error),v.h*(1+error)) for k,v in data.items()})
        assert bounds.contains(expect)
        widened={k:Band(v.l*(1-error),v.h*(1+error)) for k,v in data.items()}
        anydim=any_dimension(widened)
        assert anydim.contains(expect)
        print('Any dimension %d ppm: [%.8f, %.8f]'%(ppm,anydim.l,anydim.h))
        changed=expect*Q(101,100)
        rejected=bounds.h<changed*(1-error)
        print('%4d ppm   [%.8f, %.8f]   +1%% entry excluded: %s'%(ppm,bounds.l,bounds.h,rejected))
    for sign in (1,-1):
        for ppm in (500,1000,1250,1500,2000):
            err=Q(ppm,10**6)
            def box(t):return Band(t*(1-err),t*(1+err))
            obs={k:box(v.l) for k,v in data.items()}
            obs[(4,5)]=box(expect)
            assert certificate(obs,sign)<=0
            obs[(4,5)]=box(expect*(1+Q(sign,100)))
            margin=certificate(obs,sign)
            print('Any dimension, %+d%% at %d ppm: margin %.7f  rejected %s'%(sign,ppm,margin,margin>0))
    count=0
    for perm in permutations(range(6)):
        gains=[Q(j+1,j+3) for j in range(6)]
        def ray(i,j):return gains[i]*gains[j]*dot(perm[i],perm[j])
        train={k:Band(ray(*k)) for k in required}
        try:t=predict(train)
        except ValueError:
            # A singular reference submatrix must account for any skipped trial.
            mat=[[ray(i,j) for i in range(4)] for j in range(4)]
            det=sum((-1)**sum(p[i]>p[j] for i,j in combinations(range(4),2))*
                    mat[0][p[0]]*mat[1][p[1]]*mat[2][p[2]]*mat[3][p[3]]
                    for p in permutations(range(4)))
            assert det==0
            continue
        assert t.l==t.h==ray(4,5)
        count+=1
    print('Relabelled and rescaled:',count,'nonsingular and',720-count,'singular cases')
    for bad in [dict(data,extra=Band(1)),{k:v for k,v in data.items() if k!=(1,2)},
                {**data,(4,5):Band(1)},{**data,(2,4):Band(9)}]:
        try:predict(bad)
        except ValueError:continue
        raise AssertionError
    print('PASS')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input',type=Path)
    opt=p.parse_args()
    if opt.input is None:test()
    else:
        try:
            data=read(opt.input)
            print('Any dimension, two fixed witnesses')
            report(any_dimension(data))
            print('Three spatial dimensions')
            report(predict(data))
        except (ValueError,ArithmeticError,TypeError) as exc:p.error(str(exc))
