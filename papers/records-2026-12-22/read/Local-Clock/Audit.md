[All studies](../../ORDER.md) · [Original source](../../collection/Local-Clock/Audit.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A sign check and an optimal four-setting readout

[Chapter guide](README.md) · [Wave test](Test.md) · [Calculation](../../collection/Local-Clock/audit.py) · [Results](../../collection/Local-Clock/audit.txt) · [Input bounds](../../collection/Local-Clock/bounds.py)

The six wave branches reproduce the eight-setting bit, including the sign of the relay. **Four settings suffice** to measure exactly the same witness with larger contrast. Both their number and contrast are optimal among randomized products of local binary observables measuring this specific witness with zero intercept in the signed correlation. For the chapter's conservative input bounds, this reduces the sufficient trial count from 135,000 to **48,000**.

A separate warning emerged. An asymmetric error in the final relay can put a separable state **above** the decision threshold. One independent shared random sign cancels that bias in the error model below.

## 1. Reconstruct the state before testing it

Write $W(u)=e^{iX(u)}$ and $`\omega(u,v)=2\mathrm{Im}\,\sum_k u_k\overline{v_k}`$ in annihilation coefficients. Here $A$ is the sender profile, $B$ the receiver derivative profile and $C$ twice the receiver version of $A$. For $s=\pm1$ and $D_i\in(0,B,C)$ the branch is $W(D_i)W(sA)|0\rangle$. The audit evaluates the full reduced density matrix from the ordered vacuum words

$$
\rho_{si,tj}=\tfrac16\langle0|W(-tA)W(-D_j)W(D_i)W(sA)|0\rangle.
$$

The product rule $W(u)W(v)=e^{-i\omega(u,v)/2}W(u+v)$ gives a phase at each multiplication, followed by the real factor $`\exp(-\|\sum u\|^2/2)`$. In particular the phase angle in this entry is

$$
\big[(s+t)\omega(A,D_i-D_j)+\omega(D_j,D_i)\big]/2 .
$$

Transpose the sender indices, with the order $(+,0),(+,1),(+,2),(-,0),(-,1),(-,2)$. Take $v=(0,0,1,-1,i,0)^T/\sqrt3$, $O=(vv^\dagger)^{\Gamma}$ and $q=\langle v|\rho^\Gamma|v\rangle$. As a sign check, the cross terms from $(+,2)$ with $(-,1)$ and from $(-,0)$ with $(-,1)$ are proportional to $-\sin(\omega(B,C)/2)$ and $+\sin(\omega(A,B))$ respectively. Both are negative at aligned arrival.

For each sign $s$ the independent relay uses the two branches $W(s\pi A)|0\rangle$ and $W(B/2)W(s\pi A)|0\rangle$ on a fresh field, with the receiver profile at the relay time. The upper right entry of its reduced qubit is

```math
\tfrac12\exp(-\|B\|^2/8)\exp(-is\pi\omega(A,B)/2).
```

Thus measuring **minus** Pauli $Y$ returns mean $\eta s$ with $`\eta=\exp(-\|B\|^2/8)\sin(-\pi\omega(A,B)/2)`$. The receiver's sign matters.

[The program](../../collection/Local-Clock/audit.py) imports the wave amplitudes from [arrival.py](../../collection/Local-Clock/arrival.py). It computes both density matrices by ordered products, uses local effects $(I\pm M)/2$, and sums the joint probabilities of all signs including the relay. It also reconstructs the original eight products directly from the three occupied entries of $v$. All sixteen rounded rows in [arrival.txt](../../collection/Local-Clock/arrival.txt) agree. Six cases including position shifts agree within $10^{-10}$ on doubling the retained frequency range. These are numerical comparisons in the massless reference. They share the smearing routine and cannot independently validate the underlying field model or its analytic error bounds.

## 2. Use the two-dimensional part of the clock

Put $t=|2\rangle$, $h=(-|0\rangle+i|1\rangle)/\sqrt2$. Then $v=(|+\rangle t+\sqrt2|-\rangle h)/\sqrt3$. Use ordinary Pauli matrices $X,Y,Z$ in the sender basis and $X_c,Y_c$ in the ordered clock basis $(t,h)$, extended by zero on the unused direction. Put $P_t=tt^\dagger,P_h=hh^\dagger$. Take the following four terms.

| Weight $w$ | Sender $M$ | Receiver $N$ |
|---:|:---|:---|
| $1/3$ | $I$ | $P_t/2+P_h$ |
| $1/3$ | $Z$ | $P_t/2-P_h$ |
| $\sqrt2/6$ | $X$ | $X_c$ |
| $\sqrt2/6$ | $Y$ | $Y_c$ |

Expansion gives $O=\sum w M\otimes N$. The two positive transverse terms reflect the sender transpose. Every local observable is a Hermitian contraction. The weight sum is $\lambda=(2+\sqrt2)/3$. Preload matching classical setting registers with probabilities $w/\lambda$, independent of the experiment. Each site uses its ordinary binary measurement, with effects $(I\pm M)/2$ or $(I\pm N)/2$. Thus zero eigenvalues give a fair binary result. No trial is discarded. Each effect $F$ can be written to a ready bit by the local unitary with blocks $\sqrt{I-F},\sqrt F,\sqrt F,-\sqrt{I-F}$ in row order. These are alternative finite internal matrices under the chapter's control assumptions. Preparing the shared settings, assigning their probabilities and implementing the local matrices remain apparatus inputs.

Relay the sender result and write one for a negative product with the receiver result. Independence of the relay field and its common contrast give

$$
p_1=\frac12-\frac{\eta q}{2\lambda}.
$$

The earlier eight-setting decomposition has weight sum 2. The new contrast gain is $2/\lambda\simeq1.757$. In the aligned massless comparison $q=-0.091935158$ and $p_1$ increases from **0.521659885** to **0.538064200**. The lowest eigenvalue of $\rho^\Gamma$ is about $-0.110185$. The fixed vector therefore leaves room for other witnesses.

### Why the four-setting decomposition is optimal in its class

Compress any proposed product decomposition of $O$ to the two clock directions $(t,h)$. This preserves the contraction bounds. Write each resulting term's local factors as $a_0 I+\mathbf a\cdot\boldsymbol{\sigma}$ and $b_0 I+\mathbf b\cdot\boldsymbol{\sigma}$. Then $`|a_0|+\|\mathbf a\|\le1`$, and likewise for $b$. The linear functional on product tensors defined by

$$
L(a\otimes b)=a_0b_0-a_0b_z-a_zb_0+\mathbf a\cdot\mathbf b
$$

has absolute value at most one on every allowed product by the triangle and Cauchy–Schwarz inequalities. On the compressed witness

$$
O_{\rm sub}=\tfrac14(I\otimes I+Z\otimes Z)
-\tfrac1{12}(I\otimes Z+Z\otimes I)
+\tfrac{\sqrt2}{6}(X\otimes X+Y\otimes Y)
$$

it evaluates to $\lambda$. Hence any such decomposition needs total absolute weight at least $\lambda$. Its real Pauli coefficient matrix also has rank four, since the $I,Z$ block has determinant $1/18$ and both transverse coefficients are nonzero. A product contributes rank at most one, proving the setting lower bound. The table attains both bounds. This argument allows any local binary effects in a randomized product with common relay contrast. It does not optimize changes of witness, affine recentering, adaptive communication or joint quantum measurements.

## 3. Control the false positive from asymmetric relay errors

After the ideal wave relay, suppose a positive sign flips with probability $e_+$ and a negative sign with probability $e_-$. Require the two probabilities to be independent of setting, local results and any shared randomization once the incoming raw sign is fixed. The mean delivered for an input sign $s$ is

$$
(1-e_+-e_-)\eta s+(e_--e_+).
$$

The second term can create false positives. Take the product state $|-\rangle t$ with $q=0$. For the four settings the weighted receiver mean is $1/(3\lambda)$. With $e_+=0.30,e_-=0$, the ordinary bit reaches $1/2+0.05/\lambda=0.543933983\ldots$ even on this separable state.

**Repair.** Prepare one further fair shared sign $u$, independent of the setting, state and relay. Send $us$ and multiply the received result by $u$ before forming the product. Averaging cancels the offset exactly. The corrected expression is

$$
p_1=\frac12-\frac{(1-e_+-e_-)\eta q}{2\lambda}.
$$

The product control now gives exactly one half. A positive common attenuation preserves the separable ceiling. Setting-dependent attenuation can reweight the witness. If each setting's effective contrast is within $\delta$ of a common nonnegative value, the change in the final probability is bounded by $\delta/2$. Indeed each product expectation has absolute value at most one, and the normalized setting weights sum to one. The separable ceiling then becomes $1/2+\delta/2$. The random sign cannot repair a direct correlation between the two field channels.

## 4. Conditional finite-sample bounds

Use [the chapter's bounds](../../collection/Local-Clock/bounds.txt) at total mismatch at most $1/50$, weakened to $q\le-0.04$ and $\eta\ge0.87$. The audit uses $\lambda<1.1381$ and rational arithmetic for the following sufficient rules. Declare positive strictly above the tabulated fraction of ones.

| Additional sign flips | Excess above one half exceeds | Threshold | Independent trials |
|---|---:|---:|---:|
| None | 0.015288 | 0.5075 | 48,000 |
| $e_++e_-\le0.30$ with the shared sign | 0.010702 | 0.5053 | 95,000 |
| Same, plus $\delta=0.001$ contrast uncertainty | 0.010202 | 0.5053 | 116,000 |

The last row uses a separable ceiling of 0.5005. At the corresponding separable ceiling and under the stated alternative each one-sided error bound is below $1/200$ by Hoeffding's inequality. The check lower-bounds the exponential by a finite positive series. These counts assume independent preparations, accurate settings and controlled errors. Run **python -B audit.py** with NumPy in this directory to reproduce [the output](../../collection/Local-Clock/audit.txt). The numerical rows and the conditional rational inequalities are separate checks. No trials were conducted.
