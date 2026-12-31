# What if the reader can only count repetitions?

**Daniel John Murray · Bounded Observer R538 · Alternative source and observer**  
[The two-block problem](Blind.md) · [Checks](exchange.py) · [Transcript](exchange.txt)

A reader who can repeat a physical step can learn a relation among phases without an external unit of time. A reader who can only watch the same whole step act on everything can lose that ability. We make the difference explicit.

## 1. A fixed total throughout

For each of two labelled species prepare $K$ pairs of equivalent two-level systems, with one excitation per pair. Exchange within each pair takes $|10\rangle$ to $(|10\rangle+|01\rangle)/\sqrt2$. That gate conserves each species total for all possible gaps. Call the two sides A and B. Each alone is diagonal. The initial state has fixed total occupations $(K,K)$.

A repeatable operation on A adds phases $\alpha,\beta$ for the two species' upper levels. B can be stored, or the same operation can be applied a different number of times on B. Write $d=n_A-n_B$. The normalized vector $|\chi_z\rangle$ is the uniform sum over strings on A with occupations $z=(x,y)$ and their complements on B. In this basis the amplitudes, up to a common phase, are

```math
 \sqrt{P_z}\, e^{i d(\alpha x+\beta y)},\qquad
 P_z=4^{-K}\binom Kx\binom Ky .
```

Use the size $M=2K+1$ character grid in [Blind](Blind.md), now with vectors $\sum_z e^{i\theta\cdot z}|\chi_z\rangle$. For a candidate $u/v$, finite summation gives

$$
 \mathbb E[\cos(v\theta_1-u\theta_2)\mid d]=h_vh_u\cos(d\omega),
 \qquad \omega=v\alpha-u\beta.
$$

There is one joint amplitude sum here, explaining the single factor $h_v h_u$. The two independent input blocks in the other experiment give its square. Both readers use operations independent of the hidden phases.

## 2. Which answers survive?

Choose $n_A,n_B$ independently and uniformly from $0,\ldots,L-1$. The normalized score is a geometric sum times its conjugate,

$$
 F_L(\omega)=\left|L^{-1}\sum_{n=0}^{L-1}e^{i n\omega}\right|^2
 =\frac{\sin^2(L\omega/2)}{L^2\sin^2(\omega/2)} .
$$

Use value one at multiples of $2\pi$. Lock the two counts together and the normalized score is one for **every** candidate. For separately randomized counts, scores at nonzero detunings modulo $2\pi$ tend to zero. Aliases at multiples of $2\pi$ survive forever.

For two commuting diagonal steps and independently randomized differences, the factors multiply. A full score survives exactly when the candidate survives both modular tests, for $L\ge2$. If the steps evolve the same generator for positive durations $\tau_1,\tau_2$ with irrational ratio, a joint survivor satisfies $(va-ub)\tau_i=2\pi m_i$ for integers $m_i$. A nonzero detuning would give the rational ratio $m_1/m_2$. Thus in that additional model joint survival identifies $va=ub$. A finite set of readings cannot certify that two durations are incommensurate.

**A finite alternative.** Take positive integer gaps in a common unit, with coprime $a,b$ and $a+b\le23$. There are 171 possibilities. A step of order $r$ means phases $2\pi(a,b)/r$, with the two sides independently delayed by a uniform count from zero to $r-1$. Discard the count labels. The score survives exactly when $r$ divides $va-ub$. Independent random delays of several orders act together by their least common multiple.

| Orders used together | Compatible with 1/1 | Compatible with 4/7 | Compatible with 10/13 |
|---|---:|---:|---:|
| None, or delays locked | 171 | 171 | 171 |
| 3 | 45 | 45 | 45 |
| 3, 4 | 5 | 8 | 8 |
| 3, 4, 5 | 1 | 1 | 3 |
| 3, 4, 5, 7 | 1 | 1 | 1 |

These are ideal expected modes. The three ratios come from the levels $(0,1,2)$, $(0,4,11)$ and $(0,10,23)$ respectively. Each shows the same three sampled states at order three.

**Seven is the smallest possible maximum order for this exact protocol.** With orders $3,4,5,7$ the least common multiple is 420. A positive determinant $va-ub$ is at most 483. For it to be 420 both $v,a$ must be at least 20, since $19\cdot22=418$. This gives $u,b\le3$. The product $va$ would have to lie from 421 through 429. No product of two members of $`\{20,21,22\}`$ lies there. Swapping candidates excludes the negative determinant. Only equality survives. The checker exhausts all 171 truths.

Conversely, every order at most six divides 60. The triples of adjacent gaps $(10,1),(10,7),(10,13)$ are proportional modulo 60 by multipliers 7 and 13, both units. For any such order, multiplying the uniform delay count by the unit permutes its values. Hence the **entire averaged state** agrees for those three candidates for any common launch, not just the selected moments. Even an unrestricted measurement on repeated independent copies of those averaged states cannot separate them. The degeneracy is lifted at seven.

This threshold depends on the integer promise, full-cycle uniform randomization with labels removed, and the available orders. Recording the actual delay, choosing special nonuniform delays, or using a step with unrelated phases changes the experiment. No special universal frequency is implied. Choosing calibrated orders is a physical input. The blind character measurement itself uses no gap values.

## 3. Stopping and abstention

Take $K=2D^2$. In the doubled sequence $L=2,4,8,\ldots$ assign failure probability $\delta_j=\delta/((j+1)(j+2))$ to round $j$ starting at zero. Use $n_j=\lceil128\log(2N/\delta_j)\rceil$ fresh trials for $N$ candidates. Retain candidates within $1/8$ below their calibrated mean $h_vh_u$ or higher. Intersect the survivor lists seen so far. Report only a unique survivor. An empty intersection means that the model or the confidence event failed.

The [bounded sum bound](https://doi.org/10.1080/01621459.1963.10500830) and the union bound give simultaneous errors at most $1/8$ except with total probability at most $\delta$. On this event every exact joint resonance remains. Every other mode eventually falls below threshold since $h_v h_u>1/2$. Under a unique promised resonance the procedure terminates on that event. Without a lower bound on detuning there is no uniform deadline. A physically bounded machine must set a maximum delay, sample count and memory, and allow an inconclusive result.

## 4. A simpler readout

One can replace the joint character measurement with pairwise readouts. Within a trial set a common delay difference. For each species measure $m$ pairs in the logical X basis and another $m$ in the logical Y basis of the one-excitation space. The signs of Y are calibrated to the launch convention. The two empirical averages form a complex estimate $z$ of the phase $w$ on the unit circle. Its expected squared error is at most $2/m$. Normalize $z$ to unit length, using one at zero. The expected absolute error of the normalized estimate is at most $2\sqrt{2/m}$ by triangle inequality and Cauchy–Schwarz.

Take the real part of the first normalized estimate raised to $v$ times the conjugate of the second raised to $u$. Telescoping the powers bounds the error in its expectation by $2D\sqrt{2/m}$. With $m=512D^2$ that is at most $1/8$. A true resonance scores at least $7/8$. Once each false delay factor is at most $1/4$, its score is at most $3/8$. For this fixed design a threshold of $5/8$ and $\lceil32\log(2N/\delta)\rceil$ independent trials suffice. The script exercises this readout on simulated pair counts.

This construction pays for local control and a system that can be stored while its counterpart changes. Its prepared pairs and controllable steps lie outside the [lower bound's input contract](Cost.md). The construction removes a calibrated continuous time reading from a modular comparison. It still assumes that repeated operations are physically the same, that preparation and readout are stable, and that repeated trials can be recorded.
