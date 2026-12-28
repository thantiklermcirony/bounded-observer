"""Independent four-flip cohort. Uses the validated per-row parser from score362."""
from fractions import Fraction as F
from itertools import product
import csv
import sys
from score362 import N, HEADER as BASIC, charge

HEADER=BASIC+['u','v']


def mark(row,i):
    if len(row)!=len(HEADER) or int(row[0])!=i or i>N:
        raise ValueError('launch order or width')
    if any(int(n)!=1 for n in row[11:15]):
        raise ValueError('failed guard')
    u,v=map(int,row[15:])
    if u not in (0,1) or v not in (0,1):
        raise ValueError('invalid flip')
    score=charge(row[1],row[2],*map(int,row[3:11]))
    if row[1]==row[2]=='P':
        return (2-2*score)*(-1)**(u+v)
    return -score


def decide(rows):
    total=count=0
    for count,row in enumerate(rows,1):
        total+=mark(row,count)
    if count!=N:
        raise ValueError('incomplete cohort')
    return total,total>=464


def certify():
    g=F(7071,10000)
    assert g*g<F(1,2)
    for z,limits in [(F(11,10),(18,46)),(F(91,100),(19,51))]:
        c=(z+1/z)/2-1
        s=(z-1/z)/2
        if z>1:
            extra=c*c/(2*s)
            assert 0<c/s<2
            for i in range(201):
                d=F(i,100)
                val=(d-d*d/2)*s+d*(1/z-1)
                assert extra-val==s/2*(d-c/s)**2
        else:
            extra=5*g*s/13+(1/z-1)/13
        M=1+(c+extra)/4
        for f,ppm in zip([F(0),F(1,1000)],limits):
            bound=((1-f)*M+f*max(z,1/z))**N/z**232
            assert 0<bound<F(ppm,10**6)
            print(f"{z} contamination {f} upper bound {float(bound)*1.e6:.6f} per million.")


def fixtures():
    def row(i,x=0,y=0,a=0,b=0,u=0,v=0):
        return [i,'P','P',x,y,a,b,0,0,0,0,1,1,1,1,u,v]
    for x,y,a,b,u,v in product(range(2),repeat=6):
        assert mark(row(1,x,y,a,b,u,v),1)==(2 if ((a^b^u^v)==x*y) else -2)
    def audit(i,errors):
        return [i,'S','U',-1,-1,-1,-1,1,int(errors>0),0,int(errors==2),1,1,1,1,1,0]
    for e in range(3):
        assert mark(audit(1,e),1)==-e
    sample=[row(i) if i<=232 else audit(i,0) for i in range(1,N+1)]
    assert decide(sample)==(464,True)
    sample[-1]=audit(N,1)
    assert decide(sample)==(463,False)
    for j,v,msg in [(0,4,'launch'),(2,'B','unknown'),(14,0,'failed'),(15,-1,'invalid flip')]:
        bad=row(1)
        bad[j]=v
        try:
            mark(bad,1)
        except ValueError as exc:
            assert str(exc).startswith(msg)
        else:
            raise AssertionError
    print("64 play patterns, all audit costs, both thresholds and four invalid rows checked.")


if __name__=='__main__':
    if len(sys.argv)==1:
        certify()
        fixtures()
    elif len(sys.argv)==2:
        try:
            with open(sys.argv[1],encoding='utf-8-sig',newline='') as stream:
                data=csv.reader(stream,strict=True)
                if next(data,None)!=HEADER:
                    raise ValueError('unexpected header')
                total,reject=decide(data)
        except (ValueError,csv.Error,OSError) as exc:
            raise SystemExit('Inconclusive input: '+str(exc))
        print('Four-pattern sum',total/2,'on',N,'launches.')
        print('Cutoff reached.' if reject else 'Cutoff not reached.')
        print('Conditional on the precommitted four-pattern protocol and calibration.')
    else:
        raise SystemExit('Supply one CSV path or omit it for synthetic checks.')
