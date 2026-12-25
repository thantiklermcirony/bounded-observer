# How fast can a reliable record appear?

**Bounded Observer · R172 · Main result in finite quantum dynamics**

[Guide](README.md) · [Combined theorem](Arrival.lean) · [Explore the law](index.html) · [Local realization](Loop.md) · [Exact and numerical tests](chain.py) · [Results](chain.txt)

Suppose a closed device starts with a blank record. Certain changes must occur before its output can register completion. How much elapsed time does this cost? And if it works as fast as its energy range allows, how much of the motion can we reconstruct from that fact alone?

**Answer.** Under the assumptions below the shortest time fixes every active energy, its weight and the probability of reading completion at *every* time. If distance really counts transitions between distinguishable configurations, the distribution over all intermediate distances is fixed too. The internal graph and the physical law of the payload remain ambiguous. This distinction matters for any attempt to infer a world from its observers.

## 1. The input

Take finite-dimensional complex quantum mechanics with a time-independent Hermitian generator $H$, a unit launch vector $a$ and an orthogonal projector $Q$ for a specified successful record. Include the measuring apparatus to the extent that its dynamics is used. Compare undisturbed runs, each read once. We assume the Born rule. Set $U(t)=\exp(-itH/\hbar)$.

For a positive integer $d$ require

```math
 QH^k a=0\quad(0\le k<d),\qquad \|QU(T)a\|=1,\qquad T>0.
```

A sufficient reason for the first condition is that every path from the prepared configurations to the recorded configurations uses at least $d$ off-diagonal steps. Matrix multiplication then gives zero exactly. Interference can give additional zeros. The largest admissible $d$ is the order of the first nonzero amplitude term at time zero. It is independent of a common energy shift. No assignment of lengths, angles or ambient dimension enters. If a coupling writes directly to the target, the claimed large distance needs rechecking.

Let $W$ be the largest minus smallest eigenvalue with nonzero weight in $a$. A common shift in energy leaves this spread unchanged. Let $E_0$ denote the lowest such energy.

## 2. The theorem

$$
 \boxed{WT\ \ge\ \pi\hbar d.}
$$

Equality requires precisely the energies and total spectral weights

$$
 E_j=E_0+\frac{\pi\hbar}{T}j,\qquad
 p_j=2^{-d}\binom dj,\qquad j=0,\ldots,d.
$$

It also fixes a vector. Writing $b=U(T)a$, the following holds for every real $t$.

```math
 QU(t)a=e^{-iE_0(t-T)/\hbar}
 \left(\frac{1-e^{-i\pi t/T}}{2}\right)^d b,\qquad
 \boxed{P_{\rm done}(t)=\sin^{2d}\!\left(\frac{\pi t}{2T}\right)}.
```

Even a many-dimensional success space admits just the one output ray on this trajectory. Conditional on a successful reading, that ray is independent of read time. The device returns to the initial ray after $2T$. A permanent inscription would need further dynamics. A clock that stays in its target for an interval is excluded here.

### Proof of the speed limit

Use $X=(H-E_0 I)T/(\pi\hbar)$ with spectral coordinates $x_i$, weights $p_i>0$ on the active support and spectral projections $P_i$. Put $v_i=QP_i a$. Discard a common phase and let $b_0=e^{-i\pi X}a$. Success means $Qb_0=b_0$. For every polynomial $f$ of degree below $d$,

$$
 \sum_i f(x_i)v_i=0,\qquad
 \sum_i p_i e^{i\pi x_i} f(x_i)=0.
$$

The second equality follows by pairing the first with $b_0$, with the inner product linear in the second slot. This is the only place where we need the completed record to have unit probability.

Suppose all $x_i\le d$. Define

$$
 A_d(x)=\prod_{j=1}^{d-1}\frac{j-x}{j},\qquad R_d(x)=A_d(x)\sin(\pi x).
$$

The empty product is one. Both factors change sign at each interior integer. Thus $R_d$ is nonnegative on $[0,d]$ and positive except at integers. Its weighted sum vanishes by the imaginary part of the polynomial identity. Every active value lies on the integer grid.

No slot can be missing. Zero is occupied. If $`k\in\{1,\ldots,d\}`$ were absent, take the product of $j-x$ over all grid points other than zero and $k$. The real identity would reduce to the strictly positive contribution at zero. This proves both the lower bound and the full grid in the equality case. [Moment.lean](Moment.lean) checks the sign, grid, filled slots and speed implications.

### Proof of rigidity

The scalar polynomial $G(z)=\sum p_j z^j$ has a zero of multiplicity at least $d$ at $-1$. Indeed its lower derivatives there are the signed moment equations applied to falling factorials. Since $G(1)=1$ and its degree is $d$, it equals $((1+z)/2)^d$. This gives the weights after combining degeneracies.

The vector polynomial $V(z)=\sum z^j v_j$ has the same order of vanishing at $+1$, by the *unsummed vector constraint*. Consequently $V(z)=((1-z)/2)^d V(-1)$. This proves the vector and probability formulas without any reality assumption on the couplings. [Law.lean](Law.lean) checks that last step using the binomial expansion. [RecordLaw.optimum](RecordLaw.lean) combines it with the speed theorem, starting from the finite spectral data in §1–2. [Arrival.record](Arrival.lean) derives the pairing from orthogonality and a self-adjoint readout fixing the final state. See [the exact boundary of the formalization](Checks.md).

## 3. The entire path seen by this observer

The active subspace generated by $a,Ha,H^2a,\ldots$ has dimension $d+1$, even if the apparatus is enormous. On it $X$ is unitarily equivalent to

$$
 C_d=\sum_{\ell=1}^d (I-X_\ell)/2
$$

on the permutation-symmetric subspace of $d$ two-state systems. Here $X_\ell$ flips one bit. Launch all zeros. To prove equivalence, express the launch in the independent flip eigenbases. The $2^d$ strings have equal weights and collecting by energy gives exactly the binomial table. Match the normalized eigenprojections of the two launches energy by energy. This intertwines the generators and maps one launch to the other.

On normalized Hamming layers $k=0,\ldots,d$, the diagonal is $d/2$ and the coupling from $k-1$ to $k$ is $-\sqrt{k(d-k+1)}/2$. Count the $k$ downward and $d-k+1$ upward neighbors and normalize. With $u=\pi t/(2T)$, layer amplitudes apart from the common phase are

$$
 i^k\sqrt{\binom dk}\sin^k u\cos^{d-k}u.
$$

One proof multiplies the single-bit propagators. [Flight.lean](Flight.lean) independently solves the real amplitude equation after removing the displayed phase and square root. It checks existence, uniqueness and the endpoint on the forward half cycle.

**Which observer can see these layers?** Suppose a graph of orthogonal configuration blocks realizes the distance $d$ in §1. A nonzero off-diagonal block is an edge. The image of layer $k$ is a polynomial of degree $k$ in $H$ applied to the launch, by the tridiagonal recurrence with nonzero links. Running the recurrence backward gives the same layer from the final vector in $d-k$ steps. Its support therefore lies within distance $k$ from the source and $d-k$ from the target. The triangle inequality forces both distances to be exact. All occupied configurations lie on shortest paths. Extra states and off-path couplings are allowed if their amplitudes cancel.

Consequently an observer recording only distance from the prepared set sees

$$
 P(k,t)=\binom dk r^k(1-r)^{d-k},\qquad r=\sin^2 u .
$$

A growing mean distance $d r$ is compatible with reversible motion. The next half cycle reverses its trend. No entropy arrow follows. Where $`0<r<1`$, the Fisher information in this one coarse reading is $d(r')^2/[r(1-r)]=d\pi^2/T^2$. From the spectral weights this equals $`4\,\mathrm{Var}_a(H)/\hbar^2`$, the pure-state quantum Fisher information for time. A distance reading retains all this local timing sensitivity. It cannot distinguish the forward and return halves. Near any specified instant with nonzero sensitivity, an ordinary linear calibration is a first-order approximation. Extending that straight line around the cycle fails.

## 4. The cost of carrying a physically different signal

Suppose an entire input space can be loaded by one isometry $J$, with $QH^kJ=0$ below order $d$, and all inputs succeed at the same time. Now charge the width of the **union** of their supports. If that width saturates the bound, every normalized input must span the whole interval. The preceding proof fixes the same spectral table for every input. By polarization,

$$
 J^\dagger P_j J=p_j I,\qquad J^\dagger HJ=(E_0+W/2)I .
$$

The maps $P_jJ/\sqrt{p_j}$ are isometries into mutually orthogonal spaces. Together they identify the reachable subspace with a clock tensored with the input, with generator acting on the clock alone in that representation. This change of coordinates need not be local. A physical output can still be transformed. What is impossible at that total bandwidth is a nonconstant energy ledger **at launch**. At least $d+1$ orthogonal copies of the input dimension are required.

This resolves an apparent paradox in the [moving signal](Loop.md). Every free energy eigenstate runs at the clock optimum. A superposition can carry additional energy spread. Counting only the controller bandwidth and claiming equality for the full signal space would give a false answer. The [finite-error argument](Tolerance.md) gives a quantitative version.

## 5. A direct cross-check between architectures

* A six-link passage can be implemented by a [three-site loop](Loop.md) with a witness and return of its marker. An exchange registered anywhere else is excluded from success.
* Two [separate clocks](Separate.md) with two levels each, one edge bit and a root witness also give $d=6$ for joint success with both clocks home. More generally, a clock with $m$ levels needs $m-1$ steps to reach its contact, one to toggle and $m-1$ to return. The edge bits together with the witness require every toggle to be odd. No term in the generator performs two clock steps. The total distance is $n(2m-1)$ for $n$ sites. At common period $T$ the controller bandwidth is $n(2m-1)\pi\hbar/T$. On an energy eigeninput the commuting dressed signal generator contributes just a shift. Both constructions reach equality.
* A chain with seven states and six weighted links gives the same law. A hypercube with 64 vertices does too. Even complete measurement of the seven layer probabilities cannot tell those cases apart. Counting which *configuration* within a layer is occupied is a different experiment.

All four predict $P_{\rm done}(T/2)=1/64$ and $P_{\rm done}(0.9T)\simeq0.86186$. A final success frequency alone would miss this test. Failure at intermediate times calls at least one premise into question. Success alone cannot select a particular interaction, geometry or observer ontology.

## 6. Relation to previous work

The engineered spin path and hypercube are established examples of perfect transfer. [Christandl, Datta, Ekert and Landahl](https://arxiv.org/abs/quant-ph/0309131) give the physical transfer setting. [Kay](https://arxiv.org/abs/1609.01854) discusses a speed limit in terms of maximum coupling on a chain. [Song](https://arxiv.org/abs/2609.23633) optimizes polynomial Hamiltonians for prescribed strongly cospectral pairs at fixed spectral width. [Bausch and Crosson](https://arxiv.org/abs/1609.08571) study weighted and branching circuit clocks. These results motivate comparisons with the particular construction.

The statement here uses a launch, a completion subspace and vanishing lower transition moments. Neither a real graph nor a prescribed final vector, mirror symmetry, graph-polynomial degree bound or tridiagonal Hamiltonian is an input. The proof is included so the reader can check the precise overlap with prior work. Priority is unassessed. This is a conditional restriction within quantum mechanics. It does not derive quantum mechanics from finite observation.
