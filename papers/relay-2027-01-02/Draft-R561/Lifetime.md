# A record can last longer than it takes to see the motion

**R561 · Exact return identity and conditional separation of scales**  
[Walk](Walk.md) · [Record](Records.md) · [Repeated forward uses](Horizon.md) · [Checks](lifetime.py) · [Output](lifetime.txt)

Two observers can use the same doors differently. One sends a letter away and back, losing the door label at every crossing. The other keeps all paths coherent and compares the returning amplitudes. In the model the first observer's record survival is exactly a weighted mean of the second observer's **signed amplitudes**.

## 1. The exact expression

Start at the output end of the channel $\Phi$, with matrix $X$ as in the [walk calculation](Walk.md). Use fresh independent uniform door draws in each direction. The first crossing applies the adjoint channel, so a complete trip applies $R=XX^\dagger=I-W_A$ to vectorized matrices. With $C$ the coherent round trip and $E$ the uniform port embedding, put $M_k=E^\dagger C^k E$. Then

$$
 \boxed{\displaystyle
 R^n=4^{-n}\left[\binom{2n}{n}I+
  2\sum_{k=1}^n\binom{2n}{n+k}M_k\right].}
$$

Indeed $M_k=T_k(2R-I)$ by the reflection recursion, where $T_k(\cos\omega)=\cos(k\omega)$. On one spectral component $R=\cos^2(\omega/2)$ the binomial expansion of $(e^{i\omega/2}+e^{-i\omega/2})^{2n}$ gives the expression. Equivalently the compression of $[(2I+C+C^{-1})/4]^n$ is $R^n$. [ReturnSignal.lean](ReturnSignal.lean) checks the latter algebraic power identity with denominator cleared in the projected corner. For the inverse and spectral statements the two port projections are genuine projections.

For a pure letter $P$, the return probability with its original readout is $\langle P,R^nP\rangle_F$. Draw $K=|\mathrm{Binomial}(2n,1/2)-n|$ and estimate $`\mathrm{Re}\,\langle EP,C^K EP\rangle`$ by interference. Its expectation is the same probability. The expected coherent duration is at most $\sqrt{n/2}$ by variance. Truncating to zero beyond $k_0$ costs at most $n/(2 k_0^2)$ in absolute bias. This trades a coherent paired signal, a phase reference and repeatable preparations for shorter simulated times. It predicts one statistic. It does not physically keep a letter alive by shortening its journey, and measuring a squared amplitude instead would break the formula. The binomial Chebyshev expansion is elementary. Related quantum fast-forwarding methods appear in [Apers and Sarlette](https://arxiv.org/abs/1804.02321). The model-specific point is the identification of both observables on the same links.

## 2. An interval when the two records differ

Let $w_-,w_+$ be the smallest and largest eigenvalues of $W_A$ on the traceless subspace. For every pure letter we have

$$
 \frac1q+(1-1/q)(1-w_+)^n\le
 \langle P,R^nP\rangle_F\le
 \frac1q+(1-1/q)(1-w_-)^n .
$$

Split $P$ into $I/q$ and a traceless remainder of squared length $1-1/q$. This proves both bounds. If $w_->0$ each state tends to $I/q$. The best possible message success therefore also tends to $1/q$ for fixed $q$ with equal priors, by norm convergence in finite dimension.

In the [R560 equilibrium limit](../Draft-R560/Microscopic.md) with fixed $q\ge3$ and finite height, put $\epsilon=\beta^{-1/4}$. On sets of arbitrarily high limiting probability the two endpoints are between positive constants times $\epsilon^2$, by the [commutator argument](Half.md). Consequently for

$$
 \beta^{1/4}\ll N\ll\beta^{1/2}
$$

every pure letter survives $N$ independent returns with probability tending to one, **while** a traceless coherent probe with reflection scattering leaves the uniform port with time-averaged probability tending to one half. For $N\gg\beta^{1/2}$ every letter instead becomes indistinguishable. At $N\epsilon^2\to t>0$ the residual channel in the scalar chart converges in distribution to $\exp(-t\mathcal V)$ with $\mathcal V$ from the same commutators in the walk. This follows by the matrix power limit on bounded charts and tightness. The two readouts use different preparations on identical fixed links. They are not simultaneous nondisturbing observations on a single unknown state.

**A check on a fixed, constructed ray.** At $\epsilon=10^{-4}$ and $N=10^6$ the computed coherent time average over traceless modes is $0.500678$, and every letter has a return probability of at least $0.98878$ up to numerical precision. In the four finite simulation endpoints the corresponding bounds are wide. They give no such high uniform guarantee. [Slow modes](Slow.md) explains the different regime. No physical units are assigned.

## 3. A finite guarantee without the scalar limit

If a basis code for the one-way channel has average error $e$, place its **output** letters at the home side. For a rank-one letter $P_a$ its one-return success is $`\|\Phi^\dagger(P_a)\|_F^2`$, at least $(1-e_a)^2$ by the matched input component. Jensen's inequality for $x^n$ on the joint spectral weights of the letters gives average $n$-return success at least $(1-e)^{2n}$. Thus [the quantitative theorem](Stability.md) also supplies a conservative finite retention guarantee whenever its upper bound is below one. No measurements, adaptive correction or refreshed letter states are used during these independent returns.
