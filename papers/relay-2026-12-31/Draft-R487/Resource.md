# Who supplies the difference that makes time visible?

**Daniel John Murray · Bounded Observer · R487 · 31 December 2026**

[Clock theorem](Main.md) · [Simulation](resource.py) · [Output](resource.txt) · [Lean components](Resource.lean) · [Earlier energy ladder](../Draft-R486/Energy.md)

An observer cannot infer a clock here by simply letting everything run together. Even freezing the two signals while the device runs leaves a restriction. In a finite device whose visits conserve the same additive energy that drives the delay, **perfect return at zero delay rules out every nonzero clock signal in this protocol**. This identifies a resource the experiment must account for before we can use it as a model of an observer inside the system.

## Two schedules

Keep the singlet, tracial register and identical visits of [the main theorem](Main.md). Add a register energy $H$, an identical carrier energy $G$ for each signal and $[R,G\otimes I+I\otimes H]=0$. Put $V=e^{-i\tau H/\hbar}$.

**Let everything run together.** During the gap apply $U^n\otimes U^n\otimes V^n$ with $U=e^{-i\tau G/\hbar}$. The gap commutes with both visits by conservation. It preserves the singlet projector because $U\otimes U$ acts by its determinant on the antisymmetric line. Move the gap past the last visit and the measurement. Then $p_n=p_0$ even for imperfect zero-delay returns. This statement needs no tracial start.

**Hold the carriers fixed.** Apply only $V^n$ during the gap. For a degenerate carrier energy the same commutation argument applies. Otherwise take carrier energies $0,g$ with $g>0$ after a common shift. Let $m$ be the maximum number of successive levels in a chain of register energies spaced by $g$, ignoring multiplicity. For every gap,

```math
\big|\sqrt{p_n}-\sqrt{p_0}\big|^4
 \le 16\sin^4(ng\tau/(2\hbar))\, (m-1)^2 p_0.
```

In particular $m\le h$. Exact zero at the start forces silence at every gap. For a fixed nonzero change of the square root, the minimum zero-delay error falls no faster than inverse square in the ladder length. No assertion about general clock accuracy follows without these controls and energy assumptions.

## How the cost arises

Write $R=\sum_{ab}|a\rangle\langle b|\otimes A_{ab}$ in the energy basis and abbreviate its four blocks by $A_i$. Throughout this section norms of matrices are unnormalized Hilbert–Schmidt norms. Unitarity gives $\sum_i A_i^\dagger A_i=\sum_i A_i A_i^\dagger=2I$. The squared norms of the two off-diagonal blocks agree by the row and column equations. Call either squared norm divided by $h$ the flip probability $q$.

Let $S=I-2J$ exchange the carriers and $W=R_2R_1$. The two off-diagonal blocks of $W$ across the split by $J$ have equal squared norm $hp_0$, by unitarity. Therefore

```math
8hp_0=\|[S,W]\|^2=\|R_1R_2-R_2R_1\|^2
=\sum_{ij}\|[A_i,A_j]\|^2
=\sum_{ij}\|[A_i,A_j^\dagger]\|^2 .
```

For the last equality, expansion on each side gives two square terms summing to $8h$ by the two unitarity identities. The cross sums agree by cyclically moving the last block of $\mathrm{Tr}(A_j^\dagger A_i^\dagger A_j A_i)$ to the front and swapping the summed indices. In particular the two self-commutators of the off-diagonal blocks are both paid for by the observed error.

Give each resonant chain its own centered integer-spaced index operator $N$, starting at minus half its length in steps. Then $`\|N\|^2\le h(m-1)^2/4`$. Conservation makes each flip block $A$ raise or lower that index by one. Thus

```math
hq=|\mathrm{Tr}(A^\dagger[N,A])|
=|\mathrm{Tr}(N[A,A^\dagger])|\le \|N\|\ \|[A,A^\dagger]\|.
```

Square and add for the two flips to obtain $q^2\le(m-1)^2p_0$. Alternatively the same argument using $(H-\mathrm{Tr}(H)I/h)/g$ gives $q^2\le4(\sigma_H/g)^2p_0$ in terms of the tracial energy variance.

Move the hidden delay to the right of the first visit. The tracial input absorbs it. Conjugation leaves the two diagonal blocks unchanged and multiplies the two flip blocks by opposite phases of magnitude-one exponentials with angle $ng\tau/\hbar$. The reverse triangle inequality on the escaping amplitudes now gives

```math
\big|\sqrt{p_n}-\sqrt{p_0}\big|\le
\frac{\|[(I\otimes V^n)R(I\otimes V^{-n})-R]_1 J\|}{\sqrt h}
=2|\sin(ng\tau/(2\hbar))|\sqrt q .
```

Here the subscript inserts the bracket in the first carrier slot. The singlet's single-carrier marginal is $I/2$. Combining the two inequalities proves the cost.

## The exponent is attainable

Take $h\ge2$ equally spaced levels, and rotate the resonant pair $|0,j\rangle,|1,j-1\rangle$ through angle $\beta_j$ for $`1\le j<h`$. Keep the endpoints fixed, setting $\beta_0=\beta_h=0$. If the interior angles are all $\pi/2$, direct substitution yields
$$
p_n=(1-2/h)\sin^2(ng\tau/\hbar)+3/(2h).
$$
Interior starts give two opposite phases. Each endpoint has singlet survival $1/4$. At $g\tau/\hbar=\pi/8$ the curve tends to the ideal four-tick one. No finite member has perfect zero delay.

To get the inverse-square rate for **fixed nonzero contrast**, taper the angles by taking $\beta_j=(\pi/2)\min(1,4j/h,4-4j/h)$. Adjacent angles differ by at most $2\pi/h$. The blocks are two diagonal cosines and two signed weighted shifts. Commutators of a diagonal and a shift have entries bounded by $2\pi/h$ from adjacent differences. The opposite shifts give differences of squared sines bounded by $4\pi/h$, including endpoints. Each commutator has at most $h$ entries. The preceding identity gives $p_0\le32\pi^2/h^2$. Again set $g\tau/\hbar=\pi/8$. At four ticks at least $h/2-2$ starts have both neighboring angles equal to $\pi/2$ and escape with certainty. Hence $p_4\ge1/2-2/h$. The taper proves the exponent for contrast bounded away from zero. It gives no claim about the optimal constant or convergence to unit contrast at that rate.

The [direct simulations](resource.txt) include 64 randomly chosen energy-preserving visits, 16 ladders with fixed interior angle and five tapered ladders. For the last of these, with 128 levels, $p_0$ is about 0.000602 and $p_4$ about 0.813.

## Implication for the programme

The inferred tick tells us that, **if** it is generated for time $\tau$ by a time-independent energy, its eigenenergies can be paired at differences $\pm\hbar\theta/\tau$ modulo $2\pi\hbar/\tau$. The minimum possible energy range is at least $\hbar\theta/\tau$, attained for a single two-level tick with unrestricted visits. Whole phase turns remain invisible. The exact protocol placing that clock inside a fully conserving, tracial, finite apparatus runs into the obstruction above.

The energy question belongs alongside [Ozawa's conservation-law limits on measurements](https://arxiv.org/abs/quant-ph/0112154) and [resource bounds on implementing a unitary](https://arxiv.org/abs/1906.04076). Our error is the singlet escape at zero wait. The calculation does not identify it with the errors used in those papers. Additional storage dynamics, a prepared reference, a work source or a different measurement can change the assumptions. The next physical question is which of these the observer can build and reuse while keeping the record of its use.
