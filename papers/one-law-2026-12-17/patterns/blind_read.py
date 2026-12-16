# Reads the raw public counts and keeps only what the test needs: which setting each circuit used and how often it gave 0.
#
# A result file is a table. Each row is a circuit, in the order of the published list. The columns named by a string of 0s
# and 1s hold how often all the qubits together gave that string. Two more columns, i and j, hold the settings of all the
# qubits, written as one number each. The rightmost character and the last digit belong to the first qubit.
#
# Nothing is trusted until it agrees with the tables that the authors printed (machines.json). Those were known beforehand.
# The lists of jobs also hold account numbers. They are never read here.
#
# Run:  python blind_read.py <folder with the four zip files of Zenodo record 21775462>     writes blind_runs.json
import base64, csv, io, json, os, re, sys, zipfile, zlib
import numpy as np

csv.field_size_limit(10 ** 8)


def digits(v, base, n):
    out = []
    for _ in range(n):
        out.append(v % base)
        v //= base
    return out


def read_file(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return read_rows(list(csv.reader(f)))


def read_rows(rows):
    "setting[circuit, qubit], ones[circuit, qubit], runs[circuit]"
    head = rows[0]
    cols = [k for k, h in enumerate(head) if re.fullmatch(r"[01]{5,}", h)]
    n = len(head[cols[0]])
    bits = np.array([[int(c) for c in head[k][::-1]] for k in cols])
    counts = np.array([[float(r[k] or 0) for k in cols] for r in rows[1:]])
    i = [int(float(r[head.index("i")])) for r in rows[1:]]
    j = [int(float(r[head.index("j")])) for r in rows[1:]]
    setting = np.array([[5 * b + a for a, b in zip(digits(x, 5, n), digits(y, 4, n))] for x, y in zip(i, j)])
    return setting, counts @ bits, counts.sum(1)


def read_folder(folder, pattern):
    "all result files of one set, in the order of their numbers"
    found = sorted((int(re.fullmatch(pattern, f).group(1)), f) for f in os.listdir(folder) if re.fullmatch(pattern, f))
    parts = [read_file(os.path.join(folder, f)) for _, f in found]
    return [k for k, _ in found], np.array([p[0] for p in parts]), np.array([p[1] for p in parts]), np.array([p[2] for p in parts])


def table(setting, ones, runs):
    "chance of 0 for the twenty settings, all jobs together"
    n, z = np.zeros(20), np.zeros(20)
    r = np.broadcast_to(runs, setting.shape)
    np.add.at(n, setting, r)
    np.add.at(z, setting, r - ones)
    return z / n


def check(setting, ones, runs, published):
    "largest difference from the printed tables, and whether every qubit is closest to its own"
    mine = np.array([table(setting[:, :, q], ones[:, :, q], runs) for q in range(setting.shape[2])])
    far = np.abs(mine[:, None] - np.asarray(published).reshape(1, -1, 20)).max(2)
    return far.diagonal().max(), bool((far.argmin(1) == np.arange(len(far))).all())


def pack(a):
    return base64.b64encode(zlib.compress(a.tobytes(), 9)).decode()


def entry(name, when, qubits, setting, ones, runs, **more):
    r = int(runs.min())
    assert runs.max() == r < 65536
    zeros = np.rint(r - ones)
    assert zeros.min() >= 0
    return dict(set=name, when=when, jobs=setting.shape[0], circuits=setting.shape[1], qubits=[int(q) for q in qubits], runs_per_circuit=r,
                setting=pack(setting.astype("uint8")), zeros=pack(zeros.astype("<u2")), **more)


SETS = [("results_pittsburgh.zip", r"results_tests_(\d+)\.csv", "Pittsburgh", "IBM Pittsburgh", "September 2025"),
        ("results_brisbane_Feb24.zip", r"test_results_(\d+)\.csv", "Brisbane, February", "IBM Brisbane", "February 2024"),
        ("results_brisbane_Mar24.zip", r"test_results_(\d+)\.csv", "Brisbane, March", "IBM Brisbane", "March 2024"),
        ("viv-gar.zip", r"wyniki_testy_(\d+)\.csv", "Garnet, missing job", "IQM Garnet", "November 2024")]


def read_zip(path, pattern):
    "the same as read_folder, straight from the archive: only the numbered tables are opened"
    with zipfile.ZipFile(path) as z:
        found = sorted((int(m.group(1)), n) for n in z.namelist() for m in [re.fullmatch(pattern, n.split("/")[-1])] if m)
        parts = [read_rows(list(csv.reader(io.TextIOWrapper(z.open(n), encoding="utf-8-sig", newline="")))) for _, n in found]
    return [k for k, _ in found], np.array([p[0] for p in parts]), np.array([p[1] for p in parts]), np.array([p[2] for p in parts])


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "machines.json"), encoding="utf-8") as f:
        printed = {(m["machine"], m["when"]): m for m in json.load(f)["machines"]}
    out = []
    for archive, pattern, name, machine, when in SETS:
        jobs, setting, ones, runs = read_zip(os.path.join(sys.argv[1], archive), pattern)
        m = printed[machine, when]
        far, own = check(setting, ones, runs, m["tables"])
        print("%-20s %2d jobs; largest difference from the printed tables %.1e; every qubit closest to its own: %s" % (name, len(jobs), far, own))
        assert far < 1e-6 and own
        if machine == "IQM Garnet":                      # twelve of these were known; the new one is number 0
            setting, ones, runs = setting[jobs.index(0)][None], ones[jobs.index(0)][None], runs[jobs.index(0)][None]
        out.append(entry(name, when, m["qubits"], setting, ones, runs))
    source = "Rybotycki, Bialecki, Batle, Tworzydlo, Bednorz, Zenodo record 21775462, version 7, licence CC BY 4.0"
    with open(os.path.join(here, "blind_runs.json"), "w") as f:
        json.dump(dict(source=source, machines=out), f, indent=0)
    print("blind_runs.json written")
