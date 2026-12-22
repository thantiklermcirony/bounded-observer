"""LensData.md. Python 3 with NumPy. Network only with --check or --write."""
import argparse
from urllib.request import urlopen
import hashlib
from io import BytesIO
import numpy as np
from pathlib import Path

URL = "https://raw.githubusercontent.com/carronj/planck_PR4_lensing/e08f1dc256f0c442662a708eb22e2cb488408fee/planckpr4lensing/"
P = "data_pr4/pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1"
F = "data_pr4/FFP10_wdipole_lenspotentialCls.dat"
YAML = "PlanckPR4LensingMarged.yaml"
sources = [YAML, P+".dataset", P+"_CMBmarged.dataset",
           P+"_bandpowers.dat", P+"_CMBmarged_cov.dat", F] + [
               P+"_window/window%d.dat"%i for i in range(1,10)]

def get(name):
    with urlopen(URL+name,timeout=20) as stream:
        return stream.read()

def make(files):
    def read(name):
        return np.loadtxt(BytesIO(files[name]))
    y = read(P+"_bandpowers.dat")
    cov = read(P+"_CMBmarged_cov.dat")
    fid = read(F)
    W = np.zeros((9,401))
    for i in range(9):
        z = read(P+"_window/window%d.dat"%(i+1))
        L = z[:,0].astype(int)
        assert np.array_equal(L,np.arange(y[i,1],y[i,2]+1))
        W[i,L] = z[:,1]
    PP = np.zeros(401)
    PP[1:] = fid[:400,5]
    return y,cov,W,PP


digests = """11bbdc6c6c77050640657baaef79bc6f8a6c1b97c1376db319b5f95774f78c31
64b318fc5445931a0d6fa718e154c8bc154cf3f3cee2fbdfd27ae23374b7c2ff
83d2c438226bc7f4477fa27ef1512cdc92abe0e60be5ef794c11fce2e30e7f8c
712ffa482d98436dd46ab2f76782a11490c177a738d3ac89670a7700394d52ed
f4db1c9fddda9d1c59f133ba03bc78ccdd6163b7dce5ecf5d095e2a221f73df0
a8410ac5a17fb10c2ab34ab2af72b810bc197c04b361b5f238bf6a4ab5849635
5e27206e7d336b2ff2a38501d12260c62d9d705f8ff403cef9237ea4d6c7fb3b
e22cb4e63d63088b2a984da6ab6bd1df973fe4ed9bb138a63450279cfa9e719e
b7b55672fa67cf36df47e62852a655cf587bfb75ee64bd9df201c88b71f410e1
9b86d2b3d46ab96da338608b3a48f5b09e88b1a9bd56f92105bfe99cdccd001e
2ce9fc4011f96e7b4705f2d9ce043cbb57ece9c654c5021b12b386c6887fec0e
f604cb6ec5c4bc56236c5f4a6dea15de96ebfa8ce5af4a5c58e6b19b88708f18
2c3ce56a1d3e1609dfad1ed9d4588792407312064d007b68d11cd30bf1ff281d
9a133818ae57cee9bbe3072cd212ac892ea373cf8f72968868da7c3a1795c79d
0e75c66ed1cfa4b8a5e1cf760751836a546c4bfdf51896a35588c6af43885224""".split()
here = Path(__file__).resolve().parent
names = ("lens_data.txt","lens_cov.txt","lens_window.txt")
heads = ("L_av  C_bin_kappakappa", "C_bin_kappakappa covariance, CMB-marginalized",
         "rows 1..9, columns L=0..400, multiply unscaled C_L_kappakappa")
factor = np.pi/2


def reference():
    assert len(digests) == len(sources)
    files = {}
    for name,digest in zip(sources,digests):
        files[name] = get(name)
        assert hashlib.sha256(files[name]).hexdigest() == digest, name
    y,cov,W,pp = make(files)
    assert np.max(abs(y[:,4]/(W@pp)-y[:,6])) < .0005
    assert np.max(abs(cov-cov.T)) < 1.e-28
    assert np.max(abs(W@np.arange(401)/W.sum(axis=1)-y[:,3])) < .006
    return np.column_stack([y[:,3],factor*y[:,4]]), factor**2*(cov+cov.T)/2, W


def check(arrays):
    d,c,w = arrays
    assert d.shape == (9,2) and c.shape == (9,9) and w.shape == (9,401)
    assert np.all(d>0) and np.all(w>=0) and np.array_equal(c,c.T)
    assert np.all(np.isfinite(c)) and np.linalg.cholesky(c).shape == c.shape
    assert np.array_equal((w>0).sum(axis=0),np.arange(401)>=8)
    assert np.max(abs(w@np.arange(401)/w.sum(axis=1)-d[:,0])) < .006
    assert np.max(abs(w.sum(axis=1)-1.)) < .03
    print("Checked 9 centers, convergence bandpowers, covariance and L=0..400 windows.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    flags = parser.add_mutually_exclusive_group()
    flags.add_argument("--check",action="store_true",help="Fetch pinned sources and compare.")
    flags.add_argument("--write",action="store_true",help="Fetch pinned sources and replace local extracts.")
    args = parser.parse_args()
    if args.check or args.write:
        src = reference()
        check(src)
        if args.write:
            for name,head,arr in zip(names,heads,src):
                with (here/name).open("w",encoding="ascii",newline="\n") as f:
                    np.savetxt(f,arr,fmt="%.17g",header="Planck NPIPE PR4 GMV. See LensData.md\n"+head)
    local = [np.loadtxt(here/name) for name in names]
    check(local)
    if args.check or args.write:
        for saved,pinned in zip(local,src):
            np.testing.assert_allclose(saved,pinned,rtol=2e-15,atol=0.)
        print("All pinned source SHA-256 digests and converted values verified.")
