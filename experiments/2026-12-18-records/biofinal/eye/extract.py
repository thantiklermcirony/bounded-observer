"""Decode the version-specific MATLAB 5 MCOS table in the SHA-verified OSF source."""
from pathlib import Path
import numpy as np,hashlib,zlib,struct,sys,urllib.request,shutil
from scipy.io import loadmat
HASH='ab2675c64aa94f620f3b8185d12f357e4ebc2fca77815d226b7eeb6983922b25'
URL='https://osf.io/download/gxfmt/'
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def inflate(src,work):
    # The third compressed element is an unsigned byte workspace, preceded by a MAT array header.
    with src.open('rb') as f,work.open('wb') as g:
        f.seek(641)
        assert struct.unpack('<II',f.read(8))==(15,290983800)
        infl=zlib.decompressobj();first=True
        while b:=f.read(1<<18):
            out=infl.decompress(b)
            if first:
                first=False
                pos=out.index(b'\0\1IM\0\0\0\0')
                assert pos<256
                out=out[pos:]
            g.write(out)
        g.write(infl.flush());assert infl.eof
def decode(work,output):
    assert work.stat().st_size==1648490168
    w=np.memmap(work,mode='r',dtype='u1')
    fields=w[1648487624:1648488232].tobytes().replace(b'\0',b'')
    assert all(k in fields for k in (b'subject',b'session',b'trialnum',b'lumevent',b'lumtime',b'lum',b'loglum',b'time'))
    def column(j,n):
        h=w[j:j+56].view('<u4')
        assert tuple(h[[0,4,8,9,12,13]])==(14,6,1100,n,9,1100*n*8)
        x=w[j+56:j+56+1100*n*8].view('<f8').reshape((1100,n),order='F')
        assert np.all(x==np.round(x))
        return x.astype(int)
    def cells(a):
        head=w[a:a+48].view('<u4')
        assert tuple(head[[0,4,8,9]])==(14,1,1100,1)
        j=a+48;rows=[]
        for _ in range(1100):
            h=w[j:j+56].view('<u4');n=int(h[8])
            assert tuple(h[[0,4,9,12,13]])==(14,6,1,9,n*8) and int(h[1])==48+8*n
            rows.append(w[j+56:j+56+n*8].view('<f8'))
            j+=8+int(h[1])
        assert j==a+8+int(head[1])
        return rows
    sub,sess,trial,event,onset=[column(a,n) for a,n in [(1098881408,1),(1098890264,1),(1098899120,1),(1098907976,8),(1098978432,8)]]
    rows=[cells(a)for a in (832,183146928,366293024,549441120,732587216,915733312,1099049048,1465341240)]
    assert len(set(zip(sub.ravel(),sess.ravel(),trial.ravel())))==1100
    assert np.array_equal(np.unique(event),np.arange(1,8))
    L=event*7-6
    assert not np.any(L[:,1:]==L[:,:-1])
    info={k:np.repeat(v.ravel(),7) for k,v in zip(['unit','session','trial'],[sub,sess,trial])}
    info.update(step=np.tile(np.arange(2,9),1100),prior=L[:,:-1].ravel(),final=L[:,1:].ravel())
    t_ms=np.arange(-250,5150,2)
    arrays={k:np.empty((7700,len(t_ms)),dtype='float32')for k in ['diam_L','diam_R','gaze_L','gaze_R']}
    for i,row in enumerate(zip(*rows)):
        x,y,u,a,b,v,lum,clock=row
        assert len(set(map(len,row)))==1 and np.allclose(np.diff(clock),.002,rtol=0,atol=1e-9)
        loc=np.r_[0,np.where(lum[1:]!=lum[:-1])[0]+1]
        assert np.array_equal(loc,onset[i]-1) and np.array_equal(lum[loc],L[i])
        indices=loc[1:,None]+t_ms[None,:]//2
        assert np.all(lum[indices[:,125:]]==L[i,1:,None]) and np.all(lum[indices[:,:125]]==L[i,:-1,None])
        for k,z in zip(['diam_L','diam_R','gaze_L','gaze_R'],[u,v,np.hypot(x,y),np.hypot(a,b)]):
            arrays[k][i*7:i*7+7]=z[indices]
    for side in 'LR':
        d=arrays['diam_'+side];q=arrays['gaze_'+side]
        info['valid'+side]=np.all(np.isfinite(d)&(d>0)&(q<=2),axis=1)
    np.savez(output,**info,t_ms=t_ms,**arrays)
    print('7700 transitions. Valid eyes',sum(info['validL']),sum(info['validR']),'bilateral',sum(info['validL']&info['validR']))
def main(root):
    src=root/'DataTable.mat';work=root/'workspace.bin'
    root.mkdir(exist_ok=True,parents=True)
    if not src.exists():
        with urllib.request.urlopen(URL,timeout=240)as resp,src.open('wb')as f:shutil.copyfileobj(resp,f,1<<20)
    assert sha(src)==HASH
    info=loadmat(src,variable_names=['Info'],squeeze_me=True)['Info']
    assert info['dt'].item()==.002 and str(info['data'].item()[0,2])=='Pupil diameter'
    inflate(src,work)
    decode(work,root/'transitions.npz')
    work.unlink()
if __name__=='__main__':main(Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).resolve().parent/'raw')
