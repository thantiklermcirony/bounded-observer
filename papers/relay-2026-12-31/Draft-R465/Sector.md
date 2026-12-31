# How much can a single vertex or edge bit reveal?

**Bounded Observer R465 · Written result for review**

[Synthetic checks](sector.py) · [Output](sector.txt)

The patch energy can be read without a stationary reference. Launch on vertices, wait an integer number of ticks and record which of two sectors contains the excitation. The cost is a narrower unambiguous frequency band. At its endpoint one can still estimate the energy with a bounded expected wait, and the necessary maximum wait can be quantified separately.

## 1 · The measurement

Use the bipartite generator and positive vertex stiffness

```math
H=\begin{pmatrix}0&C^*\\ C&0\end{pmatrix},
\qquad L=C^*C.
```

For a normalized vertex launch $f$, let $\nu$ be its probability measure on frequencies $\omega$ of $\sqrt L$. For the patch average, take the mixture over the stipulated internal basis. Each trial starts afresh. Launch $(f,0)$, wait $\ell$ integer ticks and score $Z=1$ anywhere on the vertices or $Z=-1$ anywhere on the edges. There is no recombination, spatial resolution or branch reference in this readout. Preparing the coherent patch and imposing the physical boundary twist are still required.

The vertex component is $\cos(\ell\sqrt L)f$ by the even powers of $H$. Thus

```math
\mathbb E[Z\mid\ell]=2\|\cos(\ell\sqrt L)f\|^2-1
=\int\cos(2\ell\omega)\,d\nu .
```

Projecting only onto the original patch would instead square a mean amplitude. It does not supply this statistic. The contract below concerns this sector bit at a fixed twist, without interventions during a wait.

## 2 · Exact information and its limit

Write $u(\omega)=\mathrm{dist}(\omega,\pi\mathbb Z)\in[0,\pi/2]$. The readings determine the distribution of $u$. Indeed they give all polynomial moments of $\cos(2u)$ by the Chebyshev recurrence. If each candidate has at most $M$ distinct frequencies, the exact population readings at ticks $1,\ldots,2M-1$ suffice. The mass at tick zero is known, and the difference of two candidate distributions on at most $2M$ combined nodes vanishes by the Vandermonde determinant. This is an exact identification statement. Nearly coincident nodes can make inversion unstable.

Let $`E=\int\omega^2\,d\nu`$ and $`E_f=\int u(\omega)^2\,d\nu`$. For a known bound $\omega\le\Omega$,

$$
0\le E-E_f\le G(\Omega),\qquad G(\Omega)=\Omega^2-u(\Omega)^2 .
$$

The function $G$ is continuous and piecewise linear with nonnegative slopes $2j\pi$ on the cells nearest $j\pi$. The estimate $E_f+G(\Omega)/2$ has worst absolute error at most $G(\Omega)/2$. This is **sharp for the general sector experiment**, even with exact probabilities at every integer tick. Two scalar frequencies $\Omega$ and $u(\Omega)$ give exactly the same bits and energies separated by $G(\Omega)$. In particular the exact band ends at $\pi/2$, inclusive. Above it no number of repetitions solves the missing-frequency problem without further information.

The same error applies to a contrast with a known untwisted energy. If both energies must be estimated from sector bits, their two unknown folding corrections enter with opposite signs, so the contrast uncertainty is at most $G(\Omega)$ before sampling error.

### The ambiguity occurs in a positive periodic room

At twists $0$ and $\pi e_1$ one can keep the entire untwisted operator the same in the two candidates, with all seven visible residues present. Take scalar total weights $a_s>0$ on the seven residues $s$ and let $A=\sum_s a_s$. Split each weight equally between $s$ and $s+Ne_1$. Add one whole-period link $Ne_1$ of strength $b$. At zero twist the split has no effect and the extra link vanishes. At $\pi e_1$ the two cross terms of each pair cancel. The stiffness is exactly $(2A+4b)I$.

For $\pi/2<\Omega\le\pi$, choose $\omega_+\in(\pi/2,\Omega)$ and $\omega_-=\pi-\omega_+$. Use $b_\pm=(\omega_\pm^2-2A)/4$ with $2A<\min(\omega_-^2,\Omega^2-\omega_+^2)$. At every twist the stiffness norm is at most $4(A+b_\pm)=2A+\omega_\pm^2<\Omega^2$. At the two stated twists all integer sector probabilities agree. Taking $\omega_+$ up to $\Omega$ approaches the full energy gap. Additional twists can distinguish this example, as the calculation shows. It is a limit on the fixed-setting readout.

## 3 · Finite cost without a strict band margin

The cosine series of the square on $[-\pi,\pi]$, obtained by two integrations by parts and extended periodically, gives

$$
u(\omega)^2=\frac{\pi^2}{12}+\sum_{\ell\ge1}\frac{(-1)^\ell}{\ell^2}\cos(2\ell\omega).
$$

At cap $J\ge1$ put $B_J=\sum_{\ell=1}^J\ell^{-5/2}$ and $S_J=\sum_{\ell=1}^J\ell^{-3/2}$. Choose a wait with probability $\ell^{-5/2}/B_J$ and return

```math
Y=\frac{\pi^2}{12}+B_J\sqrt\ell\,(-1)^\ell Z .
```

The expectation differs from $E_f$ by at most $\sum_{\ell>J}\ell^{-2}\le1/J$. The expected wait is $S_J/B_J<3$ ticks and the variance is at most $B_JS_J<5$, by integral bounds. With no cap the estimator is exactly unbiased for $E_f$ and still has finite expected cost and finite variance. Its possible wait and score are unbounded.

For a finite decision use an odd number $b\ge8\log(1/\beta)$ of independent blocks of $\lceil20/\epsilon^2\rceil$ trials each. Report the median of the block averages. Chebyshev bounds each block's chance of missing its expectation by more than $\epsilon$ by $1/4$. Hoeffding bounds a mistaken majority by $\exp(-b/8)$. Thus with probability at least $1-\beta$ the folded energy error is at most $\epsilon+1/J$. Apply the midpoint correction of section 2 for a wider band. A known untwisted baseline can be subtracted directly. With independently sampled uniform twists the same procedure estimates the mean. The cap and the random draw require an external scheduling resource.

For $\Omega<\pi/2$ the alternative binomial schedule for amplitudes also applies. Treat the sector bit as the amplitude score at frequency $2\omega$, and divide the final energy estimate by four. Its bias bound becomes $(\pi^2/4)\sin^{2J+2}\Omega$ because the power series variable is now $\sin^2\omega$. The endpoint result above does not need this margin.

**Why this wait law.** Among unbiased estimators of this truncated series from one independently chosen tick and one bit, write $p_\ell$ for the wait law and $c_\ell$ for half the difference between the two conditional mean scores. On scalar frequencies throughout $[0,\pi/2]$, cosine orthogonality forces $p_\ell c_\ell=(-1)^\ell/\ell^2$ for $1\le\ell\le J$. Under a uniform scalar frequency the bit at each positive tick is fair. The variance of the score over frequency, tick and bit is therefore at least $\sum_{\ell=1}^J1/(\ell^4p_\ell)$. Its product with mean waiting time is at least $S_J^2$ by Cauchy–Schwarz. The displayed estimator attains equality. This is a one-draw variance criterion, with no claim of minimax sample complexity over arbitrary protocols.

## 4 · The order of the cap error is necessary

With only ticks $0,\ldots,J$, even noiseless sector probabilities can leave an energy ambiguity of order $1/J$ at the band endpoint. The following finite examples allow the dimension to grow with $J$.

Use $M=8J$ angles $\theta_k=\pi+2\pi k/M$, folded frequencies $\omega_k=\tfrac12\arccos(\cos\theta_k)$, and probability arrays

$$
F_a(k)=\frac1{aM}\left|\sum_{q=0}^{a-1}e^{2\pi i q k/M}\right|^2 .
$$

Compare $(\delta_0+F_J)/2$ with $F_{2J}$, where $\delta_0$ is the point at index zero. Each is realized by a finite positive diagonal spectrum with launch amplitudes equal to square roots of its probabilities. A basis change can keep the launch vector fixed. These are general bipartite systems, with no assumption of a particular lattice.

For $d_\ell=\mathrm{dist}(\ell,M\mathbb Z)$, root-of-unity summation gives the signed cosine moment $(-1)^\ell\mathbb E\cos(2\ell\omega)$ of $F_a$ as $`(1-d_\ell/a)_+`$. The difference of these signed moments is nonnegative at all ticks, zero through $J$ and $1/2$ from $2J$ through $4J$. The square series therefore gives an energy difference at least

$$
\tfrac12\sum_{\ell=2J}^{4J-1}\ell^{-2}\ \ge\ 1/(8J).
$$

One of the two errors must reach $1/(16J)$ for any common point estimate, also in expected absolute error for randomized estimates. Adaptive choices among the allowed independent launches cannot separate identical bit laws. This lower bound concerns the largest wait allowed per launch. It is compatible with a small mean wait and with exact recovery when an independent fixed dimension bound is supplied.
