from pathlib import Path
from check import design, reduced, floor
import numpy as np
import json,sys

def calculate():
    data=[]
    for d in (16,64,256,1024):
        k,L,g,a,b=design(d)
        t=(a+b)*np.arange(201)/200
        yy=[np.sum(abs(reduced(L,c,t)[k:])**2,axis=0) for c in (g,1)]
        data.append([d,g,a,b,floor(d),L-k,*[p.tolist() for p in yy]])
    return data

if __name__=='__main__':
    target=Path(__file__).resolve().parent.parent/'index.html'
    text=target.read_text(encoding='utf8')
    data=calculate()
    left,rest=text.split('const traces=')
    old,right=rest.split(';\nconst $=')
    if '--build' in sys.argv:
        target.write_text(left+'const traces='+json.dumps(data,separators=(',',':'))+';\nconst $='+right,encoding='utf8',newline='\n')
    else:
        for x,y in zip(json.loads(old),data,strict=True):
            assert np.allclose(x[:6],y[:6],rtol=0,atol=1.e-10)
            assert np.allclose(x[6:],y[6:],rtol=0,atol=1.e-9)
        print('All 1,608 sampled probabilities and settings match the page.')
