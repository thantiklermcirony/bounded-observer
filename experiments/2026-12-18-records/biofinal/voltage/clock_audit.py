"""Return timing comparison from the supplied offline windows."""
from pathlib import Path
import hashlib, itertools as it
import numpy as np,pandas as pd
from scipy.optimize import linprog
ROOT=Path(__file__).resolve().parent
configs={'main':(1,.75,False),'bin05':(.5,.75,False),'bin2':(2,.75,False),'wide':(1,.8,False),'narrow':(1,.7,False),'relative':(1,.75,True)}
P=np.array([np.eye(3)[list(p)] for p in it.permutations(range(3))])
cycles=np.array([i-j for i,j in it.combinations(P,2)])
lens=np.abs(cycles).sum((1,2))
assert (sum(lens==4),sum(lens==6))==(9,6)
def extrema(T):
 costs=abs((cycles*T).sum((1,2)))/lens
 i=costs.argmax()
 return costs[lens==4].max(),costs[lens==6].max(),int(i)
def compatible(lo,hi):
 # An upper and lower box allows additive completion iff all cycle
 # oriented sums with upper entries in one matching are nonnegative.
 for C in (cycles,-cycles):
  if np.any((np.where(C==1,hi,0.)-np.where(C==-1,lo,0.)).sum((1,2))<0):
   return False
 return True
def lp_check(T):
 A=np.array([[(r==i) for i in range(3)]+[(c==j) for j in range(2)] for r,c in np.ndindex(3,3)],dtype=float)
 y=T.ravel()
 mat=np.c_[np.vstack([A,-A]),-np.ones(18)]
 p=linprog([0]*5+[1],A_ub=mat,b_ub=np.r_[y,-y],bounds=[(None,None)]*6,method='highs')
 assert p.success
 v=(A@p.x[:5]).reshape(3,3)
 assert abs(abs(T-v).max()-p.fun)<1e-7
 return p.fun,v
def binned(a,dt):
 hz,v,n=a
 width=max(1,round(hz*dt/1000))
 span=1000*width/hz
 num=int(np.ceil(200/span))+1
 pre=v[n-(n//width)*width:n].reshape(-1,width).mean(1)
 x=v[2*n-width:2*n+width*num].reshape(-1,width).mean(1)
 t=(np.arange(len(x))-.5)*span
 return x,t,pre
def first(x,t,m):
 # t[0] is the centre of the final bin before release.
 reached=(x[:,None]>=m[None,:])
 loc=reached.argmax(0)
 out=np.full(3,np.inf)
 for i,k in enumerate(loc):
  if k>0:out[i]=t[k-1]+(t[k]-t[k-1])*(m[i]-x[k-1])/(x[k]-x[k-1])
  elif reached[0,i]:out[i]=t[0]
 return out
def brackets(curves,marks,e):
 # A monotone true trajectory is not assumed. A first crossing of level m
 # must lie between first observed crossings at m-e and m+e. An absent
 # upper crossing gives an infinite upper bound.
 lo=np.array([np.maximum(0,first(x,t,m-e)) for (x,t),m in zip(curves,marks)])
 hi=np.array([first(x,t,m+e) for (x,t),m in zip(curves,marks)])
 return lo,hi
def needed(curves,marks,depth):
 l=0.;h=depth
 while not compatible(*brackets(curves,marks,h)):h*=2
 for i in range(42):
  m=(l+h)*.5
  if compatible(*brackets(curves,marks,m)):h=m
  else:l=m
 return h
def analyze(f,group,tag,rec):
 dt,frac,relative=configs[tag]
 levels=np.array([frac,.5,1-frac])
 base=np.array([np.median(v[:n]) for hz,v,n in rec])
 late=np.array([np.median(v[n:2*n]) for hz,v,n in rec])
 rests=base if relative else np.full(3,np.median(base))
 D=min(rests-late)
 out=dict(file=f,source=group,setting=tag,depth=D,base_spread=np.ptp(base),late_spread=np.ptp(late),ranked=int(np.all(np.diff(late)>0)))
 if D<=0:return dict(**out,result='nonpositive'),[]
 curves=[];marks=rests[:,None]-D*levels[None,:]
 residual=[]
 for a in rec:
  x,t,pre=binned(a,dt)
  curves.append((x,t));residual.extend(pre-np.median(pre))
 T=np.array([first(x,t,m) for (x,t),m in zip(curves,marks)])
 sigma=np.std(residual)
 allowance=np.max(np.abs(residual))
 out.update(pre_sd=sigma,pre_max=allowance)
 obs=[]
 for i,j in np.ndindex(3,3):
  t=T[i,j]
  obs.append([f,tag,i,j,base[i],late[i],marks[i,j],t if np.isfinite(t) else None])
 if T.min()<0 or T.max()>200 or not np.all(np.diff(T,axis=1)>0):
  return dict(**out,result='missing_or_unordered'),obs
 q,r,c=extrema(T);e=max(q,r)
 elp,fit=lp_check(T)
 assert abs(e-elp)<1e-7 and compatible(T-e-1.e-9,T+e+1.e-9)
 if e>1e-8:assert not compatible(T-e+1.e-9,T+e-1.e-9)
 value=needed(curves,marks,D)
 baseline=T[:2,2].mean()
 forecast=baseline+T[2,:2].mean()-T[:2,:2].mean()
 out.update(result='ok',four=q,six=r,minimum=e,lp_error=abs(e-elp),witness=c,minimum_voltage=value,vs_pre=value-allowance,vs_sd=value/sigma if sigma>0 else np.inf,mean_middle_time=T[:,1].mean(),test=T[2,2],forecast=forecast,naive=baseline,ae=abs(T[2,2]-forecast),naive_ae=abs(T[2,2]-baseline),ordered_fit=int(np.all(np.diff(fit,axis=1)>0)),nonnegative_fit=int(np.all(fit>=0)))
 for row,z in zip(obs,fit.ravel()):row.append(z)
 return out,obs

def run():
 source=pd.read_csv(ROOT/'steps.csv')
 details=[];times=[]
 with np.load(ROOT/'windows.npz',allow_pickle=False) as w:
  for f,d in source.groupby('file'):
   group='flat' if d.exact.min() else 'varying'
   rec=[]
   for row in d.sort_values('rank').itertuples(index=False):
    a=w[f+'_'+str(row.rank)]
    assert hashlib.sha256(a.tobytes()).hexdigest()==row.sha256
    rec.append((row.Hz,a[0].astype(float),row.n20))
   for tag in configs:
    out,obs=analyze(f,group,tag,rec)
    details.append(out);times.extend(obs)
 tab=pd.DataFrame(details)
 tab.to_csv(ROOT/'results.csv',index=False)
 pd.DataFrame(times,columns='file setting rank mark pre late level t_ms fit_ms'.split()).to_csv(ROOT/'timings.csv',index=False)
 rows=[]
 for tag,g in tab.groupby('setting'):
  for s,p in [('all',g),*g.groupby('source')]:
   ok=p[p.result=='ok']
   r=[tag,s,len(p),len(ok),*np.percentile(ok.minimum,[0,25,50,75,100]),sum(ok.minimum>.5),sum(ok.minimum>1),sum(ok.minimum>2),sum(ok.six>ok.four+1e-9),ok.minimum_voltage.median(),ok.pre_sd.median(),ok.pre_max.median(),sum(ok.vs_pre>0),ok.ae.mean(),ok.naive_ae.mean(),sum(ok.ae<ok.naive_ae)]
   rows.append(r)
 summary=pd.DataFrame(rows,columns='setting source total n min q1 median q3 max gt05 gt1 gt2 six_wins median_voltage median_pre_sd median_pre_max gt_baseline mae naive_mae better'.split())
 summary.to_csv(ROOT/'summary.csv',index=False)
 print(summary.query("setting=='main' or source=='all'").round(4).to_string(index=False))
 print('max lp error',tab.lp_error.max())
 print(tab.query("setting=='main'").groupby(['source','result']).size())
if __name__=='__main__':run()
