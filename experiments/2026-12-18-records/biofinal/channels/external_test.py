from pathlib import Path
import numpy as np,pandas as pd
root=Path(__file__).resolve().parent
def voltage(V):
    d=pd.read_csv(V/'steps.csv');z=np.load(V/'windows.npz')
    mat=[]
    for r in d.itertuples():
        v=z[f'{r.file}_{r.rank}'][0].astype(float);n=r.n20
        seq=v[2*n:];base=np.median(v[:n])
        ix=(np.arange(10,201,5)*int(r.Hz)+999)//1000
        assert max(ix)<=len(seq) and int(r.Hz)==r.Hz
        mat.append([base-seq[i:j].mean() for i,j in zip(ix,ix[1:])])
    ok=d.groupby('file').exact.min()
    return np.array(mat),d.file.to_numpy(),ok.to_dict()
def train(X):
    P=X[:,[6,9]];Y=X[:,10:]
    def fit(Z,l):
        G=Z.T@Z
        return np.linalg.solve(G+l*np.eye(G.shape[0])*np.trace(G),Z.T@Y)
    U=np.array([[.5],[.5]])
    f=fit(P,.00001);mean=U@fit(P@U,.00001)
    last=fit(P[:,[1]],.01);latest=fit(P[:,[1]],.00001)
    B=[np.where((f[:,k]>=0).all(),f[:,k],np.zeros(2)) for k in range(f.shape[1])]
    # Convex smoothing + nonnegative gain equals 2-variable nonnegative regression.
    A=np.column_stack(B)
    for j in range(Y.shape[1]):
        opts=[A[:,j],np.zeros(2)]
        for h in [0,1]:
            b=np.zeros(2);b[h]=max(0,P[:,h]@Y[:,j]/(P[:,h]@P[:,h]));opts.append(b)
        ls=np.linalg.lstsq(P,Y[:,j],rcond=None)[0]
        if ls.min()>=0:opts.append(ls)
        A[:,j]=min(opts,key=lambda v:np.square(Y[:,j]-P@v).sum())
    return dict(last=last,latest=latest,pair=f,mean=mean,smooth=A,ten=fit(X[:,:10],0))
def run(folder):
    vx,vid,flat=voltage(folder)
    d=pd.read_csv(root/'currents.csv')
    x=d.loc[:,'y10':].to_numpy(float)/1000
    k=pd.read_csv(root/'external/kemp5.csv')
    K=np.stack([g.negative_pA.to_numpy() for _,g in k.groupby('cell')])
    rows=[];details=[]
    def score(label,c,protocol,b,m,exact=0):
        preds={name:b[:,{1:[9],2:[6,9],10:list(range(10))}[M.shape[0]]]@M for name,M in m.items()}
        for j in range(b.shape[0]):
            rows.append(dict(archive=label,unit=c,protocol=protocol,row=j,flat=exact,**{name:abs(v[j]-b[j,10:]).mean() for name,v in preds.items()}))
    fixed=train(x)
    pd.DataFrame(dict(time_ms=np.arange(60,200,5),early=fixed['pair'][0],late=fixed['pair'][1],as_level=fixed['pair'].sum(0),as_change=-fixed['pair'][0],single=fixed['last'][0])).to_csv(root/'coefficients.csv',index=False)
    for i,g in d.groupby('cell'):
        for j,z0 in g.groupby('protocol'):
            score('Clerx',i,j,x[z0.index],train(x[(d.cell!=i)&(d.protocol!=j)]))
    for i in range(5):score('Kemp',i+1,0,K[[i]],fixed)
    for name in np.unique(vid):
        m=vid==name
        score('UHN',name,0,vx[m],fixed,flat[name])
        score('UHN_refit',name,0,vx[m],train(vx[~m]),flat[name])
    a=pd.DataFrame(rows);a.to_csv(root/'external_scores.csv',index=False)
    df=a.groupby(['archive','unit','protocol','flat'])[list(fixed)].mean().groupby(level=[0,1,3]).mean()
    df.to_csv(root/'external_units.csv')
    for key in ['Clerx','Kemp','UHN','UHN_refit','UHN flat','UHN_refit flat']:
        g=df.loc[key.split()[0]]
        if ' ' in key:g=g[g.index.get_level_values(1)==1]
        print(key,len(g),g.mean().round(5).to_dict(), 'wins',g.gt(g.pair,axis=0).sum().to_dict())
    print(fixed['pair'][:,[0,7,16,27]])
if __name__=='__main__':
    import sys
    run(Path(sys.argv[1]) if len(sys.argv)>1 else root.parent/'voltage')
