"""R303 survival bounds used by the one-way comparisons in R304."""
from threshold import np, beat, Q, S, dagger, mult, sites, isqrt

def run():
    U = {}
    E = {0:np.zeros((2,1,1),dtype=np.int64)}
    P = {}
    for w in range(1,5):
        U[w] = np.stack([np.asarray(z*S//Q,dtype=np.int64) for z in beat(w)])
        I = np.eye(len(sites(w)),dtype=np.int64)
        E[w] = np.stack([I*S,I*0])
        labels = np.array(sites(w))
        for j in range(8):
            J = np.flatnonzero((labels>>j)&1)
            P[w,j] = np.flatnonzero(((labels>>j)&1)==0), J, np.searchsorted(sites(w-1),labels[J]-2**j)
    assert np.max(abs(mult(dagger(U[4]),U[4])-E[4])) < 100
    ids = [sites(4).index(i) for i in (85,170)]
    print("Upper bounds, 0246 and 1357 averaged, all basis starts worst case, all vectors worst case")
    for t in range(1,193):
        # Backwards, first remove port seven. Only report multiples of eight.
        for w in range(4,0,-1):
            z,f,g = P[w,(-t)%8]
            C = np.zeros_like(E[w])
            C[:,z[:,None],z] = E[w][:,z[:,None],z]
            C[:,f[:,None],f] = E[w-1][:,g[:,None],g]
            E[w] = mult(dagger(U[w]),mult(C,U[w]))
        if t in (48,72,96,120,144,168,192):
            err = 500*t
            diag = np.diag(E[4][0])
            fro = isqrt(sum(int(x)**2 for x in E[4].flat))+1
            vals = [(sum(int(x) for x in diag[ids])+1)//2,int(diag.max()),fro]
            caps = [v+err for v in vals]
            print(t,*caps,"/",S)
            print("  P(error) <=",*[f"{x/S:.10g}" for x in caps])

            if t == 192:
                assert 1000*caps[2] < 112*S and 1000*caps[1] < 14*S and 100*caps[0] < S
                assert all(100*(isqrt(sum(int(x)**2 for x in E[j].flat))+1+err) < 12*S for j in range(1,5))
                print("  all weights",*[isqrt(sum(int(x)**2 for x in E[j].flat))+1+err for j in range(1,5)])

if __name__ == '__main__':
    run()
