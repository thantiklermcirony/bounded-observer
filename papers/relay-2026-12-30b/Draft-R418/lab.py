"""Check the app's spectral table and all five comparison modes."""
from pathlib import Path
import json
import re
import numpy as np

def spectra():
    A=np.array([0,1,4,10,12,17])
    B=np.array([0,1,8,11,13,17])
    v=np.ones(6)/np.sqrt(6)
    table={}
    for g in [0,7,9,-9]:
        rows=[]
        for E in [A,B,17-B,17-A]:
            w,Q=np.linalg.eigh(np.diag(E)+g*np.outer(v,v))
            rows.append([w.tolist(),((Q.T@v)**2).tolist()])
        table[str(g)]=rows
    return table

if __name__=='__main__':
    s=Path('index.html').read_text('utf8')
    data=json.loads(re.search(r'id="spectra" type="application/json">(.+?)</script>',s)[1])
    for k,z in spectra().items():
        assert np.max(abs(np.array(z)-np.array(data[k])))<1e-10
    def prob(g,t):
        return np.array([abs(np.exp(-1j*np.array(e)*t)@w)**2 for e,w in data[str(g)]])
    for t in np.linspace(0,6,401):
        assert np.ptp(prob(0,t))<1e-12
        assert np.max(abs(prob(9,t)-prob(-9,t)[::-1]))<1e-12
    values=prob(9,3*np.pi/4)
    assert np.all(values>[.15,.461,.686,.884]) and np.all(values<[.261,.504,.701,.972])
    for i,(e,w) in enumerate(data['7']):
        D=np.subtract.outer(e,e)*40/np.pi
        assert abs(w@np.sinc(D)@w-[.34506206,.40217756,.45028491,.51776807][i])<1e-8
        assert abs(w@(np.sinc(D/2)**2)@w-[.345607694,.401909366,.449495528,.518199893][i])<1e-8
    print('16 spectral records, 401 timing comparisons and 4 broad and copy checks passed.')
    print('Fixed signed setting at 3*pi/4:',*(round(float(x),7) for x in values))
