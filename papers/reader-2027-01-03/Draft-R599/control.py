"""R599. Compression, partial access and lifetime of the homogeneous background.
Taylor arithmetic adapted from the R595 solver and R597 adjoint tape.
"""
from pathlib import Path
import sys
import re
base=Path(__file__).resolve().parent
prior=base.parent/'Draft-R595'
if not prior.is_dir():prior=base.parents[1]/'outputs'/'Draft-R595'
sys.path.insert(0,str(prior))
from fluid import Q,I,U,CASES,AVG,CUT,rhs,start,check,val
from spectrum import NODES,witness
m=Q(999,1024)
F0=(4+m)/3
zero=I(0)

class X:
    def __init__(a,op,x=None,y=None):
        a.i=len(tape);tape.append((op,x,y))
    def __add__(a,b):
        if b==0:return a
        if not isinstance(b,X):b=X('c',I(b))
        return X('+',a.i,b.i)
    __radd__=__add__
    def __neg__(a):return X('-',a.i)
    def __sub__(a,b):return a+(-b)
    def __rsub__(a,b):return b+(-a)
    def __mul__(a,b):
        if isinstance(b,X):return X('*',a.i,b.i)
        if not b:return 0
        if b==1:return a
        if b==-1:return -a
        return X('s',a.i,I(b))
    __rmul__=__mul__
tape=[]
def graph(beta,active):
    tape.clear()
    y=[X('x') for _ in range(20)]
    r=rhs(y,beta,mean=AVG if active else 0,cut=CUT)
    if not active:
        for i in range(3):r[i]=r[i]+y[8]*((m-1)/6)
        r[-1]=X('c',zero)
    steps=tape[20:]
    indices=[x.i for x in r]
    def expand(Y,n):
        tab=[[a] for a in Y]+[[] for _ in steps]
        for i in range(n):
            for dst,(op,j,k) in enumerate(steps,20):
                if op=='*':
                    v=tab[j];w=tab[k];lo=hi=0
                    for b in range(i+1):
                        x=v[b];z=w[i-b]
                        aa,ab,ba,bb=x.a*z.a,x.a*z.b,x.b*z.a,x.b*z.b
                        lo+=min(aa,ab,ba,bb)
                        hi+=max(aa,ab,ba,bb)
                    Z=I(lo//U,-((-hi)//U))
                elif op=='s':Z=tab[j][i]*k
                elif op=='+':Z=tab[j][i]+tab[k][i]
                elif op=='-':Z=-tab[j][i]
                else:
                    assert op=='c'
                    Z=j if i==0 else zero
                tab[dst].append(Z)
            for j,k in enumerate(indices):
                v=tab[k][i]
                tab[j].append(I(v.a//(i+1),-((-v.b)//(i+1))))
        return tab[:20]
    return expand
def advance(Y,h,g,n):
    H=I(0,h.b)
    box=Y[:]
    for _ in range(24):
        reach=[z+c[1]*H for z,c in zip(Y,g(box,1))]
        if all(q.within(b) for q,b in zip(reach,box)):break
        for i,(q,b,z) in enumerate(zip(reach,box,Y)):
            if not q.within(b):
                v=q-z
                r=max(-v.a,v.b)*11//10+1
                box[i]=z+I(-r,r)
    else:raise ValueError('shorten step')
    assert sum(box[:3]).a>0 and min(z.a for z in box[3:6]+box[8:10]+[box[14],box[18]])>0
    x=g(Y,n-1);t=g(box,n)
    return [a+[b[-1]] for a,b in zip(x,t)]
def event(beta,n):
    y=list(map(I,start()+[0]));h=I(Q(1,64))
    check(y,beta,AVG,CUT)
    g=graph(beta,True)
    for i in range(50):
        assert y[8].a>U*CUT
        p=advance(y,h,g,n)
        y=[val(c,h) for c in p]
        check(y,beta,AVG,CUT)
        if y[8].b<U*CUT:break
    assert y[8].b<U*CUT
    def bracket(left):
        lo=0;hi=h.b
        while hi-lo>1:
            mid=(lo+hi)//2
            v=val(p[8],I(mid,mid))
            if (v.a>U*CUT if left else v.b>=U*CUT):lo=mid
            else:hi=mid
        return lo if left else hi
    d=I(bracket(True),bracket(False))
    assert val(p[8],I(d.a,d.a)).a>U*CUT>val(p[8],I(d.b,d.b)).b
    y=[val(c,d) for c in p]
    y[8]=I(CUT)
    check(y,beta,AVG,CUT)
    return i*h+d,y
def background(beta,debug=False,n=17):
    tf,y=event(beta,n)
    g=graph(beta,False)
    t=Q(0)
    for j in range(4):
        h=Q(2**j,64)
        for _ in range(64):
            p=advance(y,I(h),g,n)
            y=[val(c,I(h)) for c in p]
            check(y,beta,0,CUT,rest=m)
            t+=h
            if debug and t*8%4==0:
                A=(y[0]+y[1])*Q(1,2);Y=A*A*y[8].inv()
                E=Y+2*A*y[2]*y[8].inv()-F0
                print(t,(A*y[9].inv()).ratio(),Y.ratio(),E.ratio(),flush=True)
    return tf,y

def orbit(beta):
    tf,y=background(beta)
    A=(y[0]+y[1])*Q(1,2);Y=A*A*y[8].inv()
    E=Y+2*A*y[2]*y[8].inv()-F0
    B=A*y[9].inv()
    z=y[8]*y[9].inv()*y[9].inv()
    assert Y.within(I(53*U//100,55*U//100))
    assert E.within(I(0,14*U//100))
    assert B.within(I(0,36*U//100))
    assert z.within(I(20*U//100,24*U//100))
    assert y[9].a>U//10
    lines=(prior/'fluid.txt').read_text(encoding='utf8').splitlines()
    row=next(l for l in lines if l.startswith('Fluid '+str(beta)+' '))
    t,r,_=[I(int(u),int(v)) for u,v in re.findall(r'\[(\d+),(\d+)\]',row)]
    assert max(tf.a,t.a)<=min(tf.b,t.b)
    assert 0<t.a and t.b<Q('.404')*U and 0<r.a and r.b<Q('.33754')*U
    def printval(z):return '[%d,%d]'%(z.a//10**26,-((-z.b)//10**26))
    return ' '.join([str(beta)]+[printval(q) for q in [Y,E,B,z,y[10]]])

def late():
    s=Q(45,400)
    lo,hi=Q('.37'),Q('.62')
    rmin=(F0/hi-1)/2
    assert rmin>Q('.83')
    assert (F0+Q('.18'))/lo<5
    assert F0-3*lo-3*Q('.18')>0 and F0+Q('.18')-3*hi<0
    assert Q('.24')*hi<Q('.45')**2
    assert (1-s)*rmin-2*s>Q('.5')
    assert 1-s>Q('.5') and Q('.18')<lo
    assert (1+Q('.36')/4)*Q('.14')<(1-s)*Q('.18')
    assert Q('.5')/(1+s)>Q('.44')
    print('Barrier checks. 0.37<Y<0.62, E<0.18, Aa3<0.45, corrected decay rate >0.44')
    w0=(1+Q('.36')/4)*Q('.14')
    assert 2*w0/((1-s)*Q('.44')*lo)<Q('2.12')
    from math import factorial
    t=Q('2.12')
    exp=sum(t**i/factorial(i) for i in range(15))+t**15/factorial(15)/(1-t/16)
    assert Q('1.55')**2>Q('2.4') and Q('1.55')*hi/Q('.53')*exp<16
    assert Q('1.6')**2*15**2>500 and 4*hi<Q('1.6')**2 and 16**2*Q('1.6')**2<9**3
    print('Future axial upper bound a3(t) < 9 t^(2/3) for all t >= 16')

def access():
    _,w=witness()
    ns=NODES+[-u for u in NODES[1:]]
    p=[w[0]]+[a/2 for a in w[1:]]*2
    assert sum(p)==1 and sum(a*n for a,n in zip(p,ns))==0
    nu=sum(a*n*n for a,n in zip(p,ns))
    v=20000000
    assert nu>v
    print('Nominal integer variance above',v)
    for mm in [1,28]:
        mass=sum(a*b for a,n in zip(p,ns) for b,k in zip(p,ns) if abs(n-k)<=mm)
        assert mass<(Q('.04859') if mm==1 else Q('.074'))
        print('Reference fidelity ceiling, blocks',mm,'<',int(mass*10**7+1),'/ 10^7')
    pi=Q('3.14159')
    assert 2*Q('.33754')/(8*pi/1000)+2<29
    H=Q(27,16);C2=(4+m)/4
    print('M, requested loss, minimum blocks, minimum time in model units')
    for M,target,tm in [(250000,Q(1,100),273000000),(250000,Q(25,10**6),273000000),
                        (56000000000,Q(25,10**6),25*10**23),
                        (2500000000000,Q(544,10**9),223*10**27)]:
        a=(v-target*400000000)*(M-1)
        assert a>0
        cnt=(M*a/(a+M**2*target)).__ceil__()
        x=4*pi*(cnt-2)/1000
        t=((1+x*C2/(3*H))**3-1)/H
        assert t>tm
        print(M,target,cnt,int(t))
    assert Q(v,v+1375000)>Q('.9356')
    print('Asymptotic accessible fraction above 0.9356 for eventual loss at most 5500000/N')
    from math import isqrt
    sums={0}
    residues=set(range(-9999,10000))
    for i in range(6):
        assert not residues.issubset(sums)
        sums={s+t for s in sums for t in ns}
    assert residues.issubset(sums)
    print('All signed remainders of magnitude below 10000 in six cells')
    for M in (250000,56000000000,2500000000000):
        bits=(M+1).bit_length()
        cells=(M//2+19999)//20000
        exact=(M//4+5001)//10000+6
        power=1
        while 271**power<100**power*M:power+=1
        R=10002+isqrt(M*power)
        assert 271**power>=100**power*M and (R-10001)**2>=M*power
        print('M, two-register bit budget, exact charge cells lower/upper, safe R, capped cells upper',
              M,2*bits,cells,exact,R,R//10000+6)

def compression():
    import numpy as np
    from math import sqrt
    prev=[{():{():1.}}]
    checks=0;sectors=0;steps=0
    for r in range(1,11):
        nxt=[{} for _ in range(r+1)]
        for k,rows in enumerate(prev):
            q=k-(r-1)//2
            for path,row in rows.items():
                j=sum(path)
                for s in (0,1):
                    kp=k+s
                    v=2*kp-r
                    assert kp-r//2==q+s-(1-r%2)
                    sa=sqrt((j+1+v)/(2*(j+1)));sb=sqrt((j+1-v)/(2*(j+1)))
                    for inc,coef in ((1,sa if s else sb),(-1,-sb if s else sa)):
                        if not coef:continue
                        assert j+inc>=abs(v)
                        dest=nxt[kp].setdefault(path+(inc,),{})
                        for string,c in row.items():
                            key=string+(s,)
                            assert key not in dest
                            dest[key]=c*coef
                        steps+=1
        prev=nxt
        if r%2:continue
        basis=sorted(nxt[r//2])
        words=[];maps=[]
        for k,rows in enumerate(nxt):
            w=sorted({u for row in rows.values() for u in row})
            assert len(w)==len(rows)
            words.append(np.array(w))
            v=np.array([[rows.get(path,{}).get(u,0.) for u in w] for path in basis])
            maps.append(v)
            assert abs(v.T@v-np.eye(len(w))).max()<1e-12
            assert abs(v[basis.index((1,)*r)]-1/sqrt(len(w))).max()<1e-12
            sectors+=1
        for k in range(r+1):
            v=np.eye(len(words[k]))
            h=k
            while h!=r//2:
                g=h+(1 if h<r//2 else -1)
                L=np.array((abs(words[g][:,None,:]-words[h][None,:,:]).sum(axis=2)==1),float)
                a,b,c=np.linalg.svd(L,full_matrices=False)
                assert b.min()>.1
                v=a@c@v
                h=g
                checks+=1
            assert abs(maps[r//2]@v-maps[k]).max()<1e-12
    print('Schur transition branches, sectors, direct polar steps',steps,sectors,checks)
    print('All charge identities, Dicke rows, isometries and polar products through M=10 checked')

if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    print('Post-cutoff duration 15. Enclosures in millionths for Y, E, Aa3, z, chi')
    with ProcessPoolExecutor(max_workers=3) as pool:
        for row in pool.map(orbit,CASES):print(row)
    late()
    access()
    compression()
