"""Portable checks of the R554–R570 release, without running study programs."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile

root = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit('Run with assertions enabled')


def check(folder, name):
    manifest = folder / name
    entries = {}
    for line in manifest.read_text('utf8').splitlines():
        digest, key = line.split('  ', 1)
        path = (folder / key).resolve()
        assert path.is_relative_to(folder) and path not in entries, key
        assert sha256(path.read_bytes()).hexdigest() == digest, key
        entries[path] = digest
    files = {p for p in folder.rglob('*') if p.is_file()
             and '__pycache__' not in p.parts and p.suffix != '.olean'}
    assert files == set(entries) | {manifest}, files ^ (set(entries) | {manifest})
    return files


files = check(root, 'EDITION-SHA256SUMS.txt')
sources = []
for n in range(554, 571):
    study = root / f'Draft-R{n}'
    check(study, 'SHA256SUMS.txt')
    assert (study / 'README.md').stat().st_size
    for name in (f'R{n}-replay.txt', f'Where-we-stand-R{n}.md'):
        assert (root / name).stat().st_size, name
    sources.extend(study.rglob('*.lean'))
reports = [s.with_name(s.stem + '-log.txt') for s in sources] + [root / 'Helpers.txt']
lines = [line for r in reports for line in r.read_text('utf8').splitlines() if line.strip()]
assert len(sources) == 33 and len(lines) == 400
assert all('axiom' in line and 'sorryAx' not in line for line in lines)
print('17 study inventories and 400 axiom lines checked in', len(files), 'files')
archive = root.parent / 'Bounded-Observer-R554-R570-review.zip'
if root.parent.name == 'papers' or archive.exists():
    assert sha256(archive.read_bytes()).hexdigest() == Path(str(archive)+'.sha256').read_text('ascii').split()[0]
    with ZipFile(archive) as z:
        assert len(z.namelist()) == len(files)
        for p in files:
            assert z.read('relay-2027-01-02/' + p.relative_to(root).as_posix()) == p.read_bytes(), p
    print('Archive and release directory agree')
