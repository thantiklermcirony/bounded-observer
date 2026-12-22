"""One source build can verify all of horizon, trade and certificate."""
from certificate import *
import trade, spot, sys
from contextlib import redirect_stdout
from io import StringIO
def check_text(name,func,*args,partial=False):
    stream=StringIO()
    with redirect_stdout(stream):
        func(*args)
    result=stream.getvalue()
    ref=(here/(name+'.txt')).read_text(encoding='utf8')
    if partial:ref=ref.split('Every degree count')[0]
    if result!=ref:
        import difflib
        print('\n'.join(list(difflib.unified_diff(ref.splitlines(),result.splitlines()))[:14]))
        raise ValueError(name+' differs from reference')
    print(name,len(result.splitlines()),'lines match',flush=True)
def trials(args):
    n,p,nr,pr,bs,z,g,full=args
    compare(n,p,nr,pr)
    if full:
        alln,allp=project(bs,z[:,:,:1].copy(),g,1)
        every(alln,allp)
        assert np.array_equal(spot.select(alln,allp),np.loadtxt(here/'peaks.txt',dtype=np.int64))
if __name__=='__main__':
    full='--full' in sys.argv
    bs,z,g=compute()
    n,p=project(bs,z,g)
    check_text('horizon',table,p)
    check_text('trade',trade.audit,p)
    nr,pr=project(*compute(True),stride=32)
    check_text('certificate',trials,(n,p,nr,pr,bs,z,g,full),partial=not full)
