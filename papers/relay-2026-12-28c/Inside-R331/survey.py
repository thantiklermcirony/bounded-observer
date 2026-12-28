"""R331 survey. Seeds and sizes reuse the prior 30-web pilot, not a holdout."""
from web import np, scattered, measure, shell


def survey(n=1600, count=30):
    rows = []
    print('seed    k from trees*     plain^2     dual^2     shell ratio')
    for seed in range(count):
        p,t = scattered(n,seed)
        k,G,L,C = measure(p,t)
        x,y = shell(L,n), shell(C,n)
        rows.append([k,x,y])
        print('%02d       %9.6f       %8.6f    %8.6f    %8.6f'%(seed,k,x,y,x/y))
    k,x,y = np.array(rows).T
    add = n*1e-6/(2*np.pi)**2
    print('* harmonic determinant checked against tree counts by sparse elimination')
    print('mean k %.6f  SD %.6f  range %.6f to %.6f'%(k.mean(),k.std(ddof=1),min(k),max(k)))
    print('unshifted speeds %.6f %.6f  ratio of mean squares %.6f'%(x.mean()**.5,y.mean()**.5,x.mean()/y.mean()))
    print('adding the pilot diagonal shift 1e-6 gives %.6f %.6f  ratio %.6f'%(
          (x.mean()+add)**.5,(y.mean()+add)**.5,(x.mean()+add)/(y.mean()+add)))
    print('max per-web relative error using two shells for k %.6f'%max(abs(x/y/k-1)))
    print('mean absolute relative error %.6f'%np.mean(abs(x/y/k-1)))


if __name__ == '__main__':
    survey()
