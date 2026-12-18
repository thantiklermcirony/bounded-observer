"""Rebuild the current public edition. All inputs are local, Python 3.11+."""
import sys
sys.dont_write_bytecode = True
from edition import build

if __name__ == "__main__":
    build("--check" in sys.argv)
