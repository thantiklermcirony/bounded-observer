# A shared random stop detects motion outside the product span

**Daniel John Murray · Bounded Observer R512 · Written argument for review**

[Guide](README.md) · [Proof scope](Kernels.md) · [Extension to loss](Clocks.md) · [Calculation](shared.py) · [Results](shared.txt)

An observer can start two independent preparations, stop both with the same random signal and compare each against a fresh probe. Multiplying the two replies before averaging tests motion that the average reply can hide. For a clock with any nonincreasing waiting-time density, one such experiment bounds leakage at every instant up to the median wait. The sharp universal factor for squared leakage is four. No delay needs to be recorded in seconds.

## Physical contract

Let $S$ be the span of a finite independent list $b_1,\ldots,b_d$ of product records. Let $P$ be its orthogonal projection for the positive comparison pairing $G$ and $Q=I-P$. Work in a finite-dimensional real record space, with no supplied upper bound on its dimension. Assume a continuous time-homogeneous group $U_t$ of $G$-orthogonal transformations. The experiment addresses this group, and the separate product-span test in R511 addresses comparison returns.

A waiting time $T$ has one fixed law $\mu$ on the nonnegative reals, independent of the records. Each trial has a fresh draw. **Within a trial both replicas receive the same start and stop.** Inputs evolve under the same map and the probe measurements have conditionally independent outcomes given $T$. Prepare the comparison probes fresh at the stop or protect them from the tested motion. Evolving every probe together with the input would erase the effect. Time synchronization, an independent clock and a stationary isolated device are substantive requirements. This test does not derive them.

## A finite list of paired measurements

Define

```math
H_{ij}=G(b_i,b_j),\quad K=H^{-1},\quad C_{ij}(t)=G(b_i,U_t b_j),\qquad
L(t)=\|Q U_t P\|_{\rm HS}^2.
```

A single sign has conditional mean $C_{ij}(t)$. For every required pair of settings, the product of the two signs has mean $\mathbb E[C_{ij}(T)C_{kl}(T)]$. Thus $d^2$ Gram entries and at most $d^4$ two-sign means determine the scalar

```math
D=d-\mathbb E\,\mathrm{tr}\!\left(K C(T)^{\mathsf T} K C(T)\right)
=\mathbb E L(T).
```

Indeed $H^{-1/2} C(t)H^{-1/2}$ is the compression in an orthonormal basis of $S$. Its squared Hilbert–Schmidt norm is $d-L(t)$. This whitening is only an operation on the data. No signed preparation is required.

For any unit vector $v\in S$, $`\|Q U_t v\|^2\le L(t)`$. A positive $D$ therefore detects some motion out of $S$. With an atomless clock, exact zero forces $U_t S=S$ for every real $t$. The set of preserving times is a closed subgroup, since the finite-dimensional inclusion $U_tS\subseteq S$ implies equality. A proper closed subgroup of the line is countable. To see this, arbitrarily small positive elements would give a dense subgroup by integer multiples. Otherwise, if there is a positive element, the least positive one exists by closedness and generates the subgroup by division with remainder.

If the R511 bilinear tests also vanish, every finite circuit assembled from the tested returns, preparations, waits, mixtures and positive-probability normalizations stays in $S$. Extra operations require their own check. The result concerns accessible directions, without ruling out a larger carrier.

## A sharp criterion for clock robustness

Let
$$
g_\mu(w)=\mathbb E[1-\cos(wT)].
$$
For a horizon $h>0$ in the same time coordinate, the least universal constant in $L(s)\le C D$ for all $0\le s\le h$ is

```math
C_\mu(h)=\sup_{w>0}\frac{1-\cos(\min\{wh,\pi\})}{g_\mu(w)}.
```

A zero denominator means infinity. The ratio is unchanged by a common change of time units.

**Proof.** Orthogonality gives

```math
L(s)=\tfrac12\|U_s P U_s^*-P\|_{\rm HS}^2.
```

On complexifying the real space, the commuting orthogonal maps become commuting unitary matrices. Diagonalize them in a common orthonormal basis. The continuous scalar characters on that basis are $e^{i\omega_j s}$, as follows by lifting a continuous phase near zero and using the additive equation there. If $p_{jk}$ are the entries of $P$ in this basis, then
$$
L(s)=\sum_{jk}|p_{jk}|^2[1-\cos((\omega_j-\omega_k)s)],\qquad
D=\sum_{jk}|p_{jk}|^2g_\mu(\omega_j-\omega_k).
$$
Every weight is nonnegative. Bounding each term gives the formula as an upper bound. For equality of the optimal constants take a single real plane turning at $w/2$ with one visible axis. Then $L(s)=\sin^2(ws/2)$ and $D=g_\mu(w)/2$. Extra fixed axes can be appended. The sharpness assertion is for the full orthogonal model class.

**Sharpness inside R511's two-rebit example.** Take all real symmetric $4$ by $4$ matrices with trace pairing. The nine products of local real symmetric basis states leave the single unit direction $E=(R\otimes R)/2$ out of the span, where $`R=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)`$. Put $Z=\mathrm{diag}(1,-1)$ and let $X$ exchange the coordinate axes. The skew matrix $A=R\otimes Z$ satisfies $A^2=-I$ and anticommutes with $E$, with $AE=I\otimes X/2=:v$ visible. Conjugation by $\exp(\omega t A/2)$ preserves densities and rotates $E$ to $\cos(\omega t)E+\sin(\omega t)v$. Since the missing space has dimension one, $L(t)=\sin^2(\omega t)$. This realizes every single-frequency witness above with ordinary positive preparations and reversible real matrix dynamics. In this model $G(v,U_t v)=\cos(\omega t)$, and $v$ is the difference of the two product densities $(I/2)\otimes((I\pm X)/2)$. One may measure this difference by signed data analysis. The example tests motion relative to the original nine probes even though R511's joint comparison can itself also leave their span.

For an atomless clock, finiteness of $C_\mu(h)$ is equivalent to a positive lower bound on $g_\mu$ for all sufficiently large $w$. In fact $g_\mu$ is continuous and positive away from zero, and mass in one bounded interval $[a,b]$ with $`0<a<b`$ gives $g_\mu(w)\ge\mu([a,b])a^2w^2/4$ when $`0<w\le1/b`$. At high frequency the numerator is exactly two.

For an exponential waiting time of unknown rate $\lambda$, $g_\mu(w)=w^2/(\lambda^2+w^2)$ by one elementary integral. Thus for every $s$
$$
L(s)\le \bigl(2+(\lambda s)^2/2\bigr)D.
$$
Use $1-\cos x\le\min(2,x^2/2)$ on the two terms of $1+\lambda^2/w^2$. This measures duration only in mean waits and requires no bound on the true frequencies.

## A clock with unknown shape and no external time unit

Suppose only that $\mu$ has a nonincreasing density on $[0,\infty)$. Let $m$ denote its median. Then
$$
\boxed{\ \Pr(T\ge s)L(s)\le 2D,\qquad
\sup_{0\le s\le m} L(s)\le 4D.\ }
$$
For any positive integer $k$, the bound up to $k$ median waits is $4k^2D$. Indeed $\sqrt{L}$ is subadditive by the triangle inequality for $`U_tPU_t^*-P`$ and invariance of the norm under conjugation. These guarantees apply to the true but potentially unknown quantile horizons. They do not tell an observer how to fire a deterministic gate at the median.

**Proof.** Start with a uniform wait on $[0,a]$. For $s\le a$, put $x=wa$ and $y=ws$. The needed scalar inequality is
$$
(1-y/x)(1-\cos y)\le 2(1-\sin x/x),\qquad 0\le y\le x,\quad x>0.
$$
For $y\ge1$ the left is at most $2(1-1/x)$, which suffices since $\sin x\le1$. For $0\le y\le1$, both $\sin y$ and $\cos y$ are nonnegative. The addition formula gives
$$
\sin x=\sin y\cos(x-y)+\cos y\sin(x-y)\le y+(x-y)\cos y.
$$
Thus $(x-y)(1-\cos y)\le x-\sin x$ in this range. The cases $s>a$ and $w=0$ need no bound beyond nonnegativity.

Any nonincreasing probability density $f$ on the half-line is a mixture of such uniform laws. Write $`f(t)=\int_0^\infty {\bf1}_{f(t)>u}\,du`$. Each superlevel interval has length $a(u)$ and $`\int a(u)\,du=1`$. Thus use the mixing weights $`a(u)\,du`$ on uniform laws of those lengths. Average the scalar inequality over this mixture and sum the nonnegative spectral weights. This proves the bound.

**Sharpness.** Set the median to one. Mix a uniform wait on $[0,\epsilon]$ with weight $1-p$ and a uniform wait on $[0,M]$ with weight $p=1/[2(1-1/M)]$, where $0<\epsilon<1$ and $M>2$. The density is nonincreasing and the survival probability at one is exactly $1/2$. For the plane turning at $\pi/2$ per unit, $L(1)=1$ while
$$
D=\tfrac12\big[(1-p)(1-\mathrm{sinc}(\pi\epsilon))
+p(1-\mathrm{sinc}(\pi M))\big]\ \longrightarrow\ 1/4
$$
as $\epsilon\downarrow0$ and $M\to\infty$, where $\mathrm{sinc}(u)=\sin(u)/u$. No smaller universal factor works at a median. A general survival threshold $q\in(0,1)$ gives the same proof and sharp constant $2/q$ by choosing $p=q/(1-1/M)$ for sufficiently large $M$.

## What fails without the clock contract

* **Finitely many deterministic delays.** Two delays of irrational ratio rule out exact aliases by the closed-subgroup argument. For any fixed finite list $t_j$, however, there are arbitrarily high frequencies $w$ with all $wt_j$ arbitrarily close to multiples of $2\pi$. Partition the unit cube of fractional parts of $nt_j$ into fine boxes and subtract two indices in the same box, using $w=2\pi|n_1-n_2|$. Either the differences grow unboundedly along a subsequence or an exact common multiple exists and can be repeated. A visible axis then leaks almost nothing at each test but fully at $\pi/w$.
* **Atomlessness alone.** A uniform waiting time on $[1-\epsilon,1+\epsilon]$ has median one. In a plane turning at $2\pi$, $D\le4\pi^2\epsilon^2/3$ but $L(1/4)=1$. Exact identification survives while a uniform precision guarantee across such clocks fails.
* **Independent stops instead of a shared stop.** Two independent waits estimate products of averages. With $R=\mathbb E U_T$, inserting them unchanged into the shared-stop formula yields $`d-\|PRP\|_{\rm HS}^2`$. This includes the contraction $`d-\|RP\|_{\rm HS}^2`$ from averaging. Even a rotation entirely inside a visible two-dimensional plane gives a false positive of $2\omega^2/(1+\omega^2)$ for exponential waits of mean one and speed $\omega$.
* **Correcting for contraction.** With those exponential waits, $R=(I-A)^{-1}$ for $U_t=e^{tA}$ and $`R^*R=(R+R^*)/2`$ by skew symmetry of $A$. The corrected score $`\mathrm{tr}(PRP)-\|PRP\|_{\rm HS}^2=\|QRP\|_{\rm HS}^2`$ on a plane with only one visible axis is $\omega^2/(1+\omega^2)^2$. This tends to zero as $\omega$ increases. The shared-stop statistic tends to $1/2$ since $D=2\omega^2/(1+4\omega^2)$. The resolvent still determines exact invariance, since $RS=S$ implies $R^{-1}S=S$, but this small residual alone gives no such uniform leakage bound.
* **Shared apparatus fluctuations.** A random speed, drifting source or correlated readout error shared by the replicas can change the product mean. The square interpretation requires conditional factorization and a common actual evolution. A small but unspecified timing mismatch can also have an order-one effect at high frequency. No robustness to arbitrary synchronization error is implied.

## Finite precision with a measured Gram table

Use independent calibration and evaluation samples. Suppose a positive definite symmetric estimate $\widehat H$ satisfies $`\|\widehat H-H\|_{\rm op}\le\eta<\lambda_{\min}(\widehat H)`$ on a calibration confidence event. For example, bounding each entry by error $a$ gives $\eta=da$. Put $\widehat K=\widehat H^{-1}$, $\varepsilon=\eta/\lambda_{\min}(\widehat H)$ and $W=(\sum_{ij}|\widehat K_{ij}|)^2$.

On each evaluation trial sample indices $a,b,c,d'$ with probabilities $|\widehat K_{ab}\widehat K_{cd'}|/W$. Use the same stop to measure signs for $(c,b)$ and $(d',a)$. Multiply the signs by $W$ and the sign of the two coefficients' product to form $Z$. Its conditional expectation given $T$ and the calibration is $\mathrm{tr}(\widehat K C(T)^{\mathsf T}\widehat K C(T))$. For $n$ fresh independent trials a one-sided bound with additional failure probability $\alpha$ is
$$
D\le d-\overline Z+W\sqrt{2\log(1/\alpha)/n}+d(2\varepsilon+\varepsilon^2).
$$
Reverse the two error signs for a lower confidence limit. For both limits together allocate the failure budget across tails. The sampling term follows from the bounded-mean inequality for $|Z|\le W$. For the calibration term, $H^{1/2}\widehat K H^{1/2}=I+E$ has $`\|E\|\le\varepsilon`$ by the identical eigenvalues of $\widehat H^{-1/2}H\widehat H^{-1/2}$. Expand the two factors $I+E$ in the whitened trace. The compression has squared Hilbert–Schmidt norm at most $d$, giving the stated error by Cauchy–Schwarz. Ill-conditioned probe families can make the experiment expensive.

A positive lower limit is evidence of leakage conditioned on the model. A small upper limit can be inserted into the horizon bounds. Neither certifies exact zero from finite data. This extends the timing question in R501 and R502 to the product span without fitting a proposed generator. The new experimental resource is a common random stop across two independent comparison replicas.

## A smaller experiment for the specified two-rebit motion

The two-rebit model explicitly predicts $L(t)=1-G(v,U_t v)^2$. Suppose both product densities $b_\pm=(I/2)\otimes((I\pm X)/2)$ can be prepared. The minus preparation is an additional control within the nine-dimensional span. Independently select two fair labels $`i,j\in\{-1,1\}`$ for a probe and an input. Measure a sign $S$ against the stopped input. The conditional mean of $4ijS$ given $T$ is $G(v,U_T v)$ since $b_+-b_-=v$. Use two independent replicas with a common stop and multiply these two weighted signs. Their product lies in $[-16,16]$ and has mean $1-D$.

Compare the two simple alternatives $D=0$ and $D=1/2$ with midpoint $3/4$ for the product mean. The latter alternative occurs for a uniform phase over a full cycle. The one-sided bounded-mean error under either exact alternative is at most $\exp(-n/8192)$ for $n$ independent paired trials. Thus 24,542 paired trials suffice for a 5% error bound under each specified alternative. This test uses the known rotation plane. Without that assumption a reduced self-overlap can also reflect a turn wholly inside the visible subspace.

The [synthetic calculation](shared.py) checks the nine-probe formula against direct projection, tests clock and synchronization controls, approaches the sharp factor four, compares the spectral formula with an eight-dimensional rotation, and verifies the setting weights with a perturbed Gram matrix. Run `python -B shared.py` with NumPy and assertions enabled. The printed trial count is a design bound. No trial data were collected.
