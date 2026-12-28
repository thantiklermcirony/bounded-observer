"""Build equation-safe reading copies without changing either review draft."""
from hashlib import sha256
from pathlib import Path
from posixpath import relpath
import re
import runpy
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
COLLECTION = ROOT / "papers/relay-2026-12-29"
DRAFTS = ("Draft-R361", "Draft-R362")


def build(convert, write=False):
    pages = {}
    for name in DRAFTS:
        folder = COLLECTION / name
        manifest = {
            line[66:]: line[:64]
            for line in (folder / "SHA256SUMS.txt").read_text("ascii").splitlines()
            if line.endswith(".md")
        }
        if not manifest or set(manifest) != {p.name for p in folder.glob("*.md")}:
            raise ValueError(f"Draft manifest differs in {name}")
        for filename, digest in sorted(manifest.items()):
            source = folder / filename
            if sha256(source.read_bytes()).hexdigest() != digest:
                raise ValueError(f"Archived source differs {source}")
            pages[source] = HERE / name / filename

    for source, page in pages.items():
        def relative(target):
            return relpath(target.as_posix(), page.parent.as_posix())

        def link(match):
            url = match[1]
            if url.startswith(("https:", "http:", "#")):
                return match[0]
            path, sep, fragment = url.partition("#")
            target = (source.parent / path).resolve()
            if not target.is_file() or not target.is_relative_to(COLLECTION):
                raise ValueError(f"Check link {url} from {source}")
            return "](" + relative(pages.get(target, target)) + sep + fragment + ")"

        run = source.parent.name.split("-")[-1]
        header = (f"[{run} review draft](README.md) · [Reading guide](../README.md) · "
                  f"[Archived source]({relative(source)}) · "
                  "[Lean index](../../../proofs/relay334.md) · [Rebuild](../build.py)\n\n")
        text = convert(header + re.sub(r"\]\(([^ )]+)\)", link, source.read_text("utf8")))
        text = text.rstrip("\n") + "\n"
        if convert(text) != text:
            raise ValueError(f"Unstable output {page}")
        if write:
            page.parent.mkdir(exist_ok=True)
            page.write_bytes(text.encode("utf8"))
        elif not page.is_file() or page.read_text("utf8") != text:
            raise ValueError(f"Rebuild {page.name} with python -B docs/relay334/build.py")

    print(f"R361 and R362 reading edition verified against {len(pages)} archived sources.")
    return {k.relative_to(ROOT).as_posix(): v.relative_to(ROOT).as_posix()
            for k, v in pages.items()}


if __name__ == "__main__":
    build(runpy.run_path(str(ROOT / ".github/scripts/formulas.py"))["to_github"],
          write="--check" not in sys.argv)
