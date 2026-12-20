import numpy as np,pandas as pd
from pathlib import Path
root=Path(__file__).resolve().parent
def solve(X,Y,B):
    G=X.T@X
    return B @ np.linalg.solve(G+.001*np.trace(G)*np.eye(X.shape[1]),X.T@Y)
def calc(a,b,groups):
    x=a[:,:10];y=a[:,10:]
    z=b[:,:10]
    q={'last':[-1],'first':[0],'pair':[0,9],'all':list(range(10))}
    R={k:solve(x[:,v],y,z[:,v]) for k,v in q.items()}
    R['average']=solve(x.mean(1)[:,None],y,z.mean(1)[:,None])
    # Pick a single bin on the training groups alone, by group-balanced absolute error.
    val=[]
    for g in np.unique(groups):
        m=groups==g
        val.append([abs(solve(x[~m,[i]][:,None],y[~m],x[m,[i]][:,None])-y[m]).mean() for i in range(10)])
    k=np.mean(val,axis=0).argmin()
    R['best_bin']=solve(x[:,[k]],y,z[:,[k]])
    for k0 in ['last','pair']:
        v=q[k0]
        scale=np.std(x[:,v],axis=0)
        XX=x[:,v]/scale;ZZ=z[:,v]/scale
        kern=lambda u:np.exp(-.5*((u[:,None,:]-XX[None,:,:])**2).sum(2)/len(v))
        R['gauss_'+k0]=kern(ZZ)@np.linalg.solve(kern(XX)+.01*np.eye(len(x)),y)
    _,_,w=np.linalg.svd(a,full_matrices=False)
    for m in (1,2):
        R['basis'+str(m)]=np.linalg.lstsq(w[:m,:10].T,z.T,rcond=None)[0].T@w[:m,10:]
    return R,k
def run():
    d=pd.read_csv(root/'currents.csv')
    x=d.loc[:,'y10':].values.astype(float)/1000
    c=d.cell.values;p=d.protocol.values
    results=[]
    def analyse(a,b,groups,case,cell,prot):
        R,k=calc(a,b,groups)
        Z=b.copy();Z[:,10:]=np.nan
        W,h=calc(a,Z,groups)
        assert k==h and all(np.allclose(R[z],W[z]) for z in R)
        results.append(dict(case=case,cell=cell,protocol=prot,N=len(b),selected_bin=k,**{z:abs(v-b[:,10:]).mean() for z,v in R.items()}))
    for i in np.unique(c):
        for j in np.unique(p):
            sel=(c==i)&(p==j)
            for case,mask in [('protocol',(c==i)&(p!=j)),('cell',c!=i),('both',(c!=i)&(p!=j))]:
                assert (mask&sel).sum()==0
                analyse(x[mask],x[sel],(p if case=='protocol' else c)[mask],case,i,j)
    ext=pd.read_csv(root/'external/kemp5.csv')
    for i,g in ext.groupby('cell'):
        assert np.array_equal(g.start_ms.to_numpy(),np.arange(10,200,5))
        b=g.negative_pA.to_numpy()
        analyse(x,b[None,:],c,'Kemp',i,0)
    f=pd.DataFrame(results);f.to_csv(root/'transfer.csv',index=False)
    r=f.groupby(['case','cell'])[list(f.columns)[5:]].mean()
    print(r.groupby(level=0).mean().round(2).to_string())
    for k,g in r.groupby(level=0):print(k,'pair beats last, best single, all, nonlinear gain',*[int((g.pair<g[z]).sum()) for z in ['last','best_bin','all']],int((g.gauss_pair<g.gauss_last).sum()))
    print(r.loc['Kemp'].round(1).to_string())
if __name__=='__main__':run()
