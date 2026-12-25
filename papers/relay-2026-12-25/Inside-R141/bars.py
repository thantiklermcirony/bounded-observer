"""Recompute all the timed bars of the interactive page."""
from Delay.check import decompose,pi,np
from pathlib import Path
import json
def curves():
    models=[decompose(2,20,10*pi,'spin',a) for a in (None,0.,.37)]
    for i in range(201):
        u=i*pi/5
        def row(E,A,F,B):
            a=A@np.exp(-1j*u*E)
            b=B@np.exp(-1j*u*F)
            return [round(float(np.linalg.norm(z)**2/4),10) for z in (a+b,a-b)]
        yield [row(*m) for m in models]
if __name__=='__main__':
    data=json.loads(Path(__file__).with_name('index.html').read_text(encoding='utf8').split('const data=')[1].split(';')[0])
    assert np.max(np.abs(np.array(data)-np.array(list(curves()))))<1.e-9
    print('All 201 delays and three entrance designs matched within 1e-9.')
