# The cost of access across different preparations

**Daniel John Murray · Bounded Observer · R384 · Local research supplement**

[Read the theorem](Scale.md) · [R383 paper](../Draft-R383/Record.pdf) · [Derivation of the contact bound](../Draft-R383/Volume.md) · [The original rotation argument](../Draft-R383/Turn.md)

R383 found that a measurement could become cheaper when it sensed how readily the whole preparation turned. R384 derives the full dependence of that cost on a specified orienting field, including zero. The bounds match in their powers of size. The field and observer are assumed physical models. A count growing as the square of a length in one regime does not identify an actual surface or prove a gravitational area law.

The uniform design here gives up finite constants to work at every allowed orientation strength. For the particular nonzero field in R383, the construction in Turn uses many fewer contacts at moderate sizes.

[Four selected Lean implications](Scale.lean) · [Axiom report](Scale-log.txt) · [Finite comparisons](scale.py) · [Results](scale.txt) · [Verifier](verify.py) · [Hashes](SHA256SUMS.txt)

Keep Draft-R383 alongside this folder. Use the environment specified in the [R383 guide](../Draft-R383/README.md). Run the following commands inside this folder.

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL
```

The four formal steps concern the trajectory comparison after changing time variable, a lower bound on an angular fluctuation, the contact budget and separation of root probabilities. The general spin and measurement derivations remain written mathematics. The numerical checks cover small systems and formula evaluations, with no physical trial or external referee endorsement.
