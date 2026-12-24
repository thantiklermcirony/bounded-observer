[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R127/Plateau/Cost.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# The clock cannot be arbitrarily small

**Daniel John Murray · R127 · 25 December 2026**

[Residence theorem](README.md) · [Control assumptions](Transfer.md) · [Arithmetic](../../../../papers/records-2026-12-25/Inside-R127/Plateau/bounds.py) · [Formal inequality](../../../../papers/records-2026-12-25/Inside-R127/Plateau/Tag.lean)

## A general obstruction

Let a normalized launch have $N$ distinct occupied energies and let $B$ project onto the blank reporter. For one clock line per distinct energy, tracing that clock gives

```math
 p_{\rm blank}=\sum_E\|BP_E\psi\|^2\ge\frac{\|\sum_E BP_E\psi\|^2}{N}=\frac{\|B\psi\|^2}{N}.
```

This is Cauchy–Schwarz, formalized as **Tag.clock_cost**. The same inequality works with the square root of any positive effect. Degenerate modes count together. For a perfectly blank launch the bound sharpens to $`\sum_E\|P_E\psi\|^4`$ by projecting each vector onto $\psi$. A large nominal Hilbert space with all the weight concentrated on one energy is of little help.

The [stationary counter](README.md) starts within $2b$ of a compact blank launch, so $`\|B\psi\|^2\ge1-4b^2`$. Its failure probability $f$ therefore gives
$$
 N\ge (1-4b^2)/f\ge(1-4b^2)L/(c+0.014/s).
$$
At $L=2^{20}$, $s=1$, $c=100$ this requires at least **10,485 distinct occupied energies**. It does not imply a clock with only that many lines suffices.

## Controlling the other direction

Fix one word and put $L=2^{20}s$. The dimension $d=306$ of the internal block stays fixed. Apply the quadratic-form min–max principle to $-H=-\partial_a^2/(4P)-2P(I+z)$. Cut at 121. Allow independent Neumann ends on both intervals and replace $z$ by $\delta I$ on the first and zero on the second. This lowers the operator in form order. Conversely imposing Dirichlet ends at the cut and using $-\delta I$ on the first raises it. The extra Neumann freedom at the original endpoints only increases the upper count.

Subtract the count strictly below $-Q$ for the upper operator from the count at most $Q$ for the lower one. On an interval of length $l$ with possible load $\delta_i$ the resulting count per channel is at most
$$
 2+\frac{l}{\pi}\big(2\sqrt{P[2P(1+\delta_i)+Q]}-2\sqrt{P[2P(1-\delta_i)-Q]}\big).
$$
Indeed Neumann modes start at zero, Dirichlet modes at one, and the allowance of two handles both roundings. The wavenumber difference is at most $4P\delta_i+2Q$ by differentiating $2\sqrt{P x}$ on $x\ge P$. Add the two estimates. Distinct occupied lines are bounded by multiplicity in the band, so
$$
 N\le306\left[4+(2QL+4P\delta\cdot121)/\pi\right]<4\times10^{11}s .
$$
For the whole source menu a union of 17 such spectra suffices. The two bounds are widely separated. They do determine the scaling for this sequence of devices.

## What scales and what resets

Along this sequence $N=\Theta(s)$, $f=\Theta(1/N)$ and nonblank wrong probability is $O(1/N^2)$. These are asymptotic statements for the exact normalized band preparation. The background coefficient grows quadratically with $s$. The box grows linearly. The construction also needs calibrated material gates, an exact spectral correlation, clean registers and a method of inspection. It uses a continuous scale coordinate. No optimal energy budget follows.

The counter writes and can erase, with no built-in absorbing sector. In any finite occupied spectrum a unitary orbit returns arbitrarily close to the launch. For example, sample phases at integer times, partition the finite phase torus into arbitrarily fine boxes and take differences of two visits to a box. Either the return times are unbounded or some exact period repeats. A fixed report effect is continuous in the state. Thus an almost blank launch rules out a guaranteed correct, unchanging label for all sufficiently late times. The [finite-visit design](../Return/README.md) and [exact register cost](../Visits/README.md) address a different requirement.
