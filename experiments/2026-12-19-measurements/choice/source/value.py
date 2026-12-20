"""Separate the value of decoding from changing the selected experiment."""
from score import solve,draw,save,ACTIONS
from fractions import Fraction as F
from collections import defaultdict
from pathlib import Path
import sys

def decompose():
    rows=[]
    names=defaultdict(list)
    for i in draw():
        key,_,_,_=solve(i)
        a,b,c,d=[tuple(map(int,x)) for x in i[3]]
        opts={'S':[0,0]}
        for label,mask in zip('MWPX',['00001111','00110011','01010101','01100110']):
            opts[label]=[2*abs(sum(int(m)*(u-v) for m,u,v in zip(mask,l,r)))-2 for l,r in ((a,b),(c,d))]
        before=sum(max(x[k] for x in opts.values()) for k in (0,1))//2
        after=max(sum(x)//2 for x in opts.values())
        blind=key['hidden_value64']
        assert before==key['informed_value64'] and before>=after>=blind
        row=dict(id=i[0],family=i[1],blind64=blind,late64=after,early64=before,
                 interpretation64=after-blind,selection64=before-after)
        rows.append(row);names[i[1]].append(row)
    for family,grp in list(names.items())+[('all',rows)]:
        print(family,'interpretation and selection, percentage points',
              *(round(100*sum(v[k] for v in grp)/64/len(grp),6) for k in ('interpretation64','selection64')))
    return rows

def joint():
    # Complete source laws compatible with the two marginal rates.
    def acc(d):
        return F(1,2)+(abs(d)+2*abs(d-F(1,5))+abs(d-F(2,5)))/4
    pts=[F(i,5) for i in [-1,0,1,2,3]]
    assert list(map(acc,pts))==[F(9,10),F(7,10),F(3,5),F(7,10),F(9,10)]
    for x in range(20,61):
        for y in range(41):
            pa=[x,60-x,60-x,x-20];pb=[y,40-y,40-y,20+y]
            assert min(pa+pb)>=0 and sum(pa)==sum(pb)==100
            assert acc(F(x-y,100))==F(sum(max(a,b) for a,b in zip(pa,pb)),200)
    print('Paired calibration check passed.')
if __name__=='__main__':
    save(Path(sys.argv[1]),decompose())
    joint()
