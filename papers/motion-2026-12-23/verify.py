"""Reproduce the four original study directories. Run with --lean for recompilation."""
from pathlib import Path
import json,sys,hashlib,subprocess,tempfile,shutil
if not __debug__:raise RuntimeError("Enable assertions.")
here=Path(__file__).resolve().parent
assert sys.argv[1:] in ([],['--lean'],['--portable'])
expected=(here/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines()
actual=[hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(here).as_posix()
        for p in sorted(here.rglob('*'),key=lambda p:p.relative_to(here).as_posix())
        if p.is_file() and p!=here/'SHA256SUMS.txt' and p.name!='.gitattributes' and '__pycache__' not in p.parts]
assert expected==actual
with tempfile.TemporaryDirectory() as temp:
    for study in json.loads((here/'order.json').read_text(encoding='utf8')):
        folder=study['folder']
        work=shutil.copytree(here/folder,Path(temp)/folder)
        subprocess.run([sys.executable,'-B','verify.py',*sys.argv[1:]],cwd=work,check=True)
print('Four studies verified.')
