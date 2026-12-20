"""Cross-job determinants for a necessary condition of one-bit mediation."""
import numpy as np
import json,sys,zlib,base64,csv
from pathlib import Path
def datasets(folder):
 for key in ['runs_in_order','blind_runs']:
  for g in json.loads((folder/(key+'.json')).read_text())['machines']:
   lab=g.get('machine',g.get('set'))
   if 'missing' in lab:continue
   shape=(g['jobs'],g['circuits'],len(g['qubits']))
   def read(k,t):return np.frombuffer(zlib.decompress(base64.b64decode(g[k])),t).reshape(shape)
   x=read('setting','u1').astype(int);y=1.-read('zeros','<u2')/g['runs_per_circuit']
   assert x.min()==0 and x.max()==19 and 0<=y.min()<=y.max()<=1
   yield lab,x,y
def ideal():
 b,f=np.meshgrid(np.array([1,-1,3,-3,0])*np.pi/4,-np.array([1,-1,3,-3])*np.pi/4)
 p=(1-np.cos(b)*np.cos(f)+np.sin(f)*np.sin(b)*np.cos(b-f)).ravel()/2
 return (p-p.mean())/np.std(p)
def moments(x,y,blocks,offset):
 J,N,Q=x.shape
 # common slots for predecessor, future and two-back
 t=np.arange(2,N-1)
 j,i,q=np.indices((J,len(t),Q))
 c=x[:,t]+20*(q+Q*j)
 g=blocks*c+t[None,:,None]*blocks//N
 def reduce(z):
  return np.bincount(g.ravel(),z.ravel())[g]
 cnt=reduce(np.ones_like(g))
 def table(z):
  r=z-reduce(z)/cnt
  labels=c*20+x[:,t+offset]
  return np.bincount(labels.ravel(),r.ravel(),minlength=J*Q*400).reshape(J,Q*20,20)*20/len(t)
 a=table(y[:,t]);b=table(y[:,t-1])
 return a,b
def eliminate(a,b,u,v):
 # E[a_i]=s E[b_i] and E[u_j]=s E[v_j] under the model for i != j.
 n=len(a)
 av=a.sum(0)*v.sum(0)[:,None]-(a*v[:,:,None]).sum(0)
 bu=b.sum(0)*u.sum(0)[:,None]-(b*u[:,:,None]).sum(0)
 return (av-bu)/(n*(n-1))
def compare(anchor,probe):
 u=anchor[0]@ideal();v=anchor[1]@ideal()
 a,b=probe
 n=len(a);J=n//2
 def D(ix):return eliminate(a[ix],b[ix],u[ix],v[ix])
 tr=np.arange(J);te=np.arange(J,n)
 # Train a direction with no test outcomes. Project both axes of the
 # held-out moment pair, so the slope may differ from that in training.
 w=D(tr)
 w/=np.linalg.norm(w)
 def score(ix):return np.sum(w*D(ix))
 test=score(te)
 del1=np.array([score(te[te!=i]) for i in te])
 pseudo=len(te)*test-(len(te)-1)*del1
 split=np.arange(n)%2==0
 alternate=np.sum(D(split)*D(~split))/np.linalg.norm(D(split))
 # Independent ordered pairs in test, no reuse within the displayed pair partition.
 pairs=np.array([score(te[i:i+2]) for i in range(0,len(te)-1,2)])
 return dict(projection=test,jack_se=pseudo.std(ddof=1)/np.sqrt(len(te)),delete_min=del1.min(),delete_max=del1.max(),alternating=alternate,positive_pairs=sum(pairs>0),n_pairs=len(pairs),anchor_v=v.mean())
def run(folder):
 rows=[]
 for lab,x,y in datasets(folder):
  num=len(np.unique(x.reshape(len(x),-1),axis=0))
  for blocks in [1,4]:
   anchor=moments(x,y,blocks,-1)
   for tag,lag in [('predecessor',-1),('two_back',-2),('future',1)]:
    probe=moments(x,y,blocks,lag)
    r=compare(anchor,probe)
    rows.append(dict(label=lab,orders=num,blocks=blocks,probe=tag,**r))
    print(f'{lab:19s} {blocks} {tag:12s} {r["projection"]:.3g} ±{r["jack_se"]:.3g} ({r["projection"]/r["jack_se"]:.2f}) delete min {r["delete_min"]:.3g} alt {r["alternating"]:.3g} pairs {r["positive_pairs"]}/{r["n_pairs"]}')
 with open(Path(__file__).with_name('scores.csv'),'w') as g:
  f=csv.DictWriter(g,fieldnames=rows[0]);f.writeheader();f.writerows(rows)
if __name__=='__main__':run(Path(sys.argv[1]))
