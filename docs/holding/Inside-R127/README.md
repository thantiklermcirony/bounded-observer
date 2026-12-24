[All studies](../README.md) · [Original source](../../../papers/records-2026-12-25/Inside-R127/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# R127 · A record without choosing the time

**Daniel John Murray · 25 December 2026 · Bounded Observer · Research in progress**

[Interactive comparison](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R127/index.html) · [Reproduction and proof map](Checks.md)

A detector can count correctly when we know exactly when to look. What happens if we remove that privilege? A record can be present almost all the time yet fail to preserve the very first event.

1. **[Reading the count without choosing the clock](Plateau/README.md).** A meter reads a conserved sixteen-bit bank through a shared dynamical scale. Give its ready state a quarter-turn in phase. In the stationary history the probability of a blank or wrong answer differs from the fraction of the interval before the trigger by at most $0.014/(Ls)$. One example gives more than 99.99046% correct. [How the controls work](Plateau/Transfer.md) and [why that example needs at least 10,485 distinct occupied energies](Plateau/Cost.md).
2. **[The same first click can conceal different futures](Bench/README.md).** In a separate two-lane lattice calculation both first readings exceed 99.97%. The long-time means in the largest box are 50% and 88.25%. See the finite-time test and the exact symmetry argument.
3. **[A solution that breaks under tiny changes](Mirror/README.md).** An imposed interaction with an exact spectral pairing can hold a flag with high stationary probability. An arbitrarily small generic splitting in the stated family reduces it to one half.
4. **[How to keep the first answer](Return/README.md).** A different detector preserves its first count through 10,000 visits. At any one inspection in the holding interval the calculated failure probability is below $4.78\times10^{-9}$. The device can eventually reset.
5. **[How much memory that costs](Visits/README.md).** With $K$ possible first letters, $N$ visits and a pure blank, $1+KN$ dimensions are necessary and sufficient for exact reversible storage under fixed letter updates. For 17 answers and 10,000 visits this is 170,001 levels. The proof also treats noisy open channels. A flag that says only that something happened can be much cheaper.

## What changed

R126 compared clocks at a specified reading. Its 3.572% upper bound concerned exact time labels in one narrow window. The R127 stationary counter uses a new pulse schedule and reads a persistent register directly. The finite-horizon detector uses a third schedule. Its guarantee and the stationary bound cannot be multiplied or combined into an irreversible recorder.

The shared calculation assumes a homogeneous Einstein cell, quantum probabilities, a radiation clock, an initial preparation and engineered material controls. A bank, a clock and a reporter enter one constrained calculation with both directions of travel retained. This establishes compatibility in that model. It leaves selection of the dynamics, material spectrum, clock preparation, experimental verification and subjective experience open. The next test is whether an observer with uncertain gain and no supplied phase standard can calibrate the apparatus from the records it can obtain.
