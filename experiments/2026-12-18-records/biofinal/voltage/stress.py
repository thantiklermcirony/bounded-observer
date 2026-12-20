"""Secondary checks, including independent noncrossing and direct interval timing tests."""
import pandas as pd,numpy as np
from pathlib import Path
from itertools import combinations
from scipy.optimize import linprog
ROOT=Path(__file__).resolve().parent

def ordered(T,starts):
 # vectorised all 9 fitted times plus one allowance
 index=np.eye(10)
 grad=index[:9].reshape(3,3,10)
 inc=np.diff(grad,axis=1).reshape(-1,10)
 order=np.diff(grad,axis=0).reshape(-1,10)
 fits=grad.reshape(-1,10)
 A=np.vstack([fits-index[-1],-fits-index[-1],-inc])
 b=np.r_[T.ravel(),-T.ravel(),np.zeros(len(inc))]
 if starts:
  A=np.vstack([A,order]);b=np.r_[b,np.zeros(len(order))]
 eq=np.diff(np.diff(grad,axis=1),axis=0).reshape(-1,10)
 p=linprog(index[-1],A_ub=A,b_ub=b,A_eq=eq,b_eq=np.zeros(len(eq)),bounds=(0,None),method='highs')
 assert p.success
 return p.fun

def check_cross(X,m,dt):
 # Different orders at two sample instants inside the common marked band,
 # after allowing all observations to vary independently by epsilon.
 best=0.;info=None
 for i,j in combinations(range(len(X)),2):
  x,y=X[i],X[j]
  guard=np.minimum(np.minimum(x,y)-m[0],m[-1]-np.maximum(x,y))
  pos=np.minimum((x-y)/2,guard)
  neg=np.minimum((y-x)/2,guard)
  a=pos.argmax();b=neg.argmax()
  bound=min(pos[a],neg[b])
  if bound>best:
   best=bound
   info=(i,j,dt*(a+.5),x[a],y[a],dt*(b+.5),x[b],y[b],m[0],m[-1],best)
 return best,info

def run():
 inp=pd.read_csv(ROOT/'steps.csv')
 t=pd.read_csv(ROOT/'timings.csv').query('setting=="main"')
 z=pd.read_csv(ROOT/'results.csv').query('setting=="main"').set_index('file')
 rows=[];points=[]
 with np.load(ROOT/'windows.npz',allow_pickle=False) as f:
  for file,b in inp.groupby('file'):
   hz=b.Hz.iloc[0];n=int(b.n20.iloc[0]);q=round(hz/1000);dt=1000*q/hz
   assert b.Hz.nunique()==b.n20.nunique()==1
   raw=np.stack([f[file+'_'+str(j)][0] for j in range(3)]).astype(float)
   length=int(200/dt)
   X=raw[:,2*n:2*n+q*length].reshape(3,-1,q).mean(2)
   base=np.median(np.median(raw[:,:n],axis=1));D=base-np.median(raw[:,n:2*n],axis=1).max()
   M=base-D*np.array([.75,.5,.25])
   minimum,info=check_cross(X,M,dt)
   if info is not None:points.append([file,*info])
   T=t[t.file==file].pivot(index='rank',columns='mark',values='t_ms').values
   observed=T[-1,-1];unshift=T[:2,-1].mean()
   pred1=T[-1,1]+np.diff(T[:2,1:],axis=1).mean()
   ratios=np.diff(T[:2,1:],axis=1)[:,0]/np.diff(T[:2,:2],axis=1)[:,0]
   pred2=T[-1,1]+ratios.mean()*(T[-1,1]-T[-1,0])
   pred3=2*T[-1,1]-T[-1,0]
   AE=np.abs((T-T.mean(axis=1,keepdims=True)-T.mean(axis=0,keepdims=True)+T.mean())*9/4)
   naive_ae=np.abs((T-T.mean(axis=0,keepdims=True))*3/2)
   v=z.loc[file]
   assert abs(v.ae-AE[2,2])<1e-9 and abs(v.naive_ae-naive_ae[2,2])<1.e-9
   pos=ordered(T,False);ordinal=ordered(T,True)
   assert min(pos,ordinal)>=v.minimum-1.e-8
   rows.append([file,v.source,v.minimum,pos,ordinal,minimum,v.pre_max,v.minimum_voltage,v.base_spread,v.depth,v.ae,v.naive_ae,abs(pred1-observed),abs(pred2-observed),abs(pred3-observed),AE.mean(),naive_ae.mean()])
 p=pd.DataFrame(rows,columns='file source basic nonnegative_ordered ordinal cross_margin pre_max minimum_voltage spread depth additive naive middle ratio speed all9 all9_naive'.split())
 p.to_csv(ROOT/'stress.csv',index=False)
 pd.DataFrame(points,columns='file i j pos_time pos_i pos_j neg_time neg_i neg_j deep shallow margin'.split()).to_csv(ROOT/'cross_witnesses.csv',index=False)
 for name,x in [('all',p),*p.groupby('source')]:
  print(name,len(x),'nonnegative raises',sum(x.nonnegative_ordered>x.basic+1.e-8),'ordinal raises',sum(x.ordinal>x.basic+1.e-8),'crossings',sum(x.cross_margin>0),'above pre max',sum(x.cross_margin>x.pre_max))
  print(x[['additive','naive','middle','ratio','speed','all9','all9_naive']].mean().round(4).to_dict())
  print('additive beats middle',sum(x.additive<x.middle),'all nine wins',sum(x.all9<x.all9_naive))
 print(p.nlargest(7,'cross_margin')[['file','source','cross_margin','pre_max','basic','ordinal','spread']].round(4).to_string(index=False))
if __name__=='__main__':run()
