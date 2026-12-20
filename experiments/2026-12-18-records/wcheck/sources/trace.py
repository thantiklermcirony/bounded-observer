"""Audit the earlier public tables and reconstruct an earlier model. No network."""
from pathlib import Path
import base64,json,zlib
import numpy as np
here=Path(__file__).resolve().parent
archive=here.parent.parent/'circuits'/'inputs'/'blind_runs.json'
reference=json.loads((here/'published_tables.json').read_text())
t=reference['march']
m=next(m for m in json.loads(archive.read_text())['machines'] if m['set']=='Brisbane, March')
assert t['qubits']==m['qubits']
def read(k,dtype):
 return np.frombuffer(zlib.decompress(base64.b64decode(m[k])),dtype).reshape(m['jobs'],m['circuits'],-1)
c=read('setting','u1');z=read('zeros','<u2')
n=len(t['qubits'])
mean=np.zeros((n,20)); tot=0
for u in range(n):
 for s in range(20):
    mask=c[:,:,u]==s
    assert mask.sum()*m['runs_per_circuit']==t['runs_per_entry']
    count=z[:,:,u][mask].sum()
    mean[u,s]=count/t['runs_per_entry']
    assert int(count)==round(t['runs_per_entry']*np.array(t['tables'][u]).ravel()[s])
    tot+=1
print('Matched integer totals for',tot,'qubit-setting cells')
print('Max absolute difference to earlier extracted rounded probabilities',np.max(abs(mean-np.array(t['tables']).reshape(n,20))))
# Recreate the three-lag affine extrapolation in the pinned past.py, using
# ordinary least squares with job means projected out within each current setting.
q=t['qubits'].index(81); codes=c[:,:,q];raw=z[:,:,q]/m['runs_per_circuit']; entry=mean[q]
v=(1-1/np.sqrt(2))/2
ideal=1-np.array([.25,.5,1,.75,v,.5,.25,.75,1,v,1,.75,.25,.5,1-v,.75,1,.5,.25,1-v])
floor,contrast=np.linalg.lstsq(np.column_stack([np.ones(20),ideal]),entry,rcond=None)[0]
previous=1-((entry-floor)/contrast)[codes]
history=np.stack([np.roll(previous,i,axis=1) for i in (1,2,3)],axis=-1)
new=np.zeros(20)
for s in range(20):
 h=history[codes==s].reshape(len(codes),10,3)
 y=raw[codes==s].reshape(len(codes),10)
 b=np.linalg.lstsq((h-h.mean(1,keepdims=True)).reshape(-1,3),(y-y.mean(1,keepdims=True)).ravel(),rcond=None)[0]
 new[s]=entry[s]-h.mean((0,1))@b
def W(p):
 t=p.reshape(4,5)
 return np.linalg.det(t[:,:4]-t[:,4,None])
print('Earlier W raw and three-lag extrapolation',W(entry),W(new),'fractional drop',1-W(new)/W(entry))
assert abs(W(entry)-reference['prior81']['W'])<1e-12
assert abs(W(new)-reference['prior81']['W_wiped'])<1e-12
