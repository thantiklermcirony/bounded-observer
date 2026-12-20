"""Offline secondary comparison. Python 3.10+ with NumPy. No hardware calls."""
from pathlib import Path
import argparse, csv, hashlib
import numpy as np
from prospective import X,HIGH,contrasts,bounds,B,N

# Last four axes are block, panel, H, M. Fit rates in one panel, test in the other.
def cross_fitted(n,y):
    if np.any(n<=0):
        raise ValueError('A training cell is empty. Secondary estimate unavailable.')
    losses=[]
    for axes in [(-2,-1),(-1,),(-2,),()]:   # constant, H, M, H and M
        train_y=y.sum(axis=axes,keepdims=True)
        train_n=n.sum(axis=axes,keepdims=True)
        prob=np.flip(train_y/train_n,axis=-3)
        loss=(y*(1-prob)**2+(n-y)*prob**2).sum(axis=(-2,-1))/n.sum(axis=(-2,-1))
        losses.append(loss.mean(-1))
    a,h,m,hm=losses
    return np.stack([a-h,a-m,m-hm,h-hm],axis=-1)

def measured(table):
    rows=list(csv.DictReader(table.open(encoding='utf-8-sig',newline='')))
    blocks=len(rows)//8
    if blocks<1: raise ValueError('Insufficient joint counts')
    n=np.zeros((blocks,2,2,2),dtype=np.int64)
    y=np.zeros_like(n)
    for row in rows:
        b,p,h,m,i,j=(int(row[k]) for k in 'block panel bit m shots ones'.split())
        if not (0<=b<blocks and p in (0,1) and h in (0,1) and m in (0,1) and i>0 and 0<=j<=i):
            raise ValueError('Empty or invalid cell')
        if n[b,p,h,m]!=0: raise ValueError('Duplicate')
        n[b,p,h,m]=i
        y[b,p,h,m]=j
    if n.min()==0 or np.ptp(n.sum(axis=-1))!=0: raise ValueError('Missing or unbalanced')
    v=cross_fitted(n,y)
    print('Table SHA256',hashlib.sha256(table.read_bytes()).hexdigest())
    print('Blocks',blocks,'total trials',n.sum())
    print('Improvement in millionths of Brier loss. Descriptive block SE assumes independent blocks.')
    for name,col in zip(['H over constant','M over constant','H added to M','M added to H'],v.T):
        print(name,'mean',round(col.mean()*1e6,5),'SE',round(col.std(ddof=1)/np.sqrt(blocks)*1e6,5) if blocks>1 else 'NA')

def simulate():
    # Construct two mechanisms with IDENTICAL marginal probabilities for the final readout.
    # One depends on M only. The other depends directly on x_s and ignores M.
    seed=1812202605
    repeats=2000
    rng=np.random.default_rng(seed)
    print('SYNTHETIC ONLY. Two mechanisms with matched post-reset means.')
    print('NumPy',np.__version__,'seed',seed,'experiments per model',repeats,'trials per experiment',B*2*20*N)
    print('Marginal high minus low probability',.010*(X[HIGH].mean()-X[~HIGH].mean()))
    # Population gains calculated directly from the joint distribution.
    for setting_driven in (False,True):
        print('\nModel', 'setting only' if setting_driven else 'first readout only')
        first=np.stack((1-X,X),axis=-1)
        q=.016+.010*(X[:,None] if setting_driven else np.array([[0.,1.]]))
        assert np.allclose((first*q).sum(-1),.016+.010*X)
        def collapse(a):
            return np.stack([a[...,~HIGH,:].sum(-2),a[...,HIGH,:].sum(-2)],axis=-2)
        expected=cross_fitted(*[np.broadcast_to(collapse(z),(1,2,2,2)) for z in (first,first*q)])
        print('Population gains in millionths, H over constant / M over constant / H added to M / M added to H')
        print(np.round(expected[0]*1e6,5))
        ok=0
        gains=[]
        for _ in range(repeats//50):
            m1=rng.binomial(N,X,size=(50,B,2,20))
            n=np.stack([N-m1,m1],axis=-1)
            y=rng.binomial(n,q)
            primary=bounds(contrasts(y.sum(-1)/N))[1][...,:4]
            ok+=int(np.all(primary>0,axis=-1).sum())
            gains.append(cross_fitted(collapse(n),collapse(y)).mean(axis=-2))
        g=np.concatenate(gains)*1e6
        print('Original joint passes',ok,'of',repeats)
        print('Cross-fitted mean gains in the same order',np.round(g.mean(0),5))
        print('H added to M, 2.5%, median and 97.5% of estimates',np.round(np.percentile(g[:,2],[2.5,50,97.5]),5))
        print('Fraction of estimates above zero for H added to M',np.mean(g[:,2]>0))
    print('\nFinite-sample gains include the cost of fitting extra cells. No hardware data.')
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('joint',nargs='?',type=Path,help='CSV from audit.py. Omit to run simulations.')
    arg=parser.parse_args()
    if arg.joint: measured(arg.joint)
    else: simulate()
