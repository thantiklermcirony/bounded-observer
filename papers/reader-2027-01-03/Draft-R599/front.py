"""Independent complex first variations. Diagnostic floats versus transfer enclosures."""
from transfer import here,CASES,Q
import numpy as np
from waves import Waves,Omega
def check(beta):
    w=Waves(beta)
    rows=(here/'transfer.txt').read_text(encoding='utf8').splitlines()
    fields=[list(map(int,s.split()[1:])) for s in rows if s.startswith(str(beta)+' ')]
    for a,b,c,d,e in fields:
        v=w.run(a)
        assert b<-Omega*v[-1].real/2<c
        assert d<Omega*np.linalg.norm(v[:-1])**2/4<e
    assert len(fields)==4
    # Recover the real residue from the imaginary transverse shape response.
    l=.0001
    v=w.run(l)
    z=l*v[1].imag/(-3)
    p=[list(map(int,s.split()[2:4])) for s in rows if s.startswith('summary '+str(beta)+' ')]
    assert len(p)==1
    assert p[0][0]*1.e-12-1.e-11<z<p[0][1]*1.e-12+1.e-11
    return str(beta)
def main():
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=3) as pool:
        for b in pool.map(check,CASES):
            print(b,'125 250 375 500 costs and phases enclosed. Long-wave control within 1e-11.')
if __name__=='__main__':main()
