"""Supplementary sensitivity only. Use local files already decoded by the research team."""
import base64,json,zlib,sys
from pathlib import Path
import numpy as np
from flanks import flanks
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
def load(name):
    d=json.loads((root/(name+'.json')).read_text())
    for m in d['machines']:
        shape=(m['jobs'],m['circuits'],len(m['qubits']))
        def read(key,typ):
            return np.frombuffer(zlib.decompress(base64.b64decode(m[key])),typ).reshape(shape)
        yield m.get('machine',m.get('set')),read('setting','u1'),1-read('zeros','<u2')/m['runs_per_circuit']
def main():
    beta=np.array([1,-1,3,-3,0])*np.pi/4
    b,f=np.meshgrid(beta,-beta[:4])
    z=np.cos(f)*np.cos(b)-np.sin(f)*np.sin(b)*np.cos(b-f)
    p=np.round((1-z.ravel())/2,12)
    print('P(1)',p)
    for fname in ['runs_in_order','blind_runs']:
        for name,x,y in load(fname):
            if 'missing' in name:continue
            assert np.all((x>=0)&(x<20))
            means=np.array([y[x==k].mean() for k in range(20)])
            print(name,x.shape,'corr',round(np.corrcoef(p,means)[0,1],4))
            for tie in [False,True]:
                h=(p[x]>=.5 if tie else p[x]>.5)
                print('ties high',tie,flanks(x,h,y))
                # Put the first slot of each triple in the centre. Its two
                # flanks now represent two later slots (+1 vs +2).
                t=np.arange(x.shape[1])
                i=np.arange(0,len(t)-2,3)
                t[i],t[i+1]=t[i+1].copy(),t[i].copy()
                print('future vs future',tie,flanks(x[:,t],h[:,t],y[:,t]))
                if 'Pittsburgh' not in name:
                    a=slice(len(x)//2,None)
                    print('second half',tie,flanks(x[a],h[a],y[a]))
if __name__=='__main__':main()
