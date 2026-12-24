"""Stage only web files. The output directory must be new and outside site/."""
from pathlib import Path
import shutil
import sys
site=Path(__file__).resolve().parent
dest=Path(sys.argv[1]).resolve()
if dest.is_relative_to(site):raise SystemExit('Choose a fresh destination outside site/')
dest.mkdir(parents=True,exist_ok=False)
def wanted(p):
    if any(part.startswith('.') for part in p.parts):return False
    if p.name.endswith('.test.mjs'):return False
    if p.as_posix() in {'pictures/a_moment_within_a_life.png','media/share.svg','media/entrance.svg'}:return False
    return p.suffix in {'.css','.html','.js','.json','.mjs','.mp3','.pdf','.png','.svg','.txt','.webp','.xml'}
for file in sorted(site.rglob('*')):
    path=file.relative_to(site)
    if file.is_file() and not file.is_symlink() and wanted(path):
        output=dest/path
        output.parent.mkdir(exist_ok=True,parents=True)
        shutil.copyfile(file,output)
for name in ('index.html','intro.pdf','llms.txt','llms-full.txt','echo.html','claims.html','proofs.html','media/share.png','media/return.svg','ida.html','ida-lab.html','ida-brief.pdf','ida-return.html','ida-research.json','labs.html','search.js','sitemap.xml'):
    assert (dest/name).is_file(),name
# Recheck the actual export. This catches an asset that exists in the source tree but was left out of the payload.
import check_links
check_links.d.SITE=dest
if check_links.main():raise SystemExit("The web export has broken links")
print('Pages payload ready. HTML pages:',len(list(dest.rglob('*.html'))))
