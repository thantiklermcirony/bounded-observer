"""Verify the R78 edition, calculations, Lean statements and interactive models."""
from pathlib import Path
from tempfile import TemporaryDirectory
from shutil import copyfile
import argparse, hashlib, os, re, subprocess, sys

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("--lean", action="store_true", help="recompile all R78 chapters and the joint theorem")
parser.add_argument("--display", action="store_true", help="replay the two Node display tests")
parser.add_argument("--portable", action="store_true", help="check only the inventory, links and saved Lean reports")
args = parser.parse_args()
if not __debug__ or (args.portable and (args.display or args.lean)):
    raise RuntimeError("Enable assertions and use --portable alone")
env = dict(os.environ, PYTHONUTF8="1", OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1",
           NUMEXPR_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
studies = dict(Frame=28, Current=26, Balance=27, Terminal=29, Record=25, Parity=11,
               Reference=32, Return=15, Reuse=21, Wall=28, Cross=5, TwoReadings=7)
assert sum(studies.values())==254

def text(p):
    return p.read_text(encoding="utf-8-sig")

def manifest(where):
    items = {}
    for line in text(where/'SHA256SUMS.txt').splitlines():
        d, key = line.split('  ',1)
        assert key not in items
        items[key] = d
    return items

def check_inventory():
    hashes = manifest(root)
    actual = {f.relative_to(root).as_posix():hashlib.sha256(f.read_bytes()).hexdigest()
              for f in root.rglob('*') if f.is_file() and f != root/'SHA256SUMS.txt' and '__pycache__' not in f.parts}
    assert hashes == actual, sorted(k for k in set(hashes)|set(actual) if hashes.get(k)!=actual.get(k))[:10]
    pinned='aa9bc550e7c65a0060ee48a16fbc2abe2a7a79f111e30fe4b155fcf6f00ba485'
    prior={'Baseline/'+k:v for k,v in manifest(root/'Baseline').items()}
    prior['Baseline/SHA256SUMS.txt']=pinned
    assert len(prior)==903 and prior=={k:v for k,v in hashes.items() if k.startswith('Baseline/')}
    current=set(hashes)-set(prior)
    assert {k for k in current if k.endswith('.lean')}=={str(source(n).relative_to(root).as_posix()) for n in studies}
    assert {k for k in current if k.endswith('.py')}=={n+'/check.py' for n in studies if n not in ('Cross','TwoReadings')}|{'verify.py','review.py','Record/bounds.py','crosscheck.py'}
    for key in hashes:
        p=root/key
        if p.suffix not in ('.md','.html'):
            continue
        pattern=r'\]\(([^ )]+)\)' if p.suffix=='.md' else r"""(?:href|src)=["']([^'"]+)["']"""
        for link in re.findall(pattern,text(p)):
            if link.startswith(('#','https:','http:','data:','mailto:')):
                continue
            target=(p.parent/link.split('#')[0]).resolve()
            assert target.is_file() and target.is_relative_to(root), (key,link)
    print(len(hashes),"files matched, including the 903-file R77 baseline. Local file targets passed.", flush=True)

def source(name):
    return (root if name in ('Cross','TwoReadings') else root/name)/(name+'.lean')

def compare(cwd, command, expected, environment=env):
    r=subprocess.run(command,cwd=cwd,env=environment,check=True,stdout=subprocess.PIPE)
    actual=r.stdout.decode('utf8').replace('\r\n','\n').strip()
    assert actual==text(expected).strip(),("Transcript mismatch. Check versions and precision.",expected)

def replay():
    assert {s for s in studies if s not in ('Cross','TwoReadings')}=={p.parent.name for p in root.glob('*/check.py') if p.parent.name!='Baseline'}
    with TemporaryDirectory(prefix='R78-') as tmp:
        build=Path(tmp)
        leanenv={**env,'LEAN_PATH':str(build)+os.pathsep+env.get('LEAN_PATH','')}
        for name,count in studies.items():
            path=source(name)
            code=text(path)
            log=path.with_name(name+'-log.txt' if path.parent==root else 'Lean-log.txt')
            assert not re.search(r'\b(sorry|admit|axiom|native_decide)\b',code),name
            lines=text(log).strip().splitlines()
            assert len(lines)==count==code.count('#print axioms'),name
            for line in lines:
                match=re.fullmatch(r"'(.+)' depends on axioms: \[(.*)\]",line)
                assert match and set(match.group(2).split(', ')) <= {'propext','Classical.choice','Quot.sound'},line
            if not args.portable and name!='TwoReadings':
                py, expected=('crosscheck.py','crosscheck.txt') if name=='Cross' else ('check.py','results.txt')
                compare(path.parent,[sys.executable,'-B',py],path.parent/expected)
                if name=='Record':
                    compare(path.parent,[sys.executable,'-B','bounds.py'],path.parent/'bounds.txt')
            if args.lean:
                copyfile(path,build/path.name)
                command=['lean','-j4','-DwarningAsError=true']
                if name in ('Record','Wall'):
                    command+=['-o',name+'.olean']
                compare(build,command+[path.name],log,leanenv)
            print(name,count,"statements." if not args.lean else "fresh Lean statements.",flush=True)
    if args.display:
        for folder in (root/'Demo',root/'Wall/Demo'):
            compare(folder,['node','check.js'],folder/'checks.txt')
        print('Both interactive model checks passed.')
    print('R78 passed.',sum(studies.values()),'Lean reports.', 'No calculation replay.' if args.portable else 'Twelve Python replays matched.', 'Lean compiled.' if args.lean else 'No new Lean compilation.')

if __name__=='__main__':
    check_inventory()
    replay()
