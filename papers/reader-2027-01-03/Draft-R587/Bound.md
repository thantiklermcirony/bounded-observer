# How much could a missed interaction change a record?

**Bounded Observer R587 · A finite-window bound with forward tests**  
[Partition theorem](Split.md) · [Checks](bound.py) · [Results](bound.txt) · [Earlier Gram test](../Draft-R586/Three.md)

The exact partition test concerns all times. A different question has a quantitative answer even without a dimension bound or a bound on the fastest frequency. Fix an observation window. How much could a whole sequence of readings in another group alter the outcome distribution of our own?

Use sharp binary Lüders instruments in a finite closed system. For calibration prepare the completely mixed state. Use $\alpha_t$ as in [Split](Split.md) and normalized trace norm of degree two, $`\|Q\|_2^2=\mathrm{Tr}(Q^\dagger Q)/D`$, with $D$ the dimension. We need no knowledge of its numerical value. Define

```math
 C_A(t)=D^{-1}\mathrm{Tr}(A\alpha_t A),\qquad
 x_{A,B}(t)=\|D_B\alpha_t A\|_2=\tfrac12\|[B,\alpha_t A]\|_2 .
```

$C_A$ is an ordinary two-read mean product. The second quantity lies between zero and one. It measures influence in a specified order. To cover both orders exchange the names of the signs.

## 1. Use an imperfect return

Choose a time $W$ at or after the last lag to be tested. Measure $C_A(W)$ and put $\delta=\sqrt{2(1-C_A(W))}$. At selected lags $t$ compare the mean product between 0 and $W$ with and without reading $B$ at $t$. The difference $e=E(t,W-t)$ satisfies

$$
 \left|x^2-e\right|\le\delta x,\qquad
 x\le f(\delta,|e|)=\frac{\delta+\sqrt{\delta^2+4|e|}}{2}.
$$

Indeed $e=\langle D_B\alpha_t A,D_B\alpha_{t-W} A\rangle$ and the distance between the unprojected words is exactly $\delta$. Apply Cauchy–Schwarz. Use a lower confidence limit on $C_A(W)$ and an upper limit on $|e|$. Cap the resulting bound at one. With no useful return the result can be vacuous.

There is an alternative when no single return works. Approximate $\alpha_t A$ by a fixed real sum $\sum_j c_j\alpha_{-s_j} A$ with $s_j\ge0$. Replace $e$ by $\sum_j c_j E(t,s_j)$ and use the squared error
$$
 \delta^2=1-2\sum_j c_j C_A(t+s_j)+\sum_{jk}c_j c_k C_A(|s_j-s_k|).
$$
Use simultaneous intervals or a held-out test after choosing weights. This adapts the Gram method in R586. The projected residual bound above retains the extra factor $x$.

## 2. Guard against motion between ticks

Use a grid covering $[0,T]$ so each lag is within $h$ of a tested lag. Add a single experiment for each sign $A$. Choose a fresh delay uniformly on $[0,h]$ and estimate $p_A$, the probability that the two readings of $A$ disagree. Then

```math
 \boxed{\ \sup_{0\le t\le T} x_{A,B}(t)
 \ \le\ \min\{1,\ \max_{\rm grid} f(\delta,|e|)+\sqrt{12p_A}\}\ . }
```

To prove it, $C_A$ is a convex combination of cosines of energy differences, with weights given by squared matrix elements divided by dimension. For every real frequency $\omega$,

$$
 \sup_{|u|\le h}(1-\cos\omega u)\le3\left(1-\frac{\sin(\omega h)}{\omega h}\right).
$$

At zero take the continuous limit. For $0<|\omega|h\le\pi$, $(1-\cos v)/v^2$ decreases on $[0,\pi]$ by the monotonicity of $\sin(v/2)/(v/2)$. Integrate its quadratic lower bound on the interval. For $|\omega|h\ge\pi$ the right side is at least $3(1-1/\pi)>2$. Averaging proves $1-C_A(u)\le6p_A$. The triangle inequality for the projected norms then gives the bound.

The random delays must genuinely sample the claimed distribution. A clock rounding every draw to the same finite grid can miss a fast oscillation. A total variation error in the delay law adds at most that error to the inferred average disagreement. A discrete approximation to a continuous uniform law does not have small total variation in general. Additional timing or bandwidth information would be needed in that case. A single grid alone cannot give this guarantee.

## 3. From pairs to a whole history

Fix any predetermined finite sequence of readings and times in this interval. Keep some outcomes and insert additional readings whose outcomes are ignored. Compare the distribution of the kept outcomes against the one with all insertions omitted. For each insertion $A$ before a kept reading $B$, let $u_{A,B}$ be a certified bound on $x_{A,B}$ at their time separation. Then the total variation distance of the **entire** kept record is at most

```math
 \boxed{ \min\{1,\ \sum_{\text{insertion before kept}}u_{A,B}\} . }
```

Work in the interaction picture, with every projector pulled back to the initial time. Coherently store every outcome in a fresh register. This gives an isometry whose branches are products of projectors on a purification of the mixed state. Compare two adjacent orders, keeping the outcome labels attached to their questions. For signs $U,V$ the branch difference is
$$
 [P_V^b,P_U^a]=ab[V,U]/4 .
$$

The earlier forgotten instrument is unital, so summing over all earlier records gives the mixed state again. The later isometry preserves norms. Summing the four squared branch differences thus gives $`\|[V,U]\|_2^2/4=x_{A,B}^2`$ for that pair. The distance of the two purified vectors bounds the total variation of any resulting classical distribution. Move every inserted projector family to the end by adjacent exchanges. The triangle inequality gives the sum, and deleting the final unread instruments leaves every kept probability unchanged. Times stay attached to operators throughout this algebraic comparison. No backwards evolution is performed.

If the history starts in another state $\rho\le K I/D$ with independently known $K$, multiply the sum by $\sqrt K$ before capping. This follows because every unital positive prefix preserves that inequality. Calibration above still uses the mixed state. The result does not cover adaptive choices that use discarded outcomes, postselection, arbitrary unknown instruments or unlimited observation time.

## 4. A finite example

Take $`H=(2\pi/h)\,X_0X_1/2`$, $A=Z_0$, $B=Z_1$. Then $x(t)=|\sin(2\pi t/h)|$. Every sample at integer multiples of $h$ sees an exact return and zero influence. The random-delay disagreement on $[0,h]$ is $1/2$, correctly blocking any small certificate.

For an example with a useful finite bound, use a grid of five lags from zero through $W$ and a random-delay interval $[0,W/8]$. Suppose the uninterrupted test, each of the five interrupted tests and the random-delay test each report zero disagreements in 100,000 independent trials. At joint confidence at least 99% the seven disagreement probabilities are all at most $q=1-(0.01/7)^{1/100000}$, by one-sided binomial inversion and the union bound. Thus $\delta\le2\sqrt q$, $|e|\le2q$ and $p_A\le q$. [The calculation](bound.txt) gives the corresponding bound per crossing and for three crossings of the same ordered pair. These are hypothetical counts. They are not experimental evidence of zero influence.
