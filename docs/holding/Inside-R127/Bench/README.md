[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R127/Bench/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Same first click, different long-run record

**Daniel John Murray · Bounded Observer R127 · 25 December 2026 · Research draft**

[Simulation](../../../../papers/records-2026-12-25/Inside-R127/Bench/chain.py) · [Numerical results](../../../../papers/records-2026-12-25/Inside-R127/Bench/chain.txt) · [Paired energies](../Mirror/README.md) · [Memory across returns](../Return/README.md)

Two wave packets enter the same switch. Each shows a click with probability **0.99976** on the first pass. Each switches back to nearly blank on its way home. In a box of length 512 even their averages over the first round trip agree to six decimal places. Yet a uniformly timed inspection over a very long interval finds a click **50%** of the time in one device and **76.52%** in the other.

The only change is a phase applied to the blank lane before the switch. A first pass alone misses its effect.

## What is counted

The packet moves on sites $1,\ldots,L-1$ with hard walls at $0,L$. Each site has a blank lane and a clicked lane. Let $A$ be unit nearest-neighbour hopping on the path, $X$ exchange the lanes, and $P_0$ project onto blank. The time-independent Hamiltonian is

$$
H=A\otimes I-2\pi\alpha F\otimes P_0+\pi G\otimes(I-X).
$$

The diagonal profiles $F,G$ are bumps on $[52,80]$ and $[100,140]$. Each is proportional to $[u(1-u)]^3$ in its own rescaled interval and zero outside, with site values summing to one. The initial blank packet has the same envelope shape on $[1,49]$, phase $e^{-i\pi x/2}$ and unit norm. The carrier has nominal speed two from the dispersion $2\cos p$. At that speed the first bump gives a nominal blank phase $\pi\alpha$, and the second acts approximately as a swap. The calculation uses the full finite matrix.

At each time the click probability sums over **all positions** in the clicked lane. The first-pass and return samples correspond to nominal packet centre 180 on opposite legs. The final sample corresponds to centre 25 on the way home. These are separate predictions from undisturbed evolution. Measuring after every crossing would change the experiment.

## How long is long enough?

At $L=512$ the table gives the continuous mean from launch to $T=mL$. A nominal round trip takes $L$ units of time.

| Nominal trips | No tag | $\pi/2$ tag |
|---|---:|---:|
| 1 | 0.768130 | 0.768130 |
| 10 | 0.752769 | 0.767919 |
| 100 | 0.598430 | 0.765715 |
| 1,000 | 0.503013 | 0.765258 |
| 100,000 | 0.499973 | 0.765238 |
| Infinite-time mean | 0.500000 | 0.765238 |

For $L=256,512,1024$ the tagged infinite-time means are 0.5308812, 0.7652380 and 0.8824784. Each is within 0.0004 of $1-120/L$, the fraction of a constant-speed trip to the right of the switch centre. That comparison is a numerical finding for three boxes. It supplies no general asymptotic error bound.

For distinct energies let $c_i$ be the initial amplitudes in the energy basis, $O$ the click projection in that basis, $f_{ij}=\bar c_i c_j O_{ij}$ and $\Delta_{ij}=E_j-E_i>0$ for $`i<j`$. Integrating each oscillation gives

```math
\bar p_T=\underbrace{\sum_i |c_i|^2 O_{ii}}_{\bar p_\infty}
 +2\mathrm{Re}\,\sum_{i<j} f_{ij}
 e^{-i\Delta_{ij}T/2}\frac{\sin(\Delta_{ij}T/2)}{\Delta_{ij}T/2}.
```

The absolute error relative to the infinite-time mean is at most $C/T$ with $`C=4\sum_{i<j}|f_{ij}|/\Delta_{ij}`$. The computed $C/L$ is 32.0981 without the tag and 0.2305 with it. Small energy gaps can keep interference visible for many trips. This bound concerns time averages. It says nothing about settling at a fixed instantaneous probability.

## Why the untagged answer is exactly one half

For $\alpha=0$ the Hamiltonian commutes with lane exchange. At a simple energy the eigenvector must be even or odd under that exchange. Either way it carries half its norm squared in each lane. The diagonal average is therefore exactly one half for every normalized launch. If opposite exchange sectors share an energy, their cross terms can survive averaging, as in the [mirror calculation](../Mirror/README.md). The tag breaks the exchange symmetry.

**One can check simplicity without relying on floating-point gaps.** In the ideal matrix replace $\pi$ by a variable $z$. All entries are polynomials in $z$ with rational coefficients for either tag. At $z=0$ every spatial mode $v$ of the path occurs twice, once per lane. The path eigenvalues $2\cos(k\pi/L)$ for $`1\le k<L`$ are distinct. On each doublet the coefficient of $z$ compresses to

$$
-2\alpha\langle v,Fv\rangle P_0+\langle v,Gv\rangle(I-X).
$$

Its off-diagonal entry is nonzero because $G$ is positive on consecutive sites and a path eigenvector cannot vanish on two consecutive sites. Thus the two slopes differ. To see why this suffices, suppose repeated energies persisted along a sequence of nonzero $z$ approaching zero. Pass to convergent subsequences of two orthonormal eigenvectors. Both limits lie in the same doublet. Project the eigenvalue equations onto it and divide by $z$. The common energy shift divided by $z$ stays bounded since the projected vectors have norms tending to one. Its limit along a subsequence would give the compression two orthogonal eigenvectors with the same slope, a contradiction.

The discriminant of the characteristic polynomial is therefore a nonzero rational polynomial in $z$. It cannot vanish at $\pi$ by [Lindemann’s transcendence theorem](https://doi.org/10.1007/BF01446522). This written argument covers both tags in the exact lattice. It supplies no lower bound on the numerical gaps.

## What the clock costs

A longer trip uses a larger state space of $2(L-1)$ dimensions, a prepared travelling packet, reflecting walls and calibrated couplings. Launch and the choice of inspection time are supplied externally. The uniform time average describes one random inspection across repeated preparations. A large click fraction does not give a permanent memory of the first event.

This two-lane simulation has a different Hamiltonian from the continuum carrier and lacks its source, multi-answer detector and radiation clock. It tests the distinction between timed readings and time averages. It cannot validate the continuum error estimates or establish a physical clock for the universe.

Run `python -B chain.py` with NumPy and SciPy. A replay with NumPy 2.3.5 and SciPy 1.16.3 reproduced [the saved output](../../../../papers/records-2026-12-25/Inside-R127/Bench/chain.txt). The program checks residuals, gaps, normalization and transit probabilities, then integrates the spectral terms for $L=512$. The printed decimals are floating-point results.
