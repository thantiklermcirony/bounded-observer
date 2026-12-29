"""Conserved spin experiment, independent of the spectral-chain implementation."""
from fractions import Fraction as F
from itertools import combinations
from math import pi, comb, sqrt, exp
import numpy as np

def families(m,b):
    assert m>=2 and b%2==1 and b>=1
    return [[(F(b+2*j,b+m),(b+2*j)*comb(m,j))
             for j in range(start,m+1,2)] for start in range(2)]

def moment(row,k):
    return sum(n*r**k for r,n in row)/sum(n for r,n in row)

def arithmetic():
    for m in range(2,24):
        for b in (1,3,2*(m//2)+1):
            a,c=families(m,b)
            assert sum(n for r,n in a)==sum(n for r,n in c)==(b+m)*2**(m-1)
            assert moment(a,-1)==1
            for k in range(-1,m-1):
                assert moment(a,k)==moment(c,k)
            assert moment(a,m-1)!=moment(c,m-1)
            for i,row in enumerate((a,c)):
                for r,n in row:
                    assert (r*(b+m))%4==(b+2*i)%4
    print("Exact rates and signed moments: 66 cases, orders 2..23.")
    a,c=families(5,3)
    for label,row in (("even",a),("odd",c)):
        print(label,", ".join(str(2*n)+" at "+str(r) for r,n in row))
        print("  moments -1 through 4:",*(str(moment(row,i)) for i in range(-1,5)))

def graph(n,weighted):
    edges=[(i,(i+1)%n,1.+weighted*(1+i%3)/4) for i in range(n)]
    if weighted:edges.extend([(0,n//2,.4),(1,n-1,.55)])
    L=np.zeros((n,n))
    labels=list(combinations(range(n),n//2))
    z=np.array([[1 if i in S else -1 for i in range(n)] for S in labels],float)
    index={tuple(row):j for j,row in enumerate(z)}
    H=np.zeros((len(z),len(z)))
    for i,j,q in edges:
        v=np.eye(n)[i]-np.eye(n)[j]
        L+=q*np.outer(v,v)
        y=z.copy()
        y[:,[i,j]]=y[:,[j,i]]
        H+=q*np.eye(len(z))
        H[np.arange(len(z)),[index[tuple(row)] for row in y]]-=q
    assert abs(H@z-z@L).max()<1.e-12
    return L,H,z

def sign_distribution(row, mult, z, H, lam, v, tau, jitter, sign):
    n=z.shape[1]
    x=z@v/sqrt(n/(n-1))
    om=np.ones(len(x))/sqrt(len(x))
    assert abs(x.mean())<1e-12 and abs((x**2).mean()-1)<1.e-12
    p4=(v**4).sum()
    kappa=(3+6/(n-1)+9/((n-1)*(n-3))-
           (2+8/(n-1)+18/((n-1)*(n-3)))*p4)*((n-1)/n)**2
    assert abs((x**4).mean()-kappa)<1.e-10 and kappa<=3+1e-11
    # Odd function, zero assigned a fair coin. Numerical zeros rounded symmetrically.
    tag=np.sign(np.where(abs(x)<1.e-10,0.,x))
    pulse=om*np.exp(.3j*x)
    eig,V=np.linalg.eigh(H)
    coeff=V.T@pulse
    law=np.ones(1)
    vals=[]
    for r,count in row:
        phase=float(r)*(tau+jitter)
        assert sign*np.sin(phase)>=.995-1.e-11
        psi=V@(np.exp(-1j*eig*phase/lam)*coeff)
        ideal=om+(.3j*np.exp(-1j*phase))*x*om
        assert np.linalg.norm(psi-ideal)<=.3**2*sqrt(kappa)/2+1.e-10
        polarity=sign*((abs(psi)**2)@tag)
        assert polarity>.18
        vals.append(polarity)
        for _ in range(count*mult):
            law=np.convolve(law,[(1-polarity)/2,(1+polarity)/2])
    assert abs(law.sum()-1)<1.e-11
    # P(correct votes <= M/2), includes all ties as errors.
    return min(vals),sum(law[:(len(law)-1)//2+1])

def test():
    m,b,mult=5,3,2
    rows=families(m,b)
    tau=pi*(m+b)/2
    err=0.
    minpol=1.
    matched=0
    for n in (4,6,8):
        for weighted in (False,True):
            L,H,z=graph(n,weighted)
            ev,P=np.linalg.eigh(L)
            d,U=np.linalg.eigh(H)
            # All site-to-site static susceptibilities from exact sector diagonalization.
            O=(U[:,1:].T@z)/sqrt(len(z))
            for row in rows:
                chi=sum((count/128)*2*(O.T/(d[1:]*float(r)))@O for r,count in row)
                assert abs(chi-2*n/(n-1)*np.linalg.pinv(L)).max()<1e-9
            for index in [1,n-1]:
                lam,v=ev[index],P[:,index]
                for j in range(17):
                    # Compare normalized linear step data using the full sector spectra.
                    vals=[]
                    for row in rows:
                        y=0.
                        for r,count in row:
                            om=d[1:]*float(r)
                            y+=count/128*sum((O@v)**2/om*(1-np.cos(om*j*tau/lam)))
                        vals.append(y*lam*(n-1)/n)
                    assert max(abs(y-(1-np.cos(j*pi/2))) for y in vals)<1.e-9
                    matched+=1
                for parity,row in enumerate(rows):
                    for jitter in (-.1*8/13,0.,.1*8/13):
                        sgn=(-1)**((b-1)//2+parity)
                        pol,bad=sign_distribution(row,mult,z,H,lam,v,tau,jitter,sgn)
                        minpol=min(minpol,pol)
                        err=max(err,bad)
    print("6 graphs, 12 modes, %d paired step comparisons, 72 sign distributions."%matched)
    print("Small-sector minimum signed mean %.6f, worst clean majority error %.5g"%(minpol,err))
    print("All sizes: conservative signed mean %.6f"%(2*.3*.995/sqrt(3)-sqrt(3)*.09*sqrt(1.09)))
    print("All sizes: 256 votes with allowance .01, error bound %.6f"%exp(-256*.16**2/2))
    assert exp(-256*.16**2/2)<.04
    print("Factorized local dynamics checked. No laboratory outcomes.")

if __name__=="__main__":
    assert __debug__
    arithmetic()
    test()
