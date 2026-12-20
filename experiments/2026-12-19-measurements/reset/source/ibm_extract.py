"""Extract three-round IBM repetition-code counts (Stein, Zenodo 20768087).

Run python ibm_extract.py with the original tar.gz files and 20768087.json
either alongside this script or in ../pilotdata. Alternatively supply --source
and --out. No extraction to disk, network access or special packages beyond
NumPy. A half is a split of stored rows within each state, never a time label.

Direct follows the reshape in Samuelstein1224/calibration-conditioned-decoding
src/ibm_qec/data/prepare_oneshot.py lines 319-338 (commit bbabf3158735). The
repository's scripts/consolidate_data.py copies an existing results file, so
this does not establish how the source writer ordered bits. Reversed reads
each complete register right to left before reshaping. It reverses both time
and the index within a round, preserving bit values and shot order.

ibm_counts.csv includes only physical ancillas shared by both preparations.
Channel = syndrome register and zero-based slot within the first round, then
/q and the physical qubit. When the slots differ between states they are
listed in order 0|1. n counts each (H,M) cell and y counts Y=1 within it.
ibm_audit.csv includes every three-round snapshot. For each state, subtract
physical_matches from channels_per_state to recover the unmatched count.
Only two Pittsburgh jobs have unmatched channels. d5_r3/job_4 retains six
of 36, all at differing slots between preparations. d7_r3/job_5 retains
none of 48. Every retained ancilla has the same QASM slot across rounds
within a preparation. No cross-state matches rely on register names.

The parity diagnostic compares each round against the XOR of the two
adjacent final data bits over all raw channels, including unmatched ones.
Each mismatch count uses parity_comparisons_per_round as its denominator.
This diagnostic neither selects records nor enters the forecasts.
"""

import argparse
from collections import defaultdict
import csv
import gzip
import hashlib
import json
from pathlib import Path
import re
import struct
import tarfile
import zlib

import numpy as np


HERE = Path(__file__).resolve().parent
DEVICES = ("ibm_fez", "ibm_kingston", "ibm_pittsburgh")
WANTED = {"info.json", "bitstrings.json", "circuit_state0.qasm", "circuit_state1.qasm"}
COUNT_FIELDS = "device,snapshot,channel,orientation,features,half,n00,n01,n10,n11,y00,y01,y10,y11"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def archive_jobs(path, device):
    """Stream one contiguous job at a time, skipping all irrelevant payloads."""
    seen, files, current = set(), {}, None
    with gzip.open(path, "rb") as raw, tarfile.open(fileobj=raw, mode="r|", bufsize=65536) as tar:
        for item in tar:
            if not item.isfile():
                continue
            match = re.fullmatch(device + r"/(d\d+_r(\d+)/job_\d+)/([^/]+)", item.name)
            require(match, item.name)
            snapshot, rounds, name = match.groups()
            if rounds != "3" or name not in WANTED:
                continue
            if current != snapshot:
                if current is not None:
                    require(set(files) == WANTED, current)
                    yield current, files
                require(snapshot not in seen, snapshot)
                seen.add(snapshot)
                files, current = {}, snapshot
            require(name not in files, item.name)
            files[name] = tar.extractfile(item).read()
        # Reading through the trailer makes gzip check the uncompressed CRC32.
        while raw.read(1 << 20):
            pass
        require(current and set(files) == WANTED, str(path))
        yield current, files


def check_circuit(raw, d, chains):
    """Use explicit physical $qubit operands. Register names need not reflect layout."""
    widths, slots, events = {}, {}, defaultdict(list)
    for line in raw.decode().splitlines():
        if line.startswith("bit["):
            n, reg = re.fullmatch(r"bit\[(\d+)\] (c_(?:data|syndrome)_[\d_]+);", line).groups()
            require(reg not in widths, line)
            widths[reg] = int(n)
        elif "measure" in line:
            reg, idx, q = re.fullmatch(r"(c_[\d_a-z]+)\[(\d+)\] = measure \$(\d+);", line).groups()
            key = (reg, int(idx))
            require(key not in slots and int(idx) < widths[reg], line)
            slots[key] = int(q)
            events[int(q)].append(("M", key))
        elif "reset" in line:
            q = int(re.fullmatch(r"reset \$(\d+);", line)[1])
            events[q].append(("R",))
        elif line.startswith("cz "):
            q, r = map(int, re.fullmatch(r"cz \$(\d+), \$(\d+);", line).groups())
            events[q].append(("CZ", r))
            events[r].append(("CZ", q))
        else:
            require(line.startswith(("OPENQASM ", "include ", "x ", "sx ", "rz(")), line)

    w = d - 1
    regs = sorted(k for k in widths if k.startswith("c_syndrome_"))
    require(len(regs) == chains and len(widths) == 2 * chains, "register count")
    require(len(slots) == sum(widths.values()), "incomplete measurements")
    layout, occupied = {}, set()
    for reg in regs:
        suffix = reg.removeprefix("c_syndrome_")
        data = "c_data_" + suffix
        require(widths[reg] == 3 * w and widths[data] == d, reg)
        data_q = [slots[data, idx] for idx in range(d)]
        anc_q = [slots[reg, idx] for idx in range(w)]
        qubits = set(data_q + anc_q)
        require(len(qubits) == 2 * d - 1 and not occupied & qubits, "qubit reuse")
        occupied.update(qubits)
        for j, q in enumerate(anc_q):
            # After omitting one-qubit rotations, require two CZs to the
            # adjacent data, measurement on q, then reset on q, each round
            # except the final round (no trailing reset).
            ev = events[q]
            require(len(ev) == 11, (reg, q, ev))
            for r in range(3):
                k = 4 * r
                require(set(ev[k:k+2]) == {("CZ", data_q[j]), ("CZ", data_q[j+1])}, ev)
                require(ev[k+2] == ("M", (reg, r * w + j)), ev)
                if r < 2:
                    require(ev[k+3] == ("R",), ev)
            layout[reg, j] = q
    require(set(events) == occupied, "unexpected qubit")
    require(sum(e == ("R",) for v in events.values() for e in v) == 2 * len(layout), "reset count")
    return widths, layout


def bit_arrays(raw, info, widths):
    """Shape of each returned register is [state, shot, stored bit]."""
    circuits = json.loads(raw)
    states = {c["metadata"]["logical_state"]: c for c in circuits}
    require(len(circuits) == 2 and states.keys() == {0, 1}, "prepared states")
    for c in circuits:
        meta = c["metadata"]
        # Some circuit records omit D. info.json, the path, measured widths
        # and raw array shapes are checked independently for every circuit.
        require(meta["n_syndrome_rounds"] == 3 and meta.get("D", info["d"]) == info["d"]
                and meta["basis"] == info["basis"], meta)
        require(c["per_shot_cregs"].keys() == widths.keys(), "unexpected register")
    arrays = {}
    for reg, width in sorted(widths.items()):
        a = np.asarray([states[h]["per_shot_cregs"][reg] for h in (0, 1)])
        require(a.shape == (2, info["shots"], width), (reg, a.shape))
        require(a.dtype.kind in "iu" and a.min() >= 0 and a.max() <= 1, reg)
        arrays[reg] = a.astype(np.uint8)
    return arrays


def count_rows(prefix, triple):
    # Each label contributes exactly half of the records in each split.
    h, m, y = triple.transpose(2, 0, 1)
    state = np.array([[0], [1]], dtype=np.uint8)
    for features, code in (("history", 4*h + 2*m + y), ("label", 4*state + 2*h + m)):
        for half, part in enumerate(np.split(code, 2, axis=1)):
            hist = np.bincount(part.ravel(), minlength=8).reshape(4, 2)
            yield (*prefix, features, half, *hist.sum(axis=1), *hist[:, 1])


def extract_job(device, snapshot, files, digest, crc):
    info = json.loads(files["info.json"])
    d, shots, chains = info["d"], info["shots"], info["n_chains"]
    require(info["backend"] == device and info["rounds"] == 3
            and snapshot.startswith(f"d{d}_r3/") and info["basis"] in ("X", "Z")
            and sorted(info["logical_states"]) == [0, 1] and shots > 0 and shots % 2 == 0, info)
    w = d - 1
    widths, layout0 = check_circuit(files["circuit_state0.qasm"], d, chains)
    widths1, layout1 = check_circuit(files["circuit_state1.qasm"], d, chains)
    require(widths == widths1 and layout0.keys() == layout1.keys(), "state registers differ")
    arrays = bit_arrays(files["bitstrings.json"], info, widths)
    # Match the two logical preparations on the compiled physical qubit.
    # Some layouts change between states, so a match may span registers.
    state1_by_q = {q: slot for slot, q in layout1.items()}
    pairs = [(k, state1_by_q[q]) for k, q in sorted(layout0.items()) if q in state1_by_q]
    audit = dict(device=device, snapshot=snapshot, d=d, basis=info["basis"], shots_per_state=shots,
                 chains=chains, channels_per_state=w*chains, physical_matches=len(pairs),
                 same_slot_matches=sum(a == b for a, b in pairs),
                 resets_both_circuits=4*w*chains, qasm_checks_passed=1,
                 archive_md5=digest, gzip_crc32=crc,
                 bitstrings_crc32=f"{zlib.crc32(files['bitstrings.json']):08x}")
    physical = []

    def channel(slot):
        return f"{slot[0]}[{slot[1]}]"

    for orientation, step in (("direct", 1), ("reversed", -1)):
        syndromes = {}
        wrong = np.zeros(3, dtype=np.int64)
        for reg in sorted(k for k in arrays if k.startswith("c_syndrome_")):
            syndrome = arrays[reg][:, :, ::step].reshape(2, shots, 3, w)
            syndromes[reg] = syndrome
            data = arrays[reg.replace("c_syndrome_", "c_data_")][:, :, ::step]
            parity = data[:, :, :-1] ^ data[:, :, 1:]
            wrong += np.count_nonzero(syndrome != parity[:, :, None, :], axis=(0, 1, 3))
        audit["parity_comparisons_per_round"] = 2 * shots * w * chains
        for r, n in enumerate(wrong, 1):
            audit[f"{orientation}_parity_mismatch_r{r}"] = int(n)

        def get(state, slot):
            reg, j = slot
            return syndromes[reg][state, :, :, j]

        for a, b in pairs:
            name = channel(a) + ("" if a == b else "|" + channel(b)) + f"/q{layout0[a]}"
            physical.extend(count_rows((device, snapshot, name, orientation),
                                        np.stack((get(0, a), get(1, b)))))
    return physical, audit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, help="directory with archives and 20768087.json")
    parser.add_argument("--out", type=Path, default=HERE)
    parser.add_argument("--devices", nargs="+", choices=DEVICES, default=DEVICES)
    args = parser.parse_args()
    folders = [args.source] if args.source else [HERE, HERE.parent / "pilotdata"]

    def find(name):
        for parent in folders:
            if (parent / name).is_file():
                return parent / name
        raise FileNotFoundError(name)

    manifest = json.loads(find("20768087.json").read_text(encoding="utf-8-sig"))
    require(int(manifest["id"]) == 20768087, "unexpected record")
    index = {x["key"]: x for x in manifest["files"]}
    physical, audit = [], []
    for device in dict.fromkeys(args.devices):
        path = find(device + ".tar.gz")
        record = index[path.name]
        with path.open("rb") as stream:
            digest = hashlib.file_digest(stream, "md5").hexdigest()
            stream.seek(-8, 2)
            crc = f"{struct.unpack('<I', stream.read(4))[0]:08x}"
        require("md5:" + digest == record["checksum"] and path.stat().st_size == record["size"], path)
        for snapshot, files in archive_jobs(path, device):
            try:
                rows, log = extract_job(device, snapshot, files, digest, crc)
            except Exception as exc:
                raise ValueError(f"{device}/{snapshot}") from exc
            physical.extend(rows)
            audit.append(log)
        logs = [a for a in audit if a["device"] == device]
        n = sum(a["parity_comparisons_per_round"] for a in logs)
        rates = [sum(a[f"direct_parity_mismatch_r{r}"] for a in logs) / n for r in (1, 2, 3)]
        print(device, "snapshots", len(logs), "paired channels", sum(a["physical_matches"] for a in logs),
              "direct parity mismatch rates", rates, flush=True)
    args.out.mkdir(exist_ok=True, parents=True)
    with (args.out / "ibm_counts.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(COUNT_FIELDS.split(","))
        writer.writerows(sorted(physical))
    with (args.out / "ibm_audit.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(audit[0]))
        writer.writeheader()
        writer.writerows(sorted(audit, key=lambda row: (row["device"], row["snapshot"])))


if __name__ == "__main__":
    main()
