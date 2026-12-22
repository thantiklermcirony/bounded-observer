"""Stretch the same cells instead of adding cells. Protocol specifies mass rulers before sampling."""
from pathlib import Path
import numpy as np,math,json,sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Measurement'))
from simulate import simulate,run
from clusters import measure,clusters
def final(xi):
    return 2.+.2*np.interp(math.log(xi/2),np.log([7.88409,13.99330,25.54333,47.11578]),np.arange(4))
def cases():
    # Tilt in units of the target mass. Original ruler at fixed coupling.
    return [(206,104,2.4,25.54333,[1.94,4.21,6.82]),
            (377,188,2.6,47.11578,[1.97,4.35,7.30])]
def tasks():
    for i,(M,T,F,x,b) in enumerate(cases()):
        for k,q in enumerate([16,60,128]):
            for j in range(8):
                yield M,T,float(final(x)),x/2,q,b[k],18000,68000,j,2507201+i*311+31*k+j
def spins():
    for i,(M,T,F,x,b) in enumerate(cases()):
        for k,w in enumerate((round(2*x),round(4*x))):
            for j in range(8):
                yield w,round(8*x),float(final(x)),x/2,2807103+i*103+k*31+j,(k+1)*45000,16,(30000 if i==0 else 20000),j%2
def main():
    typ=sys.argv[1]
    assert typ in ("charge","spin")
    if typ=="charge":
        run(2,2,1.,.2,3,500,3,0,128)
        trial,seq=simulate,tasks
    else:
        clusters(3,6,1.,8,10,2,5,np.array([0,1,2]),0)
        trial,seq=measure,spins
    with Path(sys.argv[2]).open("x",encoding="ascii",newline="\n") as f,ThreadPoolExecutor(int(sys.argv[3])) as pool:
        for row in pool.map(trial,seq()):
            print(json.dumps(row,separators=(',',':')),file=f,flush=True)
            print(row[0],flush=True)
if __name__=="__main__":main()
