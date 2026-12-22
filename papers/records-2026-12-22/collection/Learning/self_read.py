"""The calibrated decoder gets the high bits of the mass index and ONLY event C.
Compare one exact angle with 378 identical qubits and their optimal joint measurement.
"""
import numpy as np
from math import comb
from scipy.linalg import eigvalsh_tridiagonal
from test import family
def main():
    print('cut transport density_bits exact_C quantum_C_378')
    N=378
    amp=np.sqrt(np.array([comb(N,j)/2**N for j in range(N+1)]))
    # Uniform phase plus cosine-weighted target selects adjacent Dicke numbers.
    gain=abs(eigvalsh_tridiagonal(np.zeros(N+1),amp[:-1]*amp[1:]/2)).sum()/2
    assert .31<gain<1/np.pi
    for n in [8,9]:
        for side in ['left','right']:
            z,_=family(n,side)
            inc=z[:,3]*z[:,2].conj()
            for bits in range(17):
                coherence=abs(inc.reshape(1<<bits,-1).mean(1)).mean()
                print(n,side,bits,f'{.5+coherence/np.pi:.9f}',f'{.5+coherence*gain:.9f}')
if __name__=='__main__':main()
