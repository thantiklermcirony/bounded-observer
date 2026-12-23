# A point has finite final visibility cost. Can it read anything?

**R54 · The three-dimensional limit of the R53 scalar pulse**  
[Replay](check.py) · [Numbers](results.txt)

In this quadratic model the answer depends on **when** we ask. After the complete pulse the unread wave leaves a finite overlap between the two signs of a shrinking receiver. At the original coupling the limiting visibility obeys

```math
                 0<V_{\rm point}<e^{-1,000,000}.
```

The upper bound follows from a high-frequency estimate with rational checks. A numerical sum through radius 1536 gives $-\log V\simeq8.93\times10^{10}$ **before** adding the remaining tail, bounded by $5.58\times10^9$. Any binary contrast of the form $V|\sin d|$ is at most $V$, whatever the ideal signal angle $d$.

The limit concerns an end-of-pulse overlap. The driven state at intermediate times, the local constitutive change and the common self-phase have singular limits. No physical point receiver follows.

## 1. Precisely which overlap?

Use a cubic torus of side 4 with normalized spatial mean $\langle\cdot\rangle$. Let $S_\epsilon\ge0$ be smooth, of mean one, supported within distance $\epsilon$ of $x_0$. A label $\pm1$ selects
$$
 R=\pm\eta h^2 f S_\epsilon/2,\qquad F=R/(2hK)=\pm\eta F_0 S_\epsilon .
$$
Write $v=b^3$, $h=1+2/v$, $K=6/v$, $a^2=2/[(v+2)b^2]$. In dimensionless background proper time $\tau$ the R53 reduced Lagrangian is
$$
 \mathcal A v\left\langle\dot\chi^2-a^2|\nabla(\chi+F)|^2+K^2 F^2\right\rangle,
 \qquad \langle\chi\rangle=0.
$$
The spatial constant mode is constrained. Its source contact stays in the action. Put $z=(v-1+2\log v)/3=1+s$, $0\le s\le1$, $u=2s-1$,
$$
 f=u(1-u^2)^3,\qquad F_0=(v+2)f/24,\qquad d\tau/ds=v/(v+2)^2 .
$$
The pulse is zero outside this interval, $m=\int_0^1 f^2ds=1024/45045$, and $\mathcal A\eta^2=2\pi/m$. We retain the same launch vacuum and ignore every outgoing field mode. No feedback, filtering or collection is assumed.

Let $\kappa=\pi/2$, $k=\kappa |n|$ for $`n\in\mathbb Z^3\setminus\{0\}`$ and $S_n=\langle S_\epsilon e^{-i\kappa n\cdot x}\rangle$. Define
$$
 P=(v+2)^2,\quad B=2v^{4/3}/(v+2)^3,\quad C=\sqrt{PB}=va,\quad C_0=C(0).
$$
Primes below mean $d/ds$. The positive-frequency launch solution and the drive integral obey

```math
 (P g')'=-k^2 B g,\quad g(0)=1,\quad P(0)g'(0)=-ik C_0,\qquad
 I(k)=\int_0^1 B F_0 g\,ds.
```

For a normalized real harmonic with real profile coefficient $c$, the free coordinate is $`(g\hat c+g^*\hat c^\dagger)/\sqrt{4\mathcal A C_0 k}`$ in units $\hbar=1$. The force times $ds$ in this time coordinate is $`-2\mathcal A\eta c\, k^2 B F_0\,ds`$. Thus the squared displacement is $\mathcal A\eta^2 c^2 k^3|I|^2/C_0$. Opposite signs double the displacement difference relative to one branch's displacement. Their vacuum overlap contributes twice this squared displacement to $-\log V$. For each pair $`\{n,-n\}`$, the normalized cosine and sine coefficients have squared sum $2|S_n|^2$. Counting **all signed vectors** therefore gives
$$
 \boxed{\displaystyle
 \Gamma_\epsilon=-\log V_\epsilon
 =\frac{2\mathcal A\eta^2}{C_0}\sum_{n\ne0} k^3 |I(k)|^2 |S_n|^2 .}
$$
This is a relative overlap obtained at finite cutoff first. A common free evolution cancels. No absolute vacuum energy or absolute infinite-mode propagator is needed.

## 2. Why the decay is exactly fourth order

Set $p=P g'/(k C)$. The equations for $(g,p)$ are a rotation at rate $k C/P$ plus $-(C'/C)p$ in the second coordinate. Since $C$ increases, every real phase projection of this pair starts at unit norm and contracts. Hence $|g|,|p|\le1$. The conserved Wronskian gives $`C\,\mathrm{Im}(g p^*)=C_0`$, so $|g|,|p|\ge C_0/C$.

For a smooth function $U$ define $\mathcal B U=(P U')'/B$. Put $H=\mathcal B F_0$ and $D=\mathcal B H$. At each endpoint $F_0,F_0',F_0''$ vanish, hence $H=0$. Transferring the free equation twice gives

```math
 k^2 I=-\int_0^1 B H g\,ds,\qquad
 k^4 I=-[P H'g]_0^1+\int_0^1 B D g\,ds .
```

The boundary term in the second identity **survives**. The one-sided values $f'''=-384$ at both ends give $-P H'=8(v+2)^8/v^{4/3}=:M$ there. One more integration on the remainder, using $|P g'|\le k C$, yields

```math
 k^4 I=M_1g(1)-M_0+E(k),\qquad
 |E(k)|\le\frac{C(1)}{k}\left(|D(0)|+|D(1)|+\int_0^1 |D'|\,ds\right).
```

Here subscripts 0 and 1 denote $s=0,1$. Bounds proved below give

```math
 1<C_0<C(1)<1.5,\quad M_0<320000,\quad
 2400000<M_1<2500000,\qquad |E(k)|<7.5\times10^9/k.
```

The two endpoint contributions cannot cancel at arbitrarily high frequency since $M_1 C_0/C(1)>M_0$. In particular,
$$
 1.28\times10^6-7.5\times10^9/k < k^4 |I(k)| <
 2.9\times10^6+7.5\times10^9/k.
$$
So $k^3|I|^2=\Theta(k^{-5})$. This two-sided statement uses the actual pulse and background. Smoothness bounds alone would only give the upper estimate.

## 3. Dimension and rate of approach

Since $|S_n|\le1$ and $S_n\to e^{-i\kappa n\cdot x_0}$ at fixed $n$, dominated convergence in three dimensions gives $\Gamma_\epsilon\to\Gamma_{\rm point}$ by replacing $|S_n|^2$ by one. Shrinking and removing the mode cutoff commute for this quantity. The comparable lattice sum $\sum |n|^{-5}$ converges precisely in dimensions $d<5$. Keeping this **same mode law** while changing the counting dimension leads to a logarithmic point divergence in $d=5$ and a power divergence above it. This counting statement does not derive a different-dimensional theory of gravity.

For a fixed smooth probability bump $W$ on the unit ball scaled as $S_\epsilon=64\epsilon^{-3}W((x-x_0)/\epsilon)$ with periodic continuation, the three-dimensional cost approaches its limit from below with a sharp rate

```math
 \Gamma_{\rm point}-\Gamma_\epsilon
 =\Theta\!\left(\epsilon^2\log(1/\epsilon)\right).
```

Indeed, for independent $X,X'$ of density $W$, $1-|S_n|^2$ equals the expectation of $1-\cos(\epsilon\kappa n\cdot(X-X'))$. It is at most a constant times $\min(1,\epsilon^2 k^2)$, and at least a positive constant times $\epsilon^2 k^2$ when $\epsilon k\le1/2$, by positive definite covariance. Summing the low-frequency part gives $\epsilon^2\sum |n|^{-3}$ above a fixed initial radius and up to order $1/\epsilon$. The remaining tail is $O(\epsilon^2)$. No monotonicity in the radius is required.

## 4. An absolute bound independent of the numerical wave solver

The scalar equation $v+2\log v=4+3s$ gives $`2.30<v_0<2.32`$ and $`4.15<v_1<4.16`$. The replay brackets the log by the positive series for $2\mathrm{atanh}((v-1)/(v+1))$ through power 31 plus a geometric error bound. The $C$ and $M$ bounds follow by monotonicity and rational powers.

Here are details of the finite rational estimate of $D$ used above. With $v'=3v/(v+2)$ and $v''>0$, a lower tangent and upper secant give
$$
 2.3+1.6s \le v(s)\le 2.32+1.84s.
$$
Expand $D$ and $D'$ in terms $v^{i/3}(v+2)^j f^{(r)}$ with rational coefficients. Differentiation sends indices $(i,j,r)$ to $(i,j-1,r)$, $(i+3,j-2,r)$ and $(i,j,r+1)$ with multipliers $i,3j,1$. Each final term has integer $(i+2)/3$ and $j\ge0$. Bound $v^{i/3}=v^{(i+2)/3}(v^{-1/3})^2$ using $v^{-1/3}\le(24-2v)/25$ by convexity and endpoint checks. For $D'$, split $[0,1]$ into 128 equal intervals. Bound each polynomial derivative by the sum of absolute Taylor terms at the midpoint with the interval half-width. For $D(0),D(1)$ use width zero. The resulting rational upper sum is below $5\times10^9$ for $|D(0)|+|D(1)|+\int |D'|$. See the functions `endpoint_check` and `coefficient_check` in [check.py](check.py).

For $|n|>10000$, the lower estimate in section 2 gives $k^4|I|>700000$. Cover the lattice by centered unit cubes of half-diagonal $\delta=\sqrt3/2$. For $N>\delta$, integrating $|x|^{-5}$ outside balls of radii $N\pm\delta$ gives
$$
 \frac{2\pi(1-\delta/N)^5}{(N+\delta)^2}
 \le\sum_{|n|>N}|n|^{-5}
 \le\frac{2\pi(1+\delta/N)^5}{(N-\delta)^2}.
$$
At $N=10000$ the left side exceeds $6\times10^{-8}$. Since $2\mathcal A\eta^2/(C_0\kappa^5)>36$, those modes alone contribute more than $36(700000)^2(6\times10^{-8})>10^6$ to the full point exponent. This analytic lower bound presumes the continuum mode law out to those frequencies. A physical ultraviolet cutoff could invalidate its use.

## 5. What fails in taking the point literally

- **Local size.** A mean-one source in a ball of radius $\epsilon$ has peak at least $64/(4\pi\epsilon^3/3)$. For fixed nonzero $\eta$ the small constitutive perturbation assumption eventually fails. Requiring bounded local amplitude for a fixed scaled bump imposes $\eta=O(\epsilon^3)$. With fixed $\mathcal A$ and a smooth external signal the receiver phase then vanishes with its coupling.
- **Self-phase.** The direct $K^2 F^2$ term has an integrated coefficient proportional to $\langle S_\epsilon^2\rangle$. Even after including the retarded response the self-phase diverges. For one mode write $(P X')'=-k^2B(X+F_0)$ with blank initial data. The R53 phase kernel is $`J_k=m+16\int F_0(P X')'ds=m+16\int(P F_0')'X\,ds`$. For $Y=X+F_0$ the same contraction as in section 2, now forced in the second coordinate by $(P F_0')'/(k C)$, gives $\sup|Y|=O(1/k)$. Thus $J_k\to m+16\int P(F_0')^2 ds>0$. A single signed drive's quadratic phase is $\mathcal A\eta^2\sum_n |S_n|^2 J_k/16$, including $J_0=m$. This factor is half the response to scaling its own source, since the scalar contact and time-ordered displacement phase are quadratic. By Parseval the leading term scales as $\epsilon^{-3}$ for the fixed bump. It cancels between opposite signs. An experiment comparing a driven arm with an idle one would need a prescription for that phase.
- **Intermediate times.** Truncating $I$ at an interior $`s_*`$ with $`F_0(s_*)\ne0`$ leaves $`-F_0(s_*)P g'(s_*)/k^2+O(k^{-2})`$ after the first transfer. The Wronskian lower bound makes its magnitude $\Theta(k^{-1})$. The corresponding point cost diverges already in one dimension. This refers to the same free-field split in the driven variables. It is not an invariant assertion about every possible dressed detector. Turning the drive off smoothly and evaluating after the pulse are essential.

## 6. Numerical check

Run `python -B check.py` with NumPy. The [log](results.txt) separates exact inequalities from the numerical estimate. Signed shell multiplicities at $|n|^2=j$ are counted by adding one square at a time with integer arrays. There are 15,179,652,248 nonzero vectors up to radius 1536. Time integration is RK4 on $(g,Pg'/(k C_0),I)$ with a continuous extension of the normalized equations to $k=0$ for interpolation only. Degree-11 local interpolation of $k^4 I$ in radius is checked against eight directly integrated noninteger radii. The time grid is doubled twice and the Wronskian monitored.

| Radius | Numerical partial $\Gamma_{\rm point}$ |
|---:|---:|
| 32 | $1.9834\times10^6$ |
| 128 | $2.2434\times10^{10}$ |
| 512 | $8.4359\times10^{10}$ |
| 1536 | $8.92795\times10^{10}$ |

The stated tail estimate uses the upper cube inequality times $2\mathcal A\eta^2(2.9\times10^6+7.5\times10^9/(\kappa N))^2/\kappa^5$, using $C_0>1$. It excludes time integration, interpolation and floating-point errors. Reducing the receiver amplitude to roughly $3.3\times10^{-6}$ of nominal would bring this model's exponent near one while also reducing any linear signal by the same amplitude factor. That tradeoff is separate from the physical problem of confining the source.
