"""Full primary regeneration in a single pass per source family."""
import contextlib,io,difflib
import basis as B
import detail as D
import wider,parameters,refit,longer,transport,audit,range_cost,summary
import numpy as np
def match(name,func,*args):
    stream=io.StringIO()
    with contextlib.redirect_stdout(stream):
        func(*args)
    text=stream.getvalue()
    ref=(B.here/(name+'.txt')).read_text(encoding='utf8')
    if text!=ref:
        print('\n'.join(list(difflib.unified_diff(ref.splitlines(),text.splitlines()))[:10]))
        raise ValueError(name+' differs')
    print(name,len(text.splitlines()),'lines match',flush=True)
def regenerate():
    bs,src,n,p=B.make()
    match('parameters',parameters.fit,n,p)
    match('range_cost',range_cost.budget,n,p)
    raw=transport.earlier(bs)
    match('detail',D.table,D.projection(bs,src,raw))
    full,w=wider.wider(bs,src)
    assert np.array_equal(n,full)
    assert np.max(abs(w[:,:,:,:,:30]-p))<1.e-8
    match('refit',refit.generate,n,w)
    nt,pt=longer.tail()
    match('longer',longer.output,n,w,nt,pt)
    match('extra',summary.extra,n,w,nt,pt)
    print('primary replay complete')
if __name__=='__main__':regenerate()
