[All studies](../../ORDER.md) · [Original source](../../collection/Physical-Reader/Joint.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What can one run put on the record?

[Guide](README.md) · [Two windows](../Quantum-Slice/Compact.md) · [Derivation of the sky test](../Quantum-Slice/Relative.md) · [Calculation](../../collection/Physical-Reader/joint.py) · [Output](../../collection/Physical-Reader/joint.txt)

Suppose a reader must return **both** numbers from the compact clock comparison, even on a run when the first measurement changes the field. Require each output to have the correct mean for every input field state. Under this calibration the smallest possible common variance doubles relative to the intrinsic two-window uncertainty bound. For two complete systems the conditional width limit rises from **94.74 to 112.67 micrometres**.

Three results have different scopes. The bound applies to any such joint reader. A pair of ideal pointers attains it at finite preparation energy in flat space. That construction assumes access to collective observables across a ball. For smooth windows a [second construction](Receiver.md) implements collection by local interactions.

## 1. The target and the cost of making two records

Use one canonically normalized residual field from [the relative comparison](../Quantum-Slice/Relative.md). Let $X,Y$ be the two **free** averages of the field rescaled by the scale factor $A$. Each uses the same ball of radius $`R=\sqrt5\,\ell`$ and a uniform conformal time window, respectively $[0,R/2]$ and $[R,3R/2]$, in units $c=1$. Before any slope calibration,
$$
[X,Y]=i\hbar C,\qquad C>0,\qquad
x=X/\sqrt{\hbar C},\quad y=Y/\sqrt{\hbar C}.
$$
Thus $[x,y]=i$. Asking about the second **free** average fixes which signal the instrument must estimate in the presence of backreaction.

Start the apparatus independently of the signal. Let $V$ insert its fixed initial state and evolve the joint system, including any storage or processing. A mixed apparatus can be purified. Two final, mutually commuting pointer observables $M_1,M_2$ have unit calibration if
$$
V^\dagger M_1V=x,\qquad V^\dagger M_2V=y.
$$
These are first-moment identities on the input space. Use finite second moments and the canonical commutator as a quadratic form on a common domain. The outputs are scored by their **total** spread around the input means. Scoring the difference between a pointer and an input operator gives a different quantity.

For a unit vector $\psi$ set $d_j=(1-VV^\dagger)M_j V\psi$. The projection onto the range of $V$ gives

```math
\mathrm{Var}\,M_1=\mathrm{Var}\,x+\|d_1\|^2,\qquad
\mathrm{Var}\,M_2=\mathrm{Var}\,y+\|d_2\|^2 .
```

The imaginary part of $\langle M_1 V\psi,M_2 V\psi\rangle$ vanishes. The components in the range of $V$ contribute $1/2$, so $`\mathrm{Im}\,\langle d_1,d_2\rangle=-1/2`$. Hence $`\|d_1\|\|d_2\|\ge1/2`$. Purifying the input with an untouched reference extends this argument to mixed states. Together with $`\Delta x\,\Delta y\ge1/2`$ this gives

```math
\Delta M_1\,\Delta M_2 \ \ge\ \Delta x\,\Delta y+\|d_1\|\|d_2\|\ \ge\ 1,
\qquad
\boxed{\max_j\mathrm{Var}(\sqrt{\hbar C}\,M_j)\ge\hbar C}.
```

This is the [Arthurs–Goodman joint measurement bound, reviewed by Ozawa](https://arxiv.org/pdf/quant-ph/0510083#page=4). The proof shows where the two halves come from. It assumes no Gaussian state and allows correlated pointer errors, sequential measurements and feedback that preserve the first-moment identities. An apparatus reporting zero on every run would be quiet on a zero-mean input and fail that calibration.

## 2. What changes in the distance test

[The compact commutator](../Quantum-Slice/Compact.md) gives $C\ell^2/2\ge\nu_{\rm ball}=0.0070929887\ldots$ under the same short-interval curvature allowance. To convert either normalized field record to a pairwise clock difference multiply by $\sqrt{t_i^{-2}+t_j^{-2}}$ and divide by that window's average of $A^{-2}$. The divisor is at most one for $A\ge1$. For a rod use $\sqrt{b_i^{-2}+b_j^{-2}}$ with no divisor. Here $t_i,b_i$ are today's positive clock slopes and rod gradients.

Require both recorded differences for every coordinate to have standard deviations at most $\eta_T\ell$ for time and $\eta_R\ell$ per axis for space. For two reference systems this implies
$$
\eta_T^2\ell^4\ge 2\hbar\nu_{\rm ball}(t_1^{-2}+t_2^{-2}),\qquad
\eta_R^2\ell^4\ge 2\hbar\nu_{\rm ball}(b_1^{-2}+b_2^{-2}).
$$
Using $(t_1^2+t_2^2)(t_1^{-2}+t_2^{-2})\ge4$ and its rod counterpart in the [expansion inequality](../Quantum-Slice/Resolution.md) gives

```math
\ell^4\ge 4\,(\ell_P r_d)^2\,
\frac{4\pi(2\nu_{\rm ball})}{3D_{ij}}
\left(\frac{\Delta_6}{\eta_T^2}+\frac{3\Delta_2}{\eta_R^2}\right).
```

Now $i,j$ label redshift bins, $D_{ij}$ is the increase in $(H r_d)^2$ and $\Delta_p$ the increase in $(1+z)^p$. For a common error $\sigma=\eta\ell$ this raises the product floor on $\ell\sigma$ by $\sqrt2$, and the width floor at fixed $\eta$ by $2^{1/4}$.

| Two complete frames, $r_d=147$ Mpc | Width at $\eta=1$ | Ball radius there | Required tolerance at $\ell=1$ mm |
|---|---:|---:|---:|
| Intrinsic spreads of two possible readings | 94.74 µm | 211.85 µm | 8.98 µm |
| Two recorded values in one run | 112.67 µm | 251.93 µm | 12.69 µm |

Values are rounded. [The calculation](../../collection/Physical-Reader/joint.py) uses the six [archived radial measurements](../Clock-Sky/Sources.md), the same Gaussian marginal and simultaneous 95% interval assumptions, and the same illustrative ruler. The largest lower bound comes from $z=1.321$ to $2.330$. The width scales as $\sqrt{r_d}$ and the tolerance at fixed width as $r_d$. This is a necessary condition for the stated free fields, linear calibration, expansion law and nondecreasing remaining density with redshift. It gives no detection of such fields or universal length scale. A localized detector's preparation energy does not enter as an extra homogeneous cosmic component.

## 3. A sequential instrument with commuting outputs

Use two oscillator pointers with $[q_j,p_k]=i\delta_{jk}$, centred and independent of the field. The pointers can be entangled with each other. In the interaction picture apply
$$
U=e^{-i g_2 y p_2}e^{-i g_1 x p_1},\qquad
g_1=2^{-1/4},\quad g_2=2^{1/4}.
$$
Read the final positions divided by the gains. Pulling them back through $U$ gives
$$
M_1=x+q_1/g_1,\qquad
M_2=y+q_2/g_2-g_1p_1 .
$$
The kick $-g_1p_1$ comes from the first interaction. It cancels $[x,y]$ in the record commutator. Both means are unbiased. For a continuous coupling to the indicated average with fixed interaction-picture pointer momentum, time ordering within each window contributes only a known phase proportional to $p_j^2$, since the free-field commutator is scalar. The gates above assume that shear is compensated. A single momentum controlling an entire ball is a collective coupling. Compact support alone supplies no local mechanism for it.

Use $Q=(q_1,p_2)^T,\ P=(p_1,-q_2)^T$ for the probe. A pure Gaussian with no symmetrized $QP$ correlations and covariances

```math
V_Q=\frac{1}{2\sqrt2}\begin{pmatrix}1&1\\1&3\end{pmatrix},
\quad
V_P=\frac{1}{2\sqrt2}\begin{pmatrix}3&-1\\-1&1\end{pmatrix}
```

adds variance $1/2$ to each record. In fact $V_QV_P=I/4$. Give each pointer frequency $c/R$ and count energy above the vacuum in units $\hbar c/R$. This state costs $\sqrt2-1$ units. These gains were chosen so the vacuum noises have equal variance. Other choices of gains or of the apparatus Hamiltonian change the cost.

## 4. A finite-energy signal in the actual flat massless field

For the energy calculation alone take $A=1$. Use the middle time $3R/4$ and dimensionless radial wave number $u=kR$. With real radial canonical quadratures $[Q(u),P(v)]=i\delta(u-v)$, define

```math
c_0=R^2 C=\frac{3}{4\pi}\frac{1141}{3840},\qquad
B(u)=3\,\frac{\sin u-u\cos u}{u^3}\frac{\sin(u/4)}{u/4}.
```

The first factor of $B$ is the ball transform and the second the window transform. The massless Fourier measure $4\pi k^2dk/(2\pi)^3$ and the oscillator factor $1/\sqrt k$ give
$$
\frac{x+y}{\sqrt2}=F\cdot Q,\quad
\frac{y-x}{\sqrt2}=G\cdot P,\qquad
\binom{F(u)}{G(u)}=\sqrt{\frac{u}{\pi^2 c_0}}B(u)
\binom{\cos(u/2)}{\sin(u/2)} .
$$
The dot denotes integration over $du$. The two window centres lie at $\pm R/2$ from the middle. In particular $F\cdot G=1$, which tests the normalization independently against the overlap formula.

Allow arbitrary states in the **two wave packets** spanned by $F,G$ and keep the orthogonal modes in their vacuum. The packet functions need no band cutoff. They decay as $O(u^{-5/2})$, giving finite mean frequencies. In an orthonormal basis $e_1,e_2$ of their span use the same letters $F,G$ for coefficient columns and $Q,P$ for the two canonical pairs. For centred states the normal-ordered field energy in our units is

```math
E=\tfrac12\mathrm{tr}\,K(V_Q+V_P-I),\qquad
K_{ab}=\int_0^\infty u\,e_a(u)e_b(u)\,du .
```

This is an expectation in a restricted preparation class. The span need not be invariant under free evolution. The packet state may require preparation outside the sampling region. With $e_1$ parallel to $F$, the [numerical integrals](../../collection/Physical-Reader/joint.txt) give

```math
F\simeq(1.174266,0)^T,\quad G\simeq(0.851596,0.884222)^T,\quad
K\simeq\begin{pmatrix}1.304244&0.184685\\0.184685&2.617928\end{pmatrix}.
```

The replay increases the upper integration limit from $256\pi$ to $2048\pi$. For $u\ge1$, $|B(u)|\le24/u^3$, bounding the omitted tail in each frequency-weighted integral of $F,G$ by $192/(\pi^2c_0 u_{\max}^3)$ before the basis change.

## 5. Sharp tradeoff for these packets and pointers

Minimize the larger record variance subject to a total **initial** excitation budget $E_0$ in units $\hbar c/R$. Use the packet restriction above and the fixed pointer gains. A displacement only costs energy at fixed variance, so centre both states. The mean of the two record variances is the sum of two terms of the form
$$
v=\tfrac12(F^TV_QF+G^TV_PG).
$$
For the field use section 4. For the probe use $F=(1/g_1,0)^T$, $G=(g_1,1/g_2)^T$, $K=I$. The two added noises are $F\cdot Q$ and $-G\cdot P$. Each model has $F^TG=1$.

For $\lambda>0$, minimizing $v+\lambda E$ is the ground-state problem for a positive quadratic oscillator with position and momentum matrices
$$
A_\lambda=FF^T+\lambda K,\qquad B_\lambda=GG^T+\lambda K .
$$
Write these as $A,B$ just within the following formulas. The canonical substitution $Q=B^{1/2}Q'$, $P=B^{-1/2}P'$ reduces the squared frequencies to the eigenvalues of $B^{1/2}AB^{1/2}$. Their positive square roots sum to $d=\sqrt{\mathrm{tr}(AB)+2\sqrt{\det A\det B}}$. Thus the minimum and minimizing covariances are

```math
L(\lambda)=\tfrac12(d-\lambda\mathrm{tr}\,K),\qquad
V_Q=\frac{B+\sqrt{\det A\det B}\,A^{-1}}{2d},\qquad
V_P=\frac{A+\sqrt{\det A\det B}\,B^{-1}}{2d}.
```

The covariances follow by taking the positive square root of the two-by-two frequency matrix, or by checking $V_Q A V_Q=B/4$, $V_QV_P=I/4$. There is no $QP$ covariance. This balances $x,y$ exactly. For the probe a reflection exchanges equal-length $F,G$ and leaves $K=I$ unchanged. Combining it with $Q\mapsto P,\ P\mapsto-Q$ exchanges the two noise variances, so the unique ground state balances these too. The larger record variance thus equals the mean at the optimum.

For either model the cost at $\lambda\downarrow0$ is

```math
E_* = L'(0^+)=
\frac{F^TKF+G^TKG+
2\sqrt{(F^T\mathrm{adj}(K)F)(G^T\mathrm{adj}(K)G)}-2\mathrm{tr}\,K}{4}.
```

Indeed $\det A=\lambda F^T\mathrm{adj}(K)F+\lambda^2\det K$, and likewise for $B$. Both covariances have finite limits, giving $v=1/2$. Any state at that variance costs at least $`E_*`$ by $v+\lambda E\ge L(\lambda)$. For the probe alone, eliminating $\lambda$ gives $v_{\min}(E)=[\sqrt2(1+E)-\sqrt{E(E+2)}]/2$ up to $`E_*=\sqrt2-1`$, then $1/2$.

The exact joint minimum within this class is
$$
\boxed{\ \sup_{\lambda\ge0}
\big[L_{\rm field}(\lambda)+L_{\rm probe}(\lambda)-\lambda E_0\big]\ } .
$$
The displayed expression bounds every allowed state by the ground-state principle. For intermediate budgets use the same $\lambda$ for both ground states. Their combined energy is the derivative of the sum, continuous and nonincreasing from the saturation cost to zero by concavity. Thus they attain the bound. At zero budget take the vacuum limit. At and above saturation use the $\lambda\downarrow0$ limit. This argument includes non-Gaussian competitors within the stated preparation class.

| Total budget | Field cost | Pointer cost | Intrinsic variance | Added variance | Larger record variance |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0.72149 | 0.70711 | 1.42860 |
| 0.10 | 0.04633 | 0.05367 | 0.62303 | 0.57906 | 1.20209 |
| 0.50 | 0.28507 | 0.21493 | 0.53440 | 0.51410 | 1.04851 |
| 1.00 | 0.64315 | 0.35685 | 0.50310 | 0.50090 | 1.00400 |
| 1.26402 | 0.84980 | 0.41421 | 0.50000 | 0.50000 | 1.00000 |

Variances are in units $\hbar C$ before slope calibration. The table is per residual field. The full four-coordinate comparison needs four pairs of outputs. Correlations with additional field modes could change the preparation cost. The universal variance floor in section 1 still applies with independent, calibrated meters.

**The gates also do work.** At saturation, in the interaction picture they shift the field quadratures by $G(-g_1p_1+g_2p_2)/\sqrt2$ and $-F(g_1p_1+g_2p_2)/\sqrt2$, respectively. Using the probe covariance in section 3 gives a field energy increase $9(F^TKF+G^TKG)/16\simeq2.85145$ and a probe increase $1/\sqrt2\simeq0.70711$ before final detection. The [replay](../../collection/Physical-Reader/joint.py) computes both by applying the full canonical transformations. These changes in the mean energies of the uncoupled systems exclude control hardware, transport, detection, storage and gravitational response.

## 6. Independent check for a smooth local receiver

The [local receiver calculation](../../collection/Physical-Reader/receiver.py) smooths the edges of the ball and the windows. We can compute its **incoming signal** cost without modelling the probes. Define $S(z)=[1+\exp(1/z-1/(1-z))]^{-1}$ on $(0,1)$ with constant extensions 0 and 1. Use $\mathbb E$ for integration against $`S'(z)\,dz`$. A ball with radial weight $S(10(1-r/R))$ is a mixture of sharp balls of radii $aR$, $a=1-z/10$. Likewise the symmetric temporal profile has sharp half-widths $bR$, $b=1/4-z/20$. Integrating the indicators against $S'$ reproduces the receiver profiles. Normalize by the weighted volumes and durations, respectively. With $J(v)=3(\sin v-v\cos v)/v^3$, replace the transform in section 4 by

```math
B(u)=\frac{\mathbb E[a^3 J(ua)]}{\mathbb E[a^3]}
\frac{\mathbb E[b\,\sin(ub)/(ub)]}{\mathbb E[b]} .
```

The two integrations are separate. The per-axis width satisfies $\ell^2/R^2=\mathbb E[a^5]/(5\mathbb E[a^3])$. In flat space the spectral commutator gives

```math
C R^2=\int_0^\infty \frac{u B(u)^2\sin u}{2\pi^2}\,du
\simeq0.0755797283,\qquad \ell/R\simeq0.4252960130.
```

This agrees with the [receiver grid](../../collection/Physical-Reader/receiver.txt) to about $5\times10^{-8}$ in $C R^2$. The vacuum signal variance is $`0.7557148\,\hbar C`$ in each window. In the corresponding two packets an excitation of **$`1.043002\,\hbar c/R`$** brings both to $\hbar C/2$. An independent receiver adding $\hbar C/2$ in each channel would then reach the joint limit. Its own energy must be evaluated with its probe dynamics. Section 2 retains the sharp profiles and their curvature allowance throughout.

## 7. A check on the independence premise

Conditioning first on a preparation label leaves the bound intact in every branch where the meter is still independent and the identities in section 1 hold. Selecting successes after measurement can change those identities. Sharing a quantum memory with the input changes the problem more directly.

For example take $x,y$ as one canonical oscillator and $q,p$ as a second. Before unknown displacements of the first oscillator, prepare their joint state so that $x-q$ and $y+p$ each have variance $V=e^{-2r}$, $r\ge0$. These two combinations commute and estimate the displacements with unit gain on this family. Squeeze $(x-q)/\sqrt2$ and $(y+p)/\sqrt2$ in the two separate difference and sum modes. Each squeezed variance is $V/2$, and each conjugate variance is $1/(2V)$. The sharp total excitation in equal-frequency oscillator quanta is
$$
N_{\min}=(V+1/V)/2-1=2\sinh^2r .
$$
The lower bound follows by applying uncertainty to each mode and minimizing the sum of its two variances under the squeeze constraint. This is an effective oscillator cost. The actual field packet Hamiltonian was specified separately in section 4.

At $r=1$ the recorded variance is about $0.1353$, while each input variance is $\cosh(2)/2\simeq1.8811$. The memory helps estimate the imposed shifts even though the field itself fluctuates strongly. An initially correlated memory cannot be inserted as a fixed independent probe for every signal state. Extending the doubled sky bound to such a protocol would require new assumptions.
