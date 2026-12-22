"""Check the fixed separator and its failure to distinguish earlier starts."""
from horizon import *
from scipy.optimize import linprog
from fractions import Fraction
here=Path(__file__).resolve().parent
raw=np.loadtxt(here/'weights.txt',dtype=np.int64).T
normal=int(abs(raw).sum())
h=raw/normal
y,s=measured()
u,l=np.loadtxt(here/'standard.txt')[:,1:].T.reshape(2,3,-1)
def score(d):return np.sum(h*(d/s),axis=(-2,-1))
def check(p):
    a=p/s
    norm=a[:,::2,:].sum(axis=(1,2))
    assert norm.min()>0
    a=a/norm[:,None,None]
    # int64 dot products. Absolute sum of all products < 2^63.
    assert abs(a).max()<4
    z=np.rint(a*10**9).astype(np.int64)
    d=z.reshape(len(a),-1)@raw.ravel()
    assert normal*4*10**9<2**63
    vals=d/(normal*1.e9)
    assert abs(vals-(a*h).sum(axis=(1,2))).max()<5.01e-10
    return vals
def exact():
    # Published decimal central values divided by quoted lower uncertainties.
    total=Fraction()
    for row,tag in zip(raw,tags):
        lines=[a.split() for a in (here/('sky_'+tag+'.txt')).read_text().splitlines() if a.strip() and not a.lstrip().startswith('#')]
        for m,r in zip(row,lines[lo//30-1:hi//30]):
            total+=int(m)*Fraction(r[1])/Fraction(r[2])
    return total/normal
def free(p,target):
    # Bounded minimax nuisance power, independent weights per sampled n.
    a=(p/s).reshape(len(p),-1).T
    b=(target/s).ravel()
    ones=-np.ones(len(b))
    res=linprog(np.r_[np.zeros(len(p)),1],
        A_ub=np.vstack([np.column_stack([a,ones]),np.column_stack([-a,ones])]),
        b_ub=np.r_[b,-b],bounds=[(0,10)]*len(p)+[(0,None)])
    assert res.success
    assert abs(np.max(abs(a@res.x[:-1]-b))-res.fun)<1.e-5
    return res.fun
def summary(p):
    assert exact()>Fraction(2137,1000)
    print('Planck, shifted Planck, CAMB unlensed, CAMB lensed scores')
    print(' '.join('%.6f'%f for f in (float(exact()),score(y+u-l),score(u),score(l))))
    print('Y    J   dist_data dist_CAMB dist_shifted best_amp dist_freeAmp worst_CAMB')
    for start,t in zip(starts0,p.sum(0)):
        a=(t/s)
        amp=np.sum(y/s*a)/np.sum(a*a)
        print(start,' '.join('%.5f'%f for f in (score(t),np.linalg.norm(a-y/s),np.linalg.norm(a-u/s),
                  np.linalg.norm(a+(l-u-y)/s),amp,np.linalg.norm(amp*a-y/s),abs(a-u/s).max())))
    print('Coarse minimax with 0 to 10 times the nominal power per mode. Planck then CAMB')
    for j in range(2):
        print(starts0[j],'%.5f %.5f'%(free(p[:,j],y),free(p[:,j],u)))
def scan(n,p,label):
    v=check(p[:,0])
    i=v.argmax()
    print(label,'count first last worst_degree largest_normalized')
    print(len(n),n[0],n[-1],n[i],'%.6e'%v[i])
    assert v[i]<-3.7e-5
    return v
def compare(n,p,nr,pr):
    summary(p)
    scan(n,p,'Main')
    scan(nr,pr,'Longer')
    print('Largest change by channel in quoted errors, longer minus main')
    for t in abs((pr.sum(axis=0)-p.sum(axis=0)[[0,-1]])/s).max(axis=-1):
        print(' '.join('%.5f'%d for d in t))
def every(n,p):
    assert n[0]==1264 and n[-1]==126490 and np.all(np.diff(n)==1)
    v=scan(n,p,'Every degree')
    print('Inclusive n, maximum per block')
    for i in range(0,len(n),5000):
        print(n[i],n[min(len(n),i+5000)-1],'%.6e'%v[i:i+5000].max())
def main(full=False):
    bs,z,g=compute()
    n,p=project(bs,z,g)
    nr,pr=project(*compute(True),stride=32)
    compare(n,p,nr,pr)
    if full:
        every(*project(bs,z[:,:,:1].copy(),g,1))
if __name__=='__main__':
    import sys
    main('--full' in sys.argv)
