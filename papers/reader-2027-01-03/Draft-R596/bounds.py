"""Outward verification of the minimax coefficient from independent proper-time jets."""
import sys,re
from pathlib import Path
here=Path(__file__).resolve().parent
prev=here.parent/'Draft-R595'
if not prev.is_dir():prev=here.parents[1]/'outputs'/'Draft-R595'
sys.path.insert(0,str(prev))
from spectrum import witness
from fluid import I,U,Q,CASES
def data():
    p=here/'proper.txt'
    if not p.is_file():p=here.parent/'R596-proper'/'proper.txt'
    rows=p.read_text(encoding='utf8').splitlines()
    assert rows[0]=='Outward bounds scaled by 10^16'
    def bounds(name,t):
        row,=[r for r in rows if r.startswith(name+' '+str(t)+' ')]
        return [I(int(l)*10**16,int(h)*10**16) for l,h in re.findall(r'\[(-?\d+),(-?\d+)\]',row)]
    grad=[];k=[]
    for t in CASES:
        a,b,c,d,e,f,g,h=bounds('Gradient',t)
        n=int(6+6*t);j=12-n
        grad.append([a,b]+[e]*n+[f]*j+[c,d]+[g]*n+[h]*j)
        k.append(bounds('Response',t)[0]*(-160000000))
    return grad,k
def pair(a,b):
    return 80000000*sum(a[i]*b[i+14]-b[i]*a[i+14] for i in range(14))
def size(z,eta=1):
    return 80000000*sum(x*x*(Q(1)/eta if 2<=i<14 else eta if 16<=i else 1)
               for i,x in enumerate(z))
def show(z):
    return '[%d,%d]'%(z.a//10**20,-((-z.b)//10**20))
def inside(v,lo,hi):assert v.within(I(Q(lo))+I(0,I(Q(hi)-Q(lo)).b)),v
def main():
    x,p=witness()
    v=I(sum(u*(w/320)**2 for u,w in zip(p,x)))
    u=I(sum(u*(w/320)**4 for u,w in zip(p,x)))-v*v
    assert 0<u.a and u.b<(4*v*v).a
    inside(v,'0.000602786','0.000602787')
    T,K=data()
    A=T[0];B=T[-1];D=-pair(A,B);gap=K[-1]-K[0]
    assert all(a.b<b.a for a,b in zip(K,K[1:]))
    inside(D,'10.3319625','10.3319627')
    inside(gap,'12.24908','12.24909')
    print('Enclosures at scale 10^12')
    print('variance',show(v),'variance of square',show(u))
    print('pairing magnitude',show(D),'chirp spread',show(gap))
    L0=(K[0]+K[-1])*Q(1,2)
    cost=2*v*D+v*v*gap*gap
    inside(cost,'0.01251044','0.01251045')
    print('optimal leading error',show(cost))
    print('bias   isotropic C   chosen C    free coeff    corrected coeff    matched coeff')
    for j,(t,L) in enumerate(zip(T,K)):
        a=-pair(t,B)*D.inv()
        b=-pair(A,t)*D.inv()
        Z=[r-a*l-b*h for r,l,h in zip(t,A,B)]
        C=size(t,Q(1))
        c=(a*a+b*b)*D+size(Z,Q(1,100))
        if 0<j<5: assert c.b<8*U
        else:assert (c-D).a<=0<=(c-D).b
        inside(C,'501','504')
        def loss(r,k):return 2*v*r+4*v*v*k*k
        init,mid,end=loss(C,L),loss(C,L-L0),loss(c,L-L0)
        inside(init,'3785','3787')
        inside(mid,'0.604','0.608')
        if j==5:assert init.a>Q('3786.8554')*U and init.a>300000*cost.b
        print(str(CASES[j]),*(show(t) for t in (C,c,init,mid,end)))
if __name__=='__main__':main()
