"""Post-hoc diagnostic. Keep each person's ratings and all overlapping origins.
Break temporal order and refit the whole forecast procedure in each draw."""
from check import load, design, test, np, Path, sys
arr=load(Path(sys.argv[1]))
def gain(arr):
    loss=test([design(y) for y in arr]).mean(0)
    return np.array([1-loss[1]/loss[0],1-loss[5]/loss[4]])
obs=gain(arr)
rng=np.random.default_rng(991724)
n=199
res=np.array([gain([rng.permutation(y) for y in arr]) for _ in range(n)])
assert np.all(np.isfinite(res))
print('Post-hoc order control,',n,'refits, relative MSE gains')
for j,model in enumerate(['0 to 1','4 to 5']):
    x=res[:,j]
    print(model,'observed %.7f shuffled mean %.7f min %.7f max %.7f draws >= observed %d'%(
        obs[j],x.mean(),x.min(),x.max(),sum(x>=obs[j])))
