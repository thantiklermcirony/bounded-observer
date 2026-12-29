"""Independent spectral curves for the offline viewer, one value per eighth time unit."""
import json
from functools import reduce
from pathlib import Path
import numpy as np
from decision import long,short,bound

def kron(*args):return reduce(np.kron,args)
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
def operator(word):
    return kron(*(dict(I=I,X=X,Y=Y,Z=Z)[c] for c in word))
def points(model,v):
    h=sum(map(operator,model))+v*operator('IXIII')
    start=np.zeros(32)
    start[[0,16]]=1/np.sqrt(2)
    e,Q=np.linalg.eigh(h)
    states=Q@((Q.conj().T@start)[:,None]*np.exp(-1j*np.outer(e,np.arange(81)/8)))
    assert np.max(abs(np.sum(abs(states)**2,axis=0)-1))<2e-13
    p=np.sum(abs(states[::2,:])**2,axis=0)
    if v==2:
        a,b=bound(model)
        assert abs(float(a)-p[63])<5e-13 and abs(float(b)-p[63])<5e-13
    return np.round(p,11).tolist()
def data():
    series=[[points(model,v) for model in [long,short]] for v in (0,2)]
    assert np.allclose(*series[0],rtol=0,atol=1.1e-11)
    return json.dumps(series,separators=(',',':'))
if __name__=='__main__':
    viewer=Path(__file__).with_name('index.html')
    p=json.loads(data())
    if viewer.is_file():
        saved=json.loads(viewer.read_text('utf8').split('const curves=')[1].split(';')[0])
        assert np.allclose(saved,p,rtol=0,atol=1.1e-11)
    else:
        print(data())
    print('81 times, four curves. Agreement at the endpoints and with both exact bounds.')
    for field,rows in zip((0,2),p):
        print('field %d, t=63/8: %.8f %.8f'%(field,rows[0][63],rows[1][63]))
