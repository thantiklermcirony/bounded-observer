# What one bit can reveal about a hidden energy payment

**Daniel John Murray · R247 · A finite timing theorem for independent review**

[Interactive test](index.html) · [Energy account](Recoil.md) · [Calculation](tag.py) · [Results](tag.txt) · [Proof scope](Checks.md)

A distribution of body momenta can barely change even when every member of the ensemble recoils. What happens if the observer carries one piece of the past into the second measurement?

## 1 · A known kick

Take equally spaced momenta $P_j=P_0+jk$ and a mixture uniform on $j=1,\ldots,L$. On success the body goes from $j$ to $j-1$, and on failure it stays put. With the same success probability $p$ at every rung, the trace distance of the two untagged body mixtures is exactly $p/L$. The largest difference in the probabilities of any single body measurement is therefore $p/L$.

Before the interaction copy $j\bmod 2$ into a blank, energy-degenerate bit. After it, compare that bit to the parity of the final momentum. On the stated mixture the copy leaves the body unchanged. Every kick reverses the bit relation. The probability of mismatch is exactly $p$, so the distance between the joint body-and-bit states is at least $p$. For the ideal mixture with no other changes it equals $p$.

The same comparison works for the [single-site interaction](Crystal.md), including vibration errors, because its two channels have exactly the two stated momenta. Unequal probabilities still give the average success probability as the mismatch rate. A missed kick followed by a second kick can restore parity, so compare once per trial. Coherent inputs can be disturbed by copying. A one-bit output still requires a meter capable of resolving the alternating classes, and any reset belongs in the energy account.

## 2 · An unknown energy change

Suppose one knows only that a successful transfer costs the apparatus an energy of magnitude in $[w,Xw]$, with $w>0$ and $X\ge1$. Use one qubit in the standard Ramsey comparison of the same energy at the two endpoints. One arm acquires a phase $E_i t/\hbar$ before the interaction and $-E_j t/\hbar$ afterwards. The other arm does neither. Measuring the qubit in its initial superposition basis flags a change with probability

$$
 \sin^2((E_i-E_j)t/(2\hbar)).
$$

For an initial energy mixture this follows by summing over the input and output labels. It also holds as a weighted sum for coherent inputs in the conserving setup of [Recoil](Recoil.md). Distinct initial total charges are orthogonal at the output, and the phase gates preserve them. Resolving final apparatus labels is compatible with the trace over the output systems. This does not apply automatically to a driven apparatus with uncontrolled coherence between energy paths.

The phase method is established. See [Dorner et al.](https://doi.org/10.1103/PhysRevLett.110.230601) and [Mazzola, De Chiara and Paternostro](https://arxiv.org/abs/1301.7030). Our question is the minimum number of different timing settings for a uniform detection guarantee within this test.

## 3 · Exact minimum number of settings

Write $x=|E_i-E_j|/w$ and $\tau=wt/\hbar$. Choose one of $m$ delays with probabilities $p_j$ independently of the transfer. The mean flag probability for that change is $(1-C(x))/2$, with

$$
 C(x)=\sum_{j=1}^m p_j\cos(x\tau_j).
$$

**Theorem.** A flag probability of at least one half for every $1\le x\le X$ is possible if and only if $X\le 2m+1$. The minimum is $\max(1,\lceil(X-1)/2\rceil)$. This counts distinct delay settings, not the number of experimental repetitions. The control distribution is fixed in advance and the same transfer statistics must hold for every setting.

**Construction.** Let $n=m+1$, $\alpha=\pi/n$, $\tau_j=j\alpha$ and $p_j=\sin(j\alpha)\tan(\alpha/2)$ for $j=1,\ldots,n-1$. The positive weights sum to one. Multiplying the cosine sum by $2\cos(x\alpha)$, shifting the two indices and using the sine recursion gives

$$
 2(\cos(x\alpha)-\cos\alpha)C(x)
   =(1-\cos\alpha)(1+\cos(\pi x)).
$$

The right side is nonnegative. The first factor is strictly negative between 1 and $2n-1$. At either endpoint the sum is zero by reflection of $j$ and $n-j$. At $x=2n$ all the phases complete whole turns and the comparison misses every event. The mean delay is $\pi\hbar/(2w)$ by symmetry.

**Why fewer settings cannot work.** Assume $X>2m+1$ and $C\le0$ on the entire interval. Build the real vector $V(t)$ by putting the two components $\sqrt{p_j}(\cos(t\tau_j),\sin(t\tau_j))$ side by side for every setting. Then $V(t)\cdot V(s)=C(t-s)$. The $2m+1$ vectors $V(0),\ldots,V(2m)$ have pairwise nonpositive inner products in dimension $2m$.

Choose $a$ in the open interval $(1,X-2m)$ so every $C(a+j)$ for $0\le j\le2m$ is strictly negative. This is possible since a finite sum of cosines is real analytic, $C(0)=1$, and a finite union of isolated zero sets cannot cover the interval. Thus the vector $V(-a)$ has strictly negative inner product with each of the $2m+1$ vectors.

Such a family must be independent. In any vanishing linear combination, replacing all coefficients by their absolute values can only decrease the squared norm by the off-diagonal signs. The new sum must still vanish. Its inner product with the strict witness would be negative if any coefficient were nonzero. This contradicts the dimension. The [Lean proof](Record.lean) checks this independence argument and the dimension contradiction, given the inner product signs. The trigonometric construction and analytic choice of witness are proved here on paper.

The auxiliary vectors represent delay settings in a proof. Their ordinary inner product supplies no ruler for physical space.

| Energy range, in units of the minimum cost | Minimum settings | A blind value of the displayed construction |
|---|---:|---:|
| 1 through 3 | 1 | 4 |
| 1 through 5 | 2 | 6 |
| 1 through 9 | 4 | 10 |
| 1 through 101 | 50 | 102 |

For example, two delays $\pi\hbar/(3w)$ and $2\pi\hbar/(3w)$ chosen equally often cover a fivefold range. A zero change never raises an ideal flag. Other changes below the threshold can also raise a flag. This tests the presence of a change, not its source or its sign.

## 4 · Unlimited range

No finite menu works at all energies. With a continuously chosen delay the probability density $\sin\tau/2$ on $0\le\tau\le\pi$ gives

$$
 C(x)=\frac{1+\cos(\pi x)}{2(1-x^2)},\qquad C(1)=0.
$$

This is the scaled extremal function in [B. F. Logan's 1983 theorem on eventually negative functions](https://doi.org/10.1137/0514023). The finite design above samples the same sine profile. The half guarantee is best possible on an unbounded interval since the average of $C(x)$ over $[1,R]$ tends to the probability of zero delay as $R\to\infty$, by dominated convergence. This also covers discrete and mixed delay laws.

**A mean-time bound even for unbounded delays.** For any distribution of nonnegative delays meeting the half guarantee, $C(j)\le0$ for every positive integer $j$. The distance from $\tau$ to the nearest multiple of $2\pi$ has the absolutely convergent Fourier series

```math
 d(\tau,2\pi\mathbb Z)=\frac{\pi}{2}
  -\frac4\pi\sum_{\substack{j\ge1\\ j\ {\rm odd}}}\frac{\cos(j\tau)}{j^2}.
```

Integrating the triangular function on $[-\pi,\pi]$ gives these coefficients. Taking expectations and using $\tau\ge d(\tau,2\pi\mathbb Z)$ gives $\mathbb E\tau\ge\pi/2$. Equality is attained by the sine density. It is the only such nonnegative delay distribution attaining that mean. Indeed equality requires support in $[0,\pi]$ and vanishing of all odd cosine moments. Cosine polynomials are dense there as polynomials in $\cos\tau$, so the law is invariant under reflection about $\pi/2$. At every odd integer $j\ge3$ the differentiable transform is zero at an interior maximum. Thus $\mathbb E[\tau\sin(j\tau)]=0$, and reflection gives $\mathbb E\sin(j\tau)=0$. Even sine moments also vanish by reflection. Subtract a multiple of $`\sin\tau\,d\tau`$ to match the first sine moment. All sine moments of the remaining measure vanish. Since $\sin(j\tau)$ is $\sin\tau$ times a polynomial of degree $j-1$ in $\cos\tau$ with nonzero leading coefficient, the remainder is supported at the endpoints. Any positive endpoint mass would give positive cosine moments at sufficiently large even integers. Normalization now fixes the stated density.

Time here is the parameter of each controlled phase, not the full runtime of both gates and their preparation. See also [randomized evolution for phase suppression](https://arxiv.org/abs/0903.1652). No priority claim is made.

## 5 · A test an experiment could fail

1. Independently calibrate the two controlled phase gates and their sign, and test zero transfer. Prepare an actual energy change independently of the chosen setting. For two settings scan $x=1,1.5,2,5,6$. Predicted flag probabilities are respectively $0.5,0.75,0.75,0.5,0$.
2. Interleave the settings randomly. A controller informed of the delay can change the transfer and invalidate the guarantee. If each relative phase has absolute error at most $\eta$, the flag probability changes by at most $\eta/2$. A total variation error $\zeta$ in the timing probabilities adds at most $\zeta$. Include the independent readout error as well.
3. For independent Bernoulli trials in each of $K$ settings or prepared comparisons, $N$ trials per comparison give simultaneous two-sided Hoeffding error $\sqrt{\log(2K/\alpha)/(2N)}$ at confidence at least $1-\alpha$. For $K=5,N=5000,\alpha=0.05$ this is about 0.0231. This is a prospective design, without experimental data.

If verified, this would test the comparative readout under known phase and energy controls. It would not determine the limiting speed of another species. The observer lesson is narrower and operational. Keeping a relation between the two endpoints can reveal what even a perfect measurement on the later marginal alone cannot reliably detect.
