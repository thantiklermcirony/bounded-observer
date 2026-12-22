# Can the reader run itself and return?

**Daniel John Murray · The Bounded Observer · 23 December 2026 · R37 · Local working paper**

[12-page paper](Inside-exchange.pdf) · [Interactive test](index.html) · [Proof guide](Checks.md) · [R36 starting point](https://github.com/thantiklermcirony/bounded-observer/tree/1d8c50785176a4b3a3d75434dd8b4afb7709fca8/papers/renewal-2026-12-23/Inside-Meter)

## One answer, two ways of getting it

Give two readers exactly the same clocks. To win, they must guess the offset and leave the clocks available for another reader. In the eight special rows at energy 31, both readers can get **200 answers right in 280 trials on average**. One way to do it leaves 60 of the 200 correct answers attached to a failed return test. The other gets 200 right and passes all 200. Keep every trial in the denominator.

This comparison uses an eight-position answer register starting in two equally likely positions. The first reader conserves the number of seven-unit excitations. The other can exchange two sevens for a six and two fours. The predicted scores are exact mathematical expectations. The proposed physical trial has yet to run.

## Why the interaction matters

Across the full ensemble in R36, the A design scores 45/128 when each switched control can act on at most four binary clock sites and there is no extra helper. B scores 46/128. Allow five-site controls and A scores 93/256, beating B at 92/256. [All eight ranks](counts.txt)

A single helper can carry that exchange for pairwise controls. Its energy follows **0 → 7 → 1 → 8 → 4 → 0**. Five distinct levels and width eight are minimal in this architecture. The helper starts and finishes empty. One fixed interaction using that path leaks out of its initial level on 22 of 32 basis inputs. [Shortest routes](helper.txt) · [Failed reset](static.txt)

## What changes when we put the timing inside

Pages 8–9 give a general construction for an arbitrary chosen finite energy-conserving unitary. It takes a replica of the data, a finite timer, a fixed Hamiltonian and a specified readout time. At that time the helper returns in its initial pure state even when the data are entangled with an external reference. The construction allows a single large site with arbitrary internal couplings. For the 13-site clock experiment the sufficient helper dimension is 884,736. This is an existence bound. A smaller or spatially local implementation remains open.

The timing bound on page 11 concerns the data after discarding the helper. It allows about 4.9% of a period of root mean square error for the protected score to clear one half in the ideal model. Exact helper return is only proved at the designated times.

**What this resolves for the wider programme.** The existence of a reusable finite apparatus with no externally switched gates is compatible with many different laws. The desired unitary is encoded in the helper. Selection of a particular law would need another condition. The most informative next restriction is to charge for the helper's internal interactions, energy resolution and prepared memory at the same time.

## Replay

Use Python 3.11 or newer with NumPy. From the extracted folder run the commands below. See [Checks](Checks.md) for the Lean environment and what was proved.

~~~sh
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
~~~
