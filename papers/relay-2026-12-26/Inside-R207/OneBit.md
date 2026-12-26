# One fixed binary measurement for all the scalar collision blocks

**Daniel John Murray · The Bounded Observer · R207 · 26 December 2026 · Research draft**

[Guide](README.md) · [Locality estimate](Reference.md) · [Arbitrary angular momentum](Reconstruction.md) · [Checks](Checks.md)

Can we leave the measurement unchanged, even when the law under test, the particle count and the comparison wave all change? Yes, at the price of a vanishing signal per trial. The resolution obstruction in [Resolution §5](Resolution.md) still applies.

## 1 · Assumptions and claim

Use the local massive spin-zero field, particle calibration and wave isometries of [Reference §1](Reference.md). Take the local algebras in the covariant vacuum representation as in [Cluster §1](Cluster.md). Both direct sums $W^\pm$ are isometries, so distinct incoming sectors are orthogonal and distinct outgoing sectors are orthogonal. Scattering between different sectors is allowed. Use coherent incoming preparations and unconditional counts as in [Reconstruction](Reconstruction.md). Coherent alternatives must lie in an allowed charge sector.

**Claim.** One binary effect given by the same scalar formula on every outgoing sector of three or more of the specified particles suffices to determine all blocks $S_{rn}$ with $r\ge3$ between permitted internally scalar tests. With the [one-extra-particle construction](Spectator.md), it determines all $S_{bn}$ of this species for $b,n\ge2$ for which those comparisons can be made, up to the common free calibration. In particular the complex two-to-two law needs only three incident particles at a time and one fixed outgoing rule.

The data are a family of probabilities from repeated trials with known input settings. An individual bit cannot specify an operator. The experiment still needs precise sources and calibrated instruments.

## 2 · The reader

Let $H_r$ be the sum of squared rest energies in mass units in [Reference §1](Reference.md). Define

```math
 d(x)=\sum_{j=1}^\infty 4^{-j}\cos(2^j x),\qquad
 M=\sum_{r\ge3}W_r^+ d(H_r)(W_r^+)^*,\qquad E=\tfrac12 I+M .
```

The operator sum is an orthogonal direct sum, zero for $M$ on the complement. Since $|d|\le1/3$, $E$ is a positive effect with values between $1/6$ and $5/6$. The derivative series converges uniformly since $\sum 2^{-j}=1$. Thus the rule has a continuous first derivative and Lipschitz constant at most one. It is symmetric under particle exchange and independent of origins, boosts and spatial axes.

On an accepted outgoing event return plus with probability $1/2+d(H_r)$. Return a fair bit elsewhere. One implementation draws an integer $j\ge1$ with probability $3\cdot4^{-j}$, then uses $1/2+\cos(2^j H_r)/3$. The choice need not be stored. The mean frequency is three, although the possible frequencies are unbounded. The rule is fixed, including the distribution of the draw. Section 5 considers a finite implementation.

## 3 · The rapid estimate

Take any unit test input $F$ in sector $n$ and a unit comparison packet $G$ in sector $r\ge3$. First take $G$ smooth and compactly supported off all exceptional sets in [Reference §3](Reference.md). For real $t$ put $G_t=e^{itH_r}G$. By the joint packet estimate, for each integer $N>0$,

```math
 \rho(t)=\|(W_r^--W_r^+)G_t\|\le C_N(G)(1+|t|)^{-N}.
```

Here $t$ is a phase parameter. The time integral in the proof of the estimate runs over the whole real axis. Both signs give the same geometric separation. For this rate use the Lorentz averaging and finite shell-patch division in [Cluster §3.4](Cluster.md), then the full-rank bound and the integrated commutator estimate of Reference §§2–3. A mere norm approximation of a rough packet would lose the rate. Constants can depend on the candidate theory and packet.

Let $`B=(W_r^+)^*W_n^-`$ and let $I_{rn}$ denote identity for $r=n$, zero otherwise. The key observation uses the same norm estimate a second time,

$$
 u(t)=\langle(B-I_{rn})F,G_t\rangle
     =\langle W_n^- F,(W_r^+-W_r^-)G_t\rangle,\qquad
 |u(t)|\le\rho(t).
$$

The entire unknown response, after the known free term is removed, is rapidly small at high frequency. This requires no smoothness of $BF$ and no regularity assumption on a scattering kernel.

## 4 · Recovering the missing number

Take $L=2^k$ for $k\ge1$. Prepare normalized versions of $F+\lambda G_L$ in the incoming direct sum for $\lambda=1,-1,-i,i$. Write $N_\lambda$ for the known squared norm before normalization and $p_\lambda$ for the probability of the plus bit. Put $Q_\lambda=N_\lambda(p_\lambda-1/2)$. Set $Q=0$ for a zero vector. The factor differs from the sign convention of [Reconstruction §1](Reconstruction.md) because we measure $E-I/2$. Polarization, with inner product linear in the second slot, gives

$$
 Z_L=\frac{Q_1-Q_{-1}+i(Q_{-i}-Q_i)}4
     =\langle W_n^- F,M W_r^-G_L\rangle .
$$

Replace $W_r^- G_L$ by $W_r^+ G_L$. The cost is at most $\rho(L)/3$. Orthogonality of outgoing sectors leaves only the $r$ term, even though the detector does not change between sectors. Subtract a computable quantity,

$$
 Y_L= Z_L-\langle I_{rn}F,d(H_r)G_L\rangle
 =\frac12\sum_{j\ge1}4^{-j}
      [u(L+2^j)+u(L-2^j)]+e_L,
 \quad |e_L|\le\rho(L)/3 .
$$

The term with $j=k$ and the minus sign is $u(0)/(2L^2)$. Every other argument has absolute value at least $L/2$. The weights sum to at most $1/3$. If $R(a)=\sup_{|t|\ge a}\rho(t)$, then

$$
 \left|Y_L-\frac{u(0)}{2L^2}\right|
 \le \frac{\rho(L)+R(L/2)}3,\qquad
 \boxed{\displaystyle\langle BF,G\rangle
 =\langle I_{rn}F,G\rangle+\lim_{k\to\infty}2L^2Y_L .}
$$

Conjugate for the conventional outgoing bra. Within the same sector free interference could otherwise be mistaken for an interaction. For different particle counts no free subtraction is needed.

**Extension.** Smooth comparison packets on the good sets are dense. For internal spin zero take smooth rotation-invariant cutoffs in the common rest frame and a sufficiently narrow common envelope of total boost. The bad rest configurations are contained in the sets of equal energies or parallel momenta for a pair, including zero momenta. They are null on the full rest momentum coordinates with the last momentum fixed by balance, by the same analytic test as Reference §3. Compact good sets have positive margin, which persists for small boosts. Rotational averaging and symmetrization preserve the rest exclusions. Invariant matrix elements with matching total envelopes depend only on the envelope norm on each mass fiber by covariance, as in Cluster §3.4. This permits a different small boost neighborhood for each compact approximation. Use density **after** reconstructing each matrix element. The scattering operators are contractions.

Finally take the normalized lifted packets of [Spectator](Spectator.md) at each fixed delay. Approximate their comparison side in the good class, reconstruct, remove the approximation, and only then send the delay to infinity. The contraction with internal spherical harmonics in [Reconstruction §3](Reconstruction.md) supplies every allowed spin and multiplicity. No rate uniform in the delayed packet has been assumed. The stronger half-norm contrast guarantee for a **varying** measurement in Reconstruction §4 does not transfer to this proof. [Setting](Setting.md) gives a second fixed rule which recovers that guarantee using a different input family and a discontinuous measurement.

## 5 · What a finite observer pays

If each measured probability has absolute error at most $\epsilon$, each component of $Z_L$ has error at most $\epsilon$ because opposite norms sum to four. Allow also an absolute complex error $\eta$ in the calculated free subtraction. The error in the inferred matrix element is bounded by

```math
 2L^2\left(\frac{\rho(L)+R(L/2)}3+\sqrt2\,\epsilon+\eta\right).
```

At fixed smooth $G$, the first contribution tends to zero faster than any inverse power. The data errors must decrease as well. With independent trials, fixed target precision on the rescaled answer and fixed confidence, a sufficient sample budget from the Bernoulli variance bound and a union bound grows as $L^4$ for the statistical part. This is a sufficient scaling for this estimator. It gives no lower bound on all measurements.

If each of the two physical remainder terms before scaling is at most $C/L^3$ and total additional error is at most $\nu$, the bound simplifies to $4C/L+2L^2\nu$. For $`0<a<8C`$, $1024 C^2\nu\le a^3$ suffices for a dyadic scale with error at most $a$. Take the first power of two at least $8C/a$. The strict upper restriction on $a$ ensures the scale is at least two. [Comb.lean](Comb.lean) checks this arithmetic, including the general bracketing step. A known value of $C$ is needed for a useful setting.

* Truncate the sum after $J$ terms and make the omitted trials fair. The change of a probability is at most $4^{-J}/3$. Taking $J=2k$ makes this negligible after scaling. At fixed $J$ and $k\to\infty$ the matching frequency eventually disappears. With the corresponding free subtraction the estimate then tends to zero for the interaction contribution.
* An error at most $\Delta$ in $H_r$ costs at most $\Delta$ in a probability by the derivative bound, on correctly classified events. A bound $o(L^{-2})$ suffices here. Missing channels, phase errors and classification errors need separate bounds. On a finite energy window only finitely many massive particle counts are possible. [Rooms](Rooms.md) treats their individual projections by separated cells. A finite joint readout can assign each accepted tuple its own weight using the same cells and the same total-energy band. Approximate each sector on a finite code and sum the finitely many error bounds.
* The fixed rule assumes arbitrarily fine calibration as the family of trials grows. A fixed finite table of probabilities cannot be substituted without another argument. This distinction resolves the apparent conflict with the vanishing contrast in [Resolution](Resolution.md).

The [simulation](comb.py) computes probabilities by evolving all four superpositions in a synthetic two-sector system and includes a permanently truncated rule. [Results](comb.txt). The field-theoretic estimate is a paper argument. Whether a local autonomous apparatus can produce the required comparisons remains open.

## 6 · A second construction using corners

This independent check also illustrates how sensitive ideal uniqueness can be to the response shape. Replace the phase coordinate by $x=H_r/(1+H_r)$ on $(0,1)$. The transverse gradient merely gains a positive scalar bounded away from zero on compact patches. Define

```math
 d_*(x)=\sum_{j\ge1}2^{-j-1}|x-q_j|
```

for a dense sequence of distinct rationals $q_j$ inside the interval, and use $E=I/2+M$ with $`d_*`$ in place of $d$. Its right derivative minus its left derivative at $q_j$ is $2^{-j}$ by dominated convergence on difference quotients. The probability lies in $[0,1]$.

Push the integrable product $`\overline{(B-I_{rn})F}\,G`$ forward to $x$. It has an integrable density $v$ by Reference §4, supported on a compact subinterval. Its Fourier coefficients, with phase $e^{2\pi i k x}$ for all integer $k$, are rapidly decreasing by §3. Hence $v$ has a smooth periodic representative. Indeed the Fourier series and all differentiated series converge absolutely, and uniqueness follows by testing against the dense trigonometric polynomials. The same replacement and subtraction as §4 give the coefficients of $`d_* v`$ plus a rapidly decreasing sequence. Inverting therefore gives $`d_* v`$ plus a smooth nuisance function. The derivative jump at $q_j$ is exactly $2^{-j}v(q_j)$. This determines $v$ by continuity and hence its integral $u(0)$. [Kink.lean](Kink.lean) checks the derivative and dense-set implications under the stated differentiability and corner hypotheses. The argument does not make numerical differentiation of noisy records reliable.
