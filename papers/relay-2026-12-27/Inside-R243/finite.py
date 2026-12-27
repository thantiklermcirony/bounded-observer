"""A finite Weyl dimension test. Output normalized experimental weights or score data."""
import math,sys,csv
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache

@lru_cache(None)
def weights():
    # p_n(z)=2*a^n z^(n/2) T_n((z^.5+z^-.5)/(2c)), c=a/b.
    # The recurrence uses integers, no phase sampling or polynomial fitting.
    a,b=9994,10000
    prev,cur=[2],[b,b]
    for j in range(1,240):
        prev,cur=cur,[b*(x+y)-a*a*z for x,y,z in zip(cur+[0],[0]+cur,[0]+prev+[0])]
    assert min(cur)>=0 and len(cur)==241 and cur==cur[::-1]
    norm=sum(x*x for x in cur)
    return tuple(F(x*x,norm) for x in cur), F(4*a**480,norm),cur

def certificate():
    p,L,_=weights()
    assert sum(p)==1 and min(p)>=0
    x=F(3,1)/84
    assert 1-x*x/2+x**4/24<F(9994,10000)
    assert L<F(37,10**6)<F(61,10000)**2
    assert F(2,100000)<F(45,10000)**2
    assert F(37,10**6)+F(106,10000)**2<F(15,100000)<F(123,10000)**2
    assert F(3,4)<F(867,1000)**2
    upper=F(867,1000)+2*F(123,10000)+F(15,100000)+F(45,10000)
    assert upper<F(9,10)
    print("241 weights, rational leakage < 0.000037. Coarser bound on r for d<=6: %.6f."%upper)
    print("Analytic leakage ceiling %.10f. Sum of display weights %.12f."%(L,sum(map(float,p))))

def score(path):
    with open(path,encoding="utf-8-sig",newline="") as f:
        rows=list(csv.reader(f))
    if not rows or rows[0]!=["n","aligned_lower","visibility_lower"]:
        raise ValueError("Need n,aligned_lower,visibility_lower with calibrated lower bounds.")
    if len(rows)!=242:raise ValueError("Need the 241 powers in order.")
    r=None
    total=F(0)
    for n,(key,val,vis) in enumerate(rows[1:]):
        if int(key)!=n:raise ValueError("Missing or reordered power.")
        if n==0:r=F(vis)
        elif vis:raise ValueError("Supply visibility only on row 0.")
        lower=F(val)
        if not (-1<=lower<=1):raise ValueError("Invalid aligned return.")
        total+=weights()[0][n]*lower
    if not (0<=r<=1):raise ValueError("Invalid visibility.")
    reject=(r>=F(9,10) and total>=F(99999,100000))
    return r,total,reject

def trial(loss,vis='0.90'):
    return 'n,aligned_lower,visibility_lower\n'+''.join(
      '%d,%s,%s\n'%(n,'1' if n==0 else str(1-loss),vis if n==0 else '') for n in range(241))
def preview():
    p,L,coefs=weights()
    print("Projector and leakage checks on phase grids and off-grid spectra.")
    import numpy as np
    rng=np.random.default_rng(2507)
    f=np.array(coefs,dtype=object)
    a=np.array([int(k)/max(coefs) for k in f])
    a/=np.linalg.norm(a)
    indices=np.arange(len(a))
    w=a*a
    check=lambda x,y:np.testing.assert_allclose(x,y,rtol=1e-9,atol=1e-9)
    check(w,list(map(float,p)))
    N=7
    theta=2*np.pi/N
    points=2*np.pi*np.arange(7*192)/(7*192)
    W=np.exp(1j*points[:,None]*indices)
    keep=np.minimum(points,2*np.pi-points)>=np.pi/42
    assert np.max(np.abs(W[keep]@a)**2)<float(L)+1e-12
    for d in range(1,7):
        for z in range(15):
            phase=rng.uniform(0,2*np.pi,d)
            if z<5:phase=theta*np.arange(d)+rng.uniform(-.03,.03,d)
            V,_=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
            if z<5:V=np.roll(np.eye(d),1,axis=0)
            x=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
            x/=np.linalg.norm(x)
            offsets=np.sort(phase%theta)
            gaps=np.diff(np.r_[offsets,offsets[0]+theta])
            i=np.argmax(gaps);base=(offsets[i]+gaps[i]/2)%theta
            assert gaps[i]>=theta/d-1e-10
            bins=np.floor((phase-base)/theta).astype(int)%7
            occupied=np.bincount(bins,minlength=7)>0
            # Midpoint quadrature over each of seven bins.
            grid=(base+points+np.pi/len(points))
            U=np.exp(-1j*indices[:,None]*phase)
            raw=(np.exp(1j*grid[:,None]*indices)@(a[:,None]*U))
            def binned(x):
                prob=(np.abs(raw)**2@np.sum(np.abs(x)**2,axis=1)).reshape(N,-1).mean(axis=1)/N
                check(prob.sum(),1.)
                return prob
            prob=binned(x)
            assert prob[~occupied].sum()<float(L)+1e-10
            y=V.conj().T@x
            check(np.linalg.norm(y),1)
            assert binned(y)[~occupied].sum()<float(L)+1e-10
            lhs=U[:,:,None]*y
            rhs=np.exp(1j*indices*theta)[:,None,None]*(V.conj().T@(U[:,:,None]*x))
            defect=np.dot(w,np.sum(np.abs(lhs-rhs)**2,axis=(1,2)))
            visible=np.einsum('nij,nij->n',(U[:,:,None]*x).conj(),V@(U[:,:,None]*x))
            first=abs(np.dot(w*np.exp(-1j*indices*theta),visible))
            good=occupied & np.roll(occupied,1)
            E=float(L)+(np.sqrt(defect)+np.sqrt(float(L)))**2
            assert prob[~good].sum()<=E+1e-9
            assert first<=np.dot(np.sqrt(prob),np.roll(np.sqrt(prob),1))+1e-9
            assert first<=np.cos(np.pi/d)+2*np.sqrt(E)+E+1e-9
            assert abs(visible[0])<=first+np.sqrt(defect)+1e-9
    print("90 direct unitary and bin tests passed. Quadrature is diagnostic.")
if __name__=='__main__':
    certificate()
    if len(sys.argv)>1:
        if len(sys.argv)!=2:raise ValueError("Supply a single data CSV.")
        r,total,reject=score(sys.argv[1])
        print("Input lower visibility %.10f. Weighted aligned return >= %.12f."%(r,total))
        print("Dimensions 1 to 6 excluded under the stated assumptions." if reject else "Inconclusive under this certificate.")
    else:
        for name,loss in [('example.csv',F(1,200000)),('control.csv',F(1,5000))]:
            path=Path(__file__).with_name(name)
            assert path.read_text(encoding='utf8')==trial(loss)
            r,total,reject=score(path)
            assert reject==(name=='example.csv')
            print(name,"weighted lower bound %.12f, exclude d<=6:"%total,reject)
        preview()
