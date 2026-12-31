"""Optional full, independently implemented trajectory replay. No external inputs.
Run python -B thermal_worlds.py > regenerated.csv to compare with thermal.csv.
Add --other to reproduce thermal_other.csv. Floating point trajectories are sensitive to implementation and platform.
Thermal.md defines the interventions, assumptions and reported precision.
"""
from concurrent.futures import ProcessPoolExecutor
import csv
import sys
import numpy as np

N = 64
BATCH = 8
STATES = ('before', 'release', 'closed', 'coast', 'fixed', 'restored')
SEED = 61000


def make_cloud(dim, batch, soft, stream):
    gen = np.random.default_rng([SEED, stream, dim, batch])
    pos = gen.normal(size=(BATCH, N, dim))
    pos /= np.linalg.norm(pos, axis=-1, keepdims=True)
    pos *= gen.uniform(size=(BATCH,N,1)) ** (1/dim)
    pos -= pos.mean(axis=1,keepdims=True)
    vel = gen.normal(size=pos.shape)
    vel -= vel.mean(axis=1,keepdims=True)
    stretch = (pos*vel).sum((1,2))/(pos*pos).sum((1,2))
    vel -= stretch[:,None,None]*pos
    vel *= np.sqrt(2*N/(vel*vel).sum((1,2)))[:,None,None]
    potential = grav(pos, np.ones(BATCH), soft, False)
    return pos, vel, -N/potential


def grav(pos, coupling, soft, acceleration):
    # Pair potential -g/(r²+e²)^((D-2)/2). Each unordered pair counts once.
    m = pos.shape[-1]-2
    displacement = pos[:,:,None,:]-pos[:,None,:,:]
    normsq = np.einsum('...i,...i->...',displacement,displacement)+soft**2
    if acceleration:
        weights = normsq**(-1-m/2)
        return (-m*coupling[:,None,None])*np.einsum('...ij,...ijd->...id',weights,displacement)
    rows,cols = np.triu_indices(N,1)
    return -coupling*(normsq[:,rows,cols]**(-m/2)).sum(1)


def wall(pos):
    return 50*(np.maximum(np.linalg.norm(pos,axis=-1)-1.2,0)**2).sum(1)


def energy(pos, vel, coupling, soft):
    return .5*np.square(vel).sum(axis=(1,2))+grav(pos,coupling,soft,False)


def evolve(pos,vel,coupling,soft,step,interval,confined):
    x,u = pos.copy(),vel.copy()
    def acceleration():
        a = grav(x,coupling,soft,True)
        if confined:
            r = np.linalg.norm(x,axis=2,keepdims=True)
            a -= (100*np.maximum(r-1.2,0)/r)*x
        return a
    force = acceleration()
    for _ in range(round(interval/step)):
        u += (.5*step)*force
        x += step*u
        force = acceleration()
        u += (.5*step)*force
    return x,u

def cells(x):
    # Only positions determine the grouping. The two halves use particle indices.
    d2 = np.square(x[:,None,:]-x[None,:,:]).sum(2)
    pending = np.arange(N)
    parts = []
    for _ in range(8):
        d = d2[np.ix_(pending,pending)]
        centre = np.argmin(np.partition(d,7,axis=1)[:,7])
        chosen = np.argsort(d[centre],kind='stable')[:8]
        parts.append(np.sort(pending[chosen]))
        pending = np.delete(pending,chosen)
    return np.array(parts).reshape(8,2,4)

def calorimeter(x,v,index):
    # Separate translation and isotropic expansion in every sample.
    x,v = x[index],v[index]
    x = x-x.mean(axis=-2,keepdims=True)
    v = v-v.mean(axis=-2,keepdims=True)
    proj = (x*v).sum(axis=(-2,-1),keepdims=True)/(x*x).sum(axis=(-2,-1),keepdims=True)
    return np.square(v-x*proj).sum(axis=(-2,-1))/2

def contrast(x,v):
    # Old overlapping neighbourhood statistic, for comparison only.
    near = np.argsort(np.square(x[:,None,:]-x[None,:,:]).sum(2),axis=1)[:,:8]
    h = np.sort(calorimeter(x,v,near))
    return h[-8:].sum()/h[:8].sum()
    
def simulate(args):
    dim,b,stream = args
    grain = {3:.1,4:.2,5:.3}[dim]
    dt = .005 if dim==5 else .01
    p,v,g = make_cloud(dim,b,grain,stream)
    assert np.max(np.abs(energy(p,v,g,grain)))<1e-10
    x,u = evolve(p,v,g,grain,dt,32,True)
    de = energy(x,u,g,grain)+wall(x)
    sw = wall(x)
    door = evolve(x,u,g,grain,dt,64,False)
    shut = evolve(x,u,g,grain,dt,64,True)
    # Put the switching energy back by uniform velocity rescaling.
    boost = np.sqrt(1+sw/(.5*np.square(u).sum((1,2))))
    restore = evolve(x,u*boost[:,None,None],g,grain,dt,64,False)
    drift = np.maximum.reduce([np.abs(de),
          np.abs(energy(*door,g,grain)+sw),
          np.abs(energy(*shut,g,grain)+wall(shut[0])),
          np.abs(energy(*restore,g,grain))])/N
    rows=[]
    for j in range(BATCH):
        original = cells(x[j])
        for state,(a,c) in zip(STATES,[(x,u),door,shut,(x+64*u,u),door,restore],strict=True):
            index = original if state=='fixed' else cells(a[j])
            assert np.array_equal(np.sort(index.ravel()),np.arange(N))
            k = calorimeter(a[j],c[j],index)
            assert 0<k.min() and k.sum()<=.5*(c[j]**2).sum()+1e-10
            values=[drift[j],sw[j],contrast(a[j],c[j]),*k.ravel()]
            rows.append([dim,b*BATCH+j,state]+[f'{value:.10g}' for value in values])
    return rows

if __name__=='__main__':
    if sys.argv[1:] not in ([],['--other']):
        raise SystemExit("Use thermal_worlds.py [--other]")
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(['D','id','condition','drift','switch','contrast']+
                 [f'{letter}{i}' for i in range(8) for letter in 'ab'])
    with ProcessPoolExecutor(max_workers=3) as pool:
        for rows in pool.map(simulate,((d,b,426 if '--other' in sys.argv else 436) for d in (3,4,5) for b in range(4))):
            out.writerows(rows)
            sys.stdout.flush()

