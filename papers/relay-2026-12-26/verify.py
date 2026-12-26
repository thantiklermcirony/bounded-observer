"""Check the complete R192–R236 collection with Python 3.12+ and no network."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

root = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(file):
    return sha256(file.read_bytes()).hexdigest()


def check():
    seen = set()
    for row in (root/'COLLECTION-SHA256SUMS.txt').read_text('utf-8').splitlines():
        expected, name = row.split('  ', 1)
        path = root/name
        require(root in path.resolve().parents and name not in seen, name)
        require(digest(path) == expected, name)
        seen.add(name)
    inventory = {file.relative_to(root).as_posix() for file in root.rglob('*')
                 if file.is_file() and '__pycache__' not in file.parts}
    require(inventory == seen | {'COLLECTION-SHA256SUMS.txt'}, 'Collection inventory mismatch')
    members = 0
    for path in sorted(root.glob('*.zip')):
        expected, name = path.with_suffix('.zip.sha256').read_text('utf-8').split()
        require(path.name == name and digest(path) == expected, path.name)
        with ZipFile(path) as archive:
            require(archive.testzip() is None, path.name)
            if path.stem.count('-R') == 1:
                n = int(path.stem.split('-R')[-1])
                require(expected in (root/f'R{n}-checks.txt').read_text('utf-8'), name)
                names = archive.namelist()
                require(len(set(names)) == len(names), name)
                for item in names:
                    require(item.startswith(f'Inside-R{n}/') and item in seen, item)
                    require(archive.read(item) == (root/item).read_bytes(), item)
                members += len(names)
    for n in range(192, 237):
        require(f'Bounded-Observer-R{n}.zip' in seen, str(n))
        subprocess.run([sys.executable, '-B', '-X', 'utf8', 'verify.py', '--portable'],
                       cwd=root/f'Inside-R{n}', check=True)
    print(f'R192–R236 passed. {len(seen)} files hashed. {members} study archive members matched.')


if __name__ == '__main__':
    check()
