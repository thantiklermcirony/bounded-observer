from pathlib import Path
import numpy as np,pandas as pd,itertools as it
root=Path(__file__).resolve().parent
d=pd.read_csv(root/'currents.csv')
x=d.loc[:,'y10':].to_numpy(dtype=float)/1000
c=d.cell.to_numpy();p=d.protocol.to_numpy()
params=list(it.product([False,True],[0.,.00001,.001,.01]))
def evaluate(a,b,bins):
    # dimensions [candidate,record,input] and [candidate,input,output]
    X=a[:,bins].transpose(1,0,2)
    T=b[:,bins].transpose(1,0,2)
    y=a[:,10:];q=b[:,10:]
    scores=[]
    for intercept in [False,True]:
        U=X-X.mean(1,keepdims=True) if intercept else X
        V=T-X.mean(1,keepdims=True) if intercept else T
        z=y.mean(axis=0) if intercept else 0
        gram=U.transpose(0,2,1)@U;rhs=U.transpose(0,2,1)@(y-z)
        reg=gram.trace(axis1=1,axis2=2)[:,None,None]*np.eye(X.shape[2])[None,:,:]
        for b0 in [0.,.00001,.001,.01]:
            h=V@np.linalg.solve(gram+reg*b0,rhs)+z
            scores.append(np.mean(abs(h-q),axis=(1,2)))
    return np.array(scores)
def trial(cols,outer_cell,outer_protocol,holdout=None):
    ok=(c!=outer_cell)&(p!=outer_protocol)
    if holdout is None:holdout=x[(c==outer_cell)&(p==outer_protocol)]
    bins=np.array(list(it.combinations(range(10),cols)))
    loss=[]
    for i,j in it.product(np.unique(c[ok]),np.unique(p[ok])):
        a=ok&(c!=i)&(p!=j);b=ok&(c==i)&(p==j)
        assert a.sum() and b.sum()
        loss.append(evaluate(x[a],x[b],bins))
    E=np.mean(loss,axis=0)
    m,h=np.unravel_index(E.argmin(),E.shape)
    # Only use outcomes from the outer holdout after selection, for scoring.
    scores=evaluate(x[ok],holdout,bins[[h]])
    return [int(params[m][0]),params[m][1],' '.join(str(10+k*5) for k in bins[h]),E[m,h],scores[m,0]]
def run():
    ext=pd.read_csv(root/'external/kemp5.csv')
    rows=[]
    for b in [1,2,10]:
        for i,j in it.product(np.unique(c),np.unique(p)):
            rows.append(['Clerx',i,j,b]+trial(b,i,j))
        for i,g in ext.groupby('cell'):
            e=g.negative_pA.to_numpy()
            rows.append(['Kemp',i,0,b]+trial(b,0,0,e[None,:]))
    df=pd.DataFrame(rows,columns=['archive','cell','protocol','bins','intercept','penalty','starts_ms','train_mae','test_mae'])
    df.to_csv(root/'nested.csv',index=False)
    a=df.pivot_table(index=['archive','cell'],columns='bins',values='test_mae')
    print(a.round(3));print(a.groupby(level=0).mean().round(3))
    print(df[df.bins==2].groupby(['archive','starts_ms']).size())
if __name__=='__main__':run()
