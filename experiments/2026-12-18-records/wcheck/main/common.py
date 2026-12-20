"""Shared decoding for the reweighting, analytical score and proposed schedules."""
from pathlib import Path
import numpy as np,pandas as pd
import hashlib,base64,zlib,json
root=Path(__file__).resolve().parents[2]
a=(1-1/np.sqrt(2))/2
p=np.array([.25,.5,1,.75,a,.5,.25,.75,1,a,1,.75,.25,.5,1-a,.75,1,.5,.25,1-a])
hi=(p>.5).astype(float)
c=np.where(np.arange(20)%5==4,0,(-1)**np.arange(20))
def data():
    files=[('runs_in_order','c71aabaaac11696f34246f1ebc45b131ee0e52fc',['Torino','Garnet']),('blind_runs','a31125149e91f8f02ed2933783c1b64cfef18434',['Pittsburgh','Feb','Mar','extra'])]
    for f,sha,names in files:
        b=(root/'circuits/inputs'/(f+'.json')).read_bytes()
        assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
        for name,m in zip(names,json.loads(b)['machines'],strict=True):
            if name in ('Pittsburgh','extra'):continue
            def unpack(k,typ):return np.frombuffer(zlib.decompress(base64.b64decode(m[k])),typ).reshape(m['jobs'],m['circuits'],-1)
            x=unpack('setting','u1').astype(int);y=1-unpack('zeros','<u2')/10000
            assert m['runs_per_circuit']==10000 and np.all(np.sort(x,axis=1)==np.repeat(np.arange(20),x.shape[1]//20)[None,:,None])
            for q,label in enumerate(m['qubits']):yield name,label,x[:,:,q],y[:,:,q]
def q81():
    return next((x,y) for n,q,x,y in data() if n=='Mar' and q==81)
def pool(x,y):
    return np.bincount(x.ravel(),y.ravel(),minlength=20)/np.bincount(x.ravel(),minlength=20)
def cell(x,y):
    n=len(x)
    return pool(x+20*np.arange(n)[:,None],y).reshape(n,20)
def W(t):
    a=t.reshape(*t.shape[:-1],4,5)
    return np.linalg.det(a[...,:4]-a[...,4:])*1e5
def grad(t):
    # Each column of the derivative is exact by multilinearity.
    return (W(t+np.eye(20))-W(t-np.eye(20)))/2
def dump(rows,path):
    d=pd.DataFrame(rows);d.to_csv(path,index=False,float_format='%.12g');return d
assert np.allclose(grad(p),1e5*c/16,atol=1e-8) and np.isclose(hi.mean(),.5)
