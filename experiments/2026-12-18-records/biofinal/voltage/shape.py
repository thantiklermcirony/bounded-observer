"""More restrictive common exponential, ordered starts and raw trace sensitivities."""
from pathlib import Path
from itertools import combinations
from scipy.optimize import linprog
import pandas as pd,numpy as np
from stress import check_cross
root=Path(__file__).resolve().parent
def exponential(T,frac):
 s=-np.log([frac,.5,1-frac])
 s-=s[0]
 a=np.array([[t[k]-t[j],s[k]-s[j]] for t in T for j,k in combinations(range(3),2)])
 v,w=a.T
 e=np.max(abs(v[:,None]*w-w[:,None]*v)/(2*(w[:,None]+w)))
 bound=np.max((v-2*e)/w)
 assert bound<=np.min((v+2*e)/w)+1.e-9
 # Independent linear program allowing free offsets and positive scale.
 x=np.c_[np.repeat(np.eye(3),3,axis=0),np.tile(s,3)]
 q=linprog([0,0,0,0,1],A_ub=np.c_[np.vstack([x,-x]),-np.ones(18)],b_ub=np.r_[T.ravel(),-T.ravel()],bounds=[(None,None)]*3+[(0,None)]*2,method='highs')
 assert q.success and abs(q.fun-e)<1.e-8
 shape_ratio=(s[2]-s[1])/s[1]
 pred=T[2,1]+shape_ratio*(T[2,1]-T[2,0])
 return e,bound,abs(T[2,2]-pred)
def run():
 data=pd.read_csv(root/'timings.csv')
 src=pd.read_csv(root/'steps.csv')
 stats=pd.read_csv(root/'results.csv').set_index(['file','setting'])
 rows=[]
 z=np.load(root/'windows.npz',allow_pickle=False)
 for (file,tag),g in data.groupby(['file','setting']):
  v=stats.loc[file,tag]
  if v.result!='ok':continue
  T=g.pivot(index='rank',columns='mark',values='t_ms').values
  frac={'narrow':.7,'wide':.8}.get(tag,.75)
  e,k,ae=exponential(T,frac)
  assert e>=v.minimum-1.e-8
  a=src[src.file==file].iloc[0]
  fs=a.Hz;n=int(a.n20)
  raw=np.stack([z[file+'_'+str(i)][0] for i in range(3)]).astype(float)
  hz={ 'bin05':.5,'bin2':2}.get(tag,1)
  q=round(fs*hz/1000);dt=1000*q/fs
  X=raw[:,2*n:2*n+int(200/dt)*q].reshape(3,-1,q).mean(2)
  if tag=='relative':
   X-=np.median(raw[:,:n],axis=1,keepdims=True);marks=-v.depth*np.array([frac,.5,1-frac])
  else:marks=g[g['rank']==0].sort_values('mark').level.values
  cross=check_cross(X,marks,dt)[0]
  spike=int(np.max(raw[:,2*n:2*n+round(.2*fs)])>0)
  rows.append([file,tag,v.source,v.minimum,e,k,ae,cross,v.pre_max,spike])
 r=pd.DataFrame(rows,columns='file setting source additive exponential fitted_tau exponential_ae reversal pre_max positive_peak'.split())
 r.to_csv(root/'shape.csv',index=False)
 d=r.query('setting=="main"')
 for name,g in [('all',d),*d.groupby('source')]:
  print(name,len(g),'median e exp, add',g.exponential.median(),g['additive'].median(),'exp>0.5',sum(g.exponential>.5),'add>0.5',sum(g['additive']>.5),'only exp fails',sum((g['additive']<=.5)&(g.exponential>.5)),'exp MAE',g.exponential_ae.mean())
  print('positive peak',sum(g.positive_peak),'elevated cross with positive peak',sum((g.reversal>g.pre_max)&g.positive_peak.astype(bool)))
 print('Order reversals exceeding pre-step comparison')
 print(r.assign(robust=(r.reversal>r.pre_max)).groupby('setting').robust.agg(['sum','size']))
 q=r.assign(robust=(r.reversal>r.pre_max)).groupby('file').robust.sum()
 print('every sensitivity:',q[q==6].to_dict())
 print('all robust main cases',d[d.reversal>d.pre_max][['file','reversal','pre_max','positive_peak']].round(3).to_string(index=False))
if __name__=='__main__':run()
