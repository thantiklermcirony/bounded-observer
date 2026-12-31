"""Local replay of a frozen retrospective analysis. Pass the authors' original ZIP as the only argument.
Source: https://ethz.ch/content/dam/ethz/special-interest/phys/quantum-electronics/tiqi-dam/documents/Datasets/ExpDataYuOh.csv.zip
No downloading, extraction to disk, or code execution from the archive.
"""
from pathlib import Path
from hashlib import sha256
import sys,zipfile
from fractions import Fraction as F
import numpy as np
from scipy.stats import binomtest
EXPECTED="5e10a3e6085cce998a2659e001597db46667afc0c2b0b947e7b310f1a23fc8b3"
PLAN="3b55458e876693db1e8597a8c4ef335c619ced16130da56a4a5d5d79753d7974"

def parse(file):
    assert sha256(Path(file).read_bytes()).hexdigest()==EXPECTED
    assert sha256(Path(__file__).with_name('Ion-plan.md').read_bytes()).hexdigest()==PLAN
    rows=[]
    n=0
    skip=0
    with zipfile.ZipFile(file) as archive,archive.open("ExpDataYuOh.csv") as raw:
        for row in raw:
            if row.startswith(b'o'):
                skip+=1
                continue
            r=np.fromstring(row.strip(),dtype=np.int32,sep=',')
            assert len(r)==row.count(b',')+1 and len(r)%2==0
            v=r.reshape(-1,2)
            n+=len(v)
            assert 1<=v[:,0].min() and v[:,0].max()<=13 and 0<=v[:,1].min() and v[:,1].max()<256
            m=np.zeros((996,2),dtype=np.uint8)
            vals=v[1:997]
            m[:len(vals)]=vals
            rows.append(m)
    c=np.stack(rows)
    print(f'rows kept={len(rows)}, omitted={skip}, readings kept={n}')
    return c[:,:,0].copy(),c[:,:,1].copy()

def test(k,n,upper=False):
    ci=binomtest(int(k),int(n)).proportion_ci(.99,method="exact")
    p=binomtest(int(k),int(n),.5,alternative="greater" if upper else "two-sided").pvalue
    print(f"{k}/{n} = {k/n:.8f} 99% [{ci.low:.8f}, {ci.high:.8f}] p={p:.9g}")

# Coordinates are not normalized. Set code 2 to the natural minus only
# for the stated sensitivity. Both geometry tests omit that code.
vectors=np.array([[0,0,0],[0,1,-1],[1,0,-1],[1,-1,0],[0,1,1],
                  [1,0,1],[1,1,0],[-1,1,1],[1,-1,1],[1,1,-1],
                  [1,1,1],[1,0,0],[0,1,0],[0,0,1]],dtype=np.int32)
dot=vectors@vectors.T
dia=np.diag(dot)
sq=np.zeros((14,14),int)
sq[1:,1:]=36*dot[1:,1:]**2//(dia[1:,None]*dia[None,1:])
assert 2*24==np.sum(sq[1:,1:]==0)
assert set(sq[1:,1:].flat)=={0,4,9,12,18,24,36}

def window(R,C,threshold=6,step=4):
    a=R[:,:-3:step]
    ix,iy=np.where((a==R[:,2:-1:step]) & (R[:,3::step]!=0))
    col=iy*step
    rays=R[ix[:,None],col[:,None]+np.arange(4)]
    flags=(C[ix[:,None],col[:,None]+np.arange(4)]>=threshold)
    A,B,_,D=rays.T
    X,Y,Z,T=flags.T
    keep=(A!=2)&(B!=2)
    g=sq[A,B]
    main=keep&(A!=B)&(g!=0)
    flip=(X!=Z)
    mask=main&flip
    return ix,A,B,D,X,Y,Z,T,keep,g,main,flip,mask

def analyze(R,C):
    n=len(R)//2
    i,A,B,D,X,Y,Z,T,keep,g,main,flip,mask=window(R,C)
    print(f"all disjoint quartets={np.sum(R[:,3::4]>0)}, ABA={len(i)}, eligible={main.sum()}, changes={mask.sum()}")
    print("Test 1 middle bright")
    test(Y[mask].sum(),mask.sum())
    early=(i<n)
    keys=np.ravel_multi_index((A,B,X,D,T),(14,14,2,14,2))
    def predict(m):
        learn=m&early
        score=np.bincount(keys[learn],weights=2*Y[learn].astype(int)-1,minlength=14**3*4)
        pred=score[keys]>0
        valid=m&~early
        return np.sum(pred[valid]==Y[valid]),valid.sum()
    print("Test 2 held-out successes")
    test(*predict(mask),upper=True)
    for h in (True,False):
        for x in (True,False):
            m=mask&(early==h)&(X==x)
            print('early' if h else 'late','bright first' if x else 'dark first',
                  f'{Y[m].sum()}/{m.sum()} = {Y[m].mean():.7f}')
    print('bright first, ideal and observed changes by overlap')
    for v in sorted(set(g[keep])):
        sel=keep&(g==v)&X
        x=F(int(v),36)
        print(f'{str(x):>4}  {float(2*x*(1-x)):.7f}  {flip[sel].sum()}/{sel.sum()} = {flip[sel].mean():.7f}')
    for title,w in [('code 2 included',window(R,C)),('five live',window(R,C,5)),('all starts',window(R,C,step=1))]:
        ip,aa,bb,dd,xx,yy,zz,tt,kk,gg,mm,ff,m=w
        if title=='code 2 included':
            m=(aa!=bb)&(gg!=0)&ff
        print(title,f'{yy[m].sum()}/{m.sum()} = {yy[m].mean():.7f}')
    print('negative controls, both first signs')
    for title,m in [('repeat',keep&(A==B)),('orthogonal',keep&(g==0))]:
        q=m&flip
        print(title,f'{q.sum()}/{m.sum()} changes, middle bright {Y[q].sum()}/{q.sum()}')

if __name__=='__main__':
    if not __debug__ or len(sys.argv)!=2:
        raise SystemExit("python -B ion.py PATH_TO_ExpDataYuOh.csv.zip")
    analyze(*parse(sys.argv[1]))
