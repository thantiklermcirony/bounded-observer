# When the size of the verifier forces independence

**Bounded Observer R531 · Mathematical draft for review**  
[Matrix checks, error calculations and counterexamples](small.py)

A verifier can test a 16-bit record by asking one of just 17 possible questions. If its complete quantum memory has at most 17 dimensions and it is calibrated perfectly on every word, no reader can hold advance information about its question beyond the word itself. A single additional dimension can defeat this guarantee. Five qubits have 32 dimensions, so the number of qubits alone is insufficient.

## 1. What the experiment supplies

A fresh word $U$ is uniform on the $N=2^n$ binary words, $n\ge1$. Write $\chi_u(v)=(-1)^{u\cdot v}$ with binary arithmetic. Conditional on the word $u$, there may be **any** joint quantum state $\omega_u$ of verifier $Q$ and the three readers together $R$. Write $\rho_u,\sigma_u$ for its two marginals.

The dimension $D$ counts the verifier's entire retained system, including any controller or seed that can affect the subsequent question. The verifier uses one fixed measurement with effects $E_{v,y}$, $y=\pm1$, to return a mask $V$ and a sign $Y$. Fresh private randomness is allowed. Nothing else retained from writing or correlated with the readers may influence this operation. All later communication is restricted to the prescribed questions. Every trial counts.

The **small menu** is $`S=\{0,e_1,\ldots,e_n\}`$, where $e_i$ selects bit $i$. Perfect calibration means that for **each** $u$ the distribution of $V$ is uniform on $S$ and $Y=\chi_u(V)$ with certainty. This is a different task from R530's uniform distribution over all $2^n$ masks. Here a pooled histogram across words cannot establish calibration.

Draw fresh uniform $s,t$ independently of everything prepared. Send $s,t,V+s+t$ to three isolated readers, respectively. Their sign product must equal $Y$. A reader whose local word is $x$ can answer the character of $x$ at its own mask. If all three use the same $x$, the sign product is $\chi_x(V)$.

The zero mask matters. With only the unit masks, the word and its bitwise complement have opposite signs on the entire menu. The writer could give all readers the same representative of that pair and three random sign shares whose product corrects the orientation. Every proper subset of shares can be uniform. All trials then pass while no individual reader knows which word was written. More generally, any support of at most $n$ masks has affine span smaller than $n$, so some nonzero binary character is constant on that support. The same construction applies. This proves minimality of the menu size for a guarantee against this ambiguity.

## 2. The exact quantum minimum

The minimum is **$n+1$ dimensions**. At this minimum the verifier marginal is pure for each word, even if the joint preparation was otherwise unrestricted. Consequently $\omega_u=\rho_u\otimes\sigma_u$ for every $u$.

**Proof.** Fix $u$. Let $F_i=E_{e_i,-\chi_u(e_i)}$ be the effect for an incorrect sign at unit mask $i$. Every $F_i$ annihilates the support of $\rho_u$, since it is positive and has expectation zero there. For the neighbour $u+e_i$, that same effect has positive expectation, whereas all $F_j$ with $j\ne i$ have expectation zero. Pick a vector $v_i$ in the neighbour's support such that $F_i v_i\ne0$. All other $F_j$ annihilate this vector.

The $v_i$ are linearly independent modulo the common kernel of the $F_i$. Indeed applying $F_j$ to any linear combination in that kernel forces the coefficient of $v_j$ to vanish. Hence

```math
D\ \ge\ n+\mathrm{rank}\,\rho_u.
```

At $D=n+1$ the support of $\rho_u$ is a line. The projection onto its orthogonal complement tensored with reader identity has zero expectation in $\omega_u$. Positivity therefore places the entire joint state on the line tensored with the reader space, giving the asserted product. Only positivity of the correct unit-mask probabilities and zero sign errors were needed for purity. Uniformity is used to specify the reader test.

**Attainment.** In the orthonormal basis $|0\rangle,\ldots,|n\rangle$ store

$$
|\psi_u\rangle=\frac{|0\rangle}{\sqrt2}+
\frac1{\sqrt{2n}}\sum_{i=1}^n\chi_u(e_i)|i\rangle .
$$

With probability $1/(n+1)$ return mask zero and plus. Otherwise use the outer products of

$$
|f_{i,\pm}\rangle=\frac{|0\rangle}{\sqrt{2n}}\ \pm\ \frac{|i\rangle}{\sqrt2}.
$$

These outer products sum to identity. For each unit mask the correct conditional outcome before the zero-mask mixture has probability $1/n$ and the incorrect one has probability zero. This reaches the required law. It also shows why the verifier can be small. It samples one question and its answer together. It never has to answer a specified question chosen by somebody else after the write.

## 3. Two failure cases at perfect scores

**The minimum classical verifier can fail.** The classical cost is exactly $2n$ distinguishable states. For a lower bound, a retained state with $k$ possible nonzero masks in its output must fix the signs of those $k$ bits for all compatible words. It can cover at most $k2^{n-k}\le2^{n-1}$ of the $n2^n$ required word-index pairs. A state producing only the zero mask covers none. At least $2n$ states are required.

Choose an index $i$ uniformly and store $(i,u_i)$. Use the same independent zero-mask coin at readout. Otherwise return $e_i$ and the sign of $u_i$. This attains the classical minimum. During writing also give every reader the surrogate word $x=u_i e_i$. Its character agrees with the true word on both possible masks, so all readers win every trial. The best probability of recovering $U$ even with their three identical labels together is

$$
\frac1N\sum_x\max_u \Pr(x\mid u)
=\frac{1+n(1/n)}{N}=\frac2N .
$$

The zero label is certain at the all-zero word. Each of the $n$ unit labels has maximum probability $1/n$. At $n=16$ the best recovery probability is just $2/65{,}536$.

**One extra quantum dimension can fail.** For $n\ge2$ use orthogonal sectors of sizes two and $n$, totaling $n+2$. With probability $1/(n+1)$ choose the first sector, retain bit 1, and always ask $e_1$. Otherwise use the second sector with the exact quantum construction on the last $n-1$ bits, including mask zero. The resulting law is perfectly calibrated on every word.

Give each reader the sector and the retained portion of the word, padding the remaining positions by zeros for the character responses. The readers win every trial. Even joint word recovery is at most

$$
\frac{1}{n+1}\frac2N+\frac{n}{n+1}\frac12 .
$$

For $n=16$ this is less than 47.06%. Both examples use only ordinary correlations established at writing and fresh local operations during readout. They demonstrate the need for the *dimension* guarantee when the measurement itself is unknown.

## 4. If the verifier can make mistakes

Assume $D=n+1$ and the same fixed verifier measurement throughout. Suppose that, conditional on every word,

* the joint probability of each unit mask and its correct sign is at least $\alpha>0$,
* the probability of a wrong sign summed over all masks is at most $\epsilon$.

For $\epsilon<\alpha/n$ put

```math
g_*=(\sqrt{\alpha/n}-\sqrt{\epsilon})^2,\qquad
\delta=\min(1,\epsilon/g_*) .
```

Then $\lambda_{\max}(\rho_u)\ge1-\delta$ for every $u$. For larger errors take $\delta=1$, which is uninformative. With exactly uniform masks we can set $\alpha=1/(n+1)-\epsilon$ when positive.

### A spectral gap without a trusted measurement matrix

Fix $u$ again and define $`\Phi z=(\sqrt{F_i}\,z)_{i=1}^n`$ as a map into a direct sum of $n$ copies of the verifier space. Write $`M=\Phi^*\Phi=\sum_i F_i`$ and let $g$ be its $`n`$th largest eigenvalue. The orthogonal projection $P$ onto the first $n-1$ left singular directions of $\Phi$ satisfies $`\|(I-P)\Phi\|_{\rm op}\le\sqrt g`$.

Take $X_i=\Phi\sqrt{\rho_{u+e_i}}$ and let $\Pi_i$ select direct-sum block $i$. In Hilbert–Schmidt norm,

```math
\|\Pi_i X_i\|_2^2\ge\alpha,\qquad
\|(I-\Pi_i)X_i\|_2^2\le\epsilon,\qquad
\|(I-P)X_i\|_2\le\sqrt g .
```

The first two inequalities follow because only the $`i`$th sign changes at that neighbour. For the last, use $`\|\sqrt{\rho_{u+e_i}}\|_2=1`$. Define $`Z_i=\Pi_i X_i/\|\Pi_i X_i\|_2`$. The matrices $`Z_iZ_i^*`$ have unit trace and mutually orthogonal supports, so their sum is bounded by identity. Thus

```math
1\le n-\mathrm{Tr}\left(P\sum_i Z_iZ_i^*\right)
=\sum_i\|(I-P)Z_i\|_2^2
\le \frac{n(\sqrt g+\sqrt\epsilon)^2}{\alpha}.
```

The upper bound uses the triangle inequality on $X_i-(I-\Pi_i)X_i$. Rearranging yields $`g\ge g_*`$. Since $D=n+1$, all but one eigenvalue of $M$ are at least $`g_*`$. With $\mathrm{Tr}(\rho_u M)\le\epsilon$, the remaining line has weight at least $`1-\epsilon/g_*`$. This proves the purity estimate for mixed states and arbitrary positive measurement effects.

For the specific construction of section 2 one can do better. After conjugating by the diagonal signs of the word, $M$ has eigenvalues $0$, $n/(2(n+1))$ with multiplicity $n-1$, and $n/(n+1)$. The middle eigenvalue acts on combinations of the unit directions whose coefficients sum to zero. The remaining two-dimensional block has determinant zero and trace $n/(n+1)$. The unknown-measurement estimate above need not attain this stronger gap.

### How close to a product?

Use trace distance $`T(\omega,\tau)=\|\omega-\tau\|_1/2`$. The conditional joint state obeys

$$
T(\omega_u,\rho_u\otimes\sigma_u)
\le \Delta:=\sqrt{1-(1-\delta)^3}.
$$

Purify $\omega_u$ by adding a spectator to the readers. Across the verifier cut the pure state has Schmidt form $|\Psi\rangle=\sum_j\sqrt{\lambda_j}|j,j\rangle$. Denote the enlarged reader marginal by $\tau$. The overlap $\langle\Psi|\rho_u\otimes\tau|\Psi\rangle$ equals $\sum_j\lambda_j^3\ge(1-\delta)^3$. For a pure state and a general state $B$ the trace distance is at most $\sqrt{1-\langle\Psi|B|\Psi\rangle}$. Indeed two unit vectors have trace distance $\sqrt{1-|\langle\Psi|\phi\rangle|^2}$ by diagonalizing the difference of projections in their span. Average over an eigenvector decomposition of $B$ and use the triangle inequality and concavity of the square root. Discarding the spectator cannot increase trace distance, since any effect on the remaining systems is also an effect tensored with spectator identity. The maximum probability difference over effects equals the trace distance by taking the positive spectral projection of the state difference.

There is a useful sharper bound for a rare loss. Let $L$ be the conditional probability of any loss event in the true joint state, $L_{\rm prod}$ its probability under the product of the same marginals, and $J$ the effect for that event, extended by spectator identity. In the Schmidt decomposition write $|\Psi\rangle=\sqrt\lambda|1,1\rangle+|r\rangle$ with $\lambda\ge1-\delta$ and $`\|r\|\le\sqrt\delta`$. Then

```math
\sqrt\lambda\|\sqrt J|1,1\rangle\|\le\sqrt L+\sqrt\delta .
```

The product state assigns probability $\lambda^2$ to $|1,1\rangle$ and has residual mass at most $2\delta$. Consequently

$$
L_{\rm prod}\le L+\min\left(\Delta,2\sqrt{L\delta}+3\delta\right).
$$

This second estimate can remain useful when the square-root trace-distance correction is too large. The two inequalities also apply to the corresponding mean losses across words by concavity.

## 5. From measured wins to recovery of the fresh word

Let $\ell$ be the population loss rate scored against the verifier's actual sign. Let $\nu$ bound the mean across words of the total variation distance between the conditional mask law and the uniform law on $S$. For the same reader states under an independent, correct, uniform small-menu verifier, the loss rate is at most

```math
L_*=\ell+\min(\Delta,2\sqrt{\ell\delta}+3\delta)+\epsilon+\nu .
```

First replace the conditional preparation by the product of its marginals. This costs the correction derived above because the operations defining a loss compose to a single effect for each word. In the product model, correcting the sign changes the probability of losing by at most $\epsilon$. Coupling the conditional mask with the ideal one costs at most $\nu$, as the reader state is now independent of the choice given the word. These replacements leave the reader marginal unchanged.

There exist three local word measurements on that reader marginal whose probability $G$ of simultaneously recovering the actual $U$ satisfies

```math
\boxed{G\ge\left[1-(n+1)L_*\right]_+^2.}
```

For completeness, let $A_s,B_t,C_r$ be the readers' sign observables. Write $a_x=N^{-1}\sum_s\chi_x(s)A_s$ and likewise $b_x,c_x$. For $K_x=a_x\otimes b_x\otimes c_x$ put $D_x=|K_x|$. Then $\sum_x D_x\le I$. Indeed for three real contractions $3|abc|\le a^2+b^2+c^2$ by arithmetic and geometric means. Apply this in the joint spectrum of the separate factors at each $x$ and sum, using $\sum_x a_x^2=N^{-1}\sum_s A_s^2\le I$ and its analogues.

Averaging the three mask responses over independent $s,t$ leaves only common frequencies $x$. The ideal score bias is therefore

```math
w_*=\mathbb E_u\sum_x\left(1-\frac{2|u+x|}{n+1}\right)\mathrm{Tr}(\sigma_u K_x),
```

where $|u+x|$ counts differing bits. For $x\ne u$ the absolute value of the scalar coefficient is at most $\eta=(n-1)/(n+1)$. If $H=\mathbb E_u\mathrm{Tr}(\sigma_u D_u)$, then $`1-2L_*\le w_*\le H+\eta(1-H)`$. The squared coefficients $a_x^2,b_x^2,c_x^2$ define the three local word measurements after assigning any unused effect to a fixed word. Variance positivity yields $G\ge \mathbb E_u\mathrm{Tr}(\sigma_u D_u^2)\ge H^2$. This proves the formula.

At perfect calibration the slope of the bound on $H$ is sharp. Have all readers store the word with its first bit set to zero, and answer its characters. Their $H$ equals $1/2$ and they lose exactly when the first bit was one and the unit mask for it was drawn. The loss rate is $1/(2(n+1))$. This example does not assert sharpness of the final $G$ bound with errors.

## 6. Numbers for sixteen bits

Take exactly uniform conditional masks and an observed population loss of $0.0001$. The following are conservative calculations for an unknown fixed verifier measurement on exactly 17 dimensions. The error column bounds the verifier sign error **for each word**. No observations were collected.

| Verifier error bound | Upper bound on impurity $1-\lambda_{\max}$ | Upper bound on ideal loss | Lower bound on joint recovery |
|---:|---:|---:|---:|
| 0 | 0 | 0.000100 | 99.66% |
| $10^{-8}$ | 0.00000273 | 0.000142 | 99.52% |
| $10^{-7}$ | 0.00002749 | 0.000288 | 99.02% |
| $10^{-6}$ | 0.00028121 | 0.001280 | 95.69% |
| $10^{-5}$ | 0.00302811 | 0.010295 | 68.06% |

Each column is rounded separately, using the unrounded inputs to the final column. The [script](small.py) checks all 65,536 ideal input words at this length, the leakage controls, and mixed-state examples of the spectral and product inequalities. These checks do not certify physical isolation or provide finite-sample calibration. In particular, the per-word error limit and dimension bound need independent justification. The small menu reduces the number of possible verifier outputs while leaving a stringent calibration problem.
