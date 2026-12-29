# How far may an imperfect device miss the prediction?

**Daniel John Murray · Bounded Observer R400 · 30 December 2026 · Written proof**

[Main theorem](Main.md) · [Synthetic adversarial checks](margin.py) · [Output](margin.txt) · [Phase comparison](Contrast.md)

Use the notation and natural logarithms of [Main](Main.md). Let $B$ be a fixed receiver sign. A tracially calibrated measurement gives $C_B(t)=\tau(B B(t))$. The assisted and fully mixed trials use the same physical evolution. First suppose $z_0(T)=0$, $q=z(T)>0$. Put $\Delta=J-j(q)$.

## 1. An error bar on the entire curve

For every wait $t$,
$$
  \boxed{|z(t)-z_0(t)-q C_B(t-T)|\le(2+2u)\sqrt{\Delta}\le4\sqrt{\Delta},}
$$
where $u=(\sqrt{1+q}+\sqrt{1-q})/2$. The bound is useful near the best possible preparation. No bandwidth or support restriction is needed.

Use $F,a_i,k_i,u,v$ from Section 3 of [Main](Main.md). Write $K_0$ for the diagonal matrix with entries $k_i$ in the selected eigenbasis of $F$. For each index choose a sign $s=\pm1$ with probabilities $(1+s k_i)/2$. Average also over the uniform index. Then $\mathbb E a_i^2=\mathbb E (1+s q)=1$ and
$$
  \mathbb E(a_i-\sqrt{1+s q})^2 \le \Delta.
$$
By factoring the difference of squares and Cauchy–Schwarz, $\tau_E|F-I-qK_0|\le 2\sqrt{\Delta}$. Further,

```math
 \|B(T)-S\otimes K_0\|_2^2=1-\mathbb E k_i^2\le\Delta/v^2
```

by the same row penalty. Pair these two errors with $B(t)$ in turn, using its operator norm and normalized Hilbert–Schmidt norm. Since $q/v=2u$, the claim follows.

This is a stability theorem for the *relationship* between two calibrations and the message response. It does not infer a total Hamiltonian from a few measurements.

## 2. A stronger cost away from a possible arrival

Suppose all preparation order is confined to a named set $G$ of nonsender sites occupying at most $r$ positive layers. Thus $F=F_G\otimes I$ on the rest. This is stronger than bounding the number of occupied layers in each separate word. Set $k=2d-r$ and

```math
 V=R_k(B,T)^2=\min_{\deg p<k}\int|e^{iT\omega}-p(\omega)|^2\,d\mu_B(\omega).
```

Then $0\le V\le1$. If $V=0$ the signal vanishes. For $V>0$,

```math
 \boxed{J\ \ge\
 D_{\rm bin}\left(\frac{q+V}{1+V}\, \middle\|\,\frac{V}{1+V}\right).}       \tag{1}
```

Here $`D_{\rm bin}(a\|b)=a\log(a/b)+(1-a)\log((1-a)/(1-b))`$. In particular perfect delivery requires $J\ge\log(1+1/V)$. At $V=1$ this reduces to the unqualified entropy price. This is a necessary condition. No claim that a prescribed chain attains every value of (1) is made.

**Proof.** Compress the effective background contraction $K$ of [Main](Main.md) to $G$ by taking the normalized partial trace on the other background factors. Denote the result by $M$. It is still contractive and centered, with $\tau_G F_G M=q$. Orthogonal projection of $B(T)$ onto the operator subspace $S\otimes X_G\otimes I$ gives $S\otimes M\otimes I$. That subspace is orthogonal to every $\mathcal L^a B$ for $`a<k`$ by [Layers](Layers.md). Therefore $\tau_G M^2\le V$.

Let $x_i$ be the diagonal of $M$ in an eigenbasis of $F_G$. For $\lambda>0$ the scalar log-sum inequality gives $J\ge\lambda q-\log\mathbb E e^{\lambda x_i}$, where the expectation is uniform. The $x_i$ lie in $[-1,1]$, have mean zero and second moment at most $V$. Use the quadratic interpolant of $e^{\lambda x}$ matching its value and slope at $-V$ and its value at 1. This is an upper bound on $[-1,1]$ because the remainder has the sign of $(x+V)^2(x-1)$ by three applications of Rolle's theorem. The quadratic coefficient is positive by convexity. The expectation is thus bounded by its value for the centered two-point variable supported on $1,-V$ with variance $V$,
$$
          \mathbb E e^{\lambda x_i}\le
            (V e^\lambda+ e^{-\lambda V})/(1+V).
$$
Use $\lambda=\log((V+q)/(V(1-q)))/(1+V)$, taking the limit for $q=1$. This proves (1). The interpolation is an elementary bounded-moment estimate. It avoids assuming Gaussian measurement errors or assuming that entropy controls the largest eigenvalue uniformly in dimension.

A weaker but convenient form follows directly from (5) in [Main](Main.md), since the diagonal square average for the compressed observable is at most $V$,
$$
                    J-j(q)\ge v^2(1-V).
$$
For $V=1/4$, perfect readout needs at least $\log_2 5$ bits under (1). In a background with only one bit of deficit the success is therefore bounded strictly below one at this time. An unaccounted correlated ancilla can invalidate the cost assignment.

## 3. Imperfect reference silence

A small reference read is evidence of a potential unassisted path. Write $m=z_0(T)$ and suppose $|m|<1$. Put

```math
 J_0=D_{\rm bin}\left((1+q)/2\,\middle\|\,(1+m)/2\right),\quad
 r_\pm=\frac{1\pm q}{1\pm m}=c\pm a,\quad
 w=\frac{\sqrt{r_+}-\sqrt{r_-}}2 .
```

Then $J\ge J_0$, and for $q\ne m$
$$
 |z(t)-c z_0(t)-a C_B(t-T)|
       \le (2+\sqrt{r_+}+\sqrt{r_-})\sqrt{J-J_0}.
$$
In Section 1 replace $1+s q$ by $r_s$. The weighted input and reference masses have averages one, and the divergence difference is exactly $J-J_0$. Conditional square-root variance is $w^2(1-k_i^2)$. The coefficient in front of the second error is $|a/w|=\sqrt{r_+}+\sqrt{r_-}$. These facts give the two inequalities. The interval count in [Main](Main.md) for the exactly silent case should not automatically be carried over to this comparison.

## 4. A prospective test with held-out times

1. Specify the sender sign, launch and receiver convention, background budget, calibration delay $T$ and evaluation delays in advance. If choosing any from preliminary data, use independent trials for evaluation.
2. In separate trials measure the fixed-read success biases with the prepared and fully mixed backgrounds, and the receiver sign autocorrelation with the entire system tracial. Hold the dynamics fixed. Verify the stated bound on $J$ independently from preparation. A claimed minimum cannot be used as its own evidence.
3. For $L$ estimates of averages of independent $\pm1$ scores with $N$ trials per estimate use simultaneous half-width $\sqrt{L/(N\alpha)}$, clipped to the physical range. Variance of the mean is at most $1/N$, so Chebyshev and the union bound give failure probability at most $\alpha$. Use an independently justified systematic-error allowance as well.
4. Test whether **any** values in those intervals and the allowed cost range satisfy Section 3 at all evaluation times with the same $q,m$. A rejection rules out at least one joint assumption. Passing is consistency with the ordinary quantum model used in the derivation. It does not establish physical completeness.

A spectral test additionally needs the tracial measure or a justified bound on $V$. If only an upper bound is known, use that in the moment proof. A few low-resolution samples alone cannot certify a missing frequency. A numerical replay can check the algebra but cannot verify laboratory control or a preparation budget.
