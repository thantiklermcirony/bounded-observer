# Which bank holds the sum? A finite test without added delays

**R479 calculation · [Code](triple.py) · [Transcript](triple.txt) · [Clock model](../Draft-R478/Clock.md) · [Earlier reconstruction](../Draft-R478/Inverse.md)**

Three labelled banks hold a permutation of the ages $T,U,V=T+U+d$. Find the bank containing $V$. The reference and source are both known positive. No calibrated delay, entanglement or retained preparation label is needed. A shared choice of quadrature between banks is needed.

| Promise | Independent trials | Single signs per trial | Total signs | Upper bound on error |
| --- | ---: | ---: | ---: | ---: |
| Exact sum, $d=0$ | 224 | 72 | 16,128 | 0.000016950 |
| Unknown $-3\le d\le3$ | 256 | 72 | 18,432 | 0.000017854 |

In each trial the two base ages are independent uniform integers on intervals of **395 consecutive ticks each**, with arbitrary starts. The same bounds also work if **both widths are at least 8,192**. All ages must be nonnegative over the full support. The sum bank is fixed across trials. The unknown skew may be fixed or drawn before the counters, provided the stated independent window law holds conditionally. Within each bank every replica sees the same age. Different trials use fresh counters and fresh states.

A fixed timing error on each bank can be absorbed into the base window starts and $d$. Thus up to one tick in either direction on each whole bank is covered. Independent errors within a bank and errors chosen after inspecting the counts are outside the proof.

## Two product launches

Use the [R477 apparatus](../Draft-R477/Main.md), with $\chi=X$, $\alpha_4=Z$ and route $v=(2,1,1,1,1)^t/\sqrt8$ at vertex zero. On **every** replica set $X_b=+1$ and use the same spin
$$
 \beta=\sqrt{5/54},\qquad
 w=(-\sqrt{(1-\beta)/2},\sqrt{(1+\beta)/2})^t,\qquad
 Kw=-\sqrt6w,\quad K=(7X+\sqrt5Z)/3 .
$$
Using $w$ on both flip branches gives a much larger directional signal than the orthogonal spins used in R478 to cancel a negative source. Here the source is known.

Read the ordinary first sign $Z_a$ on every replica. Per bank, prepare eight replicas with $Z_a=+1$ and sixteen with $Y_a=-1$, where $Y=iXZ$. Denote the two averages of the resulting signs by $\widehat R,\widehat J$. Equivalently use $Z_a=+1$ on all launches and read $Y_a$ on the latter sixteen.

Write $L,H$ for the flip sectors $(-,+),(+,+)$ and $\psi=v\otimes w\otimes|0\rangle$. The conditional expectations are the real and imaginary parts $R,J$ of
$$
 C(t)=\langle L^t\psi,H^t\psi\rangle.
$$
Indeed $Z_a$ interchanges the flip branches. The preparation $(|X_a=-1\rangle-i|X_a=+1\rangle)/\sqrt2$ has $Y_a=-1$ and changes the real part to $\mathrm{Re}(-iC)=J$. Both preparations are independent product states. The 160-component direct check compares both implementations to the spectrum at ticks 0 through 4,099.

## Scoring three candidates

For bank $j$ and the other two banks $i,k$ form one number per trial,
$$
 S_j=\widehat R_j\widehat J_i\widehat J_k .
$$
For each ordered pair $j,l$ let $D=S_j-S_l$ on that trial. Say that $j$ beats $l$ if the product over trials of $1+2D+2D^2$ is less than one. Return the bank beating both others. Count an absent winner as failure. This uses only rational arithmetic. At most one bank can win since the factors for $D,-D$ multiply to $1+4D^4$.

For the true sum bank $j$ versus either wrong $l$, the calculations below bound $\mathbb E D\le-\delta$ and $\mathbb E D^2<0.0194$. Use $\delta=0.0448$ for exact sums or $0.0416$ for the stated skew range. Every factor is positive. Independence, Markov's inequality and the union bound over two opponents give
$$
 \Pr(\text{failure})\le 2(1-2\delta+2\cdot0.0194)^n .
$$
The two rows of the table use exact rational powers. The 21 seeded numerical examples are checks of the implementation, separate from this guarantee.

## The spectrum and the direction of time

Write $C(t)=\sum_k c_k z_k^t$ with the 16 modes of R478. Put $h=-\sqrt6/8$, $x=(1+h)/2$, $p=\sqrt{1-x^2}$. For $\delta_0=\pm1$, take $\lambda=\pm\sqrt{10-28\delta_0/3}$, $g=\lambda/8$, $y=(1+g)/2$, $q=\sqrt{1-y^2}$. For $\epsilon,\eta=\pm1$ use
$$
 k=-\epsilon e_{-\sqrt6}+\eta e_\lambda,\qquad
 z_k=(x-i\epsilon p)(y+i\eta q).
$$
The R478 two-plane overlap calculation applies with the same initial $w$ on both sides. The vertex-zero spin overlap is
$$
 \gamma_\lambda=\tfrac14\left(1+\frac{-\sqrt6+14\delta_0/(3\sqrt6)}{\lambda}\right)
$$
because $w^\dagger Xw=-7/(3\sqrt6)$. The real coefficient is
$$
 c_k=\gamma_\lambda\left[
 \left(\tfrac12+\frac{\epsilon(h-1)}{4p}\right)
 \left(\tfrac12+\frac{\eta(g-1)}{4q}\right)
 +\frac{\epsilon\eta(3/4-hg)}{8pq}\right].
$$
Use $a_k=(c_k+c_{-k})/2$, $b_k=(c_k-c_{-k})/2$. Then $R=\sum a_k z_k^t$ is even and $J=-i\sum b_k z_k^t$ is odd.

For infinite uniform windows the true score has mean $-H(d)$ and each wrong score has mean $H(d)$ where

```math
 H(d)=\mathrm{Re}\,\sum_k a_k b_k^2 z_k^d .
```

This follows by averaging the two base modes against the mode of the sum bank. Only the negatives of that last mode survive for both base ages. Switching which bank supplies the real part reverses the sign of one odd coefficient. The values are $H(0)\simeq0.02333585$, $H(3)\simeq0.02176718$. At $d=14$ the sign flips, and the interval check proves that the mean ordering is then wrong even at width 395.

## Finite windows and sampling noise

Represent $R$ by the real array $a$ and $J$ by $-ib$. Products of functions use convolution of their coefficient arrays. For any real arrays $X,Y,Z$ let $\mathcal M(X,Y,Z)$ denote the expected product of their Fourier sums evaluated at $T,U,V$ respectively. Remove any scalar factors $-i$ first. Its resonant part is
$$
 M(X,Y,Z)=\sum_k Z_k X_{-k}Y_{-k}z_k^d.
$$
For arbitrary starts the absolute error is bounded by
$$
 \sum_k |Z_k|\left[E_X(k)|Y_{-k}|+E_Y(k)|X_{-k}|+E_X(k)E_Y(k)\right],
 \quad E_X(k)=\sum_{l\ne-k}|X_l|G(z_l z_k).
$$
For width 395 use $G(z)=|1-z^{395}|/(395|1-z|)$, and for both widths at least 8,192 use $G(z)=2/(8192|1-z|)$. These are the finite geometric sum bound on each base age. The specific width 395 reduces leakage between the two large nearby frequencies. No alignment of the start is used.

Compare the true bank $V$ against $T$. Then $D=\widehat J_U(\widehat J_T\widehat R_V-\widehat R_T\widehat J_V)$. Let $\mathbf1_0$ denote a unit constant mode. Define

```math
 r=(\mathbf1_0+7a*a)/8,\qquad j=(\mathbf1_0-15b*b)/16,\qquad w'=a*b.
```

The first two give the conditional second moments of the sample means since a mean of $m$ independent signs with mean $f$ has second moment $(1+(m-1)f^2)/m$. The conditional mixed moment is $-iw'$ since the two batches are independent at fixed ages. Consequently
$$
 -\mathbb E D=\mathcal M(b,b,a)-\mathcal M(a,b,b),\qquad
 \mathbb E D^2=\mathcal M(j,j,r)+\mathcal M(r,j,j)+2\mathcal M(w',j,w').
$$
The same error bounds hold for the other opponent. All resonant terms here are real and even in $d$. The [integer calculation](triple.py) merges identical frequency vectors before the bound and rounds outward on a $2^{-192}$ grid. The [output](triple.txt) lists the margins, including the errors.

## What the signs cannot tell us

A common reversal of all imaginary quadratures in any trial leaves every score unchanged. Uncalibrated **relative** reversals are a real obstruction. With zero skew in the uniform phase limit, let the base phases be $x,y$. Then $x+y,-y$ are also independent uniform phase vectors. Their sum is $x$. Reversing the imaginary sign at the second bank exchanges which other bank could be the sum. Real-only data from this launch have that ambiguity even with unlimited replication since $R$ is even. This argument concerns these quadratures and the limiting clock law.

**Optional skew direction.** The main score does not determine whether a slip was early or late. With an absolute quadrature convention and the promise of a fixed $`d\in\{\pm1,\pm2,\pm3\}`$, another statistic is $Q=\widehat J_T\widehat J_U\widehat J_V$. It needs no bank assignment. Its resonant mean is $`-\mathrm{Im}\,\sum_k b_k^3 z_k^d`$, odd in $d$. At width 3,978 the same bounds give $\mathrm{sign}(d)\mathbb E Q>0.000990$ and $\mathbb E Q^2<0.0044$ from $\mathcal M(j,j,j)$. To accept a candidate sign $s$, require the product of $1-sQ/5+Q^2/50$ to be less than one. The two factors for opposite choices have product at least one. With 100,000 fresh trials of sixteen imaginary signs per bank the failure bound is $(1-0.000990/5+0.0044/50)^{100000}<1/50000$. This is a separate 4.8-million-sign experiment. Global quadrature reversal reverses this interpretation.

Run **python -B triple.py** with NumPy and the R478 companion folder available. This calculation assumes a positive calibration input, independent replicas conditioned on the ages, common tick dynamics, three labelled banks and a promised sum. It neither supplies physical synchronization nor solves unrestricted reconstruction without delays.
