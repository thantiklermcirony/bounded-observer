[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R129/Meter/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# A stationary meter with four lights

**Daniel John Murray · Bounded Observer R129 · 25 December 2026 · Conditional model**

[Result](../README.md) · [Propagation proof](Proof.md) · [Rational arithmetic](../../../../papers/signal-2026-12-25/Inside-R129/Meter/bounds.py) · [Replay](../../../../papers/signal-2026-12-25/Inside-R129/Meter/bounds.txt) · [Lean](../../../../papers/signal-2026-12-25/Inside-R129/Meter/Meter.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R129/Meter/Meter-log.txt)

Look at four lights together. The first pair can be lit in one region of a stationary history, the second in another. A single light may appear rarely because the region is small or because that light is insensitive. Two lights sometimes appearing together carry information about both possibilities. We never sort the data by clock reading or by the region the system actually occupied.

## Claim

Let $W\ge2^{20}$, $P=W^4$ and $1\le U\le4$. There are two regions of equal length $W-6$ in a room of length $9W$. The dimensionless background $g_0$ equals $U$ in the first and 1 in the second. Set

```math
 N=\int_0^{9W} g_0^{-1/2}\,da,\qquad
 x=\frac{W-6}{N\sqrt U},\qquad y=\frac{W-6}{N}.
```

In the normalized stationary state below, **every event** on the four reported bits has probability within
$$
 \varepsilon=150(\xi+10^6/P)+21/W
$$
of the following mixture, for return mismatch $0\le\xi\le10^{-8}$. The total variation convention is the supremum over events.

| Component | Weight | Which lights have an elevated probability |
|---|---:|---|
| X | $x$ | 1 and 2 |
| Y | $y$ | 3 and 4 |
| Remainder | $1-x-y$ | None |

Conditional on each component the four ideal outputs are independent. Write their ordinary probabilities as $b_i$ and the elevated ones as $b_i+d_i$. The sign convention is $d_i>0$ for informative lights. Neither number needs to be known and **all eight can change with the source setting**. A zero contrast or very small contrast can defeat the inverse calculation. The [inversion](../Readout/README.md) recovers $x/y$ from the joint readings in the ideal case and brackets it for finite errors. The ratio is $U^{-1/2}$. The shape of the connecting ramp and the normalization $N$ cancel. Reversal and the conditional error structure matter.

This construction replaces R128's weak copy of a load with a measurement of relative residence. No load changes between source and meter roles. There is no comparison of a fast rotating angle with a separately calibrated small one. We retain a physical assumption about the relative lengths of two regions and about how density controls the device.

## What the model assumes

Use the same homogeneous Einstein cell with $\hbar=1$, coupling $3/P$, radiation energy $(P+q)/a$, other material energy $P(2g-I)/a$ and the clock offset $q$. Multiplication of the lapse constraint by positive scale $a$, followed by the specified quantization in measure $da$, gives
$$
 H=\partial_a^2/(4P)+2P g(a),\qquad C=q+H .
$$
Use Dirichlet conditions at both ends. Use the conserved source label $S$ to set $U=1+\sum_{i\in S}h_i$ with positive loads whose total is at most 3. The controller can use a local conserved density $a^{-3}$. The kinetic law, measure, operator ordering, walls, additive loads, quantum rules, initial direction, prepared band and observation scheme are inputs. The source is fixed for a run.

For $a\le W$ use $g_0=U$. For $a\ge8W$ use $g_0=1$. Join with
$$
 t=\frac87(1-W/a),\quad S_5(t)=10t^3-15t^4+6t^5,\qquad
 g_0=1+(U-1)(1-S_5(t)).
$$
The loads enter linearly even on the ramp. No square-root profile has been inserted in the controls.

## Device

Take four two-state systems in the ready direction $e=|0000\rangle$. Use a unit-width gate starting at $l$ with
$$
 g=g_0 I+\frac{f(a-l)K}{\sqrt2 P},\qquad
 f(t)=140t^3(1-t)^3\quad (0\le t\le1),
$$
and zero profile elsewhere. Use real symmetric generators of norm at most $\pi$. The profile integrates to one. On a constant background $v$ the leading excess action is $\exp(-iK/\sqrt v)$. Let $X_i$ interchange the two levels of bit $i$. The four outward generators are $K_i=\gamma_i X_i$. Neither a beam splitter nor a final calibrated analyzer is needed.

| Region | Operation |
|---|---|
| 0 to 2 | Free |
| 2 to 4 | Undo 1 and 2, one per unit |
| 4 to $W-2$ | Readable region X |
| $W-2$ to $W$ | Gates 2 and 1, one per unit |
| $W$ to $8W$ | Common ramp |
| $8W$ to $8W+2$ | Undo 3 and 4 |
| $8W+2$ to $9W-4$ | Readable region Y |
| $9W-4$ to $9W-2$ | Gates 4 and 3 |
| $9W-2$ to $9W-1$ | Ready tag $K=-\tau ee^T$ with $\lvert\sin\tau\rvert\ge1/4$ |
| $9W-1$ to $9W$ | Free launch |

List entries give the operations in increasing $a$. Traverse them in reverse order, measuring distance from the **right** wall. The tag is on the common, unloaded end. For example $\tau=\pi/2$ works throughout. Allow total operator norm errors of the returning generators relative to the exact negatives summing to at most $\xi$. The outward action in X or Y produces a product state. Conjugation in the other travelling direction gives the same bit probabilities $\sin^2(\gamma_i/\sqrt v)$. The meter returns to blank after each region in the ideal limit. Thus the construction measures residence with reversible marks. It supplies no archive of earlier visits.

Read all four bits together in the computational basis. Allow an independent binary reporting channel on each bit with false-positive probability $b_i$ and sensitivity $s_i$. Then $d_i=(s_i-b_i)\sin^2(\gamma_i/\sqrt v)$ in its active region. The channel must be the same for a given bit through the whole history within one setting. It can be different in a different setting. Arbitrary errors in common are not covered. No choice of a clock bin, scale, direction or nonblank event is allowed.

## State and clock

Put $r=9W-a$. On $0\le r\le1$ use the same unit launch $`x_e=c\sin^{20}(\pi r)e^{-2iP\sqrt{2}\,r}e`$ for every source, zero elsewhere. The Hamiltonian has compact resolvent on a finite interval with bounded potential. Project onto $|H|\le1024$ and normalize to $\psi$. The lost norm is at most $`[(\sqrt2\,20\pi+(20\pi)^2/(4P))/1024]^{10}`$. Indeed conjugating the free kinetic operator by the carrier leaves $-i\sqrt2\partial_r+\partial_r^2/(4P)$. The envelope has frequencies at most $20\pi$ and its first 19 derivatives and value vanish at the ends, enough to apply the spectral tenth-moment bound. The projection retains more than 0.99 probability.

Any unit profile on this same initial free interval in direction $e$ with at least 0.99 retention suffices. Starting at the far wall avoids supplying the unknown load to the carrier. This is a boundary-value problem. The coordinate $r$ is used for solving it and does not change the physical scale $a$ in the material law. With distinct clock levels for the occupied energies form
$$
 \Omega=\sum_E|-E\rangle_C\otimes P_E\psi,\qquad C\Omega=0 .
$$
Here $P_E$ is the entire energy projection. Read the bits without conditioning. The distribution is the sum of the energy contributions with weights $`\|P_E\psi\|^2`$. No claim is made that repeated visits form independent trials or that this distribution equilibrates quickly.
