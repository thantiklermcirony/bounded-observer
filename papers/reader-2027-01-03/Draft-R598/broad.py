"""Enclose the displacement row throughout a finite bandwidth, including its interior."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
root=here.parent if (here.parent/'Draft-R597').is_dir() else here.parents[1]/'outputs'
sys.path[:0]=[str(root/'Draft-R597'),str(root/'Draft-R595')]
from adjoint import I,Q,U,CASES,reverse,orbit
from spectrum import trig_mid
cuts=[4,6,8,10,12,14,16,18,20,22,24,26,28,29,30,31,32]
piLo=Q('3.14159')
piHi=Q('3.14160')
def target(lo,hi):
    arg=piLo*max(lo-18,18-hi,0)/28
    c=trig_mid(I(arg))[1]
    assert c.a>0
    return Q(c.b,U)
def enclose(beta):
    end=orbit(beta)
    results=[]
    for lo,hi in zip(cuts,cuts[1:]):
        v,row=reverse(beta,I(lo*U,hi*U),end,order=8,step=64)
        low=Q(v[2].a//10**26,10**6)
        high=Q(-((-v[2].b)//10**26),10**6)
        assert low>0
        w=1-(piHi*hi/1000)**2/6
        C=80000000*(low*w)**2
        results.append((lo,hi,int(10**6*low),int(10**6*high),int(C),int(C/target(lo,hi)),1+v[1].b*80000000//U,1+max(-v[0].a,v[0].b)*160000000//U))
    return results
def main():
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=3) as pool:
        res=list(pool.map(enclose,CASES))
    print('Each displacement row interval in millionths. Integer lower bounds include slice weight squared.')
    print('beta left right row_low row_high weighted_C minorant_constant raw_C_upper abs_Lambda_upper')
    for beta,rows in zip(CASES,res):
        for row in rows:print(beta,*row)
    print('Uniform minimum of weighted_C and minorant_constant')
    print(min(z[4] for v in res for z in v),min(z[5] for v in res for z in v))
if __name__=='__main__':main()
