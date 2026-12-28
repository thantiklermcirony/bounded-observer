# Can the same interaction make the missing measurement?

**Daniel John Murray · Bounded Observer · R346**

[Guide](README.md) · [Formal instrument](Meter.lean) · [Dependency report](Meter-log.txt) · [Why the intermediate record matters](Controls.md)

A parity meter answers one question. Do the left and right occupations agree? Resolving the two occupations separately and throwing away their names can destroy the interference needed for a later measurement. The meter must actually leave alternatives inside each answer coherent.

## An exact pointer on a specified family

Use two more sites $p,q$, initially occupied and empty respectively. Supply switchable positive hopping contacts on a loop $p,L,R,q,p$, including a new $L,R$ contact. Isolate all other couplings during the measurement. On this loop assume the same two-site energy law as in [the signed square](../Inside-R345/Square.md) on a positive bond. Assume $|\Delta|=4/o$ for a **known** odd positive integer $o$. This includes every optimal recorder in that study. The sign remains unknown.

On a single bond with only one excitation, dimensionless time $\pi/4$ makes a balanced exchange with relative amplitude $-i$. Call it $S$. Time $o\pi/2$ on an arbitrary input makes a full exchange $W$ with common phase $w=\pm i$ on unequal occupations. The doubly occupied input acquires $\exp(-i\Delta o\pi/2)=1$ for either sign. Triple that full-exchange duration realizes the inverse. Empty pairs stay fixed.

1. Split the pointer with $S$ on $p,q$.
2. Carry the $p$ label past both data bits with $W$ on $p,L$ and then $L,R$.
3. Split the travelling label and the $q$ label with $S$ on $R,q$.
4. Undo the two carries in reverse order.

Each splitter acts on a pair with exactly one excitation. The extra two-particle phase of a physical split pulse is therefore immaterial. The two travelling branches exchange unequal bits $2-a-b$ and $a+b$ times respectively for data $a,b$. Their relative phase depends only on parity. The result in order $p,L,R,q$ is

```math
|1ab0\rangle \ \longmapsto\
\begin{cases}
|1ab0\rangle & a=b,\\
-i|0ab1\rangle & a\ne b .
\end{cases}
```

[Meter.lean](Meter.lean) checks the supplied gate sequence on arbitrary inputs and proves the projected density matrix identity on every outer product. The common phase cancels within each answer. Other degrees of freedom may be spectators. In the two-particle sector agreement means opposite, disagreement means adjacent. Observing one pointer site now implements the required parity reading. Direct conditioning on a second, finer occupation label would be a different operation.

## What the meter costs

The six sequential contacts take dimensionless time $\pi/2+4o\pi$ under this schedule. The system must be isolated from its ordinary evolution during these operations. The new bond, preparation, timing of contacts, physical coupling switches, protected output, and renewal before a new reading are resources. A single definite orthogonal pointer state cannot retain two distinguishable outcomes. This construction uses two pointer sites for a fixed one-excitation encoding. It does not prove that every possible implementation needs that architecture.

The [stationary block](Square.md) also gives an energy account in the measured system. Its active energy in units of $J$ is $4c+\Delta B$ with $c=-G/\Omega$. Ignoring an ideal parity result removes $c$ and raises mean energy by $4JG/\Omega$ in the normalized sector. Applying the parity phase $Q$ without measurement reverses $c$ and raises it by $8JG/\Omega$. For the phase flip the reduction in final opposite probability is twice the directed crossing difference. [Channels.lean](Channels.lean) checks the block identities, including the relation between the reduction and the injected energy in units of $J$. These changes omit hardware overhead, gradients in the pointer and reset. They are not universal thermodynamic minima.

## What an observer with no calibration can still do

The [two local settings](Square.md) recover the endpoint table without this special meter. The [three-wait inversion](Tables.md) needs no calibrated delay. The [hidden-setting inversion](Controls.md) can use this meter or correct the rates for fully resolved site readings at a sampling cost. The switched construction above proves existence on a known family. Using a pulse schedule selected from the unknown answer would invalidate a blind test. A reusable autonomous meter with unknown strength and no external timing remains open.
