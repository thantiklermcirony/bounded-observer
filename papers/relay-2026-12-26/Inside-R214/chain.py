"""Finite time samples of one component. Control and inverse use separate paths."""
from mpmath import mp
import numpy as np
from scipy.linalg import expm
from fractions import Fraction as F
from math import prod

mp.dps=70
h=mp.mpf('.4')
directions=[(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1)]
zero=(0,0,0)
def truths(split):
    # Linear r-coefficients, positive spatial forms, diagonal masses squared, links.
    a=mp.matrix([['.12','-.08','.10']]*3)
    b=[mp.eye(3) for _ in range(3)]
    if split:
        b[-1][1,2]=b[-1][2,1]=mp.mpf('.35')
    return a,b,[mp.mpf(i) for i in [2,3,4]],[mp.mpf('.8'),mp.mpf('.7')]

def project(law,k):
    a,b,m,g=law
    v=mp.matrix(k)
    return list(a*v),[mu+(v.T*bi*v)[0] for mu,bi in zip(m,b)],g

def generator(law,k):
    a,d,g=project(law,k)
    n=len(a)
    C=mp.matrix(2*n)
    for i in range(n):
        C[i,n+i]=1
        C[n+i,n+i]=mp.j*a[i]
        C[n+i,i]=-d[i]
        if i+1<n:
            C[n+i,i+1]=C[n+i+1,i]=-g[i]
    return C

def experiment(law,k,num):
    C=generator(law,k)
    S=mp.expm(h*C)
    state=mp.matrix(C.rows,1)
    state[C.rows//2]=1
    obs=[]
    for _ in range(num):
        obs.append(state[0])
        state=S*state
    return obs

def positive_modes(y):
    # Use one time sample more than the highest retained lag.
    # Detect support from the first singular Toeplitz section.
    m=[mp.re(y[1])]+[(y[j+1]-y[j-1])/2 for j in range(1,len(y)-1)]
    for r in range(1,len(m)):
        G=mp.matrix([[m[j-i] if j>=i else mp.conj(m[i-j]) for j in range(r+1)] for i in range(r+1)])
        # Negative sizes here are not used as indices in mp matrices.
        K=G[:r,:r]
        rhs=mp.matrix([G[i,r] for i in range(r)])
        a=mp.lu_solve(K,-rhs)
        gap=mp.re(G[r,r]+(rhs.H*a)[0])
        if abs(gap)<mp.mpf('1e-46'):break
        assert gap>mp.mpf('1e-30')
    else:raise ValueError("An additional reading is required")
    comp=mp.matrix(r)
    for j in range(r):
        if j+1<r:comp[j,j+1]=1
        comp[r-1,j]=-a[j]
    roots=mp.eig(comp,left=False,right=False)
    assert max(abs(abs(z)-1) for z in roots)<mp.mpf('1e-33')
    V=mp.matrix([[z**j for z in roots] for j in range(r)])
    wt=mp.lu_solve(V,mp.matrix(m[:r]))
    assert all(mp.re(w)>0 and abs(mp.im(w))<mp.mpf('1e-33') for w in wt)
    return [(mp.arg(z)/h,w/mp.sin(mp.arg(z))) for z,w in zip(roots,wt)],r+2

def prony(obs,n):
    r=2*n
    H=mp.matrix([[obs[i+j] for j in range(r)] for i in range(r)])
    c=mp.lu_solve(H,mp.matrix([-v for v in obs[r:2*r]]))
    comp=mp.matrix(r)
    for j in range(r):
        if j+1<r:comp[j,j+1]=1
        comp[r-1,j]=-c[j]
    roots=mp.eig(comp,left=False,right=False)
    assert max(abs(abs(z)-1) for z in roots)<mp.mpf('1e-38')
    V=mp.matrix([[z**i for z in roots] for i in range(r)])
    R=mp.lu_solve(V,mp.matrix(obs[:r]))
    assert max(abs(sum(w*z**j for z,w in zip(roots,R))-obs[j]) for j in range(2*r,len(obs)))<mp.mpf('1e-38')
    return [(mp.arg(z)/h,mp.j*w) for z,w in zip(roots,R)]

def conv(p,q):
    res=[0]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):
            res[i+j]+=x*y
    return res

def peel(modes):
    # Descending coefficient order. R=N/D is the measured resolvent.
    roots=[z for z,r in modes]
    den=[1]
    for z in roots:den=conv(den,[1,-z])
    num=[0]*(len(den)-1)
    for j,(z,r) in enumerate(modes):
        pol=[r]
        for i,t in enumerate(roots):
            if i!=j:pol=conv(pol,[1,-t])
        num=[a+b for a,b in zip(num,pol)]
    tol=mp.mpf('1e-34')
    assert abs(num[0])<tol and abs(num[1]-1)<tol
    num=num[1:]
    A,D,G=[],[],[]
    while True:
        rem=den[:]
        quot=[]
        for i in range(3):
            quot.append(rem[i]/num[0])
            for j,z in enumerate(num):rem[i+j]-=quot[-1]*z
        assert abs(quot[0]-1)<tol
        A.append(-quot[1]);D.append(-quot[2])
        if len(num)==1:break
        assert abs(rem[3])<tol
        g2=-rem[4]
        assert mp.re(g2)>0
        G.append(mp.sqrt(g2))
        den,num=num,[-z/g2 for z in rem[4:]]
    return A,D,G

def moments(scans):
    # Three scales in each direction. Zero-scale in 1/scale^2.
    W=[F(1,24),-F(16,15),F(81,40)]
    assert all(sum(w/F(k)**(2*j) for k,w in enumerate(W,1))==int(j==0) for j in range(3))
    S=[]
    for m in range(5):
        S.append(sum(mp.mpf(w.numerator)/w.denominator*sum((r/k)**m for r,c in modes)
                     for k,(w,modes) in enumerate(zip(W,scans),1)))
    a,b=mp.lu_solve(mp.matrix([[S[2],S[1]],[S[1],S[0]]]),mp.matrix([S[3],S[2]]))
    return (S[4]-a*S[3]-b*S[2])/S[0]

def recover(read):
    zeroA,m,g=read[zero]
    n=len(m)
    a=mp.matrix(n,3)
    b=[mp.matrix(3) for _ in range(n)]
    for j,k in enumerate(directions[:3]):
        A,D,G=read[k]
        for i in range(n):
            a[i,j]=A[i]
            b[i][j,j]=D[i]-m[i]
    for k in directions[3:]:
        r,s=[j for j,t in enumerate(k) if t]
        for i,di in enumerate(read[k][1]):
            b[i][r,s]=b[i][s,r]=(di-m[i]-b[i][r,r]-b[i][s,s])/2
    return a,b,m,g

def maxerror(x,y):
    return max(abs(i-j) for i,j in zip(sum([list(z) for z in x],[]),sum([list(z) for z in y],[])))

def replay(split):
    law=truths(split)
    def measure(k):
        y=experiment(law,k,18)
        found,used=positive_modes(y)
        assert used==8 and len(found)==6
        other=prony(y,3)
        for r,c in found:
            assert min(abs(w-r)+abs(d-c) for w,d in other)<mp.mpf('1e-30')
        assert max(abs(sum(c/mp.j*mp.exp(mp.j*h*j*r) for r,c in found)-y[j]) for j in range(used,len(y)))<mp.mpf('1e-30')
        return found
    inputs={zero:peel(measure(zero))}
    vals=[]
    for k in directions:
        trials=[measure(tuple(t*w for w in k)) for t in (1,2,3)]
        inputs[k]=peel(trials[0])
        vals.append(moments(trials))
    inferred=recover(inputs)
    worst=max(maxerror(project(inferred,k),project(law,k)) for k in [zero]+directions)
    hold=experiment(law,(-1,1,2),30)
    pred=experiment(inferred,(-1,1,2),30)
    assert worst<mp.mpf('1e-30') and max(abs(z-t) for z,t in zip(hold,pred))<mp.mpf('1e-30')
    exact=[0]*5+[mp.mpf(98)/900 if split else 0]
    assert max(abs(v-z) for v,z in zip(vals,exact))<mp.mpf('1e-28')
    print('split',split,'six mean square residuals',' '.join('%.8f'%float(abs(v)) for v in vals))
    print('8 samples infer 3 fields. 10 later samples predicted. Prony match from 12. Coefficients and new direction < 1e-30.')
    print('absolute last spatial 23 entry %.4f'%float(abs(inferred[1][-1][1,2])))

def stress():
    # Rank and sensitivity in an unregularized, overdetermined recurrence.
    law=truths(True)
    C=np.array(generator(law,(0,3,3)).tolist(),dtype=complex)
    S=expm(float(h)*C)
    state=np.eye(6)[:,3]
    y=[]
    for _ in range(512):
        y.append(state[0])
        state=S@state
    omega=np.sort(np.linalg.eigvals(C).imag)
    for length in (12,512):
        z=np.array(y[:length])
        j=np.arange(length)
        z+=1e-7*(np.sin(.31*j+.2)+1j*np.cos(.47*j))
        H=np.lib.stride_tricks.sliding_window_view(z,7)
        c=np.linalg.lstsq(H[:,:6],-H[:,6],rcond=None)[0]
        roots=np.roots(np.r_[1,c[::-1]])
        err=np.max(abs(np.sort(np.angle(roots)/float(h))-omega))
        print('noisy samples %3d  max frequency error %.3g'%(length,err))
        if length==12:assert err>1e-2
        else:
            assert err>1e-3
            Z=np.lib.stride_tricks.sliding_window_view(z,161)
            U,s,Vh=np.linalg.svd(Z[:,:-1],full_matrices=False)
            small=(U[:,:6].conj().T@Z[:,1:]@Vh[:6].conj().T)/s[:6]
            roots=np.linalg.eigvals(small)
            newerr=np.max(abs(np.sort(np.angle(roots)/float(h))-omega))
            print('rank-six shifted Hankel fit, 512 samples, frequency error below 1e-5:',bool(newerr<1e-5))
            assert newerr<1e-5

if __name__=='__main__':
    replay(False)
    replay(True)
    stress()
