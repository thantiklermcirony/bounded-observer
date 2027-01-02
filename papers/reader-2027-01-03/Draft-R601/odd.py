"""R601. Repeat the sign experiment with a half-period reversal built into the drive."""
from finite import CASES,samples
from concurrent.futures import ProcessPoolExecutor
POINTS=[(346,i,j) for i,j in [(13,0),(5,66),(65,13),(7,66),(53,40),(47,-47)]]
def sweep(b):
    return samples(b,POINTS)
if __name__=='__main__':
    print('Eulerian, 1e14 times normalized action, phase removed. Rounded numerical estimates.')
    print('bias L i j central side4 side8')
    with ProcessPoolExecutor(max_workers=3) as pool:
        for group in pool.map(sweep,CASES):
            for row in group:print(row,flush=True)
    print('6 limiting checks. 36 finite cases at two resolutions. All x indices odd.')
