"""R368. One synthetic trajectory. Python standard library only."""
from fractions import Fraction as F
from math import sqrt, log
from random import Random
from itertools import product

N=200000
ALPHA=.01
SEED=368
I=((1,0),(0,1))
X=((0,1),(1,0))
Y=((0,-1j),(1j,0))
Z=((1,0),(0,-1))
P=(I,X,Y,Z)
names=[a+b for a,b in product('IXYZ',repeat=2)]

def kron(A,B):
    return [[A[i//2][j//2]*B[i%2][j%2] for j in range(4)] for i in range(4)]

def mul(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]

def adj(A):
    return [[x.conjugate() for x in row] for row in zip(*A)]

def coeff(A,B,den):
    # Only Gaussian integers, products and sums below 2**53.
    z=sum(a.conjugate()*b for u,v in zip(A,B) for a,b in zip(u,v))
    assert z.imag==0 and z.real==int(z.real)
    return F(int(z.real),len(A)*den)

paulis=[kron(a,b) for a,b in product(P,repeat=2)]

def wait(target):
    # U = exp[-i theta (lambda XI + .6 XZ + .8 IX)].
    M=[[0]*4 for _ in range(4)]
    for s in (-1,1):
        phase=3-4j*s if target else 5
        a=((1,s),(s,1))
        b=((15-12j*s,-16j),(-16j,15+12j*s))
        z=kron(a,b)
        for i,j in product(range(4),repeat=2):
            M[i][j]+=phase*z[i][j]
    assert mul(M,adj(M))==[[250**2*(i==j) for j in range(4)] for i in range(4)]
    return M

def ptm(M,den):
    # Columns are the coefficients of M^dagger P M.
    return list(zip(*[[coeff(p,mul(mul(adj(M),q),M),den**2) for p in paulis]
                       for q in paulis]))

def solve(T,b):
    A=[[F(i==j)-T[i][j] for j in range(1,16)]+[b[i]] for i in range(1,16)]
    for k in range(15):
        m=next(i for i in range(k,15) if A[i][k])
        A[k],A[m]=A[m],A[k]
        A[k]=[x/A[k][k] for x in A[k]]
        for i in range(15):
            if i!=k:
                A[i]=[x-A[i][k]*y for x,y in zip(A[i],A[k])]
    h=[F(0)]+[row[-1] for row in A]
    assert all(h[i]-sum(t*x for t,x in zip(T[i],h))==b[i] for i in range(1,16))
    return h

# K+ and K- have common denominator 325. Both are invertible.
Kp=((300,0),(0,125))
Km=((120,-84),(35,288))
def signed(a,b):
    return coeff(a,mul(mul(Kp,b),adj(Kp)),325**2)-coeff(a,mul(mul(Km,b),adj(Km)),325**2)
bz,cz=signed(I,Z),signed(Z,I)
d=bz*cz
assert bz==F(119,169) and cz==bz*F(576,625)

def certify(target):
    U=wait(target)
    A=ptm(U,250)
    V=ptm(mul(U,U),250**2)
    Xp=ptm(kron(X,I),1)
    Zp=ptm(kron(Z,I),1)
    # Equal singleton weights .1, empty probe .2, U probe .3.
    T=[[F((i==j)+Xp[i][j]+Zp[i][j]+A[i][j]+V[i][j]
          +(2*(i==j)+3*A[i][j])*(i<4 and j<4),10)
          for j in range(16)] for i in range(16)]
    assert T[0]==[1]+[0]*15 and [a[0] for a in T]==T[0]
    # f_U = .3 d (I tensor C), C extracted from U^dagger ZI U.
    g=[F(3,10)*d*A[12+i][12] if i<4 else F(0) for i in range(16)]
    h=solve(T,g)
    H=sum(map(abs,h))
    if target:
        check_branches(U,g,T,h)
    print(('target' if target else 'rival'),'a_U',A[12][12],'score mean %.9f'%g[0])
    print(' h',[(names[i],str(x)) for i,x in enumerate(h) if x])
    print(' certified norm <= %.9f'%H)
    return float(H),float(A[12][12])

def check_branches(U,g,T,h):
    # Enumerate both probe words with every independent Pauli and outcome
    # choice. Check the signed effects and averaged evolution of h directly.
    def scaled(A,w):
        return [[z*w for z in row] for row in A]
    def add(A,B):
        return [[u+v for u,v in zip(a,b)] for a,b in zip(A,B)]
    def operator(coefs):
        R=scaled(paulis[0],0)
        for b,z in zip(paulis,coefs):
            if z:R=add(R,scaled(b,float(z)))
        return R
    def compare(A,B):
        assert max(abs(A[i][j]-B[i][j]) for i,j in product(range(4),repeat=2))<1e-11
    U=scaled(U,1/250)
    I4=paulis[0]
    O=operator(h)
    R=scaled(I4,0)
    for B in (I4,kron(X,I),kron(Z,I),U,mul(U,U)):
        R=add(R,scaled(mul(mul(adj(B),O),B),.1))
    slots=[]
    chi=(1,-1,-1,1)
    for i,j in product(range(4),repeat=2):
        for s,K in ((1,Kp),(-1,Km)):
            K=scaled(kron(mul(mul(P[j],K),P[i]),I),1/325)
            slots.append((s*chi[i],s*chi[j],K))
    for p,W,want in ((.2,I4,scaled(I4,.2*float(d))),(.3,U,operator(g))):
        C=scaled(I4,0)
        M=scaled(I4,0)
        for (_,a,B),(b,_,D) in product(slots,repeat=2):
            L=mul(D,mul(W,B))
            F0=scaled(mul(adj(L),L),p/256)
            M=add(M,F0)
            C=add(C,scaled(F0,a*b))
            R=add(R,scaled(mul(mul(adj(L),O),L),p/256))
        compare(C,want)
        compare(M,scaled(I4,p))
    compare(R,operator([sum(a*b for a,b in zip(row,h)) for row in T]))
    print('2048 probe branches checked against signed effects and T* h')

def evolve(M,u):
    a,b,c,e=u
    return tuple(v*a+w*b+x*c+y*e for v,w,x,y in M)

def pauli(q,u):
    # Drop overall phase of Y.
    a,b,c,e=u
    if q==0:return u
    if q==1:return c,e,a,b
    if q==2:return c,e,-a,-b
    return a,b,-c,-e

def measure(u,rng):
    a,b,c,e=u
    p=(144*(abs(a)**2+abs(b)**2)+25*(abs(c)**2+abs(e)**2))/169
    if rng.random()<p:
        out=(300*a,300*b,125*c,125*e)
        y=1
    else:
        out=(120*a-84*c,120*b-84*e,35*a+288*c,35*b+288*e)
        y=-1
    norm=sqrt(sum(abs(v)**2 for v in out))
    return tuple(v/norm for v in out),y

def trajectory():
    rng=Random(SEED)
    U=[[v/250 for v in row] for row in wait(True)]
    psi=(.6,0,0,.8j)
    totals=[0,0]
    uses=[0]*7
    chi=(1,-1,-1,1)
    for _ in range(N):
        q=rng.randrange(10)
        if q<5:
            uses[q]+=1
            if q==1:psi=pauli(1,psi)
            if q==2:psi=pauli(3,psi)
            if q>=3:psi=evolve(U,psi)
            if q==4:psi=evolve(U,psi)
            continue
        j=int(q>=7)
        uses[5+j]+=1
        a,b,c,e=(rng.randrange(4) for _ in range(4))
        psi,s=measure(pauli(a,psi),rng)
        psi=pauli(b,psi)
        if j:psi=evolve(U,psi)
        psi,t=measure(pauli(c,psi),rng)
        psi=pauli(e,psi)
        totals[j]+=s*t*chi[b]*chi[c]
    print('uses I X Z U V empty probe-U',*uses)
    print('raw signed totals',*totals)
    assert abs(sum(abs(x)**2 for x in psi)-1)<1e-10
    return totals

def radius(norm):
    return (1+norm)*sqrt(2*log(4/ALPHA)/N)+2*norm/N

if __name__=='__main__':
    print('Synthetic stream, seed',SEED,'blocks',N,'simultaneous coverage',1-ALPHA)
    print('b_z',bz,'c_z',cz,'d',d,'%.9f'%d)
    t,a=certify(True)
    r,b=certify(False)
    x,y=trajectory()
    dh,nh=x/(.2*N),y/(.3*N)
    dr,nr=radius(0)/.2,radius(max(t,r))/.3
    print('d %.9f +/- %.9f'%(dh,dr))
    print('d*a_U %.9f +/- %.9f'%(nh,nr))
    assert dh>dr
    ends=[(nh+i*nr)/(dh+j*dr) for i,j in product((-1,1),repeat=2)]
    print('ratio %.9f, interval [%.9f, %.9f]'%(nh/dh,min(ends),max(ends)))
    assert min(ends)<=a<=max(ends)<b
    print('Target inside, rival outside. No hidden reset.')
