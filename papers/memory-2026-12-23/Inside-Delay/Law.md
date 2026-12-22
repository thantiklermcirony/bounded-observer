# Finding a generator from inside

**Daniel John Murray · Bounded Observer · 23 December 2026**

[Overview](README.md) · [Three-qubit test](Trial.md) · [Three-level application](Source.md) · [Lean guide](Checks.md)

## The claim and the inputs

Take a finite laboratory and a finite hidden system, a fixed Hermitian generator $K$ on both, and a candidate Hermitian $H$ in the lab algebra $\mathcal A=M_d(\mathbb C)\otimes I$. Set $\hbar=1$. Each trial starts with the same $\rho_0=I_d/d\otimes\sigma$. This can be achieved by averaging a complete set of local randomizing unitaries, provided the hidden marginal is repeatable. Its support $S$ is nonzero and invariant under every laboratory operation. A pure hidden state is allowed.

Two ideal experiments below have the same exact zero criterion. On the joint sector reachable from $S$ by free motion and laboratory operations, the restriction of $K-H$ commutes with all laboratory matrices. Equivalently, on that sector $K=H\otimes I+I\otimes D$ with the understood embedding of the lab operator. This follows by applying the diagonal matrix units and then the off-diagonal units to the invariant sector and the commuting operator. The sector must be a full lab factor times a hidden subspace. Thus local interventions evolve as if the lab ran autonomously. Adding a scalar to $H$ changes no comparison.

The criterion concerns exact averages. An arbitrarily small average error can hide a very large error on a rare part of the initial state. No bound on a worst-case generator error follows here.

## A. Calibrated changes with unlabelled waits

Apply known lab fields $F_i$ whose differences generate $\mathcal A$ as a unital complex algebra. Put $K_i=K+F_i$, $Y_i=H+F_i$, $U_i(t)=e^{-itK_i}$. For each setting measure

```math
L_i=\tfrac12\mathbb E_t\|(U_i^\dagger Y_i U_i-Y_i)\sqrt{\rho_0}\|_{\rm HS}^2.
```

Expanding gives half the sum of the initial and final second moments of $Y_i$, minus the real two-time correlation. They may be obtained on separate preparations by linear expansion in a measured basis. The cross term is accessible by measuring the first observable spectrally at time zero, keeping its eigenvalue, then measuring the second after the wait. The initial density commutes with all first lab measurements. For a hidden system the final second moment cannot generally be replaced by the initial one.

Assume each timing distribution has support with a finite accumulation point. No duration label, known mean, or common distribution between settings is required. Within a setting the distribution must be the same for all terms of the reconstruction. If $L_i=0$, continuity gives zero on the support. Multiplying by $U_i$ and using finite-dimensional analyticity, the commutator vanishes on $S$ for all times. Taking derivatives at zero gives

$$
K_i^m Y_i v=Y_i K_i^m v\quad(v\in S,\ m=0,1,\ldots).
$$

The exponential series gives the converse. These moments are the interface to [FieldLaw.one](FieldLaw.lean).

Let $P_i$ be the span of $K_i^m S$. The moments imply $[K-H,Y_i]=0$ on $P_i$ by taking consecutive powers. On $B=\bigcap_i P_i$, subtraction gives commutation with every difference $F_i-F_j$. Work on the smaller space $`P=\{v:\mathcal A v\subseteq B\}`$, which contains $S$ and is lab-invariant. Multiplication and linearity now extend commutation to the whole lab on $P$. For $v\in P$, $(K-H)v=K_i v-Y_i v$ lies in every $P_i$. The same holds for every lab multiple of $v$. Commutation thus gives $(K-H)v\in P$ and $KP\subseteq P$. Minimality gives $P_i=P$ for every setting. Conversely this common sector implies all the moments.

**Finding an unknown $H$.** In the loss replace $Y_i$ by $J+aF_i$, with $J$ traceless Hermitian. The loss is a positive quadratic form in the coefficients and $a$. A null vector with $a\ne0$ gives $H=J/a$. A null vector with $a=0$ would force $[K_i,J]=0$ on $S$ for every $i$. Subtraction forces $J$ to commute with the generating differences on the full lab, so it is scalar and hence zero. Therefore a fit, if it exists, is unique after fixing the origin. For qubits three settings suffice in principle. Take zero, $\sum_j 2^j Z_j$ and $\sum_j X_j$. The first nonzero field has distinct diagonal entries. The second connects the binary strings by individual flips. Projection onto the endpoints of each edge and multiplication along paths give all matrix units.

The direction from a true autonomous lab to zero loss holds even at a single time. The converse can fail for a timing law concentrated at returns. A failure to find a null vector excludes the specified lab class under the calibration assumptions. It does not identify the cause by itself.

## B. A known random timer without applied fields

Use units in which an independent exponential timer has rate one, and rescale both generators accordingly. Write $B_K X=i[K,X]$, $X(t)=e^{itK}Xe^{-itK}$ and

```math
R X=\int_0^\infty e^{-t}X(t)\,dt=(I-B_K)^{-1}X.
```

In an energy basis the integral multiplies entry $j,k$ by $1/(1-i(E_j-E_k))$. [ClockLaw.lean](ClockLaw.lean) checks the improper integral and the inverse identity given separating spectral coordinates. Lean uses the skew generators $iK,iH$ and $iF_i$.

First allow one independent exponential delay from $\rho_0$. The averaged state $\rho$ has support $`P_0=\mathrm{span}\{K^m S\}`$. Indeed, a vector in the kernel has zero averaged squared overlap with the evolved support, hence zero overlap at every time by continuity. Derivatives and the exponential series give precisely $P_0^\perp$.

Choose Hermitian involutions $X$ generating the lab, for example individual Pauli probes. Set $Y=X-i[H,X]$. Test

```math
\delta_X=\mathrm{Tr}\,\rho(RY-X)^2
=1+\mathbb E_{s,t}\mathrm{Re}\,\mathrm{Tr}\,\rho Y(s)Y(t)
-2\mathbb E_t\mathrm{Re}\,\mathrm{Tr}\,\rho X Y(t).
```

Here $s,t$ are independent exponential waits from the same start after the first delay. Independence gives the square of the average. For the double term, read whichever timer rings first, then the other. The minimum has rate two and the remaining wait has rate one. For a first binary observable $P$ with projectors $(I\pm P)/2$, the signed state after a projective measurement is $(P\rho+\rho P)/2$, giving the real correlation for any later observable. Expand into binary observables and run each ordered term on separate trials. A multi-site parity measurement at the first time can require a coherent parity projection. Measuring and recording all individual signs can destroy extra coherence.

The test is zero exactly when $RY-X$ annihilates $P_0$. On the space of operators annihilating $P_0$, the map $I-B_K$ preserves that space because $P_0$ is $K$-invariant. Its inverse does too by finite dimensionality. Applying it in the forward direction gives

$$
(I-B_K)(RY-X)=i[K-H,X].
$$

Thus zero for every generating probe implies commutation there. The same invariant-core argument as in A, now inside $P_0$, gives lab stability of $P_0$ and commutation for all lab operators. The converse follows by reversal. [Agreement.one](Agreement.lean) links the moment criterion of A and the two correlation inputs of B under their explicit hypotheses. The operational timing, analytic continuation, spectral representation and readout identities are supplied or proved in prose.

## Controls and context

[Calculations](delay.txt) include nonstationary hidden states, an inaccessible sector, a rare rapidly evolving component and a false signal from an incorrectly specified timer. A four-spin pair of stationary sources also agrees on every proper marginal while differing in parity. Local agreement alone cannot supply the independence needed by [the contact model](Source.md).

The design is related to energy-conservation methods in [Li, Zou and Hsieh](https://arxiv.org/abs/1912.09492), the use of control fields in [Evans and colleagues](https://arxiv.org/abs/1912.07636), and [Hamiltonian property testing](https://arxiv.org/abs/2403.02968). The results here address a specified finite lab, two observation protocols and a reachable support. They do not derive finite quantum dynamics from boundedness.
