"""Keep one equation-safe reading page for each R331 paper in both archives."""
from hashlib import sha256
from pathlib import Path
import re, runpy, sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
COLLECTION = ROOT / 'papers/relay-2026-12-28c'
NAMES = ('README.md', 'Flat.md', 'Winding.md', 'Tones.md')


def build(convert, write=False):
    manifest = {line[66:]: line[:64] for line in
                (COLLECTION / 'COLLECTION-SHA256SUMS.txt').read_text('ascii').splitlines()}
    routes = {}
    for name in NAMES:
        page = HERE / name
        source = COLLECTION / 'Inside-R331' / name
        for part in ('Inside-R331/', 'Inside-R332/R331/'):
            original = COLLECTION / part / name
            if sha256(original.read_bytes()).hexdigest() != manifest[part + name]:
                raise ValueError(f'Archived source differs {original}')
            if original.read_bytes() != source.read_bytes():
                raise ValueError(f'Unexpected R331 variant {original}')
            routes[original.relative_to(ROOT).as_posix()] = page.relative_to(ROOT).as_posix()

        def link(match):
            url = match[1]
            if url.startswith(('https:', '#')) or url.split('#')[0] in NAMES:
                return match[0]
            if not (source.parent / url.split('#')[0]).is_file():
                raise ValueError(f'Missing source link {url}')
            return '](../../papers/relay-2026-12-28c/Inside-R331/' + url + ')'

        header = ('[R331](README.md) · [R327–R333](../../papers/relay-2026-12-28c/README.md) · '
                  f'[Archived source](../../papers/relay-2026-12-28c/Inside-R331/{name}) · '
                  '[Rebuild these reading pages](build.py)\n\n')
        text = convert(header + re.sub(r'\]\(([^ )]+)\)', link, source.read_text('utf8')))
        if convert(text) != text:
            raise ValueError(f'Unstable output {name}')
        if write:
            page.write_bytes(text.encode('utf8'))
        elif not page.is_file() or page.read_text('utf8') != text:
            raise ValueError(f'Rebuild {name} with python -B docs/relay327/build.py')
    print('R331 reading edition verified against both archived copies.')
    return routes


if __name__ == '__main__':
    build(runpy.run_path(str(ROOT / '.github/scripts/formulas.py'))['to_github'],
          write='--check' not in sys.argv)
