"""Subsequent checks against simple returns to the recorded baseline and extrapolation."""
from external_test import np,pd,train,root,voltage
def scores(a,x,src,groups,fit,flags=None):
    p=x[:,[6,9]]
    S=np.arange(1,29)
    level=p[:,[1]]
    change=p[:,[1]]-p[:,[0]]
    slope=change/3
    Y=x[:,10:]
    w=fit['pair']
    estimators={'rest':np.zeros_like(Y),'keep':level,'last':level@fit['last'],'pair':p@w,'ten':x[:,:10]@fit['ten'],'mean':p@fit['mean'],'smooth':p@fit['smooth'],'linear_trend':level+S*slope}
    # Clip log decay estimates to [0,1] per time step. Fit using only the selected two measured bins.
    r=np.clip(np.divide(level,p[:,[0]],out=np.zeros_like(level),where=p[:,[0]]!=0),0.,1.)
    estimators['exp']=level*r**(S/3)
    # Half-time family with no optimisation against the scored outcomes.
    for half in [10,20,40,80]:
        estimators['half'+str(half)]=level*np.exp2(-5*S/half)
    for i,g in enumerate(groups):
        a.append(dict(archive=src,unit=g[0],protocol=g[1],flat=0 if flags is None else flags[g[0]],**{k:abs(v[i]-Y[i]).mean() for k,v in estimators.items()}))
def run():
    a=[]
    d=pd.read_csv(root/'currents.csv');x=d.loc[:,'y10':].values/1000
    for i,g in d.groupby('cell'):
        for j,b in g.groupby('protocol'):
            X=x[(d.cell!=i)&(d.protocol!=j)]
            scores(a,x[b.index],'Clerx',[(i,j)]*len(b),train(X))
    fixed=train(x)
    k=pd.read_csv(root/'external/kemp5.csv')
    K=np.stack([g.negative_pA.to_numpy() for _,g in k.groupby('cell')])
    scores(a,K,'Kemp',[(i,0) for i in range(1,6)],fixed)
    v,vid,fl=voltage(root.parent/'voltage')
    scores(a,v,'UHN',[(i,0) for i in vid],fixed,fl)
    df=pd.DataFrame(a)
    m=df.groupby(['archive','unit','flat','protocol']).mean().groupby(level=[0,1,2]).mean()
    m.to_csv(root/'rival_scores.csv')
    print(m.groupby(level=0).mean().T.round(4).to_string())
    for s,g in m.groupby(level=0):
        print(s,'medians',g[['last','pair','exp','rest']].median().round(3).to_dict(),'wins',g.gt(g.pair,axis=0).sum().to_dict())
    print(m.loc['UHN'].nlargest(4,'pair')[['pair','last','rest','ten']])
if __name__=='__main__':run()
