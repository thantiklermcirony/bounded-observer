# Four spectra, one fixed bias and a return bit

**Daniel John Murray · Bounded Observer R418 · 30 December 2026 · Written calculation and proposed test**

[Guide](README.md) · [R417 echo](../Draft-R417/Echo.md) · [Calculation](settings.py) · [Output](settings.txt)

Four different six-level spectra give exactly the same ordinary return curve. The R417 echo separates two shapes while leaving each reflection unresolved. Here a fixed signed interaction separates **all four**. One version works even when the observer never learns the individual waiting times.

## 1. What the experimenter must be able to do

Use the four fixed hypotheses $A=(0,1,4,10,12,17)$, $B=(0,1,8,11,13,17)$ and the level-wise reflections $17-B,17-A$. Use $\hbar=1$ and the same calibrated frequency unit throughout. Prepare the normalized all-ones vector $\psi$ on these six labels and put $P=|\psi\rangle\langle\psi|$. Hold the same Hamiltonian throughout a trial,
$$
 H_g=\mathrm{diag}(E)+gP,\qquad
 p_g(t)=|\langle\psi,e^{-itH_g}\psi\rangle|^2.
$$
Read the binary effect $P$ once. Each trial uses a fresh preparation. There is no operation at the midpoint. In this basis the extra term adds $g/6$ to every matrix entry. This is a coherent coupling. Shifting every level equally would have no effect.

Reflection sends $p_g(t)$ to $p_{-g}(t)$ because the reflected Hamiltonian equals $17I-H_{-g}$ up to relabelling. The sign of the applied bias therefore matters. If it is unknown, or randomized symmetrically and forgotten, reflection ambiguity can return. Preparing and testing $P$, realizing the coupling and arranging the stop are supplied capabilities. The coupling generally fails to commute with the original diagonal energy. This calculation assumes evolution under the modified Hamiltonian. It does not provide a cost-free switch or a construction of a clock from closed finite dynamics.

## 2. Two choices to register before collecting returns

For each protocol choose one column below. The entries enclose the **conditional return probability per fresh trial**, inclusive of the additional error allowances specified below. For randomized waits the probability averages over the unrecorded stop within that trial.

| Candidate | Broad random stop, $g=7$ | Short window, $g=9$ |
|---|---:|---:|
| $A$ | 0.338–0.353 | 0.140–0.271 |
| $B$ | 0.394–0.409 | 0.451–0.514 |
| $17-B$ | 0.442–0.457 | 0.676–0.711 |
| $17-A$ | 0.511–0.526 | 0.874–0.982 |

**Broad random stop.** Use either a uniform wait on any interval $[s,s+T]$ with $s\ge0$, $T\ge40$, or an exponential wait from preparation with any rate $0<\gamma\le1/2$. A mixture of these laws also works. The actual constant bias may differ from seven by up to $0.005$. Allow another $0.0005$ absolute error in the averaged return probability. Choose the bias and stopping law before the draw. The delay must be sampled afresh without monitoring the evolving state. An exponential law is a model of an independent random trigger. A single unknown delay reused across trials gives no such guarantee.

**Short window.** Stop anywhere in $[2.31,2.40]$, for instance at $3\pi/4$. At nominal $g=9$ the certified ideal bands are $[.150,.261]$, $[.461,.504]$, $[.686,.701]$, $[.884,.972]$. Allow an additional total probability error of $0.01$ including bias, preparation and readout. A constant bias error $\delta g$ alone costs at most $|t\delta g|/2$. Subtract $\delta g I/2$ as a global phase, bound the propagator difference by integrating the generator difference, and use pure-state trace distance. Thus $|\delta g|\le0.008$ fits this budget if everything else is ideal.

**Decision rule.** Count the returns. Start in the first row and move down one row for each cutoff reached or exceeded.

| Protocol | Trials | Cutoffs | Worst conditional-on-hypothesis error |
|---|---:|---|---:|
| Broad stop | 6,000 | 2,250 · 2,550 · 2,910 | < 0.74% |
| Short window | 220 | 79 · 132 · 177 | < 0.87% |

The [script](settings.py) sums binomial tails using integers at the adverse endpoints of each probability band. Add the two error tails for an interior row. These bounds hold if the stated probability constraint holds conditional on every prior record history. A new independent uniform draw per trial can couple the return bit between the two endpoint Bernoulli bits. Marginal constraints alone do not justify this argument. These thresholds assume one of the four specific candidates. They neither test arbitrary spectra nor estimate how well a real apparatus meets the calibration assumptions.

## 3. Why a broad wait still separates

Write $\lambda_i$ for the eigenvalues of $H_g$, $w_i=|\langle i|\psi\rangle|^2$ for their weights in its eigenbasis, and $\omega_{ij}=\lambda_i-\lambda_j$. The spectral expansion gives
$$
 p_g(t)=F+\sum_{i\ne j}w_iw_j\cos(\omega_{ij}t),\qquad
 F=\sum_i w_i^2.
$$
Thus the long uniform mean $F$ depends on how the **biased** eigenvectors overlap the prepared state. Define
$$
 D=\sum_{i\ne j}\frac{w_iw_j}{\omega_{ij}^2},\qquad
 S=\sum_{i\ne j}\frac{w_iw_j}{|\omega_{ij}|}.
$$

| At $g=7$ | $F$ | $D$ | Uniform $[0,40]$ | Exponential rate $1/2$ |
|---|---:|---:|---:|---:|
| $A$ | .34559502 | .01504501 | .34506206 | .34929828 |
| $B$ | .40189566 | .01467294 | .40217756 | .40550611 |
| $17-B$ | .44948992 | .00965159 | .45028491 | .45186831 |
| $17-A$ | .51818624 | .00783985 | .51776807 | .52012021 |

Uniform averaging leaves each oscillating term with magnitude at most $2/(T|\omega_{ij}|)$, regardless of start. The mean differs from $F$ by at most $2S/T$. Exponential averaging replaces each cosine by $\gamma^2/(\gamma^2+\omega_{ij}^2)$, giving an error at most $\gamma^2D$. At seven the exact checks give $D<.016$ and $S\le\sqrt{(1-F)D}<.1$ by Cauchy–Schwarz.

**Bias tolerance over arbitrarily long waits.** The secular equation
$$
 1+\frac g6\sum_a(E_a-\lambda)^{-1}=0
$$
follows by solving the eigenvector equation entry by entry. A root lies in each successive gap and one above the top level for positive $g$. The left side increases strictly between poles. Rational bisection at $g=7$ certifies all spacings greater than $1.1$. Throughout $|g-7|\le.005$ they remain above one, since differentiating the normalized eigenvalue equation gives $\lambda_i'=w_i\in[0,1]$.

Differentiating its off-diagonal components in the instantaneous eigenbasis gives
$$
 w_i'=2w_i\sum_{j\ne i}w_j/\omega_{ij}.
$$
All weights are positive since no eigenvector orthogonal to $\psi$ can be a bare eigenvector. Thus $|(\log w_i)'|\le2$ and $|(\log|\omega_{ij}|)'|\le1$. Each summand of $S,D$ grows by at most $e^{6(.005)}\le100/97$. Pairing opposite indices in $F'=2\sum_i w_iw_i'$ gives $|F'|\le2S$. Relative to the nominal $F$ the entire error is therefore at most

```math
 \frac{100}{97}\left[.2(.005)+\max\{.2/40,\ .016/4\}\right]+.0005 < .007 .
```

This argument controls the averaged experiment even when the individual phases can drift by many cycles.

## 4. Certificates from integer arithmetic

The two example columns on the right of the long-mean table use numerical roots and trigonometry for illustration. All decision bands are checked separately with rational bounds.

Set $K=6H_g$ and let $J=6P$ be the all-ones matrix. Compute $X_0=J$, $X_{k+1}=KX_k-X_kK$ and $`s_k=\|X_k\|_F^2/36`$. In the eigenbasis these are moments of $x=36\omega_{ij}^2$ with masses $w_iw_j$, including the mass at zero. The numerators use integers at both nominal settings.

**Broad stop.** There are at most fifteen distinct positive nodes. Solve $\sum_{k=1}^{15}c_k s_{j+k}=-s_j$ for $1\le j\le15$. The exact nonzero pivots in each case force fifteen positive nodes by the moment matrix rank bound. Then $q(x)=1+\sum c_k x^k$ vanishes on all of them by invertibility of the Vandermonde matrix on distinct positive nodes. Hence
$$
 F=1+\sum_{k=1}^{15}c_k s_k,\qquad
 D=36\left(c_1 F-\sum_{k=1}^{15}c_k s_{k-1}\right).
$$
The second identity follows by dividing $q(x)=0$ by $x$ on the positive nodes.

**Short window.** At $g=9$ the spectral width is at most $17+9=26$. On a grid of spacing $1/200$ from $2.31$ through $2.40$ evaluate
$$
 \sum_{k=0}^{120}(-1)^k s_k(t/6)^{2k}/(2k)! .
$$
The Taylor remainder through order 241 is bounded by $(26\cdot2.4)^{242}/242!<10^{-30}$. Between grid points, the absolute second derivative is bounded by $s_1/36=682/9$, twice the energy variance in the prepared state. The rank-one bias leaves this variance unchanged. Linear interpolation on a cell of width $h$ costs at most $(682/9)h^2/8$ by the second derivative remainder. Outward rounding yields the ideal bands in section 2.

These settings were selected by numerical exploration and then bounded as above. They are sufficient examples. No optimality, priority or laboratory validation is claimed.
