from pathlib import Path
import numpy as np,pandas as pd
root=Path(__file__).resolve().parent
def predict(a,b,n,last,no_pad):
    H=b[:,:n]
    T=a[a[:,:n].mean(1).argmax()]
    shifts=np.arange(len(T)-last+1 if no_pad else len(T))
    Z=T[np.minimum(shifts[:,None]+np.arange(len(T))[None,:],len(T)-1)]
    i=np.argmin(((H[:,None,:]-Z[None,:,:n])**2).sum(2),1)
    Q=dict(last=np.repeat(H[:,[-1]],len(T),axis=1),shift=Z[i],amplitude=(H@T[:n]/(T[:n]@T[:n]))[:,None]*T[None,:])
    _,s,w=np.linalg.svd(a,full_matrices=False)
    for k in [1,2,3,4]:
        coeff=np.linalg.lstsq(w[:k,:n].T,H.T,rcond=None)[0].T
        Q['modes'+str(k)]=coeff@w[:k]
    P=a[:,:n];G=P.T@P
    Q['ridge']=H@np.linalg.solve(G+np.eye(n)*np.trace(G)*.001,P.T@a)
    return {k:u[:,n:last] for k,u in Q.items()}
def test():
    data=pd.read_csv(root/'currents.csv')
    rows=[]
    for c,g in data.groupby('cell'):
        for p in range(1,5):
            x=g.loc[:,'y10':].values.astype(float)/1000
            m=(g.protocol==p).to_numpy()
            for t,last,nopad in [('main',38,False),('short',18,True)]:
                n=10
                A=predict(x[~m],x[m],n,last,nopad)
                test=x[m].copy();test[:,n:]=np.nan
                B=predict(x[~m],test,n,last,nopad)
                for k,v in A.items():
                    assert np.array_equal(v,B[k])
                    scores=abs(v-x[m,n:last])
                    rows.append([c,p,t,k,int(m.sum()),scores.mean(),np.max(scores)])
    d=pd.DataFrame(rows,columns=['cell','protocol','window','method','sweeps','mae_pA','max_pA'])
    d.to_csv(root/'forecasts.csv',index=False)
    p=d.groupby(['cell','window','method']).mae_pA.mean().unstack()
    for key in ['main','short']:
        a=p.xs(key,level=1);print(key);print(a.mean().round(2));print('wins vs two modes',a.lt(a.modes2,axis=0).sum().to_dict())
        if key=='main':print(a.round(2))
if __name__=='__main__':test()
