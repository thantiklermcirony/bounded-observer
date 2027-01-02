"""R597. One-bit assisted reading with additional local Gaussian dephasing.
Only exact rational bounds and outward integer intervals decide comparisons.
"""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import sys,re

here=Path(__file__).resolve().parent
root=here.parent
if not (root/'Draft-R595').is_dir():root=here.parents[1]/'outputs'
for path,digest in [
 ('Draft-R595/fluid.py','274b44ac4bc3cf0f958e151fb4645634002a37a8aca1fb14b97c363b10ce4ef3'),
 ('Draft-R595/fluid.txt','a3a76e5c31beaa11d63f4acfc25afecfc9d99586ab9e6be6b543b96b1e1a3c74'),
 ('Draft-R595/spectrum.py','3d5eca3da7de96ab4841d3dff3af0883ecf77e21304d03d28d4b04332745f1f6'),
 ('Draft-R596/message.txt','a6ca8ead9814e52cafca22fb70c6c40da040310ed671cecf9149a6712bc11bd3'),
 ('Draft-R596/message.py','06245828e80d7a75a51b9bab66a44ce23297fdd7b8b5bce2c66b7ed2218b5098'),
 ('Draft-R596/proper.txt','e6a8737e650c92c5f4efc93250d37919340eaa13e8b0a460dcd1f71f899023bc'),
 ('Draft-R596/nonlinear.py','aa92e50eb5bc2fa50ad99e4a4c6a422b027baaeadf3f0bf442a27b75411603bb'),
 ('Draft-R596/nonlinear.txt','b8f8b2efb169c994ad92a1842ddd69f93e4a470f18f7110d627a89741c4d54e7'),
 ('Draft-R596/bounds.txt','225d9032bdf45c857ff85da81fbd7fc0b1c915bafdc58a9312facf5bdc41f61a')]:
    assert sha256((root/path).read_bytes()).hexdigest()==digest,path
sys.path.insert(0,str(root/'Draft-R595'))
from spectrum import phases,trig_mid,witness,inverse
from fluid import I,U

def hi(z):return F(z.b,U)
def lo(z):return F(z.a,U)
def mag(z):return max(hi(z),-lo(z))
def rootup(x):return hi(I(x).sqrt())
def rootdown(x):return lo(I(x).sqrt())

# R596 nonlinear comparison improved using the covariance spectrum.
def moments():
    # Use R596's proved total < 8 and 0.01342 four-bit MSE bound. Check
    # Lambda and the isotropic C explicitly from independent proper-time jets.
    txt=(root/'Draft-R596/proper.txt').read_text(encoding='utf8')
    rows=re.findall(r'(?m)^Response \S+ \[(-?\d+),(-?\d+)\] \[(\d+),(\d+)\]$',txt)
    assert len(rows)==6
    for row in rows:
        l,h,u,v=map(int,row)
        assert 51027*10**16 < -160000000*h <= -160000000*l < 51041*10**16
        assert 0 < 80000000*u <= 80000000*v < 504*10**16
    a=F(7,2);g=F(3,2);d=F('.025');om=320_000_000
    gain=F('3.26');A=F('.000373');B=F('.0064');C=F('.0143')
    tr=2*(a*a+1/a**2)+12*(g*g+1/g**2)
    r=a*a/tr
    m=2*om*B**2*d**2/tr
    r2=(r+2*r*m+m*m)/(1+m)**2
    r3=(r*r+3*r*r*m+3*r*m*m+m**3)/(1+m)**3
    f=rootup((1+6*r2+8*r3)/15)
    D2=tr*(gain**2+1)/(2*om)+(gain*B*d)**2
    h3=3*2*F('2.69')*F(25,64)/F('4.46')**2*A
    hx=3*F('2.24')/F('4.46')*A
    other=F('.001')+om*rootup(15)*(C*d*D2/2+h3*d**3/6+hx*d*d*rootup(D2)/2)
    total=8*f+(1-f)*other
    print('Husimi bounds r %.10g m %.10g sixth-moment norm multiplier %.10g'%(r,m,f))
    print('Nonspatial and tail allowance %.10g, full-state norm coefficient < %.8f'%(other,total+F(1,10**8)))
    assert r<1 and f<1 and total<F('4.2')

# Upper decoder B=U0 H, where U0 projects the derivative waveforms
# orthogonally away from the six ideal waveform columns.
H=[
 [11345008022,1416040201,781895256,40409474,2677766689,1363871777],
 [1416040201,19808724029,7807695806,-583452060,602069827,7689638250],
 [781895256,7807695806,16075586741,-929867006,242082719,983853855],
 [40409474,-583452060,-929867006,10076240205,17741505,-170059855],
 [2677766689,602069827,242082719,17741505,10922306815,551895993],
 [1363871777,7689638250,983853855,-170059855,551895993,15467774536]]
H=[[F(v,10**10) for v in row] for row in H]
# Lower certificate, an arbitrary positive definite matrix on three columns.
B=[[794969,-358244,-365428],[-358244,796445,133222],[-365428,133222,829992]]
B=[[F(v,10**6) for v in row] for row in B]
J=(1,2,5)

def frame(nodes,p,v):
    n=range(6)
    ph=phases()
    A=[[I(0) for _ in n] for _ in n]
    W=[[I(0) for _ in n] for _ in n]
    sv=I(v).sqrt().inv()
    for i in n:
        for j in n:
            for y,w in zip(nodes,p):
                s,c=trig_mid((ph[i]-ph[j])*10**6*y)
                A[i][j]+=s*(w*y/320)*sv
                W[i][j]+=c*(w*(y/320)**2/v)
    # Residual Gram. Polar adjustment to R changes QQ* by < 5e-12.
    pad=I(-5*10**20,5*10**20)
    gram=[[W[i][j]-sum(A[k][i]*A[k][j] for k in n)+pad for j in n] for i in n]
    D=[[sum(gram[i][k]*H[k][j] for k in n) for j in n] for i in n]
    Fm=[[sum(D[k][j]*H[k][i] for k in n) for j in n] for i in n]
    scale=F('1.0000001')
    assert max(sum(mag(z) for z in row) for row in Fm)<scale
    assert min(lo(D[i][i]) for i in n)>0
    losses=[1-lo(D[i][i])**2/scale for i in n]
    assert max(losses)<F('.373')
    print('Derivative mode decoder failure upper bounds',' '.join('%.7f'%(v+F(1,10**7)) for v in losses))
    # Three-label dual.
    a,b,c=B[0];_,d,e=B[1];_,_,f=B[2]
    assert a>0 and a*d>b*b and a*d*f+2*b*c*e>a*e*e+d*c*c+f*b*b
    k=1/(1/a+1/d+1/f)
    priors=[k/a,k/d,k/f]
    assert sum(priors)==1
    inv=inverse(B)
    dual=hi(sum(gram[i][j]*inv[l][h] for l,i in enumerate(J) for h,j in enumerate(J))*k)
    weighted=sum(t*sum(mag(A[i][j])+F('2e-12') for i in n) for t,j in zip(priors,J))
    assert dual<F('.652') and weighted<F('.57')
    print('Three-label dual upper bound %.10f, weighted off-axis sum %.10f'%(dual,weighted))
    return A

def lower(v,m4,m6):
    n=10**6
    s=2*(504+100000)+4*51041**2*v
    assert 4*51027**2*v**2*F(n-1,n)>F('61.5')**2
    e=(s/2+51041)*rootup(m4)
    odd=(s/2+51041)*rootup(m6/v)
    assert e<3100 and odd<7400
    t=29+F('4.2')
    eps=t/1000+F(3100,n)+F('2e-12')
    u=(t/F('61.5')+F(7400,n))**2
    l=1-F('.652')-2*F('.57')*eps-F('4e-12')
    print('Assuming all isolated errors <= 841/N forces weighted failure >= %.9f and <= %.9f'%(l,u))
    assert u<l

def upper(x,v,m4,m6,budget):
    n=10**6
    # Absolute first moment via cosine comparison on [0,650].
    assert max(x)**2*650**2<F('1.5')**2*v*(n-1)
    assert m4/(24*v*v)<F(1,8)-F(650**2,48*(n-1))
    assert rootdown(F(2)/F('3.142'))-2/(F('3.14')*650)>F('.796')
    b0=F('.799');b1=F('.801')
    assert b0<F(4,5)*F(51034,51041) and F(4,5)*F(51034,51027)<b1
    # The maximum quadratic bound is at b1.
    m2=1+b1*b1-2*b1*F('.796')
    e4=b1**4+F(4*4**4,6**6)*15/b0**2
    e6=b1**6+F(4*6**6,8**8)*105/b0**2
    A2=4*51041**2*v;G=2*(504+budget)
    T2=A2*m2+G
    T4=A2**2*e4+6*A2*G*m2+3*G**2
    T6=A2**3*e6+15*A2**2*G*e4+45*A2*G**2*m2+15*G**3
    even=rootup(T4*m4)/2000+F('.03')
    odd=rootup(F('.373')*T2*v)+rootup(T6*m6)/(6*n)
    tot=(rootup(even**2+odd**2)+F('4.2')+7*rootup(m4)/1000)**2
    print('ND <= %d. Even and odd amplitudes %.8g %.8g. One-bit upper bound %.9f'%(budget,even,odd,tot))
    assert tot<(800 if budget else 744)

def floor(nodes,p,v,m4,m6,A):
    # Gaussian dephasing, one retained cell, ideal waveform input.
    c=F('.00038')
    u=(rootup(c/(2*v))+rootup(m6/v))**2
    l=1-F('.652')-2*F('.57')*(rootup(c)+rootup(m4)+F('2e-12'))-F('4e-12')
    assert u<l
    print('Nominal ideal Gaussian floor at least 0.00038 * min(D,1), bounds %.9g < %.9g'%(u,l))
    # Perturb each combined probability by the certified R595 allowance.
    pchange=F('.002145')
    lo2,hi2=[v+k*pchange*sum((x/320)**2 for x in nodes) for k in (-1,1)]
    hi4=m4+pchange*sum((x/320)**4 for x in nodes)
    hi6=m6+pchange*sum((x/320)**6 for x in nodes)
    assert lo2>0
    ph=phases()
    def overlap(i,j):
        t=[trig_mid((ph[i]-ph[j])*10**6*x)[0]*(x/320) for x in nodes]
        g=sum(y*w for y,w in zip(t,p))
        return (max(lo(g),-hi(g))-pchange*sum(map(mag,t)))/rootup(hi2)
    s=[overlap(i,j) for j,i in enumerate((5,2,5,2,0,2))]
    assert min(s)>F('.0083')
    assert all(max(-hi(A[j][i]),lo(A[j][i]))>F('.03') for j,i in enumerate((5,2,5,2,0,2)))
    c=F('.00016')
    u=(rootup(c/(2*lo2))+rootup(hi6/lo2))**2
    l=sum((overlap(i,2)-rootup(c)-rootup(hi4))**2 for i in (1,5))
    assert all(overlap(i,2)>rootup(c)+rootup(hi4) for i in (1,5))
    assert u<l
    print('Exact ideal Gaussian floor at least 0.00016 * min(D,1), bounds %.9g < %.9g'%(u,l))
    # For unequal dephasing powers with maximum D <= 1.
    c=F('2e-8')
    assert rootup(c/(2*lo2))+rootup(hi6/lo2)+rootup(c)+rootup(hi4)<F('.0083')
    print('Both codes, unequal D_j <= 1, ideal floor at least 2e-8 * max(D_j)')
    # Asymptotic one-bit absolute reduction for fixed weak common leakage.
    meansign=F(4,5)
    phase=4*lo2*(2*51027*51034*meansign*rootdown(2/F('3.142'))-51034**2*meansign**2)
    for name,D,gap,target in [('nominal',F('1e-4'),F('.03'),F('.5')),('exact',F('1e-7'),F('.0083'),F('.08'))]:
        eps=rootup(2*hi2*D)+F('3e-12')
        assert gap>eps
        lower=phase*(lo2*(gap-eps)**2-rootup(hi4)*eps)
        print('%s at D <= %.2g, asymptotic gain coefficient lower bound %.8g'%(name,D,lower))
        assert lower>target


def multi(v,m4):
    # Four bits as in R596, or the exact sum, with improved norm bound.
    for budget in [0,100000]:
        for name,rms,limit in (
            ('Four bits',rootup(F('.01342')),304 if budget else 131),
            ('Exact sum',F(0),233 if budget else 26)):
            lead=2*(504+budget)*v+4*v*v*(7+51034*rms)**2+49*m4/10**6
            tot=(rootup(lead)+F('4.2')+F('.03'))**2
            print('ND <= %d. %s upper bound %.9f'%(budget,name,tot))
            assert tot<limit

def main():
    moments()
    nodes,p=witness()
    x=[y/320 for y in nodes]
    v,m4,m6=[sum(w*t**k for w,t in zip(p,x)) for k in (2,4,6)]
    assert m4<3*v**2 and max(x)**2<5*v
    A=frame(nodes,p,v)
    lower(v,m4,m6)
    for budget in [0,100000]:
        upper(x,v,m4,m6,budget)
    multi(v,m4)
    floor(nodes,p,v,m4,m6,A)
if __name__=='__main__':main()
