"""Run from Whole, with all directories extracted together."""
from pathlib import Path
import hashlib, io, contextlib, re
import check
root=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('Enable assertions.')
manifest=root/'SHA256SUMS.txt'
if manifest.exists():
    rows=manifest.read_text(encoding='utf8').splitlines()
    for line in rows:
        digest,name=line.split('  ')
        assert hashlib.sha256((root.parent/name).read_bytes()).hexdigest()==digest,name
    print(len(rows),'archive checksums match')
for path in root.iterdir():
    if path.suffix not in ('.md','.html'):continue
    for pair in re.findall(r'\]\(([^)]+)\)|href="([^"]+)"',path.read_text(encoding='utf8')):
        target=pair[0] or pair[1]
        if not target.startswith(('https://','#')):
            assert (root/target.split('#')[0]).is_file(),(path,target)
capture=io.StringIO()
with contextlib.redirect_stdout(capture):
    check.show('A C B C_c R',check.A,check.C,check.B,check.M,check.R)
    check.background()
    check.excursion()
    codes=check.forecast()
assert capture.getvalue()==(root/'check.txt').read_text(encoding='ascii')
html=(root/'index.html').read_text(encoding='utf8')
stored=list(map(int,re.search(r'const codes=\[([\d,]+)\]',html)[1].split(',')))
assert stored==codes and len(stored)==8192
# Ensure the largest expansion shown still allows a doubling.
steps=int(re.search(r'id="slider"[^>]*max="(\d+)"',html)[1])
assert check.F(10)**(6-check.F(steps)/300)>2*check.F('1.0033')
print('Local links, interval checks and all 8192 reader entries match.')
