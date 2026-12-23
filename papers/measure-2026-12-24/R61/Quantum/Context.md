# Which limit belongs to the reference, and which to the receiver?

**R61 · Comparison with earlier results and two sharper bounds**  
[Apparatus and notation](README.md) · [Single-use and sequential checks](results.txt)

The flat one-use limit is an established result in quantum reference frames. Two further questions have different answers. How much worse is the specified bare converter, even with the best possible pump? How many **entirely correct** records can one finite reference support? Here the one-use bare error is asymptotic to $\pi/(16N)$. For independent fair signs, a reference capped at $N$ supports order $N^2$ correct records at fixed joint reliability under unrestricted invariant detection. The specified sequential bare receiver supports order $N$.

These are statements about the input alphabet, the allowed receivers and the resource supplied. No claim of historical priority is needed.

## 1. What is already known

**The same binary experiment.** Subtract the common rail energy $\omega$ and use $\Delta$ as unit. Identify $a$ with level zero and $r$ with level one. Up to a global sign, the two inputs become the single-rail qubits with phases zero and $\pi$. Bartlett, Rudolph, Spekkens and Turner use exactly this discrimination task. Their equations (14)–(15) resolve the two-dimensional equal-energy sectors. Equation (21) gives the real adjacent coherence for their readout. Equations (24)–(25) give the sine reference and exact success $[1+\cos(\pi/(N+2))]/2$. These are the flat results of [§§1–2](README.md). The finite endpoints with no partner carry no sign information. Guessing fairly there preserves equal performance on both signs. [Bartlett et al., *Degradation of a quantum reference frame*, §IV and Appendices C–D](https://arxiv.org/pdf/quant-ph/0602069#page=6).

For an arbitrary known mixed reference, an invariant decision can choose a different phase in each sector, giving $\sum_n|\rho_{n,n-1}|$ for its best contrast. A fixed real mixer instead sees $`\mathrm{Re}\,\sum_n w_n\rho_{n,n-1}`$. The optimized flat values coincide because a pure pump with aligned amplitudes saturates the entrywise positivity bound.

**Why a sine appears elsewhere.** In canonical interferometric phase estimation the first circular moment of a state with nonnegative amplitudes is $\sum_n x_nx_{n-1}$. Maximizing this moment gives the same sine profile. The Holevo variance $C^{-2}-1$ and binary error $(1-C)/2$ are different functions of that moment. In particular the leading flat binary error is $\pi^2/(4N^2)$ by the exact cosine formula. The related mean-energy optimization for phase sharpness also has a more detailed Bessel-function treatment. [Berry and Wiseman, equations (6)–(10)](https://arxiv.org/pdf/quant-ph/0009117#page=2), [Berry, Hall, Zwierz and Wiseman, equations (74)–(78)](https://arxiv.org/pdf/1209.3547#page=10).

**Bare exchange.** The $a,b$ pair with one signal excitation and a lowering pump has the resonant Jaynes–Cummings square-root matrix element. The bypass $r$ is essential to the score. A control pulse that perfectly moves a known state can still leave a distinguishable pump and lose the interference with $r$. Earlier work optimizes bosonic drives for gate fidelity and for preparing known or unknown atomic states. Their tasks help explain why photon-number spread matters, but their gate errors cannot simply be inserted in this receiver. [Ikonen, Salmilehto and Möttönen, §§III–IV](https://arxiv.org/pdf/1609.02732#page=3), [Goldberg, Steinberg and Heshami, §§2–3](https://arxiv.org/pdf/2210.12167#page=3).

**Repetition.** Bartlett et al. follow the quality of a *next test* after previous outcomes have been discarded. Their cap restricts the initial reference and their update acts on an oscillator. They report numerical quadratic longevity for that criterion. R61 keeps the finite cap throughout and asks for all files jointly correct, with a separate overlap bound for returning the inputs and pump. Sine batteries for implementing reversible gates, the clock that applies gates along a path, and engineered perfect-transfer couplings all have precedents. [Bartlett et al., equations (20)–(27)](https://arxiv.org/pdf/quant-ph/0602069#page=7), [Chiribella, Yang and Renner, equation (11)](https://arxiv.org/pdf/1908.10884#page=4), [Caha, Landau and Nagaj, §2.1](https://arxiv.org/pdf/1712.07395#page=3), [Christandl et al., engineered chain](https://arxiv.org/pdf/quant-ph/0309131#page=3).

## 2. Sharp leading error for the bare converter

Optimize over all pump states on $0,\dots,N$ and $0\le A\le\pi$ for one exchange followed by the **specified** mixer. Write the optimum error as $\epsilon_N$. Then
$$
 \boxed{\displaystyle
 \epsilon_N\ge\frac{\pi}{16N+4\pi},\qquad
 \lim_{N\to\infty}N\epsilon_N=\frac{\pi}{16}.}
 \tag{2}
$$
The limit optimizes the pulse area with $N$. The numerical column at fixed $A=\pi/2$ in [the apparatus note](README.md) is a different comparison.

### A finite lower bound

At fixed area, a normalized pure pump with nonnegative amplitudes $x_n$ attains the maximum. Extend by zero off the ladder. Increasing $A$ to $\pi/2$ if it is smaller can only increase all weights. Thus take $\pi/2\le A\le\pi$. Put $\beta_n=A\sqrt{n/N}$ for $0\le n\le N$, $\beta_{N+1}=\pi$ and $w_n=\sin\beta_n$. Set $C=\sum_n w_nx_nx_{n-1}$ and $D=1-C$. Summing from $0$ through $N+1$ gives
$$
 4D=\sum_n\left[(1+w_n)(x_n-x_{n-1})^2+
                      (1-w_n)(x_n+x_{n-1})^2\right].
$$
The arithmetic-geometric mean inequality on each edge and a shift give
$$
 2D\ge\sum_n\cos\beta_n(x_n^2-x_{n-1}^2)
 =\sum_{n=0}^N(\cos\beta_n-\cos\beta_{n+1})x_n^2 .
$$
For $`n<N`$, integrate the sine over the angle interval. Its minimum is at one of the endpoints and $\beta_{n+1}-\beta_n\ge\pi/(4N)$. At $n=N$ the endpoint minimum is zero. Consequently
$$
 2D\ge\frac{\pi}{4N}\sum_{n=0}^N \min(w_n,w_{n+1})x_n^2
 \ge\frac{\pi}{4N}(2C-1).
$$
Indeed $\min(u,v)\ge u+v-1$ on the unit square, and $2C\le\sum_n(w_n+w_{n+1})x_n^2$. Solve for $D/2$ to obtain (2).

### A matching trial family

Move the conversion maximum many widths below the top, while keeping its relative position near one. For large $N$ put
$$
 r=N-\lfloor N^{3/4}\rfloor,\qquad A=\frac{\pi}{2}\sqrt{N/r},\qquad
 t_n=(n-r)/\sqrt N .
$$
For any fixed nonzero nonnegative smooth compactly supported function $\phi$, normalize $x_n\propto\phi(t_n)$. The support lies strictly inside the ladder eventually. Uniformly on bounded $t_n$,
$$
 \sqrt N(\beta_n-\pi/2)-\pi t_n/4\to0,\qquad
 N(1-w_n)-\pi^2 t_n^2/32\to0
$$
by the square-root expansion and $N/r\to1$. Use
$$
 D=\tfrac12\sum_n(x_n-x_{n-1})^2+\sum_n(1-w_n)x_nx_{n-1}.
$$
Riemann sums and convergence of the difference quotients give

```math
 \lim N D/2=\frac{\int[(\phi')^2+(\pi/4)^2 t^2\phi^2]\,dt}
                         {4\int\phi^2\,dt}.
```

Completing the square with $\phi'+(\pi/4)t\phi$ gives the minimum value $\pi/16$ in the limit of smooth cutoffs of $\exp(-\pi t^2/8)$. For example multiply by $\chi(t/R)$ with a fixed nonnegative smooth compact cutoff equal to one near zero and take $R\to\infty$ after $N\to\infty$. Gaussian decay controls both integrals. This bounds the limsup of the optimum and completes (2).

The proof uses a single exchange over the stated angle interval. A second coherent exchange, an arbitrary energy-block measurement, a different mixer or long recurrences change the optimization.

## 3. How many signs can be read together?

Supply one pump on $0,\dots,N$, independent of $k$ uniformly random input signs, all sharing a time origin. Require every sign to be recovered. Permit any joint measurement commuting with total free energy, including operations on all signals and the pump together. Independent ancillas in energy-invariant states, arbitrary degeneracy, processing of earlier files and invariant pointer tests are allowed whenever the induced effects on the inputs and pump are invariant. No other phase reference or prior correlation carrying the labels is supplied. Forget the requirement to return the inputs and pump for this optimization. This relaxation makes its upper bound apply also to protocols that do demand a return.

Let $b_k(j)=2^{-k}\binom{k}{j}$ on $0\le j\le k$, zero elsewhere. For a pure pump let $x_n$ denote amplitude magnitudes, zero off the ladder. The exact optimal all-correct probability is

```math
 P(x)=\|b_k*x\|_2^2,\qquad
 P^*_{N,k}=\lambda_{\max}\left[
 4^{-k}\binom{2k}{k+i-j}
 \right]_{i,j=0}^{N}.
 \tag{3}
```

Here the second expression optimizes the pump too. Out-of-range binomial coefficients vanish.

**Proof.** By a known diagonal phase change take the pump amplitudes real and nonnegative. Encode signs by bits $s$, and let $b$ be a binary rail string with ones for the high rail. After removing the common energy, total excitation $t$ gives the unnormalized sector vector, up to global phase,
$$
 2^{-k/2}\sum_{b}(-1)^{s\cdot b}x_{t-|b|}|b,t-|b|\rangle .
$$
Keep only valid pump indices. Averaging the measurement over sign flips with compensating output relabeling leaves the uniform success unchanged. In each sector all effects are then sign conjugates of the zero-label effect. Their sum is the identity. The different strings carry distinct characters, so the seed diagonal is $2^{-k}$. Positivity bounds each off-diagonal magnitude by the same value. The matrix with every entry $2^{-k}$ attains that bound simultaneously and its sign conjugates sum to the identity. This is the elementary character version of optimal detection for geometrically uniform pure states. [Eldar and Forney, §8](https://arxiv.org/pdf/quant-ph/0005132#page=27).

Summing the optimal sector contributions gives $\sum_t(2^{-k}\sum_b x_{t-|b|})^2$. Grouping strings by weight gives the convolution. Binomial convolution gives the matrix in (3), whose nonnegative entries allow a nonnegative maximizing vector. A mixed pump cannot improve the maximum since for a fixed measurement success is linear in its state. At $k=1$ this reproduces the flat one-use result. At general $k$, symmetry also makes the optimal conditional success the same for every string.

### Coherent return is compatible with the optimal read

Fix this pure pump and a degenerate file with $M=2^k$ labels. Write $v_{s,t}$ for the unnormalized sector vector above, $`q_t=(b_k*x^2)(t)=\|v_{s,t}\|^2`$ and $`r_t=(b_k*x)(t)`$. The square here acts entry by entry. In each sector with $q_t>0$ map every valid input basis state with a blank file to
$$
 |b,t-|b|\rangle|\mathrm{blank}\rangle
 \ \longmapsto\
 M^{-1/2}\sum_s(-1)^{s\cdot b}
 \frac{v_{s,t}}{\sqrt{q_t}}\otimes|s\rangle .
$$
Character orthogonality makes the images orthonormal. Extend to a unitary within each energy sector. It uses arbitrary coherent control inside degenerate energy spaces and knowledge of the pump state. On input $s$ the correct-file component in sector $t$ is $r_t v_{s,t}/\sqrt{q_t}$. Hence this one operation attains (3) for every string and its squared overlap with the **entire** ideal state of original signals, pump and correct file is

```math
 F_{\rm joint}(x)=\left(\sum_t\sqrt{q_t}\,r_t\right)^2,\qquad
 P(x)^2\le F_{\rm joint}(x)\le P(x).
```

The inequalities use $r_t\le\sqrt{q_t}$ and Cauchy–Schwarz. For a fixed pure pump this is also the largest possible **worst-string** joint squared overlap among energy-preserving unitaries on those registers. Indeed in each sector the target has norm $\sqrt{q_t}$ and the average squared norm of the correct-file component is at most $r_t^2$ by the sector optimization. Cauchy–Schwarz bounds the average absolute overlap in that sector by $\sqrt{q_t}r_t$. Sum using the triangle inequality and bound the minimum absolute overlap by its average. This proof compares pure states at a common time origin. The coherent construction only approximates a return, since the relative weights of the energy sectors can change on conditioning.

As a numerical illustration, at $N=256$, $k=100$, the top eigenvalue in (3) is approximately $0.9964994$. For its normalized positive eigenvector the coherent construction gives $F_{\rm joint}\simeq0.9963746$. These are rounded evaluations of the displayed formulas. The simpler sequential lower bound in the [matrix checks](results.txt) is $0.9926137$.

### Necessity and the small-error limit

The triangle inequality and $\sum x_n\le\sqrt{N+1}$ give

```math
 P^*_{N,k}\le (N+1)\|b_k\|_2^2
 =(N+1)4^{-k}\binom{2k}{k}
 =\frac{N+1}{\sqrt{\pi k}}\left(1+O(k^{-1})\right).
```

Thus fixed positive joint success requires $k=O(N^2)$. The sequential flat construction in [§4](README.md) attains this order with joint return at any fixed target error by choosing a sufficiently small prefactor.

In fact, for $1\le k=o(N^2)$ the best unrestricted error satisfies

```math
 1-P^*_{N,k}\sim\frac{\pi^2 k}{4N^2}.
 \tag{4}
```

To see this, let $Z$ have the centered binomial law $\mathrm{Binomial}(2k,1/2)-k$. Equation (3) averages the correlations $C_z=\sum_i x_ix_{i+z}$ over $Z$. For the sine pump, telescoping $|z|$ shifts in the norm of the zero-extended vector gives $1-C_z\le z^2(1-C_1)$. As $\mathbb E Z^2=k/2$ this gives the desired upper bound on error.

Conversely, for any pump and $z\ne0$, the shift splits into paths indexed by residues modulo $|z|$. The longest has $\lfloor N/|z|\rfloor+1$ vertices. Its flat path bound gives

```math
 1-C_z\ge 1-\cos\!\left(\frac{\pi}{\lfloor N/|z|\rfloor+2}\right)
 \ge\frac{\pi^2 z^2}{2N^2}-O(|z|^3/N^3).
```

For the last inequality use the smaller angle $\pi u/(1+2u)$ with $u=|z|/N$, Taylor expansion for $u\le1$ and a larger absolute remainder constant for $u>1$. At zero the lower bound is zero. Averaging, $\mathbb E|Z|^3=O(k^{3/2})$ by Cauchy–Schwarz and $\mathbb E Z^4=(3k^2-k)/4$. This proves (4). Neither the optimum nor (4) promises to restore the original input states.

### The sequential bare restriction

If every file is final once written and each fresh signal is read by one bare exchange and the specified mixer, conditional success on the next trial is at most $1-\epsilon_N$. Condition on the common time origin and the previous correct labels. Even a mixed conditional pump correlated with old systems obeys the one-shot bound when the next test acts only on this pump, the independent fresh signal and blanks. The area may be chosen from the allowed interval using previous classical information. Hence
$$
 \Pr(\text{all correct})\le(1-\epsilon_N)^k .
$$
For an optimized pump, the coherent inverse construction gives the lower bound $(1-\epsilon_N)^{2k}$. Together with (2) this fixes the order $k=\Theta(N)$ at fixed joint reliability strictly between zero and one. The upper bound does not require independent errors. A receiver retaining signals for later joint decoding belongs to the broader problem (3).

## 4. What the guarantees count

In the sequential protocol the pure-state amplitude $p^k$ is a matrix element with both pump and inputs returned and all files correct. Squaring it lower-bounds all-correct probability. It does not give the exact probability after tracing out the inputs. A common time average preserves the file statistics and can reduce the trace distance. Independent time averages remove the relative phase resource.

The clocked implementation embeds gate matrices in engineered, energy-preserving hopping terms. Its reading window and optional timed export have separate assumptions. The bounds above constrain a receiver in this mode model. They do not calculate the cost of preparing the common phase, a spatially localized converter, a persistent exported memory or its gravitational response. Equations (2)–(4) here are written mathematical proofs, outside the scope of the companion Lean file.
