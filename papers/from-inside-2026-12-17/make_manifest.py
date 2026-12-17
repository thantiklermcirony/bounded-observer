"""Writes manifest.json: every file of this release with its size and checksum. With --check it writes nothing and fails if one differs."""
import hashlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).parent
HEAD = {"release": HERE.name, "title": "From inside", "author": "Daniel John Murray", "orcid": "0009-0005-1794-5945", "date": "2026-12-17",
        "licence": "Code MIT, text and figures CC BY 4.0", "stands_on": "papers/one-law-2026-12-17"}


def listed():
    found = []
    for file in sorted(HERE.rglob("*"), key=lambda p: p.relative_to(HERE).as_posix()):
        path = file.relative_to(HERE).as_posix()
        if not file.is_file() or path == "manifest.json" or "__pycache__" in path or ".lake" in path:
            continue
        data = file.read_bytes().replace(b"\r\n", b"\n")  # the same on Windows and Linux; no file here is binary
        found.append({"path": path, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()})
    return found


text = json.dumps(HEAD | {"files": listed()}, indent=1, ensure_ascii=False) + "\n"
target = HERE / "manifest.json"
if "--check" in sys.argv:
    same = target.exists() and target.read_text(encoding="utf-8") == text
    print("manifest.json fits the files" if same else "manifest.json does not fit the files: run make_manifest.py")
    sys.exit(0 if same else 1)
target.write_text(text, encoding="utf-8", newline="\n")
print("wrote manifest.json with", len(listed()), "files")
