"""Sensitivity to coarsening of previous-circuit labels. No imported analysis code.
Run python prior_pairs.py path/to/circuits. Prints summaries and writes positive rows."""
import sys,base64,zlib,json,itertools
from pathlib import Path
import numpy as np
import pandas as pd
base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent
p=np.array([.25,.5,1,.75,.146,.5,.25,.75,1,.146,1,.75,.25,.5,.854,.75,1,.5,.25,.854])
F=952*2*192*(20*19*2+6*2)
# Same job, qubit, and exact ordered pair of neighbouring-circuit labels.
# Fix ordering per pair using ideal probability then numerical setting ID.
def scan(cur,neigh,y):
    ct=np.zeros((20,20),int);tot=np.zeros((20,20),float)
    np.add.at(ct,(cur,neigh),1);np.add.at(tot,(cur,neigh),y)
    val=tot/np.maximum(1,ct)
    v=1/(10000*np.maximum(1,ct))
    pairs=np.array(list(itertools.combinations(np.argsort(p,kind='stable'),2)))
    present=np.all(ct[:,pairs]>0,axis=-1)
    for h in np.flatnonzero(np.any(present[p==.25],axis=0)&np.any(present[p==1.],axis=0)):
        a,b=pairs[h]
        I=np.flatnonzero((p==.25)&present[:,h]);K=np.flatnonzero((p==1.)&present[:,h])
        L=val[I,a];R=val[K,a]
        d1=np.mean(val[I,b]-L);d2=np.mean(val[K,b]-R)
        if d1*d2<=0:
            yield a,b,len(I),len(K),d1,d2,0.
            continue
        s1=(v[I,b]+v[I,a]).sum()/len(I)**2
        s2=(v[K,b]+v[K,a]).sum()/len(K)**2
        gap=np.r_[((R[:,None]-2*L)/3).ravel(),((2*R[:,None]-L-1)/3).ravel(),abs(d1)/2,abs(d2)/2]
        ss=np.r_[((v[K,a,None]+4*v[I,a])/9).ravel(),((4*v[K,a,None]+v[I,a])/9).ravel(),s1/4,s2/4]
        yield a,b,len(I),len(K),d1,d2,max(0,min(gap-np.sqrt(ss*np.log(F/.05)/2)))
def main():
    rows=[]
    for fn,names in [('runs_in_order',['Torino','Garnet']),('blind_runs',['Pittsburgh','Feb','Mar','Garnet0'])]:
        for name,m in zip(names,json.loads((base/'inputs'/(fn+'.json')).read_text())['machines']):
            if name in ['Pittsburgh','Garnet0']:continue
            def arr(k,t):
                return np.frombuffer(zlib.decompress(base64.b64decode(m[k])),t).reshape(m['jobs'],m['circuits'],-1)
            x=arr('setting','u1')
            y=1-arr('zeros','<u2')/10000
            for d,ix in [(1,slice(None,-2)),(-1,slice(2,None))]:
                for j,q in itertools.product(range(len(x)),range(x.shape[2])):
                    for r in scan(x[j,1:-1,q],x[j,ix,q],y[j,1:-1,q]):
                        rows.append((name,d,j,m['qubits'][q],*r))
    a=pd.DataFrame(rows,columns='set offset job qubit prior_a prior_b low_n high_n dl dr lower'.split())
    print('F',F,'matched',len(a))
    print(a.groupby(['set','offset']).lower.agg(['size',lambda x:(x>0).sum(),'max']))
    good=a[a.lower>0]
    good.to_csv(base/'results'/'exact_hits.csv',index=False,float_format='%.12g')
    print(good.groupby(['set','qubit','offset']).agg(cases=('lower','count'),max=('lower','max'),jobs=('job','nunique')))
    print(a.nlargest(3,'lower').to_string(index=False))
if __name__=='__main__':main()
