# Can counts alone tell what the past wrote?
#
# The public files hold only how often each circuit ended in 0, not the runs one by one. So `past.py` has to work out, from
# counts, what W would be if the last three runs had ended in 0. Here the same method is tried on made-up qubits whose
# runs are all known.
#
# Each made-up qubit has 40 jobs of 200 circuits and 10,000 runs of each, as on Torino. The switch is equally busy in all:
#   pushed     a 1 in the run before may turn the switch on, and it may stay on for another run
#   by chance  the switch comes on by itself and knows nothing of the past
#   in spells  the same, but it stays on for thousands of runs at a time
#   left over  as "by chance", and the qubit is also not fully wiped after a 1
# Only in the first does the past cause any of the failure.
#
# Three ways to ask what W would be after 0, 0, 0:
#   chosen       three runs that must end in 0 are put before every test run. This is the truth, and it is an experiment
#                that anyone with a machine can do.
#   from counts  the method of past.py. The circuits were shuffled, so a fair lot chose what came before each of them.
#   sorted       keep the runs whose last three answers happened to be 0. Nobody chose those, so this can mislead.
#
# Needs numpy, scipy, past.py, torino_switch.py. Run:  python past_truth.py        about four minutes
import numpy as np
from past import Qubit, push, W, wiped, slip, G

JOBS, REPEATS, RUNS, SLIP, BUSY = 40, 10, 10000, -0.80, 0.035
BAD = G + push(SLIP)
FLOOR, CONTRAST = 0.04, 0.88


class Made:
    "many copies of one made-up qubit, all run at the same time"

    def __init__(self, kind, loud, copies, rng):
        self.kind, self.loud, self.n, self.rng = kind, loud, copies, rng
        self.spell = rng.random(copies) < BUSY * loud
        self.on = np.zeros(copies, bool)
        self.last = np.zeros(copies, int)
        self.t = 0

    def run(self, good, bad):
        "one run: good and bad are the chances of a 0 with the switch off and on. Gives the true answers and what is read"
        u = self.rng.random((4, self.n))
        if self.kind == "pushed":
            self.on = (self.on & (u[0] < 0.25)) | (u[1] < (0.010 + 0.040 * self.last) * self.loud)
        elif self.kind == "in spells":
            if self.t % 20 == 0:                                                   # a spell lasts about 4,000 runs
                turn = self.rng.random(self.n) < 0.005
                self.spell = np.where(turn, self.rng.random(self.n) < BUSY * self.loud, self.spell)
            self.on = self.spell
        else:
            self.on = u[0] < BUSY * self.loud
        p = np.where(self.on, bad, good)
        if self.kind == "left over":
            p = np.where((self.last == 1) & (u[1] < 0.02), 1 - p, p)
        self.last = (u[2] >= p).astype(int)
        self.t += 1
        return self.last, u[3] < FLOOR + CONTRAST * (1 - self.last)


def as_on_torino(kind, loud, rng, copies=1000):
    "shuffled circuits, round and round: the counts, and the tables of the runs that happened to follow 0,0,0 and 1,1,1"
    setting = np.array([rng.permutation(np.repeat(np.arange(20), REPEATS)) for _ in range(JOBS)])
    zeros, runs, kept = np.zeros(setting.shape), np.zeros((2, 20)), np.zeros((2, 20))
    for j in range(JOBS):
        q = Made(kind, loud[j], copies, rng)
        past = [np.zeros(copies, int)] * 3
        for t in range(-200, 200 * RUNS // copies):                                # one round first, to forget the start
            c = setting[j, t % 200]
            answer, read0 = q.run(G[c], BAD[c])
            if t >= 0:
                zeros[j, t % 200] += read0.sum()
                for k in (0, 1):
                    pick = sum(past) == 3 * k
                    runs[k, c] += pick.sum()
                    kept[k, c] += read0[pick].sum()
            past = [answer] + past[:2]
    return setting, zeros / RUNS, kept / runs


def chosen(kind, loud, rng, before, copies=20000, rounds=3):
    "three runs that must end in `before` are put in front of every test run"
    table = np.zeros(20)
    for x in loud:
        q = Made(kind, x, copies, rng)
        for r in range(-1, rounds):
            for c in rng.permutation(20):
                for _ in range(3):
                    q.run(1.0 - before, 1.0 - before)
                read0 = q.run(G[c], BAD[c])[1]
                if r >= 0:
                    table[c] += read0.sum()
    return table / (len(loud) * rounds * copies)


if __name__ == "__main__":
    print("W in units of 0.00001. The error of 'chosen' and 'sorted' is about 10, that of 'from counts' is given")
    for n, kind in enumerate(("pushed", "by chance", "in spells", "left over")):
        rng = np.random.default_rng(n)
        loud = np.clip(rng.lognormal(0, 0.5, JOBS), 0.3, 3)                        # how busy the switch is in each job
        setting, z, kept = as_on_torino(kind, loud, rng)
        q = Qubit(setting, z, RUNS)
        counts = 1e5 * np.array([W(v) for v in wiped(q)])
        err = 1e5 * np.std([[W(v) for v in wiped(q, rng.integers(0, JOBS, JOBS))] for _ in range(200)], 0)
        true = [1e5 * W(chosen(kind, loud, rng, b)) for b in (0, 1)]
        s = slip(q)
        print("%-10s as measured %5.0f" % (kind, counts[0]))
        for k, name in enumerate(("0,0,0", "1,1,1")):
            print("           after %s   chosen %5.0f   from counts %5.0f (+-%.0f)   sorted %5.0f" % (name, true[k], counts[1 + k], err[1 + k], 1e5 * W(kept[k])))
        print("           written by the past: truly %.0f%%, from counts %.0f%%, by sorting %.0f%%   | worth %.0f%s" % (
            *(100 * (1 - v / counts[0]) for v in (true[0], counts[1], 1e5 * W(kept[0]))), s[3],
            ", slip %.2f (%.2f to %.2f), true %.2f" % (s[0], s[1], s[2], SLIP) if kind == "pushed" else ""), flush=True)
