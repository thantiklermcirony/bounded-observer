"""Generate or independently compare the data behind the offline figure."""
from pathlib import Path
import json,sys,subprocess
from limit import limit
from math import comb,pi,sin
def data():
    # Extra time coefficient from 0 to 10, step .1.
    curve=[round(limit(k/5,k/5),10) for k in range(101)]
    uneven=[round(limit(k/10,3*k/10),10) for k in range(101)]
    assert all(0<=y<=x<=1 for x,y in zip(curve,uneven))
    assert all(x<y for x,y in zip(curve,curve[1:]))
    r=subprocess.run([sys.executable,'-B','certificate.py','--points'],capture_output=True,check=True,text=True)
    clock=[0]+json.loads(r.stdout.strip().splitlines()[-1])
    W,n=321,256
    # Sine input and the same collecting row, compared directly with binomial entries.
    f=[sin(pi*j/(W+1))*(2/(W+1))**.5 for j in range(1,W+1)]
    b=[comb(n,n//2+j)/2**n for j in range(n//2+1)]+[0.]*(W-n//2-1)
    port=sum(x*y*b[abs(i-j)] for i,x in enumerate(f) for j,y in enumerate(f))**2
    assert min(clock[336:])*port>.99265
    return [clock,round(port,11),curve,uneven]
if __name__=="__main__":
    d=data()
    if '--emit' in sys.argv:print(json.dumps(d,separators=(',',':')))
    else:
        file=Path(__file__).with_name('index.html')
        saved=json.loads(file.read_text(encoding='utf-8').split('const data=')[1].splitlines()[0])
        for i in [0,2,3]:
            assert len(d[i])==len(saved[i])
            assert max(abs(a-b) for a,b in zip(d[i],saved[i]))<1.1e-10
        assert abs(d[1]-saved[1])<1.1e-11
        print("578 clock samples and two 101-point delay curves matched.")
        print("Single-port sine probability %.9f."%d[1])
