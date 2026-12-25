"""One pump quantum, three sites, two rails. Exact rational crossing certificate."""
from fractions import Fraction as F
from math import factorial as fac, isqrt

def atan(d):
    return tuple(sum(F((-1)**k,(2*k+1)*d**(2*k+1)) for k in range(n)) for n in (18,19))

L=10**20
a,b=atan(5)
c,d=atan(239)
pi=(16*a-4*d,16*b-4*c)
r=isqrt(3*L**2)
s=(F(r,L),F(r+1,L))
e=sum(F(2**(2*k),fac(2*k)) for k in range(20))
ch=(e,e+2*F(2**40,fac(40)))
def approximate(lo,hi):
    x=round(L*lo)
    assert 0<=hi-lo<F(1,2*L) and max(abs(F(x,L)-v) for v in (lo,hi))<=1/F(L)
    return x

speed=approximate(pi[0]/(3*s[1]),pi[1]/(3*s[0]))
slow=approximate(pi[0]/(9*s[1]),pi[1]/(9*s[0]))
centre=approximate(1/(2*s[1]),1/(2*s[0]))
tail=approximate(1/(2*s[1]*ch[1]),1/(2*s[0]*ch[0]))
dim=19
A=[[0]*dim for _ in range(dim)]
def edge(i,j,v):
    A[i][j]+=v
    A[j][i]-=v
for rail in [0,1]:
    def index(i,j):return 1+9*rail+3*(i%3)+(j%3)
    for i in range(3):
        edge(index(i,i),0,[tail,centre,tail][i])
        for j in range(3):
            edge(index(i+1,j),index(i,j),speed)
            edge(index(i,j+1),index(i,j),-slow)
assert max(sum(map(abs,row)) for row in A)<2*L
assert sum((abs(v)+1)**2 for v in A[0])*10000<44**2*L**2

def certified(t):
    # Evaluate sum through n=96 in integers. Norm tail <= (2t)^97/97!.
    h=t.numerator
    g=L*t.denominator
    x=[1]+[0]*18
    u=v=1
    for k in range(1,97):
        x=[h*sum(w*y for w,y in zip(row,x)) for row in A]
        u=u*g*k+x[0]
        v=v*g*k
    z=F(u,v)
    err=t*dim/L+(2*t)**97/fac(97)
    assert err<F(2,10**18)
    print('T %.8f    pump amplitude %+.12f    absolute certificate error < 2e-18 before rounding'%(
          float(t),float(z)))
    return z-err,z+err

if __name__=='__main__':
    assert certified(F('7.27270022'))[0]>0
    assert certified(F('7.27270024'))[1]<0
    assert certified(F(10))[1] < F(-29,100)
    print('Certified zero in (7.27270022,7.27270024). Pump amplitude slope magnitude < 0.44.')
    import os
    for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
        os.environ[key]='1'
    import numpy as np
    from scipy.sparse.linalg import expm_multiply
    from scipy.sparse import csr_matrix
    # Include all four rail pairings on the two sign branches. 37 bare states.
    for sign in (1,-1):
        shift=np.roll(np.eye(3),1,axis=0)
        R=np.pi/(3*np.sqrt(3))*(shift-shift.T)
        V=np.diag(1/(2*np.sqrt(3)*np.cosh([-2.,0.,2.]))).ravel()
        free=np.kron(R,np.eye(3))-np.kron(np.eye(3),R)/3
        G=np.zeros((37,37))
        G[1:,1:]=np.kron(np.eye(4),free)
        full=np.kron(G,np.eye(9))
        labels=[0]
        good=np.zeros(333,dtype=bool)
        for i,(b,a) in enumerate([(1,1),(1,-1),(-1,1),(-1,-1)]):
            tag=(b%3)*3+(a%3)
            good[tag::9]=(b*a==sign)
            labels+=[tag]*9
            if b*a==sign:
                M=np.kron(np.linalg.matrix_power(shift,b),np.linalg.matrix_power(shift,a))
                for j,val in enumerate(V):
                    p=1+i*9+j
                    G[p,0]=val; G[0,p]=-val
                    full[9*p:9*p+9,:9]=M*val
                    full[:9,9*p:9*p+9]=-M.T*val
        G,full=map(csr_matrix,(G,full))
        y=np.eye(37)[0]
        x=np.zeros(333);x[0]=1
        reads=x.copy()
        print('branch %+d,   T       single success   all coarse reads so far'%sign)
        last=0
        for t in [7.17270023,7.27270023,7.37270023,10.,20.]:
            y=expm_multiply(G*(t-last),y)
            x=expm_multiply(full*(t-last),x)
            reads=expm_multiply(full*(t-last),reads)
            last=t
            reads[~good]=0
            expect=np.zeros_like(x)
            expect[np.arange(37)*9+labels]=y
            assert np.linalg.norm(x-expect)<1.e-11
            success=x[good]@x[good]
            assert abs(success+y[0]**2-1)<1.e-11
            print('              %11.8f  %.9f        %.9f'%(t,success,reads@reads))
