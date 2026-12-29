# A finite clock reading changes the selected Hamiltonian

**Daniel John Murray · R392 · Written theorem**

[Local rates](Network.md) · [Bandwidth](Range.md) · [Checks](ticks.py) · [Output](ticks.txt)

The rate-only minimum fails a natural test of usefulness. Ask instead for something a reader can actually observe. After a time $t$ each clock must turn the first question into the second and the second into the negative of the first, with certainty. How much initial excess free energy is needed for **all** these readings?

The answer depends dramatically on which delays the observer can use. One exact sampling grid permits arbitrarily many such readings with at most **four energy levels** and bounded initial cost. Resolving the rotations between ticks changes the conclusion. We explicitly charge initial calibration of the system, leaving the supply of measurement operations, timing and record space separate. Code and text refer to finite $n$ throughout.

## 1. Conditions and result

Use the binary pairs and costs of [Network](Network.md). In addition require a stationary faithful calibration $[\rho,H]=0$, as obtained on the recurrent support under [the history conditions](History.md) with dense waits. Here this stationarity is an input even if measurements of the response are only made at whole ticks. Require
$$
K_{X_i Z_i}(t)=1,\qquad K_{Z_i X_i}(t)=-1
$$
for each of $n\ge1$ pairs. Reversals of convention can be absorbed into the labels. No anticommutation, spectrum, coupling graph or dimension is prescribed. Write $\omega=\pi/(2t)$ and $b=\beta\omega$. For $r=0,1,2,3$ put
$$
p_r=2^{-n}\sum_{0\le k\le n:\ k\equiv r\pmod 4}\binom nk .
$$

For a cut $`c\in\{0,1,2,3\}`$ put $j_c(r)=(r-c)\bmod 4$ in $`\{0,1,2,3\}`$. The exact minimum is
$$
\boxed{\displaystyle
 C_n=\min_c\left[\log\sum_r p_r e^{-b j_c(r)}
     + b\sum_r p_r j_c(r)\right].}
$$

Every minimizer has genuine Pauli pairs on its support. One realization uses a tracial state and an energy $\omega j_c(k\bmod4)$ for a joint third-axis word containing $k$ negative signs. This fits in range $3\omega$ independently of $n$. All integer-tick Heisenberg actions on the visible algebra are exactly those of the independent Hamiltonian $-\omega\sum_iY_i/2$. Energies separated by $4\omega$ have the same phase on the grid.

## 2. Why the possible phases are restricted

Let $U=e^{-itH}$. Faithfulness and the two saturations imply operator equalities
$U^\dagger Z_i U=X_i$ and $U^\dagger X_i U=-Z_i$
by expanding the squared difference. The central Hermitian contractions $`D_i=\{X_i,Z_i\}/2`$ commute with all signs and with one another. They commute with $\rho$, and $U$ reverses all their signs together. We can work inside each eigenspace of $\rho$ because the signs and evolution commute with it.

On the joint zero space of the $D_i$ the algebra splits into Pauli factors as in [Network](Network.md). The tick equals the independent product rotation times an arbitrary spectator unitary by the commutant. For each spectator eigenphase, the four possible tick phases are a common phase times $(-\mathrm i)^r$ with multiplicity fractions $p_r$.

For any other simultaneous eigenvalues $d\ne0$, the two joint spaces $d,-d$ are exchanged by $U$. On the sum, the operator which is $+1$ on the first and $-1$ on the other anticommutes with $U$, so opposite phases have equal multiplicity. Also $U^2$ anticommutes with $X_1$, so the two opposite squared phases have equal multiplicity. Therefore every orbit of four quarter-separated phases has **uniform** multiplicities in this part.

These are counts of eigenvalues at fixed population. The logarithm $H$ might mix states with equal tick phase. One can nevertheless partition a simultaneous energy and population eigenbasis by these counts, assigning energies of a repeated phase arbitrarily among the required slots. No assumption about the eigenvectors of a particular logarithm is needed.

## 3. Which representatives of each phase cost least?

Inside a group with equal populations, write $z$ for the dimensionless energy of a uniformly drawn basis vector. The cost relative to the conditional Gibbs state is
$$
\log \mathbb E e^{-z}+\mathbb E z
=\min_a \mathbb E\left[e^{-(z-a)}+z-a-1\right].
$$
The minimum in $a$ is found by differentiating. At fixed $a$ each phase can choose its best representative independently among shifts by $4b$. For $f(x)=e^{-x}+x-1$ the difference $f(x+4b)-f(x)$ is strictly increasing and crosses zero exactly once. Thus a minimizing representative for every phase can be chosen in a **single interval of length $4b$**, with either endpoint allowed on a tie. All four phases fit in four consecutive slots. This proves the minimum over cuts for each group, allowing missing phases and split degeneracies. For the complete state the classical relative entropy chain rule adds a nonnegative mismatch between the group masses of calibration and equilibrium.

For uniform phase fractions the answer is
$C_{\rm four}=\log\cosh(b/2)+\log\cosh b$,
independent of cut, as in the [commuting quartet](Selection.md). The four cyclic permutations of $p$ average to uniform. The cost is concave in the probability vector by concavity of the logarithm. The comparison is strict on averaging these four permutations. Indeed the first discrete Fourier coefficient of $p$ is $((1+\mathrm i)/2)^n\ne0$, and the four entries $e^{-b j}$ have nonzero first Fourier coefficient too. The four partition sums cannot all be equal. Hence

```math
C_n<C_{\rm four}.
```

Any nonzero $D_i$ would put positive calibration mass in groups of strictly larger cost. Equality forces every $D_i=0$. The explicit single-group realization in section 1 attains the bound, so a preferred phase cut does select a genuinely incompatible algebra. This proves the theorem. It does not claim a unique logarithm on degenerate subspaces.

## 4. What a better time resolution uncovers

As $n$ grows, the four fractions approach $1/4$ by the discrete Fourier formula. Hence $C_n\to C_{\rm four}$. For the explicit minimizing construction, flipping one site changes $k$ by one. Condition on $k'$ negative signs on the other $n-1$ sites. The energy gap for the flip is either $\omega$ or $-3\omega$ depending on whether the cut is crossed. If
$p_{\rm wrap}=\Pr(k'\equiv c-1\bmod 4)$
under the tracial state, then

$$
A_i(s)=(1-p_{\rm wrap})\sin(\omega s)-p_{\rm wrap}\sin(3\omega s).
$$

At one tick $A_i=1$. At half a tick the response approaches $\sqrt2/4$ as $n$ grows, since $p_{\rm wrap}\to1/4$. Independent clocks would give $\sqrt2/2$. At any fixed time the limiting response in this family is $\sin^3(\omega s)$. These intermediate predictions concern the stated realization. The one-grid data do not fix the trajectories between ticks.

**A second incommensurate delay.** Keep the perfect quarter turn. At $s$ with $s/t$ irrational also require the full pair of local response columns of the independent rotation, including both autocorrelations and both cross correlations. In the stationary state the first tick makes $`\mathrm{Tr}\,\rho X_i Z_i=0`$ by sign reversal and cyclicity. Thus $X_i,Z_i$ are orthonormal. Saturation of each column norm gives the operator rotation by angle $\omega s$ at that delay. The two rotations generate the correct operators at every integer combination of the delays, including negative ones by inversion. Density and continuity give the full continuous rotation. Differentiating the involution identity forces anticommutation. The common Hamiltonian then differs from $-\omega\sum_iY_i/2$ only by a spectator, by commutation with every local sign.

The least calibration cost under this stronger requirement is **$n\log\cosh(b/2)$**, attained with a thermal spectator. Thus the amount of spectral and thermal structure that can hide behind perfect clocks depends on the times at which the observer can challenge them. Irrationality and exact equalities are mathematical conditions. Finite-precision data without a frequency bound cannot certify unlimited time resolution. The [bounded-window method](../Draft-R391/Window.md) gives another route with population averages.

The example leaves a central physical question. A choice of calibration objective and an exact observation schedule can determine an algebra and still allow a dynamics that changes when additional measurements are demanded. A fundamental law has to explain which observations are possible and why its predictions remain consistent when the instruments improve.

[Requiring the rate and the tick together](Both.md) gives a sharp limiting price and removes free-wait stationarity from the lower bound.
