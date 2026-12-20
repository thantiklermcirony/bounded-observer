"""Run the notebook's checks from any working directory. Python 3.9+."""
import argparse
from pathlib import Path
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--basic", action="store_true", help="Use only the standard library.")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    if not args.basic:
        try:
            import numpy as np
        except ImportError:
            parser.error("Full checks require NumPy. Use --basic for the standard library tests.")
        print("NumPy",np.__version__)
    print("Python",sys.version.split()[0])
    tasks = [["loops.py"] + ([] if args.basic else ["--matrix"]),
             ["clocks.py"],["arrow.py"],["maxwell_transfer.py"]]
    if not args.basic:
        tasks += [["questions.py"],["check_cutoff.py"],["check_classification.py"]]
    for task in tasks:
        print("\n==",*task,"==",flush=True)
        subprocess.run([sys.executable, *task],check=True,cwd=root)
    print("\nNotebook checks complete.")


if __name__ == "__main__":
    main()
