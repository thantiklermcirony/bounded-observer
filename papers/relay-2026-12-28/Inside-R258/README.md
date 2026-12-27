# One missing level

**Daniel John Murray · The Bounded Observer · R258 · 27 December 2026 UTC · Research in progress**

[Try the two tests](index.html) · [Read the main counting proof](Extension.md) · [Reproduce the work](Checks.md)

Imagine a device with 27 dials. Each dial can show an integer from −12 to 12. We store particles using only five readings. Taking away a reading we never use seems harmless. On the states we chose, it is harmless. Yet that single change on sixteen dials decides whether the **entire device** can obey the algebra of all sixteen charged fermion modes.

## Three questions an observer can now separate

| Question | Answer in this finite construction |
|---|---|
| Can every intended state and its motion survive a finite cutoff? | Yes. A local phase correction and an explicit penalty preserve the whole encoded dynamics. |
| Does that guarantee canonical charged operators on all other states? | No. With 25 levels everywhere even one fails. With 24 levels on 16 specified clocks, all 16 extend using neighbouring clocks. Individual site charges impose a stricter test. |
| Do those operators determine the energy to transfer a particle? | No. One calibrated link to a reference orbital separates the gapless example from both rivals. |

## Read in order

1. [Transfer](Transfer.md) proves the obstruction for a fixed finite continuous representation and builds an exact finite cyclic version on a closed triangulation.
2. [Code](Code.md) gives the correction, the encoded states, the volume-independent energy bound and a limitation of separate measurements.
3. [Extension](Extension.md) proves the counting bound, gives a worst-case error inequality and exhibits matching local operators for the three-loop model.
4. [Probe](Probe.md) derives the energy threshold and a speed limit for instruments that can only change an integer charge one unit at a time.
5. [Checks](Checks.md) separates paper arguments, Lean lemmas, exact arithmetic and numerical tests.

The host models and two replay scripts come from R257. The results needed for the new static test are derived here. The extra reference orbital is used in the probe experiment only.

**Scope.** The construction imports fermionic degrees of freedom, a particular charge assignment and an arbitrary number-conserving local dynamics. The same assumptions carry incompatible transfer gaps. This gives an exact test of what the premises leave free. Deriving a chiral particle spectrum, explaining observed matter and testing the programme against physical data remain open.
