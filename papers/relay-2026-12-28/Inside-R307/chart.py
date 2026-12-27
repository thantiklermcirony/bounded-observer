"""Page values from the checked text intervals. No external resources."""
from pathlib import Path
import re

def samples():
    here=Path(__file__).resolve().parent
    def lines(name):return (here/name).read_text(encoding="utf8").splitlines()
    w=lines('witness-full.txt')
    states=[]
    for i in range(1,17,2):
        state=int(w[i].split()[0])
        hi,lo=map(int,w[i+1].split()[-2:])
        states.append([state,hi/10**6,lo/10**6])
    assert max(r[1] for r in states)==.826190 and min(r[2] for r in states)==.926964
    light=[]
    for row in lines("light.txt")[3:]:
        n,idx,p=row.split()[:3]
        a=[float(x) for x in re.findall(r'\d+\.\d+',row)]
        assert len(a)==7
        light.append([int(n),-1 if idx=='mean' else int(idx),a[0],*(sum(a[j:j+2])/2 for j in (1,3,5))])
    assert len(light)==10
    return dict(states=states,light=light)
