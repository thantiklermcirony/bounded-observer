"""A spectral classifier with no orientation labels. Python 3.11; no network."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
import sys
sys.dont_write_bytecode=True
here=Path(__file__).resolve().parent
parent=here.parent/'Draft-R594'
if not (parent/'helix.py').is_file():
    parent=here.parents[1]/'outputs'/'Draft-R594'
assert sha256((parent/'helix.py').read_bytes()).hexdigest()=='e9b31d609c8b9888576c10e5f746d3b3c63ceb1229262de6bd5e49f36f63a757'
sys.path.insert(0,str(parent))
from helix import I,T,U,start,rhs,taylor,check,K,BEAM
if not __debug__:raise RuntimeError('Enable assertions')
# Closed bounds in millionths, sorted by gas bias, in 15/128 <= t <= 20/128.
table=[
    (Q(-1),518700,524600,484300,491700),
    (Q(-1,2),499500,500800,463500,465900),
    (Q(-1,3),492200,493800,456600,457600),
    (Q(0),476200,481000,439300,443500),
    (Q(1,2),452200,461700,413300,422600),
    (Q(1),469100,471600,431400,433100)]
unit=10**6
def horner(a,s):
    r=a[-1]
    for p in a[-2::-1]: r=p+s*r
    return r

def sources(state,beta,beam):
    """T_ii and T_00 with shared positive factor D removed."""
    L=state[3:6]
    rho=state[9]*beam+1
    press=[0,0,state[9]*beam]
    for j,wt in enumerate((2+2*beta,2-2*beta)):
        *p,u=state[11+4*j:15+4*j]
        r=[l*q*q for l,q in zip(L,p)]
        rho=rho+(sum(r)+1)*u*wt
        press=[c+t*u*wt for c,t in zip(press,r)]
    return press,rho

def margins(x,beta,lo,hi,beam):
    press,rho=sources(x,beta,beam)
    i=1 if beta==1 else 0
    q,r=[press[j] for j in range(3) if j!=i]
    tracer=sum(press)-rho*Q(630800,unit) if beam else rho*Q(624500,unit)-sum(press)
    return [tracer,q-press[i],r-press[i],rho,rho*Q(hi,unit)-q-r,q+r-rho*Q(lo,unit)]

def cover(y,beta,lo,hi,j,beam):
    N=6
    step=I(Q(1,128))
    duration=I(0,step.b)
    box=[x+I(-10*U,10*U)*step for x in y]
    reach=[x+p*duration for x,p in zip(y,rhs(box,beta,K,beam))]
    assert all(r.within(z) for r,z in zip(reach,box))
    assert min(z.a for z in box[:6]+box[8:10]+[box[14],box[18]])>0
    assert (sum(box[:3])*box[8]).b<4*U
    exact=taylor(y,beta,N-1,K,beam)
    allbox=taylor(box,beta,N,K,beam)
    if 15<=j<20:
        head=margins([T(u) for u in exact],beta,lo,hi,beam)
        tail=margins([T(u) for u in allbox],beta,lo,hi,beam)
        for a,b in zip(head,tail):
            m=horner(a.v+[b.v[-1]],duration)
            assert m.a>0,(j,beta,a.v[0],m)
    return [horner(e+[b[-1]],step) for e,b in zip(exact,allbox)]

def run(beta,lo,hi,beam):
    y=list(map(I,start()))
    if not beam:
        H=I(Q(19,16)).sqrt()
        y[:3]=[H+Q(3,4),H-Q(3,4),H]
    D=[]
    for j in range(21):
        check(y,beta,K,beam)
        D.append(y[8])
        if j<20:y=cover(y,beta,lo,hi,j,beam)
    assert D[17].a>I(Q(67,100)).b and D[20].b<I(Q(65,100)).a
    print('beta',str(beta),'band',lo,hi,'D at steps 17/20',
          ' '.join('[%d,%d]'%(D[i].a*unit//U,-((-D[i].b*unit)//U)) for i in [17,20]))

def onset():
    expansion=[]
    for beta,pos in ((Q(1,2),0),(Q(1),1)):
        series=taylor(list(map(Q,start())),beta,2)
        press,rho=sources([T(v) for v in series],beta,BEAM)
        assert press[pos].v[1]<press[1-pos].v[1] and press[pos].v[0]<press[2].v[0]
        total=sum(press)-press[pos]
        c=[]
        for n in range(3):
            c.append((total.v[n]-sum(c[l]*rho.v[n-l] for l in range(n)))/rho.v[0])
        expansion.append(c)
    assert expansion[0][:2]==expansion[1][:2]==[Q(301,621),Q(-96,529)]
    gap=expansion[1][2]-expansion[0][2]
    assert gap==Q(97814,128547)
    print('Biases 1 and 1/2 have equal initial J and slope, second-order gap',gap)

def main():
    onset()
    print('All bands and D entries in millionths')
    for beam in [BEAM,0]:
        print('Beam',beam,'trace ratio', 'above 630800' if beam else 'below 624500')
        cases=[(row[0],*row[1:3]) if beam else (row[0],*row[3:]) for row in table]
        for case in cases:run(*case,beam)
        bands=sorted(cases,key=lambda r:r[1])
        gaps=[v[1]-u[2] for u,v in zip(bands,bands[1:])]
        print('Gaps in millionths',gaps)
        assert min(gaps)>4000
    assert 624500+2000<627650<630800-2000
    # Positive partial sum below exp(8) bounds tail by 1/2500.
    from math import factorial
    assert sum(Q(8**i,factorial(i)) for i in range(16))>2500
    assert Q(4,512)+Q(2,1000)<Q(1,100)
    assert Q(1,2500)+Q(16,10000)==Q(2,1000)
    print('Trigger lag plus error',Q(4,512)+Q(2,1000),'response tail below 1/2500')
    print('Twelve cases separated, 2000 millionths per score accepted')
if __name__=='__main__':main()
