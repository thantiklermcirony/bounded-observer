"""Re-solve vulnerable local peaks directly, without frequency interpolation."""
from certificate import *
def select(n,p):
    v=check(p[:,0])
    mid=np.where((v[1:-1]>v[2:])&(v[1:-1]>=v[:-2])&(v[1:-1]>-1.e-4))[0]+1
    return np.unique(np.r_[n[0],n[mid],n[-1]])
def direct(n,grid=grid1):
    b=np.sqrt(W*n*(n+2))
    src=build(b,[10600],38,4.e-8,grid)
    tf=rays(n,W,mesh(*grid)[1],src,lo,hi)
    t,e=tf[:,0,:,0],tf[:,0,:,1]
    return check(binning(np.stack([t*t,t*e,e*e],axis=1)*mult))
if __name__=='__main__':
    n=np.loadtxt(here/'peaks.txt',dtype=np.int64)
    v=direct(n)
    print('Independent direct solves at local maxima and endpoints')
    print('count worst_degree max_normalized')
    print(len(n),n[np.argmax(v)],'%.7g'%v.max())
    print('positive cases',np.sum(v>=0))
    for i in np.argsort(-v)[:10]:print(n[i],'%.7g'%v[i])
