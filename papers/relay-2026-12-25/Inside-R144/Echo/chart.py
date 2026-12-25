"""Check the offline display directly against the operator dynamics."""
from check import probe,frame,error,sqrt,np
from pathlib import Path
import json,sys,re
page=Path(__file__).resolve().parents[1]/'index.html'
s=page.read_text(encoding='utf8')
rows={}
for d in (16,64,256,1024):
    w=int(2*sqrt(d))
    t=frame(d,w)[-1]
    rows[str(d)]=[max(0,1-error(d,w,t)**2/4),
                  [[v,*probe(d,w,v)] for v in np.linspace(t-sqrt(w)/4,t+sqrt(w)/4,21)]]
if '--build' in sys.argv:
    s=re.sub('const rows=.*?;', 'const rows='+json.dumps(rows,separators=(',',':'))+';',s)
    page.write_text(s,encoding='utf8',newline='\n')
payload=json.loads(re.search('const rows=(.*?);',s)[1])
assert rows.keys()==payload.keys()
for key,(floor,points) in rows.items():
    assert abs(payload[key][0]-floor)<1e-9
    assert np.allclose(payload[key][1],points,rtol=0,atol=1e-9)
print('Checked 84 times, 168 probabilities and four midpoint bounds.')
