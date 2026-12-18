"""Compare fictional prompt policies. Standard library only. Writes to stdout."""
import argparse
from dataclasses import asdict, dataclass
import json
from math import sqrt
from random import Random
from statistics import fmean, stdev


# Hypothetical utility units. A prompt changes the outcome relative to the
# person's own unaided choice. No prompt always has zero incremental benefit.
SLOTS = 24
SEED = 20261218
PAIRS = 1000
GAIN_LIMIT = 4
PHONE_Q = .68
STRONG_Q = .90
WEAK_Q = .65
WEAK_RATE = .25
PROMPT_COST = .35
FATIGUE = .10
MARGIN = .30


@dataclass(frozen=True)
class World:
    duplicate_phone: bool = False
    late_accuracy: float = STRONG_Q
    missing_good: float = .10
    missing_bad: float = .10
    hidden_good: float = .05
    hidden_bad: float = .05
    wear: float = .10
    help: float = GAIN_LIMIT


WORLDS = {
    "extra_clue": World(),
    "phone_copy": World(duplicate_phone=True),
    "costly_band": World(wear=.85),
    "drift": World(late_accuracy=.15),
    "selective_gaps": World(late_accuracy=.15, missing_good=.55, missing_bad=.05,
                            hidden_good=.05, hidden_bad=.85),
    "little_help": World(help=.5),
}


@dataclass(frozen=True)
class Record:
    """These are the only current inputs available to the two prompt rules."""
    phone: bool
    band: bool | None
    weak: bool


@dataclass(frozen=True)
class Moment:
    record: Record
    gain: float
    observed: bool


def episode(world, rng):
    """Use the same six random draws per slot in every scenario."""
    rows = []
    for slot in range(SLOTS):
        good = rng.random() < .5
        phone = (rng.random() < PHONE_Q) == good
        weak = rng.random() < WEAK_RATE
        accuracy = STRONG_Q if slot < SLOTS // 2 else world.late_accuracy
        correct = rng.random() < (WEAK_Q if weak else accuracy)
        band = phone if world.duplicate_phone else correct == good
        if rng.random() < (world.missing_good if good else world.missing_bad):
            band = None
        visible = rng.random() >= (world.hidden_good if good else world.hidden_bad)
        rows.append(Moment(Record(phone, band, weak),
                           world.help if good else -GAIN_LIMIT, visible))
    return rows


def forecast(record, use_band):
    """Frozen expected gross gain under equal priors and independent errors."""
    p = PHONE_Q if record.phone else 1 - PHONE_Q
    if use_band and record.band is not None:
        q = WEAK_Q if record.weak else STRONG_Q
        likelihood = q if record.band else 1 - q
        p = p * likelihood / (p * likelihood + (1 - p) * (1 - likelihood))
    return GAIN_LIMIT * (2 * p - 1)


def price(previous):
    return PROMPT_COST + FATIGUE * previous


def schedule(records, use_band):
    previous = 0
    prompts = []
    for record in records:
        # A myopic rule. Leaving the choice to the person costs no prompt.
        act = forecast(record, use_band) > price(previous) + MARGIN
        previous += act
        prompts.append(act)
    return prompts


def score(moments, prompts, wear):
    """Keep previous prompt counts separate for each policy and episode."""
    previous = 0
    for moment, act in zip(moments, prompts, strict=True):
        cost = wear + (price(previous) if act else 0)
        previous += act
        yield act * moment.gain - cost, cost


def run(world, pairs=PAIRS, seed=SEED):
    if pairs < 2:
        raise ValueError("Need at least two independent pairs for a standard error")
    if not 0 <= world.help <= GAIN_LIMIT:
        raise ValueError("The invented gain must fit the missing-outcome bounds")
    rng = Random(seed)
    names = ("self", "phone", "band", "replay")
    totals = dict.fromkeys(names, 0.)
    costs = dict.fromkeys(names, 0.)
    prompts = dict.fromkeys(names, 0)
    contrasts = {ref: [] for ref in ("self", "phone", "replay")}
    visible = gaps = uncertain = disagree = 0
    seen_delta = known_delta = unknown_width = 0.
    n = 2 * pairs * SLOTS
    for _ in range(pairs):
        blocks = [episode(world, rng), episode(world, rng)]
        records = [[m.record for m in block] for block in blocks]
        live = [schedule(r, True) for r in records]
        pair_net = dict.fromkeys(names, 0.)
        for i, block in enumerate(blocks):
            # An independent donor at the same slot supplies the replay.
            # Across this pair every band schedule is reused exactly once.
            actions = {"self": [False] * SLOTS, "phone": schedule(records[i], False),
                       "band": live[i], "replay": live[1-i]}
            results = {}
            for name, acts in actions.items():
                burden = world.wear if name in ("band", "replay") else 0.
                results[name] = list(score(block, acts, burden))
                prompts[name] += sum(acts)
                for net, cost in results[name]:
                    pair_net[name] += net
                    costs[name] += cost
            for j, moment in enumerate(block):
                gaps += moment.record.band is None
                uncertain += abs(forecast(moment.record, True)) <= MARGIN
                diff = actions["band"][j] - actions["phone"][j]
                disagree += abs(diff)
                delta = results["band"][j][0] - results["phone"][j][0]
                if moment.observed:
                    visible += 1
                    seen_delta += delta
                    known_delta += delta
                else:
                    # Charges are recorded even if the outcome is missing.
                    known_delta += results["phone"][j][1] - results["band"][j][1]
                    unknown_width += GAIN_LIMIT * abs(diff)
        for name in names:
            totals[name] += pair_net[name]
        for ref in contrasts:
            contrasts[ref].append((pair_net["band"] - pair_net[ref]) / (2 * SLOTS))

    return {
        "slots": n,
        "policies": {key: {"net": totals[key] / n, "cost": costs[key] / n,
                           "prompt_rate": prompts[key] / n} for key in names},
        "band_minus": {key: {"net": fmean(d), "mc_se": stdev(d) / sqrt(pairs)}
                       for key, d in contrasts.items()},
        "band_missing_rate": gaps / n,
        "uncertain_rate": uncertain / n,
        "band_phone_disagreement": disagree / n,
        "visible_rate": visible / n,
        "observed_only_band_minus_phone": seen_delta / visible if visible else None,
        "bounds_band_minus_phone": [(known_delta - unknown_width) / n,
                                     (known_delta + unknown_width) / n],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="print all settings and metrics")
    parser.add_argument("--pairs", type=int, default=PAIRS)
    parser.add_argument("--seed", type=int, default=SEED)
    args = parser.parse_args()
    if args.pairs < 2:
        parser.error("--pairs must be at least 2")
    results = {k: run(w, args.pairs, args.seed) for k, w in WORLDS.items()}
    if args.json:
        print(json.dumps({
            "kind": "synthetic policy comparison, invented units per eligible moment",
            "pairs": args.pairs, "seed": args.seed, "episode_length": SLOTS,
            "settings": {"gain_limit": GAIN_LIMIT, "phone_q": PHONE_Q,
                         "strong_q": STRONG_Q, "weak_q": WEAK_Q, "weak_rate": WEAK_RATE,
                         "prompt_cost": PROMPT_COST, "fatigue": FATIGUE, "margin": MARGIN},
            "worlds": {k: asdict(w) for k, w in WORLDS.items()}, "results": results,
        }, indent=2, allow_nan=False))
        return
    print(f"Synthetic only | {args.pairs} pairs x 2 episodes x {SLOTS} moments | seed {args.seed}")
    print("Mean net gain over self-led choice. Last four columns compare band minus phone.")
    print("World              Phone     Band   Replay    Delta    MC SE     Seen    Missing bounds")
    for key, row in results.items():
        p = row["policies"]
        d = row["band_minus"]["phone"]
        lo, hi = row["bounds_band_minus_phone"]
        seen = row["observed_only_band_minus_phone"]
        shown = "n/a" if seen is None else f"{seen:.3f}"
        print(f"{key:16} {p['phone']['net']:7.3f}  {p['band']['net']:7.3f}  "
              f"{p['replay']['net']:7.3f}  {d['net']:7.3f}  {d['mc_se']:7.3f}  "
              f"{shown:>7}   [{lo:.3f}, {hi:.3f}]")


if __name__ == "__main__":
    main()
