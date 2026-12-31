"""Inspect two local text files from the specified GitHub commit without running them."""
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

def main():
    if not __debug__:raise RuntimeError('Enable Python assertions.')
    if len(sys.argv)!=3:raise SystemExit('Usage: python pinned.py Challenge.lean comparator.json')
    p,q=[Path(t).read_bytes() for t in sys.argv[1:]]
    assert sha256(p).hexdigest()=='7192667d9446d5714487fb3907e57df3184e74b949f0810ab0477fc7f0b54e1d'
    assert sha256(q).hexdigest()=='ed38cb3f4b485b1110c11b77529d609d00f75b31283bc1e75ced2452e8e7b18e'
    rows=p.decode().splitlines()
    names=json.loads(q)['theorem_names']
    assert len(rows)==37779 and len(set(names))==len(names)==3858
    public=['Results.'+m.group(1) for r in rows[37619:] if (m:=re.match(r'^theorem (\w+)',r))]
    assert len(public)==29 and set(public).issubset(names)
    assert 'cofinite' in rows[23633] and 'MultiplicityOne rec F' in rows[37621]
    assert '_root_.RiemannHypothesis' in rows[37636]
    print('constantterm/gln at 2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474')
    print('Both hashes match the MIT record.')
    print(len(rows),'lines,',len(names),'comparator targets,',len(public),'Results statements.')
    print('Located the cofinite condition, its use in Results.words and the separate Mathlib RH conjunct.')
    print('Static inspection only. No compilation or proof validation of this external library.')

if __name__=='__main__':main()
