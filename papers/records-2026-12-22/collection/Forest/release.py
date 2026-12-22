"""Pinned public inputs. The offsets below are specific to the checked files."""
from pathlib import Path
import hashlib,os
import numpy as np
folder=Path(os.environ.get('FOREST_DATA',Path(__file__).resolve().parents[2]/'work/forest-raw'))
desi='https://data.desi.lbl.gov/public/dr1/vac/dr1/lya-correlations/v1.0/'
skyurl='https://raw.githubusercontent.com/andreicuceu/vega/master/vega/models/instrumental_systematics/desi-instrument-syst-for-forest-auto-correlation.csv'
files={'cf_lya_x_lya_exp.fits':'e83ee89029ccc04cb9fc462d599a5c43c8ded662bcc5f4fbd180179d3e86e4df',
       'dmat_lya_x_lya.fits':'93b78cd8e36f7138ae467f87a3cde519d9491582890ae3e4e978ea71916f53d3',
       'sky.csv':'9608b5507bca6168e7597764ef8a46282f9d74f6717f45e7e312bf9783f53c08'}
def verify(p,key):
    with p.open('rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!=files[key]:raise ValueError('Wrong SHA256 for '+str(p))
def fetch():
    import urllib.request,shutil,tempfile
    folder.mkdir(exist_ok=True,parents=True)
    for f in files:
        target=folder/f
        if not target.exists():
            with tempfile.TemporaryDirectory(dir=folder) as d:
                p=Path(d)/f
                with urllib.request.urlopen(skyurl if f=='sky.csv' else desi+f,timeout=60) as src,p.open('wb') as out:
                    shutil.copyfileobj(src,out)
                verify(p,f)
                p.rename(target)
        verify(target,f)
        print(f,files[f])
def read():
    for f in files:verify(folder/f,f)
    cf=np.memmap(folder/'cf_lya_x_lya_exp.fits',dtype=[('da','>f8'),('rp','>f8'),('rt','>f8'),('z','>f8'),('co','>f8',(2500,)),('dm','>f8',(2500,)),('nb','>i8')],mode='r',offset=5760,shape=2500)
    dm=np.array(cf['dm'],float)
    cov=np.array(cf['co'],float)
    
    path=folder/'dmat_lya_x_lya.fits'
    mat=np.memmap(path,dtype=[('wdm','>f8'),('dm','>f8',(15000,))],mode='r',offset=5760,shape=3750)
    dx=np.memmap(path,dtype=[('rp','>f8'),('rt','>f8'),('z','>f8')],mode='r',offset=450040320,shape=15000)
    D=np.array(mat['dm'][:2500],float)
    rp,rt,zz=(np.array(dx[k]) for k in ('rp','rt','z'))
    i=np.arange(15000)
    row=(i//200)*50+ (i%100)//2
    assert np.array_equal(dm,np.eye(2500)) and np.array_equal(cov,cov.T)
    assert np.all(np.floor(rp/4)*50+np.floor(rt/4)==row)
    assert np.all(np.floor(cf['rp']/4)*50+np.floor(cf['rt']/4)==np.arange(2500))
    assert np.all(row[D.argmax(axis=1)]==np.arange(2500))
    rt0,xi=np.loadtxt(folder/'sky.csv',skiprows=1,delimiter=',').T
    sky=D@((rp<4)*np.interp(rt,rt0,xi))
    return Data(np.array(cf['da']),cov,D,rp,rt,zz,sky)
class Data:
    def __init__(self,y,cov,D,rp,rt,z,sky):
        self.y=y
        self.cov=cov
        self.D=D
        self.p,self.t,self.z=rp,rt,z
        self.pp=np.arange(2500)//50*4.+2
        self.tt=np.arange(2500)%50*4.+2
        self.r=np.hypot(self.pp,self.tt)
        self.sky=sky
    def mask(self,minimum=40,perp=24,parallel=4,maximum=180):
        return (self.r>minimum)&(self.r<maximum)&(self.tt>perp)&(self.pp>parallel)
if __name__=='__main__':fetch()
