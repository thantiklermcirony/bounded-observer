"""Exact values for the extra_clue world. No sampling or participant data.

The observed cue is available before the choice. Future cues are independent.
The only action-dependent state is the number of earlier prompts.
"""
from fractions import Fraction as Q
from itertools import product

if __package__:
    from . import virtual_study as sim
else:
    import virtual_study as sim


def price(k):
    return Q(35 + 10*k, 100)


def law(band):
    """Return P(record) and E[gross gain | record] using exact joint masses."""
    sensors = [(None, False, Q('.1'))] if band else [(None, False, Q(1))]
    if band:
        for weak, share in [(True, Q('.225')), (False, Q('.675'))]:
            sensors.extend((sign, weak, share) for sign in (False, True))
    rows = []
    for phone, (sign, weak, share) in product((False, True), sensors):
        q = Q('.65') if weak else Q('.90')
        masses = []
        for good in (False, True):
            p = Q('.68') if phone == good else Q('.32')
            if sign is not None:
                p *= q if sign == good else 1-q
            masses.append(share*p/2)
        probability = sum(masses)
        gain = 4*(masses[1]-masses[0])/probability
        record = sim.Record(phone, sign, weak)
        assert abs(float(gain) - sim.forecast(record, band)) < 1e-12
        rows.append((probability, gain))
    assert sum(p for p, _ in rows) == 1
    assert sum(p*g for p, g in rows) == 0
    return rows


def backward(rows, wear, horizon, optimise):
    """Before each cue, compare continuations for silence and prompting."""
    future = [Q(0)] * (horizon + 1)
    for remaining in range(1, horizon+1):
        now = []
        for k in range(horizon-remaining+1):
            silent = future[k]
            value = -wear
            for p, g in rows:
                prompt = g - price(k) + future[k+1]
                act = prompt > silent if optimise else g > price(k) + Q('.30')
                value += p * (prompt if act else silent)
            now.append(value)
        future = now
    return future[0]


def forward_fixed(rows, wear, horizon):
    """Independent check by propagating count probabilities under the fixed rule."""
    mass = [Q(1)]
    total = Q(0)
    for _ in range(horizon):
        updated = [Q(0)] * (len(mass) + 1)
        total -= wear
        for k, previous in enumerate(mass):
            for p, g in rows:
                ask = g > price(k) + Q('.30')
                updated[k + int(ask)] += previous*p
                if ask:
                    total += previous*p*(g - price(k))
        assert sum(updated) == 1
        mass = updated
    return total


def main():
    if not __debug__:
        raise SystemExit("Run without -O so the consistency checks execute.")
    assert sim.SLOTS == 24 and sim.MARGIN == .30 and sim.GAIN_LIMIT == 4
    baseline = sim.WORLDS["extra_clue"]
    assert baseline.wear == .10 and baseline.help == 4
    assert baseline.late_accuracy == .90 and not baseline.duplicate_phone
    assert sim.WEAK_RATE == .25 and baseline.missing_good == baseline.missing_bad == .10
    assert all(abs(float(price(k)) - sim.price(k)) < 1e-12 for k in range(24))
    print("Synthetic extra_clue, expected net per moment. Exact arithmetic, rounded display.")
    for band, label, target in [(False, "Phone", (.24580734, .26640962)),
                                (True, "Band + phone", (.81102744, .81189812))]:
        wear = Q('.10') if band else Q(0)
        rows = law(band)
        # With one moment left the optimal rule simply beats the current charge.
        assert backward(rows, wear, 1, True) == sum(p*max(0, g-price(0)) for p, g in rows) - wear
        fixed = backward(rows, wear, 24, False)
        best = backward(rows, wear, 24, True)
        assert fixed == forward_fixed(rows, wear, 24)
        assert best >= fixed >= -24*wear
        assert (round(float(fixed/24), 8), round(float(best/24), 8)) == target
        print(f"{label:12} fixed {float(fixed/24):.8f}    optimal {float(best/24):.8f}")


if __name__ == "__main__":
    main()
