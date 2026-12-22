# When can a clock keep a secret?

Daniel John Murray · Bounded Observer R38 · 23 December 2026 · Research in progress

[Try four experiments](index.html) · [Read the 28-page paper](Inside-return-band.pdf) · [Check the proofs and calculations](Checks.md)

A reader changes a record, then comes back ready for another. Someone inside the same world can ask a very small question while it works. **Is it ready yet?** How much can that one bit reveal?

## The main result

Start on page 17 for the difference between hiding the contents of a record and hiding how many records are being processed. Compare separate trials stopped at a fraction of the run. The return curve is the probability of a ready signal against that fraction. Repeated checks in the same trial would disturb the evolution.

| Requirement for every number of copies of one operation | What survives |
|---|---|
| At each load, every input gives the same ready curve | Every finite unitary fits some finite width bound independent of load. The device may change with the load. |
| In addition, allow only a fixed finite list of curves across all loads | Exactly the operations that repeat after finitely many applications up to a common phase. Unlimited width cannot rescue an irrational phase difference. |
| Let the curve vary with load, but require the amplitude of a successful return to commute with every swap of input registers | For an irrational phase difference the optimal width grows logarithmically in the number of registers. Finite projective order permits bounded width. |
| Test return to the original eigenstate instead of the ready space, with one uniform width budget | Again only finite projective order survives. For orders two and three the sharp budget for projective order q is ⌈log₂ q⌉ + 1 − 1/q. |
| Require the lowest possible width as well as an input-independent ready curve on one and two copies | Apart from a common phase, the nontrivial operations must undo themselves in two steps. Protection order must be odd. |

All five rows use finite quantum mechanics and a time-independent generator. Every input shares at least the first energy moment. For specified order n it shares the first n−1 moments. Width is the *occupied* energy range times the duration divided by Planck's constant. Device dimensions can grow. The bound on width need not be small, and no common device for every load is assumed.

The first two rows are the key comparison. Hiding the input leaves room for the clock to reveal something about the load. Even a small allowed change in the curve can matter when the budget may depend on the required tolerance. The example with turns 0 and √2 − 1 agrees perfectly at each 1/32 of the run and differs in between. The result describes exact probabilities. It makes no claim that an experiment can infer exact equality.

## How it fits the programme

- [R33 on the time law](https://github.com/thantiklermcirony/bounded-observer/tree/1d8c50785176a4b3a3d75434dd8b4afb7709fca8/papers/renewal-2026-12-23/Inside-TimeLaw) supplies candidate phases from ratios of shared probabilities. For proportions 3 to 2 to 1 at nonzero time, the first test above permits a uniform budget. The second rules it out.
- R37 built a static timer with matching energy moments. Pages 3–5 of this paper determine the least possible occupied width over free finite implementations for any list of phases. Pages 6–10 identify what happens at and above that minimum.
- Pages 11–13 give a six-site example and a tolerance test. With the specified independent calibrations, a halfway projection onto the original state should succeed between 5.057% and 7.018% of the time before sampling error.
- Pages 14–15 give a counterexample to identifying interactions by their energy cost and visible timer history. The same processor supports many programs. Changing the measurement reveals them.
- Pages 17–24 prove the copy-count result. The first attempted extension to higher order failed. The failed control and the corrected composition are both included.
- Pages 25–28 give the swap test even for repeated or coincident phases. This assumption concerns the successful amplitude throughout the run. Equal probabilities by themselves do not imply it.

## What remains open

The mathematics shows how much a precise choice of measurement can select. It does not show that observers must hide their workload, use minimum width or realize these moment constraints. The next physical question is whether a reusable record imposes any of those demands when the same local hardware must keep working. No quantum hardware or other physical data were used here. The paper does not derive quantum mechanics, gravity or the particle spectrum.

## Reproduce

Extract the whole folder and keep the names intact. Run `python -B verify.py --portable` for inventory, links, exact table checks and saved Lean reports. Use `python -B verify.py` to recalculate all ten sets of results with NumPy. Use `python -B verify.py --lean` to also rerun the five Lean files in the [specified environment](Checks.md). The formal checks cover 29 named statements. The quantum constructions and the complete classification are written proofs.
