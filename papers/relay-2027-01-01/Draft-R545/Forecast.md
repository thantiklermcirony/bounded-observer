# How far can an observer predict by counting alone?

**Daniel John Murray · Bounded Observer · R545 · 1 January 2027**

[Calculation](forecast.py) · [Results](forecast.txt) · [Interaction test](README.md)

A finite observer may be able to repeat an operation without knowing how many seconds it takes or which energies it involves. Can a sample of short runs say anything rigorous about a longer run? Yes, for a specified comparison with a stationary source. There is a sharp worst-case prediction. A hidden counter defeats it if the source assumption is removed. A second experiment replaces that assumption by extra preparation and answers a different question.

This is a written derivation and computational check. No physical data have been collected.

## 1. The prediction

Let $U$ be one repeatable unitary step on a finite device, including any internal memory, and let $S$ be a fixed unitary probe. Let the initial density matrix $\rho$ satisfy $`U\rho U^*=\rho`$. A full tracial source suffices. With phase-aligned coherent control, compare $S U^k$ and $U^k S$. Their negative outcome probability is

```math
 p_k=\tfrac14\|(S U^k-U^k S)\sqrt\rho\|_F^2 .
```

The order of repetitions is meaningful, but there is no assumption that $U$ came from a known time interval or a spectrally bounded generator. No spatial metric is needed. A fixed independent random mixture of probes is allowed by linearity.

Choose the number of repetitions uniformly between 1 and $M$ on each training trial. Write $m=(p_1+\cdots+p_M)/M$. For **every** horizon $K\ge M$,
$$
 \max_{1\le k\le K} p_k\ \le\ \min(1,C(M,K)m),\qquad
 C(M,K)=\frac{6K^2}{(M+1)(2M+1)},
$$
with one exception, $C(2,2)=2$. The factor is the least possible universal multiplier, including for the local exchange example below. For every individual future count $k>M$, the multiplier $C(M,k)$ is sharp at that count.

In particular the worst failure through the entire training range is at most **three times the average**, regardless of how large that range is. Extending the horizon to twice the range costs less than a factor of twelve. The bound constrains probabilities. It does not predict an individual trial.

**Example for a future experiment.** Freeze $M=100$ and run 600 independent trials. Suppose all have zero failures. An exact one-sided 95 percent upper confidence bound on $m$ is then $1-0.05^{1/600}$. It gives simultaneous upper bounds of 1.472 percent through count 100, 1.502 percent through 101 and 5.888 percent through 200, rounded upwards. The longest training run is 100. There is no extra multiplicity penalty for these horizons because the same event bounding $m$ implies all the inequalities. This zero-failure rule reports no guarantee beyond the trivial one after any failure. For known absolute error $b$ in the training probability add $b$ before multiplying. Unknown drift or correlated miscalibration invalidates the comparison.

## 2. Why the bound is sharp

Since $U$ and $\rho$ commute, diagonalize them together. Write $U_{jj}=e^{i\theta_j}$ and $\rho_{jj}=r_j$. Then
$$
 p_k=\sum_{i,j}r_j|S_{ij}|^2\sin^2(k(\theta_i-\theta_j)/2).
$$
All weights are nonnegative. Each half difference can be reduced to $x\in[0,\pi/2]$ by periodicity and reflection. It suffices to bound $\sin^2(kx)$ by a multiple of $A=M^{-1}\sum_{j=1}^M\sin^2(jx)$.

**Slow components.** If $`0<x\le\pi/(2M)`$ then $\sin(jx)\ge(j/M)\sin(Mx)$ by concavity. Hence
$$
 A\ge\frac{(M+1)(2M+1)}{6M^2}\sin^2(Mx).
$$
For $k\le M$ the numerator is at most $\sin^2(Mx)$. For $k>M$ use $|\sin(kx)|/(kx)\le\sin(Mx)/(Mx)$. This follows from the decrease of sinc through $\pi$ and the bound $1/\pi$ beyond $\pi$, whereas $\mathrm{sinc}(Mx)\ge2/\pi$. At $x=0$ every term vanishes.

**Fast components and any future horizon.** If $\pi/(2M)\le x\le\pi/2$, summing the finite cosine series gives
$$
 A=\frac12+\frac{1-\sin((2M+1)x)/\sin x}{4M}
 \ge\frac12-\frac{\cot x}{4M}
 \ge\frac12-\frac1{2\pi}>\frac13 .
$$
Here $\csc x-1\le\cot x$ and $\cot x\le1/x$. Since $C(M,M+1)>3$, this suffices for every $K>M$.

**The sharp in-range constant.** For $M\ge4$ put $N=2M+1$. On the fast interval $\sin(Nx)/\sin x\le N/6$. Indeed the numerator is nonpositive up to $Nx=2\pi$. From $2\pi$ to $9\pi/4$ it is at most $1/\sqrt2$ while $\sin x\ge4\sqrt2/N$. Thereafter $\sin x\ge9\sqrt2/(2N)$. Both lower bounds follow from the chord of sine on $[0,\pi/4]$ and monotonicity, since $N\ge9$. Consequently $A\ge5N/(24M)\ge(M+1)N/(6M^2)$.

For $M=3$ divide the three terms by $\sin^2 x$ and put $t=\cos^2 x$. Their sum is $16t^2-4t+2$. It dominates $14/9$ times each of $1,4t,(4t-1)^2$ on $[0,1]$. For the first two differences the quadratic discriminants are negative with positive leading coefficient. For the third the difference is $4(1-t)(20t+1)/9$. For $M=1$ the statement is immediate. For $M=2$ either term is bounded by their sum, and $x=\pi/2$ attains the factor two. The accompanying script independently checks $M=1,\ldots,6$ by exact rational polynomial subdivision.

**Attainment in the limit.** A two-level diagonal $U$ with phase difference $2x$ and a flip $S$ gives the single sine square for any diagonal source. As $x$ tends to zero the ratio at $K$ tends to $K^2$ divided by the mean of $1^2,\ldots,M^2$, precisely the stated constant. This is a sharp uniform ratio, not a statement that at any given nonzero mean the linear bound is attained.

## 3. The connection to physical parts

Take two independent copies of a device, each prepared with full tracial weight. If the one-device step is $V$, use $U=V\otimes V$. Let $S$ exchange just one identified register between copies. Then
$$
 p_k=\tfrac12(1-\sum_a\lambda_a(k)^2),
$$
where $\lambda_a(k)$ are the squared Schmidt coefficients of $V^k$ as a normalized operator across that register and the rest. To see this, regard $V^k$ as a vector in the product of the two operator spaces with normalized trace inner product. Conjugating its tensor square by $S$ exchanges the local operator legs. Taking the overlap with the original tensor square gives the purity of its local operator reduction, namely $\sum_a\lambda_a(k)^2$. Expanding the path difference gives the displayed result. This uses the established operator entanglement viewpoint of [Zanardi](https://arxiv.org/abs/quant-ph/0010074).

For a uniform choice among the three register swaps the mean failure at count $k$ is $F(k)/6$ in the notation of [R544](README.md). A small failure rate limits the total operator entanglement with the other parts, including a spectator. The result concerns the chosen steps, never the dynamics between them. In particular a static interaction that revives exactly at the sampled step can remain invisible.

The same sharp multiplier survives this restriction. Use a three-level register with $R=\mathrm{diag}(1,1,-1)$ and a hidden two-level part with $Z=\mathrm{diag}(1,-1)$. Take $V=\exp(ixR\otimes Z/2)$. The two conditional unitaries are $e^{\pm ikxR/2}$, with overlap of squared magnitude $1-(8/9)\sin^2(kx)$. They have equal weights, so $p_k=(2/9)\sin^2(kx)$. The other two visible registers can be left untouched.

## 4. A hidden counter defeats the prediction

Drop stationarity. In a space of $M+2$ states, start at position zero. The step shifts the position by one on a cycle. Let $S$ be a diagonal sign change at position $M+1$ only. For every count through $M$ the two orders agree on the starting state. At $M+1$ they differ by a sign and $p_{M+1}=1$. All operations are fixed and reversible. An arbitrary starting state can contain the date of a future failure.

## 5. A finite replacement for a stationary source

This variant allows **any** fixed source. It predicts comparisons over a range of starting positions, with extra preparation steps. It cannot turn the preceding counterexample into a fixed-origin forecast.

Choose positive weights $a_b$ for $b=0,\ldots,L-1$ with $\sum a_b^2=1$ and extend by zero. For a gap $`j<L`$, let $r_j=\sum_b a_b a_{b+j}$. Choose the origin $b$ with probability $a_ba_{b+j}/r_j$. First run $b$ steps from $\rho$, then perform the order comparison at gap $j$. Call the resulting average negative probability $P_j$. There must be no label input to the operations other than the prescribed repetition schedule.

Define $v_b=U^{-b} S U^b\sqrt\rho$, which has Frobenius norm one. At origin $b$ the failure is $`\|v_{b+j}-v_b\|_F^2/4`$ by unitary invariance. On a cyclic list of length $2L$ form the sequence $y_b=a_b v_b$, zero on the second half. Then for all $`j<L`$,

```math
 Q_j=\tfrac14\sum_b\|y_{b+j}-y_b\|_F^2
     =\tfrac12(1-r_j)+r_j P_j .
```

There is no wraparound overlap from padding. Expanding $y$ in the orthonormal eigenbasis of the cyclic shift gives a positive mixture of sine squares for $Q_j$. No spectral information about the physical $U$ was used. Consequently for $`M<k<L`$,
$$
 P_k\le
 \frac{C(M,k)\big[\overline{(1-r)/2}+\overline{rP}\big]-(1-r_k)/2}{r_k},
$$
where bars average the first $M$ gaps. For a simple implementation sample $j$ uniformly and replace $\overline{rP}$ by the upper bound $\overline P$. A tighter version samples the training gap with probabilities proportional to $r_j$ and multiplies the observed mean by $\overline r$.

For $a_b=\sqrt{2/(L+1)}\sin(\pi(b+1)/(L+1))$, the script checks the identity on six nonstationary devices. With $M=100,L=2000,k=200$ the simple bound is $`P_{200}\le0.001237+12.388\,\overline P`$, rounded up. The cost is substantial. The reader may already have run 1,999 total steps during preparation and training. It is the **gap** of 200 that was held out.

## 6. What remains open

The forecast uses stable repetition, a coherent probe and a protected source assumption or an explicit way to vary the origin. A passed test supports an inequality about these observables. It gives no universal guarantee for an unmeasured state or a changing controller. The first untested count in section 4 asks exactly when a finite memory can schedule a surprise. [Timer](Timer.md) quantifies the strongest such surprise at the minimum training length, and [Window](Window.md) extends the calculation.

Run **python -B forecast.py** with Python 3.11, NumPy and assertions enabled. The computation includes exact small polynomial checks, numerical grids, explicit two-copy swaps, a hidden counter and finite starting positions. The general bound is proved above. No priority claim is made.
