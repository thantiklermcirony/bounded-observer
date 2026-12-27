# What one setting can tell us

**Daniel John Murray · Bounded Observer · R252 · 27 December 2026 UTC**

[Guide](README.md) · [Full theorem and apparatus](Scale.md) · [Experiment](index.html) · [Reproduction](Checks.md)

One setting means many preparations with the same apparatus. Each gives one of three outcomes. The fraction outside the source and port measures how differently the visible energies respond. In one special case it and the source count suffice to compare two energies.

## 1 · A test of one visible energy

Use the source, port, ground state and normalised weights of [the theorem](Scale.md). Write $P$ for the source probability, $Q$ for the port, $D=1-P-Q$ for everything else and $-s$ for the ground energy. For unknown positive coupling $g$ put

$$
 B=\sum_l \frac{w_l}{\lambda_l+s},\qquad
 C=\sum_l \frac{w_l}{(\lambda_l+s)^2}.
$$

The ground-state equations give $s=g^2B$, $P=1/(1+g^2 C)$ and $Q=Pg^2 B^2$. Define $r_l=1/[B(\lambda_l+s)]$. Its weighted mean is one, so

$$
 \frac{D}{Q}=\frac{C}{B^2}-1
 =\sum_l w_l(r_l-1)^2 .
$$

Thus **zero remainder is equivalent to a single visible energy**, with any degeneracy. Invisible excitations can have other energies. For related weak-field spectral moments see [You and He](https://arxiv.org/abs/1504.00447). Here the shifts and probabilities come from the specified finite coupling.

## 2 · A bound with imperfect counts

Put $M=1/B-s>0$ since $sB=Q/P<1$. Although we cannot put $M$ in energy units, we can bound the port weight outside a relative band about it. For $\rho>0$ put $t=\rho(1-Q/P)$. Then

$$
 \sum_{|\lambda_l-M|\geq \rho M}w_l
 \leq \min\left(1,\frac{D}{Q}\left(\frac{1+t}{t}\right)^2\right).
$$

Indeed $r_l=1/(1+y_l)$ with $y_l=(\lambda_l-M)/(M+s)>-1$. Outside the band $|y_l|\geq t$. There $|r_l-1|=|y_l|/(1+y_l)\geq t/(1+t)$. Sum the nonnegative variance terms. This cannot count distant lines or bound the largest energy.

**Hypothetical example.** Suppose 100,000 independent ideal preparations, with that sample size fixed in advance, give 75,000 source outcomes, 25,000 port outcomes and zero others. A conservative confidence procedure gives **less than 4.5% of port weight outside a 10% band** at confidence above 95%.

* Use the source frequency plus or minus 0.01. Chebyshev's inequality gives failure probability at most $1/(4\cdot100000\cdot0.01^2)=1/40$.
* When there are no remainder hits use $D\leq 4/100000$, otherwise use the trivial bound one. Failure requires zero hits when $D>4/100000$, of probability below $\exp(-4)<0.02$.
* By the union bound both intervals cover with probability above 0.955. For these counts $P$ lies in $[0.74,0.76]$, $Q\geq 0.24-0.00004$ and $Q/P\leq 0.26/0.74$ on that event. Substitution yields 0.04492531 after rounding. The [arithmetic check](rivals.py) uses fractions.

These are invented counts. State preparation errors, correlated trials and detector errors are outside this bound. Even ideal finite counts cannot certify zero remainder.

## 3 · Two equal weights

Suppose the apparatus guarantees two equal weights at $\bar\lambda\pm\Delta$, with $0\leq\Delta<\bar\lambda$. Coincident energies are allowed. Write $b=D/Q$ and $z=(1-P)/P$. Evaluating the two reciprocals gives

$$
 b=\frac{\Delta^2}{(\bar\lambda+s)^2},\qquad
 B=\frac{1}{(\bar\lambda+s)(1-b)},\qquad
 z=s C/B=\frac{s}{\bar\lambda+s}\frac{1+b}{1-b}.
$$

Eliminating the unknown shift and coupling gives the fractional splitting and ratio

$$
 a=\frac{\Delta}{\bar\lambda}
 =\frac{\sqrt b}{1-z(1-b)/(1+b)},\qquad
 \frac{\lambda_+}{\lambda_-}=\frac{1+a}{1-a}.
$$

The first denominator equals $\bar\lambda/(\bar\lambda+s)>0$. Near $a=1$ small errors in $a$ grow sharply in the ratio. Near zero the square root magnifies errors in $b$. Knowing equal weights matters. The [three-site counterexample](Scale.md) has different ratios at the same probabilities when that information is absent.

## 4 · Applying the result to the ring

For the first pair of [R251 transitions](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/relay-2026-12-27/Inside-R251), take the normalised equal-amplitude port. In the unit convention of that example the two energies are $2\sin(\pi/L)[1\pm\eta\cos(\pi/L)]$, so $a=\eta\cos(\pi/L)$. The [60 numerical checks](learn.txt) vary ring length, asymmetry and strength. On a 64-site ring with $\eta=1/2$ three settings give source probabilities near 0.970, 0.727 and 0.567. The same splitting 0.4993977 is recovered each time.

This uses an engineered coupling to the two-state sector. R251's ordinary field acts on other states as well. Implementing this measurement with that field would require an additional argument. Relating a spectral ratio to a frequency ratio also requires the quantum evolution rule.
