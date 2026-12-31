# Can a question chosen after writing force a readable record?

**Bounded Observer R532 · Finite quantum theorem on paper**   
[Checks](late.py) · [Formal arithmetic](Four.lean) · [Connecting the record to a source](Trial.md)

A device reporting its own index can keep a hidden choice correlated with what the readers forgot. Give the device a question from outside the joint preparation. The price is a larger interface and a source of independent choices. Here we calculate what becomes recoverable even if the device is never calibrated.

## 1. Protocol and claim

Use a fixed joint finite quantum state on four sites $A,B,C,V$, with unrestricted finite dimensions, no cross-talk after distribution, no discarded outcomes and fixed local binary responses to the local inputs. Any mixed state and entanglement are allowed. All controller memories influencing responses count as parts of their sites. A setting is available only where specified. A fresh setting is independent of the **joint** preparation. The order of operations, isolation and independence are assumptions. This is a different experiment from [the internally selected index](Hidden.md).

Take $n\ge1$, $N=2^n$. Words and questions are binary vectors with addition modulo two. Fix masks $v_j$ and a positive probability distribution $\pi_j$. Draw independent uniform $s,t$, and independently $j$ according to $\pi$. Ask the three readers $s,t,s+t+v_j+d$ respectively. Ask the verifier $V$ just $j$. Measure the mean product $F(d)$ of the four signs, keeping a chosen offset $d$ private except through the indicated question. Use $d=0$ to score, so $w=F(0)=1-2\ell$ with loss probability $\ell$.

Write $\chi_x(v)=(-1)^{x\cdot v}$, and consider all **signed** labels $(x,b)$, with $b=\pm1$ and answer $c_{xb}(j)=b\chi_x(v_j)$. Let $\delta$ be the smallest probability that two distinct labels disagree. Thus

$$
\delta=\frac{1-\max_{h\ne0}|\sum_j\pi_j\chi_h(v_j)|}{2}.
$$

It is positive exactly when the differences $v_j+v_1$ span the space. This requires at least $n+1$ questions at the verifier. Distances are frequencies of disagreement. No metric on space or time appears.

**Theorem.** If $\delta>0$, there are four local whole-word measurements, applicable in place of the test before any questions. The three readers use the squared Fourier effects below. With $G$ the probability that their three words and the verifier's word all agree,

$$
\boxed{G\ge 1-\max(4,1/\delta)(1-w).}
$$

The verifier predicts the specific labels read from the readers' answer functions. Choosing an unrelated common constant is not an allowed substitute for these readouts. A genuine constant strategy can still pass. Offsets diagnose that possibility. With the 64 masks in [trial.py](trial.py), $\delta=11/32$ at sixteen bits. A population pass rate of 99.5% guarantees at least 96% agreement. Sampling uncertainty is separate. Each reader must handle 65,536 possible inputs. Local extraction may require coherent access to the devices.

## 2. Recovering a word on three sites

Represent each response by its Hermitian mean-sign contraction. At the three readers use reflections on a common local extension for all inputs. For a contraction $A$ take the block matrix with diagonal $A,-A$ and both off-diagonals $\sqrt{1-A^2}$, embedding into the first block. Each correlator uses only one response at each site, so it is preserved. The new local word measurements pull back through the same embeddings.

Set $a_x=N^{-1}\sum_s\chi_x(s)A_s$ and use $b_x,c_x$ for the other two Fourier coefficients. Each is a Hermitian contraction, and $\sum_x a_x^2=1$ by character orthogonality, likewise at the other sites. Use $a_x^2,b_x^2,c_x^2$ as word measurements. With identity factors implicit, set

$$
K_x=a_x\otimes b_x\otimes c_x,\quad D_x=|K_x|,\quad
S_x=\sum_j\pi_j\chi_x(v_j) Z_j,
$$

where $Z_j$ is the verifier's mean-sign contraction. Put $r_x=\langle D_x\rangle$, $r=\sum_x r_x$, and $T=\sum_x\langle D_x^2\rangle$, the probability the three local words coincide. Fourier inversion and independent averaging over $s,t$ retain just equal frequencies, giving

$$
F(d)=\sum_x\chi_x(d)h_x,\qquad
h_x=\langle K_x\otimes S_x\rangle,\qquad |h_x|\le r_x .
$$

For a fixed $x$ diagonalize the three local factors separately. On their eigenvalues $a,b,c$, $2|abc|\le a^2+b^2$ and $4|abc|\le (abc)^2+a^2+b^2+c^2$. The latter is arithmetic–geometric mean for the four nonnegative terms. Sum over $x$ to obtain

$$
\sum_xD_x\le1,\qquad w\le r\le1,\qquad T\ge4r-3.
$$

No diagonalization across different questions or different words was used.

## 3. One readout for all verifier questions

Use the positive effects $(D_x+bK_x)/2$ on the three readers **in the analysis only**. They sum to at most identity. Their reduced subensemble on the verifier has total trace $r$. If $r=0$ the bound is vacuous. Otherwise divide by $r$ to obtain subnormalized matrices $\sigma_{xb}$ with total density $\sigma$. The mean bias in predicting the signed answers with the actual $Z_j$ is $w/r$.

Here is the decoding argument in full. For any such ensemble take the square-root measurement $P_{xb}=\sigma^{-1/2}\sigma_{xb}\sigma^{-1/2}$ on the support, extended arbitrarily on its complement. Let $H_j=\sum c_{xb}(j)\sigma_{xb}$. Write $`b_j=\mathrm{Tr}\, Z_j H_j`$. Hilbert–Schmidt Cauchy applied to $\sigma^{1/4}Z_j\sigma^{1/4}$ and $\sigma^{-1/4} H_j\sigma^{-1/4}$ gives

```math
b_j^2\le\mathrm{Tr}\, H_j\sigma^{-1/2}H_j\sigma^{-1/2}=1-2e_j .
```

Indeed the squared norm of the first factor is at most $`\mathrm{Tr}\,\sigma Z_j^2\le1`$ by $2\sqrt{\lambda_k\lambda_l}\le\lambda_k+\lambda_l$ in the eigenbasis of $\sigma$. Expanding the right side gives the mean product of the input and decoded signs at $j$, with error $e_j$. Squaring the average bias and applying Jensen shows that the unnormalized failure mass $f$ of decoding the entire signed label satisfies

$$
\delta f\le r\sum_j\pi_j e_j\le\frac{r^2-w^2}{2r}\le r-w .
$$

The verifier's final word effects are $P_x=\sum_bP_{xb}$. With the actual separate local reader measurements,

$$
T-G=\sum_x\langle D_x^2\otimes(1-P_x)\rangle
\le\sum_x\langle D_x\otimes(1-P_x)\rangle\le f.
$$

Combining gives $1-G\le4(1-r)+(r-w)/\delta$, proving the claim. The auxiliary effects need never be jointly measured in the protocol.

Even the unknown ensemble can be avoided at the level of existence. For fixed $Z_j$ and any ensemble $\tau_{xb}$ of total trace one, the preceding argument at mass one supplies a measurement with

```math
\sum_{xb}\mathrm{Tr}\,\tau_{xb}
\left[\delta(1-P_{xb})-1+bS_x\right]\le0 .
```

Both strategy sets are compact convex and the payoff bilinear. Finite-dimensional minimax gives one measurement satisfying this inequality for all ensembles. It can depend on the verifier observables. This does not give an extraction algorithm using a single ordinary input-output query.

## 4. Information and size from the same experiment

Let $g_x=\langle D_x^2\otimes P_x\rangle$ and $Q=N^{-1}\sum_d F(d)^2=\sum_x h_x^2$. Set $z_x=\min(g_x,|h_x|)$. Both arguments are at most $r_x$, so $\sum_x z_x\ge G+w-1$. At any site of dimension $D$, write $M_x$ for its local word effect pulled back to the original space and $p_x$ for the marginal word probability at another site. Since $`M_x\le(\mathrm{Tr}\,M_x)1`$, $`z_x\le(\mathrm{Tr}\, M_x)p_x`$ and $\sum_x\sqrt{z_x}\le\sqrt D$. Hölder on $z_x=(\sqrt{z_x})^{2/3}(z_x^2)^{1/3}$ gives

```math
D Q\ge [G+w-1]_+^3 .
```

At $w=1$ all the inequalities force $h_x=r_x=g_x$. Thus the distribution of the common word is exactly the inverse Fourier transform of $F$. If every nonzero offset has zero mean, the word is uniform and each site needs at least $N$ dimensions. For empirical use $Q$ needs products of independent measurements of the same mean, or another justified estimator. A squared noisy sample mean is biased.

## 5. Two ways to fool the protocol

**Missing a direction.** Choose $h\ne0$ attaining the distance and a sign $b$ so $b\chi_h(v_j)$ is negative with probability $\delta$. Take uniform $X$ and a representative $R$ of each pair $`\{X,X+h\}`$. Let $B,C$ use characters of $X$. Let $A$ use the same character with an extra factor $b$ only when $X\ne R$. Let the verifier retain only $R$ and return its character. Loss is $\delta/2$, yet its best guess of the readers' word succeeds only half the time. In particular when $\delta=0$ the score and all offsets match honest uniform records. This proves necessity for recovering the readers' Fourier label, and the inverse-distance order of the loss penalty.

**Missing independence.** Let $X$ be uniform and $b$ a fair independent sign. Select $J$ secretly before preparation with law $\pi$. Store $(X,b)$ at $A$, $X$ at each of $B,C$, and just $Y=b\chi_X(v_J)$ at the verifier. Answer with $b\chi_X(s)$, the two ordinary characters and the stored sign respectively. Each **individual** memory is independent of $J$. The joint preparation is not. Every conditional answer distribution for every offset matches a valid independent strategy where the verifier holds $(X,b)$ and computes its answer on receipt of $j$. Yet $Y$ alone gives success $1/N$ for $X$. No test of the transcript frequencies can distinguish these causal arrangements. If a fraction $\alpha$ of trials instead redraws $j$ independently with the same law, distinct masks give loss $\alpha(1-\sum_j\pi_j^2)/2$ in the preselected strategy.

More generally, suppose each setting-conditioned joint state is at least $\alpha\rho$ in positive order, for a common density $\rho$ and $0<\alpha\le1$, with unchanged response maps. Each losing effect is positive. Its average loss on $\rho$ is at most the observed loss divided by $\alpha$. The guarantee applies to that common component. Independence of the rest does not follow.

## Method and limits

The Fourier measurement builds on [Thomas Vidick's notes on quantum linearity testing](https://people.csail.mit.edu/vidick/linearity_test.pdf). The decoding and minimax steps adapt [Han-Hsuan Lin and Ronald de Wolf on quantum random access codes](https://arxiv.org/pdf/2506.01903#page=8). The contribution investigated here is their combination for this four-site measurement protocol, including its offsets and failure cases. No priority claim is made. [Four.lean](Four.lean) checks the scalar envelope, deficit, averaging, conversion of error and final constants. The operator, minimax and causal arguments are paper proofs. No experiment is reported.
