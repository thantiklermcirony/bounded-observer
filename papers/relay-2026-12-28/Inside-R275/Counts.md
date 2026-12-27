# Predict eight steps using the first four

[Guide](README.md) · [Definitions](Step.md) · [Examples](Twins.md) · [Proof code](Record.lean) · [Numerical checks](screen.txt)

## 1 · A finite test for any repeatable success operation

Let $T$ be one positive linear trace-nonincreasing operation. It can combine several ways to succeed. The same $T$ acts at each step. Use $X_j=T^j(I)$ with no intermediate renormalization, $S_j=\tau X_j$ and $M_j=\tau(QX_j)$ as before. Eight steps define full strength. Put

$$
D=X_3-3X_2+3X_1-I,\qquad V=6M_4-8M_2.
$$

**Theorem.** With $`\|X\|_1=\tau|X|`$,

```math
\lvert M_8-V\rvert \le32W\|D\|_1.
```

For Hermitian $X$, split it into positive and negative parts to get $`\|T(X)\|_1\le\|X\|_1`$. The polynomial identity

$$
z^8-6z^4+8z^2-3=(z-1)^3(3+9z+10z^2+6z^3+3z^4+z^5)
$$

gives the result by inserting $T$, applying to $I$, taking the centered score and summing the six nonnegative coefficients. This is **finite_screen** in [Lean](Record.lean) for any additive contraction with a bounded score. The constant is sharp for this forecast. Take $K=\mathrm{diag}(\sqrt{1-s},1,1)$, $T(X)=KXK^\dagger$, and labels of rank one and two aligned with the first coordinate. The ratio of absolute error to $`W\|D\|_1`$ is $(2-s)^3(3+(1-s)^2)\to32$. The [numerical check](screen.py) also covers multiple accepted branches.

$M_8$ is a signed average over **all attempts**. To predict the conditional clock $C_8$ divide by measured $S_8>0$, or propagate a separately justified survival interval. A normalized state at each step does not generally obey a linear recurrence. If $S_8\to1$ and the response is of order $\ell^4$, normalization is negligible at leading order. For an independently calibrated slope $q$ the same interval bounds $M_8-q$ after subtracting $q$ from its center. The test can fail by giving too wide an interval.

## 2 · Four short paths suffice with coherent access

For $T(X)=KXK^\dagger$ let $Y=I-KK^\dagger\ge0$. Put $a=\sqrt Y$, $b=Ka$, $c=K^2a$. Then $X_j-X_{j+1}=K^jY(K^j)^\dagger$ and $-D=aa^\dagger-2bb^\dagger+cc^\dagger$. Expanding around $b$ and using $`\|AB^\dagger\|_1\le\|A\|_2\|B\|_2`$ gives

```math
\|D\|_1\le E=\|a-b\|_2^2+\|c-b\|_2^2+2\|b\|_2\|a-2b+c\|_2.
```

All four norms come from short coherent overlaps. If $R_{ij}=\tau((K^i)^\dagger K^j)$ for $0\le i,j\le3$, the Gram matrix of $a,b,c$ is $G_{ij}=R_{ij}-R_{i+1,j+1}$ for $i,j\le2$ by cyclicity. Thus $`\|\sum v_i K^i a\|_2^2=v^\dagger Gv`$. Complex amplitudes require phase control across different path lengths. See [Oi on interference of quantum channels](https://arxiv.org/abs/quant-ph/0303178) for the distinction between a physical implementation and just its channel.

A tighter bound is the ordinary trace norm of $`\sqrt G\,\mathrm{diag}(1,-2,1)\sqrt G`$. To prove it, vectorize $a,b,c$ as columns divided by $\sqrt d$. Their signed sum of outer products has this trace norm by polar decomposition. Partial trace gives $-D/d$ and contracts the trace norm. Expanding before tracing as above also bounds this tighter quantity by $E$. Small eigenvalues in the measured Gram matrix can be swamped by subtraction. The calculation uses a QR factor of the original simulated columns to check the identity. That access is stronger than noisy overlap measurements.

If $`\|K-I\|_\infty=O(\ell^2)`$, then $`\|Y\|_\infty=O(\ell^2)`$, $`\|b\|_2=O(\ell)`$, the first differences have norm $O(\ell^3)$ and the second has norm $O(\ell^5)$. Therefore $E=O(\ell^6)$. For bounded $W$ this resolves the $\ell^4$ scale. The measured inequality remains valid when the norm hypothesis is unavailable.

## 3 · Count the complementary branch

A second implementation obtains each small probability directly. It needs the ability to prepare the particular unnormalized output $Y/d$. One way uses the instrument with matrices $K^\dagger$ and $\sqrt{I-KK^\dagger}$ on $I/d$, keeping the latter. This is the complement of the **adjoint** operation. The default rejected output of $K$ can be different. Nothing in the clock scores grants this access.

For $j=0,1,2,3$, after that preparation attempt apply $K$ a further $j$ times. On joint success measure the label and report its centered score. Record zero for every other attempt. The unconditional mean is $f_j=\tau(QK^jY(K^j)^\dagger)=M_j-M_{j+1}$. Consequently

$$
V=2f_0+2f_1-6f_2-6f_3.
$$

For the three additional settings use success matrices $(I-K)/2$, $(K^2-K)/2$, $(I-2K+K^2)/4$ after the same preparation. They are contractions by the triangle inequality. They can be implemented with coherent path control by preparing and recombining paths with amplitudes proportional to square roots of absolute coefficients, the signs on one side, common success flags and no residual path record. Ordinary independent trials of the four lengths do not do this.

With $p_j$ the four joint success probabilities and $r,s,v$ the three extra joint probabilities,

$$
E=4r+4s+8\sqrt{p_1v}.
$$

Only seven settings enter this bound and forecast, independently of dimension. Their implementation and the number of trials can grow. Direct counts avoid differencing nearly equal large overlaps.

## 4 · Finite trial guarantee

Use $n$ independent trials per setting with stable instruments and preassigned labels. For simultaneous error probability at most $\delta$ put $z=\sqrt{11/(n\delta)}$. With a hat denoting a sample average, replace each probability $p$ by its upper bound $U(p)=(\sqrt{\widehat p}+z)^2$. Use those upper bounds to get $E_U$. Then

$$
\lvert M_8-\widehat V\rvert \le32W E_U+
Wz\sum_{j=0}^3 |w_j|\sqrt{U(p_j)},\qquad w=(2,2,-6,-6).
$$

Indeed a hit indicator has variance at most $p$ and the signed score trial has variance at most $W^2p$. Chebyshev and the union bound cover seven probabilities and four means. Zero probabilities are deterministic. On that event $|p-\widehat p|\le z\sqrt p$ implies $\sqrt p\le\sqrt{\widehat p}+z$, as checked in **rare_upper**. Substitute into the four score errors and the bound on $D$. This interval excludes calibration errors, drift and misidentified success flags. It applies to the raw score. A noisy slope or survival measurement needs its own uncertainty allowance.

At fixed confidence and with the small-step scaling of section 2, $p_j=O(\ell^2)$, $r,s=O(\ell^6)$ and $v=O(\ell^{10})$. On the same event $\sqrt{\widehat p}\le\sqrt p+z$. Thus $n\ell^6\to\infty$ suffices for the total error bound to be $o(\ell^4)$ at that confidence, for bounded $W$. This is a sufficient trial budget. Simple bounded-variance estimation of an order-one noisy mean to this accuracy would use $n\ell^8\to\infty$ by the same method. No optimality claim follows.

[Simulated counts](counts.txt) use multinomial draws, including up to 40.96 trillion nominal attempts **per setting**. All 240 sample intervals contained the exact raw result. Only 120 excluded the initial extrapolation. These are illustrations of the cost and conservatism of the bound. The calculation used no experimental apparatus.
