"""Finite shell calculations at temperature scale T=1."""
import json,sys,math
from pathlib import Path

def term(j,p,w=.5):
    m=j*math.log(2)
    count=(1<<j)//j**p
    y=math.exp(-2*w*m)
    # Retain d_j*y_j even after y_j underflows.
    c=(count/(1<<j))*math.exp((1-2*w)*m)
    return c,c*((math.log1p(y)/y if y else 1)+2*w*m/(1+y)),c*4*w*m*m/(1+y)**2

def block(n,p,w=.5):
    return [math.fsum(x) for x in zip(*(term(j,p,w) for j in range(n,2*n)))]

def main():
    data={}
    for p in [2,3,4]:
        a,b=block(2048,p),block(4096,p)
        r=[y/x for x,y in zip(a,b)]
        assert all(abs(y/2**(i+1-p)-1)<.002 for i,y in enumerate(r))
        n=32
        delta=1.e-6
        num=(block(n,p,.55-delta)[1]-block(n,p,.55+delta)[1])/(2*delta)
        assert abs(num/block(n,p,.55)[2]-1)<1e-7
        data[str(p)]={'block_4096_over_2048':[round(x,7) for x in r]}
    out={'columns':['crossing','entropy','derivative_magnitude'],'by_p':data}
    path=Path(__file__).with_suffix('.json')
    if sys.argv[1:]==['--record']:path.write_bytes((json.dumps(out,indent=2)+'\n').encode())
    else:assert out==json.loads(path.read_text())
    print(out)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    main()
