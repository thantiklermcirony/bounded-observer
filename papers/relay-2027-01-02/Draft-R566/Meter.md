# One bit can test propagation without reading the whole tally

**R566 · A lower-cost interference experiment**  
[Calculation](meter.py) · [Transcript](meter.txt) · [Front theorem](Front.md) · [Full decoder](Packets.md)

The full decoder needs a label register and coherent inverse words. A binary experiment already separates a growing tally distribution from perfectly collapsed phases. It uses one coherent control bit, the uniform port launch and a maximally mixed paired carrier of dimension $q^2$. It estimates the distribution over fresh runs. It does not retrieve an individual tally.

## 1. Hold one branch untagged

With the same $S=\mathrm{diag}(Q_i)$ and $G=2ss^\dagger-I$ as [R561](../Draft-R561/Walk.md), let $Z_\lambda=\mathrm{diag}(e^{i\lambda_i})$ act on the five ports. Implement

$$
C_\lambda= Z_\lambda S G S^\dagger Z_\lambda^\dagger G.
$$

In each round trip the outward choice $j$ gets phase $-\lambda_j$ and the inward choice $i$ gets $+\lambda_i$. The tags are additional port operations. Changing a fundamental door by a scalar phase has no effect on $Q_i=U_i\otimes\bar U_i$. Start the control in a balanced superposition. Apply $C_0^t$ on branch zero and $C_\lambda^t$ on branch one. Pauli $X$ and $Y$ readings on separate launches give the real and imaginary parts of

$$
F_t(\lambda)=q^{-2}\mathrm{Tr}\big[(C_0^t E)^\dagger C_\lambda^t E\big],
\qquad Ex=s\otimes x .
$$

This uses $t$ round trips on both branches in parallel. No protection of a separate $q$-dimensional reference, diagonalization or controlled time reversal is needed. The bit itself must remain coherent. With near-commuting modeling error at most $\xi$ per fundamental door in operator norm, the two-branch state after $t$ trips differs from the ideal by at most $4t\xi$ in trace distance, by purification and telescoping.

For commuting relative doors write $a_n$ for the ideal port amplitude of tally $n$. Then $C_\lambda^t E=\sum_n e^{in\cdot\lambda}a_n\otimes Q^n$. Thus

```math
\left|F_t(\lambda)-\sum_n e^{in\cdot\lambda}\|a_n\|^2\right|\le\eta_m,\qquad t\le m .
```

The cross coefficient between $n$ and $n'$ is $|\widehat\mu(n'-n)|^2$ from the normalized trace. The Gram difference from identity has operator norm at most $\eta_m$ by row sums, and both port-amplitude lists have norm one. This bound is uniform over tag choices. For independent launches the variance of the mean Pauli reading is at most $1/N$ with $N$ repetitions. Resolving exponentially small probabilities would require separate resource estimates.

## 2. Exact contrast in a single trip

Take the five fifth roots of unity as $z_i=e^{i\lambda_i}$ in any order. Let $\beta_{ij}=|\mathrm{tr}(U_iU_j^\dagger)/q|^2$. Even for noncommuting doors, the probability of the positive $X$ outcome in one trip is

```math
P_+=\frac35-\frac{2}{25}\sum_{i<j}(1+\mathrm{Re}(z_i\bar z_j))\beta_{ij}.
```

Indeed put $R=S^\dagger E$, $P=ss^\dagger$ and $P_z=Z_\lambda P Z_\lambda^\dagger$. Zero sum of the tags means $PP_z=0$, so $GZ_\lambda G Z_\lambda^\dagger=I-2(P+P_z)$. Contract with $R$ and take the normalized trace. Each cross trace of the paired transports is $\beta_{ij}$. The weights are strictly positive and sum to $15/2$. Thus zero occurs precisely for doors all equal up to scalar phases, and $3/5$ occurs precisely for pairwise trace-orthogonal doors. Averaging uniformly over assignments gives $`P_+=(3/5)(1-\frac1{10}\sum_{i<j}\beta_{ij})`$. A single-trip success only tests pair overlaps. It cannot certify the full expanding window.

## 3. A fixed long-time separation

For a real unit vector $y$ of zero sum, set $\lambda=(\pi\sqrt5/2)y/t$. On the growing window of [Packets](Packets.md), as $t\to\infty$ with $t\le m$ and $\eta_m\to0$, the untagged-versus-tagged positive probability tends to

$$
\frac{1+\mathbb E\cos((\pi\sqrt5/2)y\cdot V)}2
\ \ge\ 1-\frac{\pi^2}{16} \ > \ 0.38 ,
$$

where $V$ is the [limiting velocity](Front.md). Its second moment matrix is invariant under five-port permutations and supported on the four-dimensional centered space. Hence $`\mathbb E(y\cdot V)^2=\mathbb E\|V\|^2/4\le1/5`$. Apply $\cos x\ge1-x^2/2$.

For scalar relative doors the untagged paired walk is the identity. Its interference signal is exactly $\cos(2t\arccos|\sum_i e^{i\lambda_i}/5|)$ by the two-reflection identity. Since $`|\sum_i e^{i\lambda_i}/5|=1-\|\lambda\|^2/10+O(\|\lambda\|^4)`$, the positive probability tends to zero. An operator error $o(1/t)$ preserves this asymptotic separation. These are predictions for the specified protocols. The contrast does not uniquely identify a microscopic energy.

## 4. A false positive to avoid

Suppose one applies a common independent uniform random tag vector $\alpha$ to both branches, held constant during each launch, and compares $C_\alpha^t$ with $C_{\alpha+\lambda}^t$. Averaging over $\alpha$ eliminates every unequal-tally cross term. The ideal characteristic function then appears **exactly for every commuting configuration**, including five identity doors, even though identical paired doors keep no tally information in the untagged walk. A finite grid of $2t+1$ phases per free component suffices. Keep the first branch untagged and independently check the needed word overlaps. The random common offset is useful as a control for what the apparatus can manufacture.

## 5. The weak tag can outlast distinguishable positions

For the special tags $\lambda=u/t$ with fixed $u$, section 3 needs only weak convergence of $\mu$ to Haar and $t\to\infty$. **No inequality between $t$ and $q$ is needed for perfectly commuting doors.** Indeed their signal is exactly the average of

$$
f_t(\theta)=\langle C(\theta)^t s,C(\theta+u/t)^t s\rangle
$$

over all ordered differences $\theta=x_a-x_b$, in the notation of [Front](Front.md). The empirical difference measures converge weakly to Haar by their Fourier coefficients $|\widehat\mu(n)|^2$. On compact subsets away from $`|\sum e^{i\theta_i}|\in\{0,5\}`$, the spectral projections and phases are smooth. The same-branch limit and vanishing crossed terms in the [front proof](Front.md) are therefore uniform there. Closed neighborhoods of the exceptional set can have arbitrarily small Haar measure. Their empirical masses have that same upper bound in the limit by weak convergence. Since $|f_t|\le1$, a continuous cutoff away from these neighborhoods proves the assertion. For approximate commuting lists add $t\xi\to0$ as in section 1. In particular, superpolynomially small operator errors allow every fixed polynomial time scale.

This result is about a single phase-sensitive signal. It does not give readable records at arbitrarily many locations. Beyond the certified box that interpretation can fail even when the weak tag continues to give the same velocity statistic.
