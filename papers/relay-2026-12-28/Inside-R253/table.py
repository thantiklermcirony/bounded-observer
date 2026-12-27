"""Build and check the local five-number table embedded in the offline page."""
import json
from pathlib import Path
from pin import ring
import numpy as np

def table():
    rows=[]
    for L in (16,64,128):
        for t in (0.,.1,.25,.5,.75,.95,1.):
            for g in (.005,.02,.1,.32,.7,1.,2.,10.):
                M,b=ring(L,t,g)
                rows.append([M[0,0],M[0,1],M[1,1],b[0],b[1]])
    return rows

if __name__=='__main__':
    s=Path('index.html').read_text(encoding='utf8')
    saved=json.loads(s.split('const tables=')[1].split('\n')[0])
    new=table()
    assert len(saved)==168 and np.max(np.abs(np.array(new)-saved))<1.e-10
    print('168 sets of five measurements matched the browser data to 1e-10.')
