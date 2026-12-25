"""R133 offline rehearsal with invented visits only. Accept no participant input."""
import csv
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from pathlib import Path
from random import Random
import sys
from types import ModuleType

HERE = Path(__file__).resolve().parent
REF = "2dc357d12dd19af9d6df63d54dfe6277cd8aa1fe18e6ccf8632a90e0d6cf5b9a"
ASSIGN = ("visit", "tick", "timing", "access")
VISIBLE = ("visit", "tick", "event", "payload")
FIELDS = "visit timing access before declined expect ease activity changed intrusive worse retrieved status".split()
LOCK = ("ease", "activity", "changed", "intrusive", "worse")
N = 16


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def calculator():
    # The published reader is a separate dependency. Normalize checkout line endings.
    for path in (HERE.parent / "Timing/check.py",
                 HERE.parent.parent / "work/publish-next/bounded-observer/apps/ida-lab/Timing/check.py"):
        if path.is_file():
            src = path.read_text(encoding="utf-8").encode("utf-8")
            require(sha256(src).hexdigest() == REF, "unexpected R133 calculator revision")
            m = ModuleType("r133")
            exec(compile(src, "R133/Timing/check.py", "exec"), m.__dict__)
            require(m.HEADER == FIELDS, "schema mismatch")
            return m
    raise FileNotFoundError("Place the pinned Timing/check.py beside this directory. See README.md.")


def ledger(n):
    """Fixed pseudo-coins for repeatable, synthetic histories. The draw is at +1."""
    require(type(n) is int and 1 <= n <= N, "assignment count")
    rng = Random(133)
    return [(str(i), str((i-1)*20 + 1), ("early", "late")[rng.getrandbits(1)],
             ("H", "L")[rng.getrandbits(1)]) for i in range(1, n+1)]


def scene(assignment, answers):
    """Render mock messages and supplied response tokens. No clock, UI or user."""
    v, draw, timing, access = assignment
    before, expected, outcome, retrieved = answers
    events = []

    def add(offset, kind, payload):
        events.append((v, str(int(draw)-1+offset), kind, payload))

    add(0, "eligible_before", before)
    news = "at return" if access == "H" else "after return"
    add(2, "notice", news if timing == "early" else "fair draw")
    add(3, "expect", expected)
    add(4, "break", "start")
    add(8, "lock", outcome)
    add(9, "notice", news if timing == "late" else "as announced")
    label = "badge-" + v
    add(10, "open", label if access == "H" else "no badge")
    add(11, "score", retrieved)
    add(12, "close", label if access == "L" else "done")
    return events


def invented(i):
    # Scores reflect only the visit ID, irrespective of assignment.
    return str(i % 8), "5", f"{i % 11}|{i % 2}|0|0|0", str((i // 2) % 2)


# A separate acceptance table. The auditor never calls the scene renderer.
MESSAGES = {
    ("early", "H"): ("at return", "as announced", "badge-{v}", "done"),
    ("early", "L"): ("after return", "as announced", "no badge", "badge-{v}"),
    ("late",  "H"): ("fair draw", "at return", "badge-{v}", "done"),
    ("late",  "L"): ("fair draw", "after return", "no badge", "badge-{v}"),
}
STEPS = [(0, "eligible_before"), (2, "notice"), (3, "expect"), (4, "break"),
         (8, "lock"), (9, "notice"), (10, "open"), (11, "score"), (12, "close")]
HALTS = {"stop": "stop", "decline": "stop", "concern": "concern", "unknown": "unknown"}


def audit(n, assignments, events, calc):
    """Check against the fixed ledger and derive R133 rows exclusively from the trace."""
    require(assignments == ledger(n), "wrong assignment ledger or length")
    rows = []
    stream = iter(events)
    for v, draw, timing, access in assignments:
        row = dict.fromkeys(FIELDS, "")
        row.update(visit=v, timing=timing, access=access, declined="0", status="clear")
        first, second, start, end = MESSAGES[timing, access]
        displays = {2: first, 4: "start", 9: second, 10: start, 12: end}
        reports = {0: "before", 3: "expect", 11: "retrieved"}
        for offset, expected in STEPS:
            event = next(stream, None)
            require(type(event) is tuple and len(event) == 4 and all(type(x) is str for x in event),
                    "missing or malformed event")
            visit, tick, kind, text = event
            require(visit == v and tick == str(int(draw)-1+offset), "wrong visit or tick")
            if offset and kind == "halt":
                require(text in HALTS, "unknown interruption")
                row.update(status=HALTS[text], declined=str(int(text == "decline")))
                break
            require(kind == expected, "event out of order")
            if offset in displays:
                require(text == displays[offset].format(v=v), "wrong visible message")
            elif offset in reports:
                row[reports[offset]] = text
            else:
                saved = text.split("|")
                require(len(saved) == 5, "incomplete lock")
                row.update(zip(LOCK, saved))
                adverse = (row["intrusive"], row["worse"])
                if adverse != ("0", "0"):
                    row["status"] = "concern" if "1" in adverse else "unknown"
                    break
        rows.append(row)
        # R133 validates domains and checks each completed prefix. No further
        # assignment after a halt or any other review/decision condition.
        decision = calc.analyze(rows, len(rows))[0]
        if row["status"] != "clear" or decision != "inconclusive":
            require(v == str(n), "assignment after stop")
    marker = object()
    require(next(stream, marker) is marker, "extra event after end")
    return rows


def table(header, data):
    buf = StringIO(newline="")
    out = csv.writer(buf, lineterminator="\n")
    out.writerow(header)
    out.writerows(data)
    return buf.getvalue()


def load_csv(name, header, body, write):
    path = HERE/name
    if write:
        path.write_bytes(body.encode("utf-8"))
    with path.open(encoding="utf-8", newline="") as f:
        inp = csv.reader(f, strict=True)
        require(next(inp, None) == list(header), "header mismatch")
        actual = [tuple(record) for record in inp]
    require(table(header, actual) == body, "synthetic fixture mismatch in " + name)
    return actual


def exercise(calc, batches, reference):
    bad = []

    def reject(name, fake, n=N, draws=None):
        try:
            audit(n, ledger(n) if draws is None else draws, fake, calc)
        except ValueError:
            bad.append(name)
            return
        raise AssertionError("accepted " + name)

    draws = ledger(N)
    all_events = [e for batch in batches for e in batch]
    coverage = {cell: sum(d[2:] == cell for d in draws) for cell in MESSAGES}
    require(min(coverage.values()) > 0, "missing cell")
    print("Assigned counts", " ".join(f"{t}-{a}={count}" for (t, a), count in coverage.items()))
    require(calc.analyze(reference, N)[0] == "inconclusive", "unexpected outcome")
    print(f"Event audit accepted {len(all_events)} events. R133 accepted {N} ordered prefixes.")
    print("Final calculator verdict | inconclusive")

    for i, draw in enumerate(draws, 1):
        v, tick = draw[:2]
        for score in range(11):
            answers = ("4", "5", f"{score}|1|0|0|0", "1")
            high = scene((v, tick, "late", "H"), answers)
            low = scene((v, tick, "late", "L"), answers)
            require(high[:5] == low[:5] and high[5] != low[5], "pre-reveal leak")
    print(f"{N*11} paired late H/L histories identical through lock under fixed answers.")
    print("Every pair first diverged at the post-lock disclosure.")

    late = next(i for i, d in enumerate(draws) if d[2] == "late")
    base = late*len(STEPS)

    # Same ledger, responses and outcome table. The timing failure is invisible
    # to an analysis that receives only assignment labels and numeric ratings.
    wrong_news = all_events.copy()
    wrong_news[base+1] = all_events[base+1][:3] + (all_events[base+5][3],)
    replies = {"eligible_before", "expect", "lock", "score"}
    require([e for e in all_events if e[2] in replies] ==
            [e for e in wrong_news if e[2] in replies], "control changed answers")
    reject("premature access news", wrong_news)
    print("Paired failure | unchanged ledger and responses, early disclosure rejected.")

    def change(name, pos, kind, text):
        events = all_events.copy()
        events[pos] = events[pos][:2] + (kind, text)
        reject(name, events)

    change("early label", base+1, "notice", "badge-" + draws[late][0])
    change("reveal before lock", base+4, "notice", "after return")
    change("lock overwritten", base+5, "lock", "9|1|0|0|0")
    change("early label on L", base+6, "open", "badge-" + draws[late][0])
    change("omitted label on H", 6, "open", "no badge")
    change("wrong label", 6, "open", "badge-7")
    change("invalid score", 4, "lock", "11|1|0|0|0")
    change("unrecorded safety then reveal", 4, "lock", "5|1|0|0|")
    change("adverse then continue", 4, "lock", "5|1|0|1|0")
    wrong = draws.copy()
    wrong[0] = ("1", "1", "early", "L")
    changed = scene(wrong[0], invented(1)) + all_events[len(STEPS):]
    reject("different schedule", changed)
    reject("rewritten ledger", changed, draws=wrong)
    reject("omitted visit", all_events[len(STEPS):])
    reject("repeated visit", batches[0]+all_events)
    reject("missing last visit", all_events[:-len(STEPS)])
    reject("short ledger", all_events[:-len(STEPS)], draws=draws[:-1])
    reject("extra event", all_events+[all_events[-1]])
    reject("timestamp reversal", all_events[:2]+[("1", "0", "expect", "5")]+all_events[3:])
    reject("side field", [all_events[0]+("H",)]+all_events[1:])
    reject("dropped lock", all_events[:base+4]+all_events[base+5:])
    reject("omitted disclosure", all_events[:base+5]+all_events[base+6:])
    print("Rejected", len(bad), "faults | " + ", ".join(bad))

    stopped = 0
    for index in range(1, len(STEPS)):
        for action, status in HALTS.items():
            halt = batches[0][index][:2] + ("halt", action)
            prefix = batches[0][:index] + [halt]
            rows = audit(1, draws[:1], prefix, calc)
            require(rows[0]["status"] == status and rows[0]["declined"] == str(int(action == "decline")),
                    "incorrect terminal state")
            require(calc.analyze(rows, 1)[0] == "hold for safety review", "missed hold")
            require(rows[0]["ease"] == ("" if index <= 4 else "1"), "bad lock retention")
            require(rows[0]["retrieved"] == ("" if index <= 7 else "0"), "bad score retention")
            reject("event after halt", prefix+[batches[0][index]], 1)
            reject("assignment after halt", prefix+batches[1], 2)
            stopped += 1
    print(f"{stopped} interruptions held and preserved observed fields. Rejected {2*stopped} continuations.")
    for flags, status in [("1|0", "concern"), ("0|1", "concern"), ("|0", "unknown"), ("0|", "unknown")]:
        terminal = batches[0][:4] + [("1", "8", "lock", "1|1|0|" + flags)]
        rows = audit(1, draws[:1], terminal, calc)
        require(rows[0]["status"] == status and rows[0]["retrieved"] == "", "missed guard")
    print("All four adverse or missing safety cases held immediately at lock.")

    # A valid-looking edit passes structural checks without the separate golden fixture.
    edited = all_events.copy()
    edited[4] = ("1", "8", "lock", "9|1|0|0|0")
    require(audit(N, draws, edited, calc)[0]["ease"] == "9", "unexpected edit behavior")
    print("Limit demonstrated | an in-range edited answer passes the structural audit.")
    print("PASS | synthetic rehearsal only")


def run(write):
    calc = calculator()
    print("Synthetic R133 rehearsal | no human data or device")
    print("Pinned calculator SHA-256 (LF)", REF)
    draws = load_csv("assignments.csv", ASSIGN, table(ASSIGN, ledger(N)), write)
    batches = [scene(d, invented(i)) for i, d in enumerate(draws, 1)]
    events = load_csv("events.csv", VISIBLE, table(VISIBLE, sum(batches, [])), write)
    rows = audit(N, draws, events, calc)
    generated = table(FIELDS, ([r[k] for k in FIELDS] for r in rows))
    records = load_csv("rows.csv", FIELDS, generated, write)
    parsed = [dict(zip(FIELDS, r)) for r in records]
    require(parsed == rows, "row mismatch")
    for i, (assignment, record) in enumerate(zip(draws, rows), 1):
        before, expected, locked, score = invented(i)
        target = [str(i), *assignment[2:], before, "0", expected, *locked.split("|"), score, "clear"]
        require([record[k] for k in FIELDS] == target, "row extraction error")
    printed = StringIO()
    with redirect_stdout(printed):
        calc.display(parsed, N)
    target = HERE / "calculator.txt"
    if write:
        target.write_bytes(printed.getvalue().encode("utf-8"))
    require(printed.getvalue() == target.read_text(encoding="utf-8"), "calculator transcript mismatch")
    print("R133 display matched calculator.txt.")
    exercise(calc, batches, parsed)


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--write-fixtures"]):
        sys.exit("Synthetic rehearsal only. No data files or participant input accepted.")
    run(bool(sys.argv[1:]))
