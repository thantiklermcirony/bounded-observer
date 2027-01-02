"""Integer proof for the continuum of stack parameters. Python 3, standard library.
Reuses low-degree orbit operations from the sealed R565 certificate.
No floating point, approximated Fourier integrals, or extrapolation.
"""
from pathlib import Path
import sys
from math import comb, factorial
from hashlib import sha256
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Draft-R565'))
from certificate import O,prod,add,times,mul,flip,power,one_minus

if not __debug__:raise RuntimeError('Enable assertions')

def interp(values):
    # Polynomial in x, ascending coefficients, nodes 0,1,...,degree.
    v=list(values)
    acc=[0]
    basis=[1]
    for j in range(len(values)):
        assert v[0]%factorial(j)==0
        acc=add(acc,times(v[0]//factorial(j),basis))
        basis=mul(basis,[-j,1])
        v=[b-a for a,b in zip(v,v[1:])]
    return acc

def evaluate(coeff,x):
    s=0
    for v in reversed(coeff):s=s*x+v
    return s

def parameters(x):
    # x = 2b-1. a=2(5+b), c=cos u.
    a=11+x
    P=[10*a*a+151,-40*a,64]
    R=add(add(power([a*a+4,-4*a],2),[1320,0,-320]),times(12,P))
    return P,R

def scalar(x):
    P,R=parameters(x)
    # r=100R/P^2, t=P/R. rho=(40-(1-x)^2)/40.
    p=40-(1-x)**2
    tests=[
        ('P',P),
        ('R-16P',add(R,times(-16,P))),
        ('2P^2-100R',add(times(2,mul(P,P)),times(-100,R))),
        ('32^2P^2-50000R',add(times(1024,mul(P,P)),times(-50000,R))),
        ('pR-640P',add(times(p,R),times(-640,P))),
        ('p^2R-1280pP+20000000',add(add(times(p*p,R),times(-1280*p,P)),[20000000])),
        ('99R-1600P',add(times(99,R),times(-1600,P))),
        ('9801R-316800P+125000000',add(add(times(9801,R),times(-316800,P)),[125000000])),
        ('40P-R',add(times(40,P),times(-1,R))),
        ('9P^2-500R',add(times(9,mul(P,P)),times(-500,R)))]
    def negative(v):
        # -c=z/(1+z), times (1+z)^degree.
        u=flip(v)
        return [sum(u[j]*comb(len(u)-1-j,k-j) for j in range(k+1)) for k in range(len(u))]
    return [(label,negative(v) if i>=8 else one_minus(v)) for i,(label,v) in enumerate(tests)]

def scalars():
    # Substitute x=y/(1+y) or y/(2+2y) and clear denominators.
    rows=[scalar(x) for x in range(11)]
    for i,(label,arr) in enumerate(rows[0]):
        d=2 if i in [6,7] else 1
        out=[]
        for j in range(len(arr)):
            v=interp([r[i][1][j] for r in rows[:9]])
            assert all(evaluate(v,k)==r[i][1][j] for k,r in enumerate(rows))
            coeff=[sum(v[h]*d**(8-h)*comb(8-h,k-h) for h in range(k+1)) for k in range(9)]
            out+=coeff
        print(label,"on x in [0,1/"+str(d)+"] minimum",min(out),"constant",out[0])
        assert min(out)>=0 and out[0]>0
        if i!=5:assert out[8]>0
        if i>=8:assert out[-1]>0 and out[-9]>0
    assert 2000*99**1024 < 100**1024

bad=[(-2,-2,1,1,2),(-2,-1,1,1,1),(-1,-1,0,1,1)]
def needed():
    for i in range(7):
        v={O:1}
        for j in range(i):v=prod(v,2*(j+1),0,19,4)
        for n in range(2*i,13):
            if n>2*i:v=prod(v,n,12,1)
            if n:
                q=factorial(12)//(n-i)*comb(n-i,i)*(-25)**i
                yield n,i,[q*v.get(k,0) for k in bad]

def paired(x,terms):
    P,R=parameters(x)
    p=[[1]]
    r=[[1]]
    for _ in range(12):
        p.append(mul(p[-1],P))
        r.append(mul(r[-1],R))
    N=[[0] for _ in bad]
    for n,i,w in terms:
        v=mul(p[n-2*i],r[12-n+i])
        for j,b in enumerate(w):N[j]=add(N[j],times(b,v))
    out=[]
    for f in N:
        q=mul(f,flip(r[12]))
        both=add(q,flip(q))
        assert not any(both[1::2])
        out.append(one_minus(both[::2]))
        assert len(out[-1])==25
    return out

def main():
    scalars()
    terms=list(needed())
    rows=[paired(x,terms) for x in range(99)]
    for i,k in enumerate(bad):
        slab=[];certificate=[]
        for j in range(25):
            coeff=interp([r[i][j] for r in rows[:97]])
            assert all(evaluate(coeff,x)==r[i][j] for x,r in enumerate(rows))
            check=[sum(coeff[h]*comb(96-h,l-h) for h in range(l+1)) for l in range(97)]
            assert min(check)>0,(k,j,min(check))
            slab+=coeff;certificate+=check
        print(k,"positive coefficients",sum(v>0 for v in certificate),"of",len(slab))
        print("b=.5 column",sha256(','.join(str(v) for v in rows[0][i]).encode()).hexdigest())
        print("b=.75 scaled column",sha256(','.join(str(sum((2**(96-j))*slab[l*97+j] for j in range(97))) for l in range(25)).encode()).hexdigest())
    print("PASS all paired polynomials and scalar bounds.")
if __name__=='__main__':main()
