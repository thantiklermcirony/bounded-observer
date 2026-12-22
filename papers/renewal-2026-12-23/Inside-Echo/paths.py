"""Two path coordinates for one generator. Independent checks with real and complex bases."""
from experiment import *
from scipy.linalg import eigh_tridiagonal
from fractions import Fraction as F
from math import factorial as fact,comb,prod as product
def discrete(n):
    prev=None
    for j in range(n):
        def raw(x):
            return product((x-a)*(x-n-a) for a in range(j))
        def monic(x):
            return F(fact(j)*sum((-1)**(j-k)*comb(j,k)*raw(x+k)
                                 for k in range(j+1)),fact(2*j))
        row=[monic(x) for x in range(n)]
        for k in range(j):assert sum(u*x**k for x,u in enumerate(row))==0
        norm=sum(y*y for y in row)
        assert norm==F(fact(j)**4*comb(n+j,2*j+1),fact(2*j))
        if prev is not None:assert norm/prev==F(j*j*(n*n-j*j),4*(4*j*j-1))
        prev=norm
def path(n,b):
    d,U=eigh_tridiagonal(np.full(n,b),links(n))
    check(d,b+(2*np.arange(n)+1-n)*pi/n)
    check(U[0]**2,1/n)
def frame(m):
    r=2*m
    H,A=chain(m)
    f=law(H,A)
    gam=[f(k) for k in range(r)]
    d=len(H)
    for i,g in enumerate(gam):
        for j,h in enumerate(gam):
            check(bracket(g,h),eye(d)*(i==j))
    for x in [.231,np.sqrt(2),m-.34,r+.32]:
        check(f(x),sum(model(m,x-j)*q for j,q in enumerate(gam)))
    a=[(g+1j*h)/2 for g,h in zip(gam,gam[m:])]
    def inner(u,v):return 2*trace(u.conj().T@v)/d
    dh=[u@H-H@u for u in a]
    h=np.array([[inner(v,w) for v in a] for w in dh])
    check(h,h.conj().T)
    check(expm(-1j*m*h),-1j*eye(m))
    gen=sum(h[j,k]*u.conj().T@v for j,u in enumerate(a) for k,v in enumerate(a))
    check(H,gen-eye(d)*trace(gen)/d)
    M=np.zeros((m,m),complex)
    M[0,0]=1
    prev=0
    b=(-1)**(m-1)*pi/(2*m)
    for j,k in enumerate(links(m)):
        y=M[j]@h-b*M[j]-prev*M[j-1]
        check(np.linalg.norm(y),k)
        M[j+1]=y/k
        prev=k
    check(M@M.conj().T,eye(m))
    check(M@h@M.conj().T,b*eye(m)+np.diag(links(m),1)+np.diag(links(m),-1))
    tag=-1j*gam[0]@gam[m]
    first=-1j*modes(m)[0]@modes(m)[1]
    return abs(scalar(first@tag)/d)
if __name__=='__main__':
    for n in range(2,25):discrete(n)
    print('Exact rational polynomial norms, orthogonality and link ratios passed for n=2..24.')
    for m in range(2,129):
        path(2*m,0.)
        path(m,(-1)**(m-1)*pi/(2*m))
    print('Equal endpoint weights and both spectra passed for m=2..128.')
    print('slots   full Hilbert dimension   absolute tag overlap in the two paths')
    for m in range(2,7):
        print('%4d %20d %24.6f'%(m,2**m,frame(m)))
