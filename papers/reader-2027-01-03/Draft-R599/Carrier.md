# Recovering a record in the presence of a repeating carrier

**R599 · A common decoder for a bounded quadratic spatial response**

[Construction in R598](../Draft-R598/Many.md) · [Rate criterion](../Draft-R598/Rate.md) · [Checks](carrier.py) · [Results](carrier.txt) · [Supporting inequalities](Carrier.lean)

The repeated pattern used to prepare the reader is identical across all the logical alternatives. It can therefore contribute a large, data-independent displacement to the fields. In a quadratic channel it can still affect the answer. Its cross term with the variable part of the pattern acts as a phase with alternating sign. The decoder must handle that phase **without being given the gas label**.

## 1. What is sufficient?

Keep $M=N/4$ even, the units $`h_*=17.56406/3200000`$ and the R598 four-site register. Bit $s_i$ has centered value $t_i=s_i-1/2$. Use the uniform superposition of all words of weight $M/2+n$ to represent total $`h_* n`$ with $|n|\le10000$. The stored signal is the phase of that total. We study the spatial channel after removing the intended signal. On a pair of words its multiplier is
$$
 \exp\left[-(s-s')^T H_j(s-s')+
 i(f_j(t)-f_j(t'))\right],\qquad
 f_j(t)=t^T B_jt+q_j\sum_i(-1)^i t_i .
$$
The finite family indexed by $j$ is specified before the experiment. The actual index is hidden. The real symmetric circulants $H_j\ge0$ and $B_j$ can depend on $M$. The assumptions below hold uniformly for all sufficiently large $M$.

1. $`\|H_j\|\le a`$ and $`\|B_j\|\le L`$ for fixed finite constants, with no smallness condition.
2. $`|(B_j)_{0,M/2}|\le 1/2`$. Section 2 explains why ordinary sampled spectra on a fixed interval satisfy this for large arrays.
3. The possible values $z_j=e^{iq_j}$ lie in a known compact set $Z$ on the unit circle with $\sigma=\min_{z,w\in Z}|z+w|>0$. A common calibrated rotation into an open semicircle with a positive margin suffices. A finite set of directions containing no opposite pair also works even if it spans more than a semicircle.

**Result.** There is one recovery for the family, with constants independent of the actual label and $M$, satisfying
$$
 1-F_{{\rm e},j}\le \min\left(1,\frac{d^2}{M}\sum_n p_n n^2\right).
$$
Here $F_{{\rm e},j}$ is the squared overlap with the ideal output including a purifying reference. The bound allows arbitrary logical input populations $p_n$. No direct readout of a field, extra test copy or pilot storing the gas label is needed. All corrections act on the internal register after the write and preserve its logical total during calibration. The collective decoder and common calibrations can depend on the allowed family. We assume unrestricted joint quantum operations and no error in implementing them.

This is an asymptotic statement within the specified quadratic spatial model. It does not infer the spectral bounds or a suitable set $Z$ from finite memory alone. The constants from the general proof can be extremely large. Section 7 gives a separate quantitative example under much sharper assumed bounds. Section 8 exhibits a physical-channel ambiguity when the phase condition is dropped.

## 2. Why there is only one alternating phase

Write $c=(A+B')/2$, $\delta=B'-A$, with the two allowed level strings $A,B'$ of [Many](../Draft-R598/Many.md). In integer units each block is $(-1)^i c+\delta t_i$. For a signed spatial frequency indexed by $m$ put $\theta_m=2\pi m/N$, $l_m=1000m/N$ and $\widehat u(\theta)=\sum_{h=0}^3 u_h e^{ih\theta}$. Only indices $m\equiv M/2\pmod M$ see the fixed carrier. Its Fourier coefficient there is $M\widehat c$. The variable coefficient is $\widehat\delta\sum_i t_i e^{2\pi i m i/M}$. Thus the carrier drops out of **differences** of spatial sources. For the scalar quadratic phase the square of the carrier alone cancels, but the cross term gives

```math
 q_j=\frac{2h_*^2}{4}
 \sum_{m\equiv M/2\bmod M} W_{l_m}^2\Lambda_{j,|l_m|}
   \Re(\overline{\widehat c(\theta_m)}\widehat\delta(\theta_m)).
```

Sum over the retained signed indices. For $2\le|l|\le500$ these are $\pm125,\pm375$. The convention here is the [two real quadratures](../Draft-R597/Band.md) per positive frequency, represented by one term for each sign. Even at 500 one takes the actual projected quadrature weight, with no extra carrier line.

At block frequency $r$, the eigenvalues of $(H_j,B_j)$ are the respective sums

```math
 \frac{h_*^2}{4}\sum_{m\equiv r\bmod M}
 |\widehat\delta(\theta_m)|^2W_{l_m}^2
 (C_{j,|l_m|},\Lambda_{j,|l_m|}).
```

These formulas follow by expansion using a unitary Fourier basis on $M$ blocks and the $1/N$ scale in the spatial quadratic form. The sign of $q$ changes with a one-block relabeling and the common calibration must use the same convention.

On a fixed bounded frequency interval the number of aliases in this sum stays bounded. If the two response functions are bounded and piecewise continuous there, the norms therefore stay bounded. The antipodal matrix entry of $B$ is the alternating mean of its eigenvalues. In the physical-index sum it is a constant times $M^{-1}\sum_m(-1)^m g(m/N)$ for a bounded piecewise continuous function $g$. The even and odd Riemann sums have the same limit. Hence the entry tends to zero, including when a particular endpoint appears only on one of the two grids. This argument requires the functions to be fixed as $M$ grows or an equivalent uniform control. A bound on the norms alone does not force a small antipodal entry.

For the R597 linear response the required regularity follows on a fixed compact positive-frequency interval whenever the six central trajectories and their coefficients are regular. The constrained launch map has only a $1/l$ inversion there. The finite-time variational equations have continuous coefficients in $l$ and the integral equation gives continuity by iteration or Grönwall. This argument does **not** give useful numerical caps at high frequency. It excludes a singular extension to zero or an unbounded frequency limit from its conclusions.

## 3. A common correction for strong quadratic phases

At a fixed label suppress $j$ in the notation. A bit flip tests the off-diagonal part of one row of $B$. Its mean complex response can vanish for a single large coupling. First undo one known common quadratic phase $t^T C t$ as follows. Let $J$ be the number of allowed labels, and let
$$
 P=\lceil4JL^2\rceil .
$$
Mark every nonzero offset $r$ where at least one $`|(B_j)_{0r}|>1/2`$. At most $P$ are marked since each row has squared norm at most $L^2$. They come in pairs $r,M-r$ by symmetry, as the antipode is unmarked. For each pair choose a single $c_r=c_{M-r}$ in $[0,\pi)$ so every

```math
 |\cos((B_j)_{0r}-c_r)|\ge 1/(4J).
```

For each label avoid the arc within $\pi/(8J)$ of its cosine zero on the circle of length $\pi$. The total excluded length is at most $\pi/4$, and $\sin(\pi/(8J))\ge1/(4J)$. Set all other entries to zero. Complete the row to a real symmetric circulant $C$. This is a finite calibration of the whole family and uses no input-specific choice. The controller needs sufficiently accurate knowledge of all strong entries. Merely knowing an upper norm bound without their locations and phases does not implement this construction.

Let $B$ now denote the residual $B_j-C$, with $`\|B\|\le U=L+\pi P`$. Write $T=B-B_{00}I$, $v$ for its row with the diagonal deleted. Then

```math
 \|T\|\le 2U,\qquad \|v\|_2\le U,\qquad |\sum_r v_r|\le 2U .
```

The last inequality uses the constant eigenvector. For independent fair signs $z_r=\pm1$ the mean flip factor obeys

```math
 \chi=\mathbb E\exp(i v\cdot z)=\prod_r\cos(v_r)
 \ \ge\ (4J)^{-P}\exp(-L^2)=:\chi_*>0 .
```

Indeed each marked pair contributes a square. At unmarked positions $\cos x\ge1-x^2/2\ge1/(1+x^2)\ge e^{-x^2}$ for $|x|\le1/2$. The upper bound on the sum of the unmarked squares uses the original row. There is no product over labels.

## 4. The actual bits have a fixed total

Let $m_k$ be the same complex mean conditional on exactly $k$ ones among the $M-1$ signs. For the central steps used by the decoder, $|k-M/2|\le10000$. We need

```math
 \Re m_k\ge\chi_*/2,\qquad |\Im m_k|=O(1/M).
```

Here is a direct comparison. For any population $j$ among the other signs let $w=v\cdot z$. Its second moment satisfies
$$
 \mathbb E w^2\le \frac{M-1}{M-2}U^2+
 \left(\frac{2j-M+1}{M-1}\right)^2(2U)^2 .
$$
The sign covariance is zero in the constant direction and scalar in the orthogonal subspace by exchangeability. Its trace is at most $M-1$, proving the estimate.

Uniformly choose one of the remaining negative signs and flip it. This couples the two uniform populations $j,j+1$. Using $|e^{2ix}-1-2ix|\le2x^2$ and $\sum_{z_i=-1}v_i=(\sum v_i-w)/2$ gives
$$
 |m_{j+1}-m_j|
 \le\frac{2U+\sqrt{\mathbb E w^2}+2U^2}{M-1-j}
 \le\frac{A}{M},\qquad
 A=(4U+2U^2)/.39
$$
for $.4M\le j\le.6M$, $M\ge250000$. Complementing all signs takes $m_k$ to its conjugate $m_{M-1-k}$. Telescoping over at most 20001 steps proves $|\Im m_k|\le20001 A/(2M)$.

Now average $m_j$ for $j$ binomial with $M-1$ trials and probability one half. The result is exactly $\chi$. The probability of falling outside $[.4M,.6M]$ is below $26/M$ by Chebyshev. On the remaining interval telescope to $k$ and apply the binomial variance bound. Thus
$$
 |m_k-\chi|\le A\big(10001/M+1/(2\sqrt M)\big)+52/M.
$$
This proves the required positive real part for large enough $M$. The crude constants explain why this proof of existence is weaker than a practical device estimate.

## 5. Concentration and phase-aware transport

Use the [R598 environment representation](../Draft-R598/Many.md#4-transport-between-populations). For each gas label use a real Gaussian $g$ with covariance $2H$. The normalized weight-$`k`$ vector $v_k$ carries the phase $f(t)+g\cdot t$. Integration over $g$ supplies the inaccessible environment. In each adjacent pair of sectors use
$$
 L_k=\frac2M\sum_i r_i \sigma_i^+ .
$$
Here $\sigma_i^+$ raises a zero bit to one and annihilates a one. For the unsplit decoder take $r_i=1$. For a split decoder use twice the indicator of either even or odd sites. Write $\rho=\max r_i$, either 1 or 2. All maps are padded to square dimension with zero entries before taking their unitary polar extensions.

Set $c_k=2\sqrt{(M-k)(k+1)}/M$. The amplitude ratio of $L_kv_k$ to $v_{k+1}$ divided by $c_k$ is exactly

```math
 F=K^{-1}\sum_{i\in S} r_i e^{-i(g_i+q(-1)^i+w_i)},\qquad
 w_i=2(Tt)_i ,
```

with $S$ the set of ones in the output and $K=k+1$. For the adjoint ratio at weight $k$, use the positive sign in the exponential, take $S$ to be the set of zeros and $K=M-k$. Both originate from listing the possible flips. After specifying the chosen bit, the other bits contain exactly $k$ ones in both calculations. Put $D_0=H_{00}$. By circulant symmetry the two means are conjugates. In the raising direction they are

```math
 e^{-D_0}\overline{m_k}\ \times
 \begin{cases}
  \cos q & \text{all positions},\\
  e^{-iq}& \text{even positions only},\\
  e^{iq}& \text{odd positions only}.
 \end{cases}
```

A bound uniform in the alternating angle is

```math
 \mathrm{Var}\, F\le
 \frac{\rho^2}{K}\left[2a+\frac12(2+7b+4b^2)^2\right],
 \qquad b=2U .
```

Here are the details including correlations. At fixed $S$, the Gaussian covariance of the phase factors has entries $e^{-2D_0}(e^{2H_{ij}}-1)$. The entrywise power of order $l$ of $H$ has norm at most $a D_0^{l-1}$ since entrywise multiplication by $H$ preserves positive order and sends the identity to $D_0 I$. Summing the exponential series gives norm at most $2a$, including the zero matrix by continuity. The squared norm of the coefficient vector in the sum is at most $K\rho^2$.

For the remaining variance, exchange a uniformly chosen $s\in S$ with a uniform $t'\notin S$. The variance of a function of a uniform subset is at most $K/2$ times the mean square change, by the reveal-and-transpose argument of [R598 section 7](../Draft-R598/Many.md#7-concentration-over-the-signs). Write $u_i=r_i\exp[\pm i(q(-1)^i+w_i)]$ before the exchange. For the unnormalized conditional sum, the removed and added terms cost at most $2\rho$ together. The other phases shift by $\pm 2T(e_{t'}-e_s)$. Their total second-order remainder is at most $4\rho b^2$. For the first order put $z=T^T(\mathbf1_S u)$. Its norm is at most $b\rho\sqrt K$. The root mean square of the two selected entries is bounded separately by $b\rho\sqrt{K/(M-K)}$ and $b\rho$. Deleting the removed summand costs at most $b\rho/2$ more, since $T_{ss}=0$ and $|T_{st'}|\le U$. Including the factor two gives at most $7b\rho$ because $K/M\in[.45,.55]$. Combining these costs, dividing by $K$ and applying the subset inequality gives the formula.

If all directions after one known rotation obey $\cos q\ge c>0$, take the unsplit map with that rotation undone. Otherwise take the two split maps and set $c=1$. Let $D_0\le D$ and $A_0$ be a positive uniform lower bound on $`e^{-D}c\,\Re m_k`$. In both cases the target scalar for the forward map is $c_k$ times its displayed mean with $m_k$ replaced by $\Re m_k$. The adjoint uses the conjugate target. Both squared residual norms divided by $c_k^2$ are bounded by the variance bound plus $(20001 A/(2M))^2$. By the [polar transport inequality](../Draft-R598/Dicke.lean) after absorbing the unit scalar phase, each unitary polar map takes $v_k$ to its target unit phase times $v_{k+1}$ within $d_0/\sqrt M$, where
$$
 d_0^2\ \ge\ \frac4{A_0^2}\left[
 \frac{\rho^2}{L_0}\left(2a+\frac12(2+7b+4b^2)^2\right)
 +\frac{(20001 A/2)^2}{M}\right],\qquad
 L_0\le K/M .
$$
Choose a fixed upper bound on the right throughout the size range in use. For the rotated unsplit map the target phase is one, so $d=d_0$ already works.

## 6. Remove a phase that spans more than a semicircle

Let $U_+,U_-$ be the two split polar maps for this step. Suppress the sector index. For the true $z=e^{iq}$ their target factors are $\bar z,z$. The unitary
$$
 W=U_+^\dagger U_-
$$
therefore satisfies $`\|(W-z^2)v_k\|\le2d_0/\sqrt M`$. It acts only on the reader. At each eigenvalue $w$ of $W$ choose any $\hat z(w)\in Z$ minimizing $|\hat z(w)^2-w|$. The same lookup is used for every gas. Then
$$
 \sigma|\hat z(w)-z|
 \le |\hat z(w)^2-z^2|\le 2|w-z^2|.
$$
The spectral theorem gives

```math
 \|(\hat z(W)-z)v_k\|\le 4d_0/(\sigma\sqrt M).
```

Consequently $U_+\hat z(W)$ transports adjacent populations with $d=(1+4/\sigma)d_0$. The [Lean file](Carrier.lean) verifies the scalar inequality and weighted finite sum. This is coherent functional calculus on a known unitary. No measurement result revealing a population is required.

For instance $`Z=\{1,e^{2\pi i/3},e^{-2\pi i/3}\}`$ has $\sigma=1$ and lies in no open semicircle. In that special case $\hat z(W)=W^\dagger$ is another valid choice with a better estimate, since $\overline{z^2}=z$. The nearest-root construction works with arbitrary separated finite candidate sets and compact uncertainty arcs with no opposite pair.

Transport to the central sector by consecutive maps or their adjoints, retaining the value $n$ coherently. The triangle inequality bounds the transported environment-inclusive residual at each total by $|n|d/\sqrt M$ relative to the central vector. Since different output totals are orthogonal, the squared norm for any input with a reference is at most $d^2\sum_n p_n n^2/M$. Projection onto the complement of the ideal state proves the claim. For the combined model the total-dependent homogeneous packet may be part of the reference for this step. The comparison with the uncut homogeneous packet and the lower rate in [Rate](../Draft-R598/Rate.md) then apply unchanged under their original assumptions.

## 7. A finite example with stated caps

Here assume $H$ has norm at most 1, $B$ after any common calibration has norm at most $.45$, and in the unsplit case a common rotation leaves $|q|\le.30$ radians. These are **conditional caps**, separate from the large-size proof. With $U=.45$ the conditional flip second moment at each required population is below $1.03 U^2$ since $|2k-M+1|/(M-1)<.081$. Thus $\Re m_k\ge1-.52U^2$. The same bound holds between $k$ and its reflected index. In that range $M-1-j\ge.45M$ for the differences in section 4, so one can use $A=4$ because $2U+1.02U+2U^2<4(.45)$. Take $A_0=.367(1-.52U^2)c$, with $c=1-.30^2/2$ or 1, respectively.

| Assumed size | $L_0$ | Unsplit $d$ | Split $d_0$ before direction correction |
|---|---:|---:|---:|
| $M\ge250000$ | .45 | 517 | 511 |
| $M\ge10^8$ | .499 | 80 | 146 |

The [rational checks](carrier.py) verify these loose constants. The corresponding error bound can exceed one for small registers. The calculations do not presume that the coupled material has these particular norm caps.

## 8. A genuine ambiguity and its size

Let two hypotheses have exactly the same spatial $H,B$ and other unwanted channel factors, with alternating angles differing by $\pi$. Then
$$
 e^{i\pi\sum_i(-1)^it_i}=(-1)^{|s|}=(-1)^{M/2+n}.
$$
The extra phase is logical parity $P|n\rangle=(-1)^n|n\rangle$ up to a common sign. This applies to **any** encoding supported in these bit sectors with the same required total, including superpositions of strings and unaffected ancillas. The two gas signals may themselves have different intended diagonal phases. Those cancel from the reference fidelity because the population matrix and the intended phase commute. In a Kraus representation one score is $\sum_\alpha|\sum_n p_n K_{\alpha,nn}|^2$, the other has $(-1)^n$ inside the sum, using the same channel including common recovery. This statement permits arbitrary recovery, and does not require an assumed polar decoder.

Write $p_e,p_o$ for the even and odd masses. Averaging the two scores removes their cross terms. For each $n$, the vector with components $K_{\alpha,nn}$ has norm at most one by trace preservation. Hence the mean is at most $p_e^2+p_o^2$ and the worst loss is at least $2p_ep_o$. It exceeds **0.499926** for the nominal R595 register. The bound is tight if parity is the only unwanted effect, because averaging the identity and parity gives this loss on either input.

The antipodal *matrix* entry also matters. Adding $\pi$ to a single opposite-offset coupling in a real symmetric circulant adds $2\pi t_i t_{i+M/2}$ per opposite pair to the phase. Each factor is $i(2t_i)(2t_{i+M/2})$. Multiplication gives a constant times $(-1)^{|s|}$, even with identical $q$. A family with uniformly bounded norm can therefore defeat recovery in the absence of the spectral regularity or small-antipode condition. These are counterexamples in the stated channel class. They do not assert that the six actual responses contain either pair. If the other disturbances differ, the receiver may have information for distinguishing the cases.

## 9. The full interval in this model

The [mode enclosures](transfer.txt) give $-99.934663\le q_j\le-99.930709$ radians on $[2,500]$ for the six gas histories with both carrier harmonics. Subtracting $-99.9327$ from all angles by a single alternating rotation leaves $|q_j+99.9327|<.0021$. Thus the unsplit construction applies with a cosine lower bound above $.99999$. Section 2 needs only bounded Riemann-integrable responses on this interval, since all even and odd subsums are Riemann sums with mesh tending to zero. Sections 3–6 give the asymptotic rate without the numerical caps of section 7. The argument covers the specified sampled spatial dynamics. It does not cover waves with arbitrary frequencies above the cutoff, nonlinear mixing with the carrier or a continuum limit of the material law.

[carrier.py](carrier.py) also constructs a small eight-bit sector decoder using polar decompositions and a spectral lookup. It checks the three phase directions of section 6, logical parity under a $\pi$ change and six strong quadratic tests near a zero of the uncorrected mean. These calculations use artificial channel coefficients and five neighboring totals. They check the algebra at finite size. The proof of the rate is analytic. [Carrier.lean](Carrier.lean) covers eight supporting identities and inequalities. No physical implementation or nonlinear spatial estimate is implied.
