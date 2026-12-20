"""Rebuild all tables, verify numerical results and write no remote data."""
from pathlib import Path
import subprocess,sys
here=Path(__file__).resolve().parent
assert __debug__
for code in ['woburn.py','legacy.py','diagnostics.py','verify.py']:
    subprocess.run([sys.executable,'-B',str(here/code)],check=True)
