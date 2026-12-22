"""Export only derived model quantities to the offline reader."""
from wide import solve,indices
from pathlib import Path
import json,numpy as np

def page_data():
    j,A,M,y,c=solve()
    mult=1+A@c
    stats=np.stack([np.exp(y),np.exp(M@np.log(mult)),M@mult],axis=1).reshape(3,3,3)
    segment=[mult[np.searchsorted(j,k)+np.arange(-22,23)] for k in indices]
    rows=np.loadtxt('cancel.txt',skiprows=4)
    cuts=[[int(x[0]),int(x[1]),int(x[2]),*x[6:10]] for x in rows]
    scores={a[0]:np.array(a[1:],float) for a in [s.split() for s in Path('score.txt').read_text().splitlines()[2:] if not s.startswith("change ")]}
    for key,a,b in [('full',40,24),('near',25,12),('distant',80,24),('strict',60,32),('wide',40,12)]:
        row=next(v for v in cuts if v[:2]==[a,b])
        assert np.allclose(row[2:],scores[key][[0,7,8,15,16]],atol=7.e-6,rtol=0)
    return dict(centres=indices.tolist(),stats=stats.tolist(),shells=np.stack(segment).tolist(),cuts=cuts)
def check():
    expected=page_data()
    doc=Path('index.html').read_text(encoding='utf8')
    loaded=json.loads(doc.split('const raw=')[1].split(';')[0])
    assert expected.keys()==loaded.keys()
    tot=0
    for k in loaded:
        assert np.allclose(loaded[k],expected[k],atol=2.e-9,rtol=1.e-10)
        tot+=np.array(loaded[k]).size
    print(tot,'interactive values checked.')
if __name__=='__main__':check()
