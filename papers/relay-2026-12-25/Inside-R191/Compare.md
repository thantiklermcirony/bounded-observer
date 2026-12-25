# One comparison can cover a whole clock window

**Daniel John Murray · The Bounded Observer · R191 · Proposed experiment**

[Guide](README.md) · [Interactive calculation](index.html) · [Independent checks](compare.py) · [Why separate scans can fail](Calibration.md)

What if we could test the missing physical assumption directly? A load is supposed to act on a clock exactly like a known change in the phase of the reference. The two constructions must agree on the **same** records. Fitting a separate spectrum to each one can miss a rotation of those records.

Choose one integer $j$ uniformly from $1,\ldots,M$. Send a coherent reference down two arms. One implements $j$ uses of the actual loaded step $V$. The other implements $j$ uses of the predicted step $U$, including the desired phase tag. Interfere the arms on the whole record and count the usually dark output.

Here is a worst-case guarantee, independent of the number of ticks $M$. A small *average* dark probability limits the largest possible discrepancy at **every tested tick**, even if the two dynamics do not commute. There is no assumption about the largest internal frequency. This is an analytic prediction with simulations. The apparatus still needs to be built or identified.

## 1. What must be measured

Take two fixed unitaries on a common $n$-dimensional record. Define

```math
 C_j=\frac1n\mathrm{tr}[(U^j)^\dagger V^j],\qquad
 p_j=\frac{1-\Re C_j}{2}=\frac{\|U^j-V^j\|_F^2}{4n},\qquad
 \bar p=\frac1M\sum_{j=1}^M p_j.
```

The cross term is a return of the original law divided by $n$, with any scalar gains removed. In a quantum implementation, choose a uniformly random basis state, put a control in the equal superposition, apply the two powers conditionally, then read the control in the plus/minus basis. The minus probability for input $v$ is $`\|(U^j-V^j)v\|^2/4`$. Averaging gives the formula. This requires an actual coherent control and known relative phase. A maximally mixed input or equivalent purification gives the same trace. The probability interpretation and successful preparation are physical premises.

A shift by $s$ relative to a base generator $X$ can be tested by $U=e^{is\tau}e^{-i\tau X}$ and $V=e^{-i\tau X_s}$ for tick duration $\tau$. This is a comparison of two operationally specified procedures. It does not supply the unit of $s$ or the sign convention by itself.

## 2. A uniform bound with sharp constant

For every positive integer $M$,

$$
 \boxed{\max_{1\le j\le M}p_j\ \le\ 3\bar p .}
$$

**Proof.** Diagonalize the unitaries separately with eigenvectors $u_a,v_b$ and eigenphases $\alpha_a,\beta_b$. Expanding the trace gives a *positive* mixture

$$
 p_j=\sum_{a,b}\frac{|\langle u_a,v_b\rangle|^2}{n}
        \sin^2(j(\beta_b-\alpha_a)/2).
$$

The weights sum to one. Fold the phase difference to $x\in[0,\pi]$. It suffices to bound each scalar sequence.

* For $Mx\le\pi$ the maximum is at $M$. Concavity of sine on $[0,\pi/2]$ gives $\sin(jx/2)\ge(j/M)\sin(Mx/2)$. The mean of $(j/M)^2$ is $(M+1)(2M+1)/(6M^2)>1/3$.
* For $Mx>\pi$, use the geometric sum
$$
 \sum_{j=1}^M\cos(jx)=\frac12\left(\frac{\sin((M+1/2)x)}{\sin(x/2)}-1\right).
$$
If the numerator is nonpositive the mean cosine is nonpositive. Otherwise $(M+1/2)x>2\pi$. Since $\sin(x/2)\ge x/\pi$, the sum is less than $`(M+1/2)/4-1/2<M/3`$. In both cases the mean sine square is at least $1/3$, and the maximum is at most one.

Summing preserves the bound. For scalar clocks take the small-phase limit at fixed $M$ and then $M\to\infty$. The ratio tends to three. No smaller constant works uniformly.

The continuous version with uniform $t\in[0,T]$ follows by taking finer grids for fixed continuous generators. The grid means converge and every duration is approached by grid points. Continuous ideal randomization is a separate assumption from a finite digital clock.

**Why repetition matters.** If one arm depends arbitrarily on $j$, set it equal to the other at every tick except one, and reverse its sign there. The ratio becomes $M$. Preparing the same two powers on every shot is essential.


### The best constant for a specified window of eight ticks or more

Keep the terms discarded in the estimate. For $M\ge8$ the sharp factor is

$$
 L_M=\frac{6M^2}{(M+1)(2M+1)} .
$$

For $Mx\le\pi$ this is exactly the reciprocal of the mean square fraction above. When $Mx>\pi$ and the numerator in the geometric sum is positive, the proof gave a mean sine square above $3/8+3/(16M)$. Subtracting $1/L_M$ leaves $(2M+1)(M-8)/(48M^2)\ge0$. With nonpositive numerator the mean is at least $1/2$, which also suffices. Mixing preserves the bound and taking $x\downarrow0$ proves sharpness. In particular $L_8=128/51$. Keep the universal factor three for arbitrary window lengths. The displayed refinement does not extend to all short windows. At $M=2,x=\pi$ the ratio is two and the formula would give only $8/5$.

## 3. What this buys for a later experiment

The root mean squared vector error over a uniform input basis is at most $\sqrt{12\bar p}$ at every tick in the window. For a particular unit vector the operator norm bound is

```math
 \max_j\|U^j-V^j\|_{\rm op}\le\min(2,\sqrt{12n\bar p}).
```

A normalized trace can hide a change on a single direction. The dimension cost for arbitrary inputs cannot in general be discarded. Products of several tested segments inherit the **sum** of their operator bounds by telescoping and unitarity. This also bounds the change in probability of any final event, capped at one, by the pure-state trace distance bound. For a direct proof, the difference of two unit projectors has nonzero eigenvalues at most $\pm\sqrt{1-|\langle u,v\rangle|^2}$ in magnitude, bounded by $`\|u-v\|`$. Its positive part has rank at most one.

For the clock response integrated to $T$ in [Clock.md](Clock.md), the continuous version gives a uniform operator error at most $\sqrt{12n\bar p}(1-e^{-\eta T})/\eta$ between the two truncated transforms on the record or in one entry between unit vectors. For a full matrix compressed by a port map $V$, multiply by $`\|V\|^2`$. Consequently one joint randomized check constrains an entire frequency scan with the same load. A distinct applied load needs its own check or a separate regularity argument.

**Exact zero.** For a finite grid $\bar p=0$ forces $U=V$, since the first tick is included. With two exact tick sizes of irrational ratio, equality extends to all elapsed times by composition and continuity, hence $X_s=X-sI$ by differentiation. A single tick cannot exclude extra whole cycles. For example $X_s=X-sI+(2\pi/\tau)P$ with any commuting projection $P$ passes exactly on its grid. The finite guarantee covers only tick powers. No finite-precision inference of equality of unbounded generators follows.

If independently known that $X_s=X-sB$ with the same Hermitian $B$ across loads, **one nonzero exact continuous comparison forces $B=I$ on the entire tested record**. No commutativity with $X$ is required. If the dependence is unconstrained, add $s(s-s_0)C$ to a good family to keep two settings identical while changing others.

## 4. A prediction for an experiment that can fail

Fix the demonstration to $n=2$, $M=8$ and $U=\mathrm{diag}(1,i)$. A rival has $V=S U S^\dagger$ for the real rotation $S$ by an angle $\theta$. Every individual power trace agrees exactly. Yet

```math
 p_j=\sin^2\theta\,\sin^2(j\pi/4),\qquad \bar p=\tfrac12\sin^2\theta .
```

At $45$ degrees this means **one dark click in four on average**. At zero degrees the ideal prediction is zero. The difference remains after hiding all separate spectral labels. A common conjugation is a change of coordinates and leaves the joint trace unchanged. Rotating just one arm is a physical relative misalignment.

A prospective test should lock the two circuits, input sampling, random tick distribution, stopping count, acceptance threshold, false-dark behavior and false-bright behavior in advance. Blind the intervention labels. Check an identical-arm reference, a deliberately rotated arm and a phase reversal. Keep all trials, including failed preparations under a declared loss model. The result tests the joint apparatus model. It does not distinguish the Bounded Observer framework from quantum theory implementing the same operations.

### What zero observed clicks would mean

For $N$ independent identically distributed trials with fresh random ticks and inputs and no recording error, the chance of no dark clicks is $(1-\bar p)^N$. An exact one-sided upper bound at confidence $1-\alpha$ after zero clicks is $`p_*=1-\alpha^{1/N}`$. The rule can return the trivial bound one for any nonzero count. For $N=10000$ and $\alpha=0.05$ it gives

| Conditional on zero, ideal recording | Upper bound, rounded up |
|---|---:|
| Mean dark probability | 0.000300 |
| Largest tick probability | 0.000899 |
| Root mean squared vector error at any tick | 0.0600 |
| Worst input vector error, two dimensions | 0.0848 |

With a certified lower detection efficiency $e>0$ for a true dark event, the bound on true mean becomes at most $`p_*/e`$ under the corresponding recording model. If the actual tick distribution has total variation distance at most $\epsilon$ from uniform, add $\epsilon$ to that probability before applying the factor three. Coherent drift, changing arms or missing outcomes outside that model can invalidate the guarantee. A failed calibration needs an apparatus investigation before a claim about physics.

## 5. Limits of the claim

The clock law fixed a particular positive weight on whole records. This test spends that resource. A single unknown pure input does not generally produce the positive mixture in the proof. The separate scans of R190 do not provide this comparison for free. And a target constructed as a phase tag by the same electronics as the supposed independent load could give circular agreement. The physical work is to implement two independently constrained arms and establish the scope of the shared record.
