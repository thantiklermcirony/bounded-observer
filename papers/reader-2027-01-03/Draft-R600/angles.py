"""R600. Calibrate a localized three-cell motif once per full twist."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
root=here.parent if (here.parent/'Draft-R599').is_dir() else here.parents[1]/'outputs'
sys.path.insert(0,str(root/'Draft-R599'))
from transfer import I,Q,U,CASES,coefficients,compact
from cover import inputs,tile,interval_row
from spectrum import HIGH,trig_mid
pi=I(I(Q('3.141592653589793238462643383279')).a,I(Q('3.141592653589793238462643383280')).b)
def angles(beta):
    F=inputs(coefficients(beta))
    q=I(0);smooth=I(0);n=0
    for c in range(10,500,20):
        z=8 if c<=10 else 32 if c<=90 else 64 if c<=190 else 128
        parts=1 if c<=250 else 2
        d=16 if c<=90 else 24
        Y,y=tile(F,c,10,parts=parts,d=d,z=z)
        for l in range(c-9,c+10,2):
            u=interval_row(Y,y,c,10,Q(l),Q(l))
            L=-160000000*(u[24]+Q(25,432)*u[9])
            x=pi*Q(l,1000)
            W=trig_mid(x)[0]*x.inv();v=trig_mid(2*x)[1]
            term=W*W*L*(9-8*v)*(13248*v+Q(2449,2))
            q=q+term
            smooth=smooth+Q(500-l,500)**2*term
            n+=1
    assert n==250
    return tuple(compact(x*Q(4,500)*(HIGH/3200000)**2,10**9) for x in (q,smooth))

def main():
    from concurrent.futures import ProcessPoolExecutor
    print('Alternating phase at pitch 500 on 250 positive odd lines, nanoradians, sharp then Fejer')
    with ProcessPoolExecutor(max_workers=3) as pool:
        for b,((lo,hi),(a,c)) in zip(CASES,pool.map(angles,CASES)):
            print(b,lo,hi,a,c,flush=True)
if __name__=='__main__':main()
