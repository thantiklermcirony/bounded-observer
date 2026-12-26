# Checking the 26 December collection

[Reading order](README.md) · [Editorial record](CORRECTIONS.md) · [File manifest](COLLECTION-SHA256SUMS.txt) · [Lean index](https://github.com/thantiklermcirony/bounded-observer/blob/main/proofs/relay192.md)

## One command from this folder

~~~console
python -B -X utf8 verify.py
~~~

Use Python 3.12 with assertions enabled. Run in a fresh copy. The [verifier](verify.py) checks the collection manifest, ZIP digests and CRCs, individual study bytes against the unpacked files, and the archived study hashes in the replay reports. It runs all 45 portable checks. Additional files other than Python caches will fail the collection inventory.

There are 45 study archives with their own checksums, 44 standalone interactive pages and four earlier combined ZIPs. R194 has a numerical and formal study only. The individual studies have 155 Lean source copies with 1,433 saved declaration reports. The public index counts 147 distinct source files and 1,384 declarations added after removing repeated material. See [the proof directory](https://github.com/thantiklermcirony/bounded-observer/blob/main/proofs/relay192.md) for the scope.

## Recompute a study

Each guide links to its own original ZIP. Extract one into a fresh directory. Read its Checks.md or the [R194 instructions](Inside-R194/README.md) before running the full numerical and compiler checks. The [R236 instructions](Inside-R236/Checks.md) give the Python, browser and Lean versions for that detector. The portable pass checks saved evidence. It does not recompile all Lean, rerun simulations, validate a physical premise or certify a complete analytical argument.

The four historical collections are [R192–R195](Bounded-Observer-R192-R195.zip), [R197–R198](Bounded-Observer-R197-R198.zip), [R192–R209](Main-physics-R192-R209.zip) and [R192–R226](Main-physics-R192-R226.zip). Their own original digests are beside them. Read the [correction](CORRECTIONS.md) with R236.
