"""Post-result controls for confounding by training size, penalty, cell and bin."""
import pandas as pd,numpy as np
from pathlib import Path
root=Path(__file__).resolve().parent
data=pd.read_csv(root/'currents.csv')
c=data.cell.to_numpy();p=data.protocol.to_numpy()
x=data.loc[:,'y10':].values.astype(float)/1000
def fit(a,b,cols,k,mode):
    X=a[:,cols];Z=b[:,cols];Y=a[:,10:]
    if mode=='standardise':
        sc=np.sqrt((X**2).mean(0))
        X=X/sc;Z=Z/sc
    if mode=='intercept':
        X=np.c_[X-X.mean(0)];Z=Z-a[:,cols].mean(0)
        base=Y.mean(0);Y=Y-base
    else:base=0
    G=X.T@X
    P=Z@np.linalg.solve(G+np.eye(G.shape[0])*k*np.trace(G),X.T@Y)+base
    return np.mean(abs(P-b[:,10:]))
def run():
    out=[]
    for i in np.unique(c):
        for j in np.unique(p):
            b=x[(c==i)&(p==j)]
            for grp in ['own','one_other','pooled']:
                for u in ([i] if grp=='own' else [0] if grp=='pooled' else [v for v in np.unique(c) if v!=i]):
                    a=x[(p!=j)&((c==u) if u else (c!=i))]
                    for k,mode in [(0,'raw'),(.00001,'raw'),(.001,'raw'),(.01,'raw'),(.001,'standardise'),(0,'intercept'),(.001,'intercept')]:
                        m=[fit(a,b,l,k,mode) for l in [[9],[0,9],list(range(10))]]
                        out.append([i,j,grp,u,len(a),k,mode,*m])
    t=pd.DataFrame(out,columns=['cell','protocol','training','donor','count','penalty','mode','single','pair','all'])
    t.to_csv(root/'controls.csv',index=False)
    m=t.groupby(['cell','training','penalty','mode'])[['single','pair','all']].mean().reset_index()
    m['wins']=1*(m.pair<m.single)
    z=m.groupby(['training','penalty','mode']).agg(single=('single','mean'),pair=('pair','mean'),ten=('all','mean'),wins=('wins','sum')).reset_index()
    print(z.round(3).to_string(index=False));z.to_csv(root/'control_summary.csv',index=False)
    s=t[(t.penalty==.001)&(t['mode']=='raw')&(t.training=='one_other')]
    print('one other wins',(s.groupby(['cell','donor']).mean(numeric_only=True).eval('single > pair')).sum())
if __name__=='__main__':run()
