"""Run the corresponding verifier from the exact original archive."""
from pathlib import Path
import subprocess,sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve()
root=here.parents[1]
subprocess.run([sys.executable,'-B',str(root/'replay.py'),here.relative_to(root).as_posix(),*sys.argv[1:]],check=True)
