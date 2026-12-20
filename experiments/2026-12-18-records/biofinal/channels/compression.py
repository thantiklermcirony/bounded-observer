"""Post hoc. Project a trained early-to-future map to one or two stored linear summaries."""
from external_test import np,pd,train,root,voltage
from pathlib import Path
def project(X,Y,k):
    G=X.T@X;B=np.linalg.solve(G+k*np.trace(G)*np.eye(X.shape[1]),X.T@Y)
    C=Y.T@X@B
    assert np.allclose(C,C.T)
    _,V=np.linalg.eigh(C)
    out=[]
    for rank in (1,2):
        P=V[:,-rank:]
        out.append(B@P@P.T)
    return *out,B
def compute(x,z):
    out={}
    for name,k,cols in [('pair',.00001,[6,9]),('ten',0,list(range(10)))]:
        a,b,M=project(x[:,cols],x[:,10:],k)
        assert np.allclose(M,train(x)[name])
        if name=='pair':assert np.allclose(b,M)
        for s,A in [('1',a),('2',b),('full',M)]:
            out[name+s]=abs(z[:,cols]@A-z[:,10:]).mean(axis=1)
    return out
def run():
    d=pd.read_csv(root/'currents.csv')
    x=d.loc[:,'y10':].values/1000
    rows=[]
    def score(label,groups,x,z):
        g=compute(x,z)
        for i,(a,b) in enumerate(groups):
            rows.append(dict(label=label,unit=a,protocol=b,**{k:u[i] for k,u in g.items()}))
    for i,g in d.groupby('cell'):
        for j,a in g.groupby('protocol'):
            score('Clerx',[(i,j)]*len(a),x[(d.cell!=i)&(d.protocol!=j)],x[a.index])
    e=pd.read_csv(root/'external/kemp5.csv')
    z=np.stack([g.negative_pA.to_numpy() for _,g in e.groupby('cell')])
    score('Kemp',[(a,0) for a in range(1,6)],x,z)
    v,n,_=voltage(root.parent/'voltage')
    score('UHN',[(a,0) for a in n],x,v)
    r=pd.read_csv(root/'scale_free.csv')
    score('uncalibrated',[(a,0) for a in r.file],x,r.loc[:,'t10':].values)
    A=pd.DataFrame(rows).groupby(['label','unit','protocol']).mean().groupby(level=[0,1]).mean()
    A.to_csv(root/'compression.csv')
    print(A.groupby(level=0).mean().round(6).to_string())
    print(A.eval('pair2 < pair1').groupby(level=0).sum())
    f=project(x[:,[6,9]],x[:,10:],.00001)[0]
    print('Ratio, earlier / later coefficient',f[0,0]/f[1,0])
    P=pd.DataFrame(dict(start_ms=np.arange(60,200,5),weight_early=f[0],weight_late=f[1]))
    P.to_csv(root/'rank_one.csv',index=False)
if __name__=='__main__':run()
