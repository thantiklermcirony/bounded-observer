"""Optional independent check on a fixed public weak-field fixture.
Pass an existing file path. To retrieve exactly this public input in memory
use --download. The archive contains no third-party gauge data.
"""
import argparse
import hashlib
from itertools import combinations
from pathlib import Path
import struct
import urllib.request

import numpy as np
import scipy.sparse as sp

from walk import GAMMA, CHI, I4

URL = ("https://raw.githubusercontent.com/CLQCD/PyQUDA/"
       "138d8ad6e4d6e0805ecc7ec0a59a45febe0482ce/tests/weak_field.lime")
SHA = "de4de48d80869ed537432e237e7cdd99aae36b31f05e2e6f6b4d0b0bc3b28576"


def read(buf):
    assert len(buf) == 296944 and hashlib.sha256(buf).hexdigest() == SHA
    pos, records = 0, {}
    while pos < len(buf):
        magic, ver, _, n, tag = struct.unpack_from(">IHHQ128s",buf,pos)
        assert magic == 0x456789ab and ver == 1
        pos += 144
        records[tag.split(b"\0")[0]] = buf[pos:pos+n]
        pos += ((n+7)//8)*8
    assert pos == len(buf)
    assert b"<dims>4 4 4 8 " in records[b"scidac-private-file-xml"]
    a = np.frombuffer(records[b"ildg-binary-data"],">c16")
    return a.reshape(8,4,4,4,4,3,3).astype(complex)


def star(x):
    return x.conj().swapaxes(-1,-2)


def direct(u):
    # Coordinate path x -> i -> i+j and x -> j -> i+j.
    vals=[]
    for i,j in combinations(range(4),2):
        a,b=u[...,i,:,:],u[...,j,:,:]
        two=a@np.roll(b,-1,axis=3-i)
        other=b@np.roll(a,-1,axis=3-j)
        vals.append(np.trace(two@star(other),axis1=-2,axis2=-1).real.mean()/3)
    return np.array(vals)


def shift(v,i):
    grid=np.arange(v.size//9).reshape(v.shape[:-2])
    col=np.roll(grid,-1,axis=3-i).ravel()
    n=3*len(col)
    return sp.bsr_matrix((v.reshape(-1,3,3),col,np.arange(len(col)+1)),shape=(n,n)).tocsr()


def compute(u):
    # No precomputed loop products enter this calculation.
    t=[shift(u[...,i,:,:],i) for i in range(4)]
    k=sum(sp.kron((I4+g)/2,v,'csr')+sp.kron((I4-g)/2,v.getH(),'csr')
          for g,v in zip(GAMMA,t))
    n=k.shape[0]
    assert n==6144
    for a in (3,4):
        d=a*sp.eye(n,format='csr')-k
        f=d.getH()@d
        mean=f.diagonal().real.mean()
        square=np.vdot(f.data,f.data).real/n
        yield a, mean, square


def check(u):
    assert abs(star(u)@u-np.eye(3)).max()<2e-12
    assert abs(np.linalg.det(u)-1).max()<2e-12
    pl=direct(u)
    delta=(1-pl).sum()
    print("plaquettes xy xz xt yz yt zt",*(f"{v:.10f}" for v in pl))
    print("six-loop cost %.10f, mean plaquette %.10f"%(delta,pl.mean()))
    for a,mean,square in compute(u):
        base=(a*a+4)**2+8*a*a+6
        assert abs(mean-a*a-4)<1e-11
        assert abs(square-base-delta)<1e-10
        print("a=%d first %.9f second %.10f excess %.10f"%(a,mean,square,square-base))
        if a==3:
            print("two-return probability %.12f, increase %.12f"%(square/2401,delta/2401))
    return pl


if __name__=="__main__":
    p=argparse.ArgumentParser()
    group=p.add_mutually_exclusive_group(required=True)
    group.add_argument("--file",type=Path)
    group.add_argument("--download",action="store_true")
    args=p.parse_args()
    if args.download:
        with urllib.request.urlopen(URL,timeout=30) as r:
            raw=r.read(296945)
    else:
        raw=args.file.read_bytes()
    u=read(raw)
    print("PyQUDA weak_field.lime 4x4x4x8 SU(3)",SHA)
    pl=check(u)
    rng=np.random.default_rng(472)
    shape=u.shape[:4]+(3,3)
    g=np.linalg.qr(rng.normal(size=shape)+1j*rng.normal(size=shape))[0]
    g[...,0] *= np.linalg.det(g).conj()[...,None]
    gauged=np.stack([g@u[...,j,:,:]@star(np.roll(g,-1,axis=3-j))
                      for j in range(4)],axis=4)
    print("site-dependent SU(3) frame change")
    assert np.max(abs(pl-check(gauged)))<1e-12
    print("all six loops unchanged after local frame change")
