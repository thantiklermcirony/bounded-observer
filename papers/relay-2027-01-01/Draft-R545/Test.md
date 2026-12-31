# When did the other part learn the bit?

**Daniel John Murray · Bounded Observer · R545 · 1 January 2027**

[Calculation](test.py) · [Replay](test.txt) · [Counting](Forecast.md) · [Memory threshold](Timer.md)

Two finite devices give the **same visible channel after every number of steps**, for every visible input. One has already stored the input bit elsewhere after the first step. The other has yet to do so. Replace the visible bit at that point and they can be told apart. The smaller working circuit needs two qubits, two controlled flips per step and ordinary bit readout.

This is a proposed experiment. All numbers below are predictions or decision thresholds.

## 1. A failed forecast leaves two explanations

Let $A$ be the visible qubit and $R$ all remaining device memory, of finite dimension $r$. Each fresh trial starts with a fair secret bit $x$ encoded as $|x\rangle$ and an independent state $\sigma$ on $R$. The mean source is $\rho=I_2/2\otimes\sigma$. The same unitary $U$ acts on $AR$ at every step. No preparation or trial labels are supplied to the step.

Read the visible bit after $k$ steps. Its probability of differing from $x$ is precisely the order failure $p_k$ in [Forecast](Forecast.md) for $S=Z_A$. On input $|x\rangle$, the commutator $[Z_A,U^k]$ multiplies the output component with the opposite bit by $\pm2$ and kills the other component. Squaring, dividing by four and averaging proves the claim even for mixed $\sigma$. This special probe needs no coherent control of order.

If $U\rho U^\dagger=\rho$, counting requires $p_2\le4p_1$. The same rule holds for any source in total dimension two by [Timer](Timer.md). Consider instead a visible and a residual qubit, with $R$ initially zero. Apply a controlled flip from $R$ to $A$, then one from $A$ to $R$. The resulting fixed step is

$$
 U|x,h\rangle=|x\oplus h,x\rangle .
$$

The visible outputs at counts one, two and three are $x,0,x$. The failures are $0,1/2,0$ and repeat with period three. The first step leaves the visible mixture uniform and copies the bit to $R$. The joint state changes. This separates repetition of one physical rule from stationarity of its source. A counter could also schedule a later change without learning $x$ at step one.

## 2. Interrupt the run

1. Make the first step. Read the visible bit $a$ and isolate that record from the apparatus.
2. Replace $A$ by an independent fair bit $y$. Choose another independent fair bit $g$ and flip the designated residual qubit if $g=1$. Use equal time slots. Supply neither the old readout nor the random labels to the next step.
3. Apply the same step and read the visible bit $z$. Count success only if **both** $a=x$ and $b=y\oplus z\oplus g=x$. Write $s$ for the success probability.

In the two-qubit circuit $a=x$, the residual bit becomes $x\oplus g$ after the pulse, and $z=y\oplus x\oplus g$. Thus $s=1$. A separate control erases the residual state to a fixed fresh state **after the pulse** and before the next step. Then $g$ is unavailable to the device and success is at most $1/2$. This control can expose a leaked pulse label or a failed erasure. A low control score alone cannot establish a calibration allowance.

The replacement is a causal break in the sense of [Pollock and colleagues, Fig. 1](https://arxiv.org/pdf/1801.09811#page=2). It must destroy transmission through $A$ without writing its old value into $R$. One implementation swaps in a freshly prepared qubit and isolates the old one for later readout. This costs an external qubit. If $R$ cannot be addressed, omit the pulse, fix $g=0$ and omit the erasure control. The state bounds below still hold. The randomized pulse contrast and control then disappear.

## 3. What a high score forces

Write $`T(B,C)=\|B-C\|_1/2`$ for trace distance, $\omega=U\rho U^\dagger$, and $\sigma_x$ for the residual state after step one given $x$, with the visible outcome ignored. Then

```math
\begin{aligned}
 T(\sigma_0,\sigma_1)&\ge 2s-1,\\
 T(\omega,\rho)&\ge s-\tfrac12,\\
 T(\sigma,I_r/r)&\ge s-\tfrac12.
\end{aligned}
```

After replacement, guessing $b$ implements a binary measurement $M_0,M_1$ on the residual state, averaged over the fresh choices. This allows arbitrary fixed residual pulses for the two choices. The guess uses no $a$ or $x$. Its probability of being right is at least $s$ and equals

$$
\tfrac12+\tfrac12\mathrm{Tr}\big[M_0(\sigma_0-\sigma_1)\big].
$$

For any effect $0\le M\le I$, the trace against a difference of states is at most the sum of the positive eigenvalues of that difference, exactly the trace distance. This proves the first bound.

Agreement of the two readouts $a=b$ has probability at least $s$ and corresponds to the effect $G=\sum_a |a\rangle\langle a|\otimes M_a$ on $\omega$. It has probability exactly $1/2$ on both $\rho$ and the full uniform state since $M_0+M_1=I$. Apply the same distance argument twice. Unitary invariance gives $T(\omega,I_{2r}/(2r))=T(\sigma,I_r/r)$, proving the last bound.

There is also a directly testable sign reversal. Put $q_g=\Pr(y\oplus z=x\mid g)$. Then $s\le(q_0+1-q_1)/2$, so **$q_0-q_1\ge2s-1$**. A secret, randomized pulse with no influence on the raw answer cannot pass above half in expectation. Cross-talk can also convey its label.

For an initial residual bit wrong with probability $\epsilon$, the circuit gives $p_1=\epsilon$, $p_2=1/2$, $s=1-\epsilon$. Both distance bounds with right side $s-1/2$ are equalities for $0\le\epsilon\le1/2$. At $\epsilon=1/2$ the full source is stationary, yet $R$ still holds $x$ perfectly after the first step. **Recovery alone would miss the distinction.** The joint score requires a surviving visible record too.

### How far from an independent step?

Every product unitary $V=V_A\otimes V_R$ gives agreement probability $1/2$ on $V\rho V^\dagger$ using the **same** effect $G$. Write $p=\mathrm{Tr}(G\omega)\ge s$. Insert $G+(I-G)$ into the inner product of $U\sqrt\rho$ and $V\sqrt\rho$. Cauchy–Schwarz on the two terms gives

$$
 |\mathrm{Tr}(\rho U^\dagger V)|
 \le \sqrt{p/2}+\sqrt{(1-p)/2}.
$$

This decreases above half. For $s\ge1/2$ every product step therefore obeys

```math
 \|(U-V)\sqrt\rho\|_F
 \ge \sqrt{2-\sqrt{2s}-\sqrt{2(1-s)}} .
```

The ideal two-qubit example attains the bound at $s=1$. Take $V$ to leave the visible bit alone and send the residual zero to $(|0\rangle+|1\rangle)/\sqrt2$. Each input then gives overlap $1/\sqrt2$. A score above $0.80$ certifies distance above $0.32$ in this source norm. For the normalized Hilbert–Schmidt norm of [the R544 isolation study](README.md), meaning the root mean square over all inputs, divide the lower bound by $`\sqrt{r\|\sigma\|_{\rm op}}`$ since $`\rho\le\|\sigma\|_{\rm op} I_{2r}/2`$. This conversion can be weak when the residual dimension is unknown.

## 4. Even complete visible channels can agree

Give both devices three residual bits $(j,t)$ with $`j\in\{0,1,2,3\}`$ and $t$ a fair classical bit. Start at $j=0$. The first device uses only the low bit of $j$ as $h$ in the two-qubit circuit. For the second, keep $t$ fixed and use the following cycles, showing the amplitude multiplier over each arrow.

$$
 |x,0,t\rangle
 \xrightarrow{(-1)^{xt}} |x,1,t\rangle
 \xrightarrow{1} |0,2+x,t\rangle
 \xrightarrow{(-1)^{xt}} |x,0,t\rangle .
$$

Fix unused basis states. The cycles are disjoint and the signs cancel after three steps. At step one averaging the sign kills visible off-diagonal terms, just as copying the bit did in the first device. At step two the output is always $|0\rangle$. Step three restores the entire input. Thus with the **same dimension, source and visible interface**, all uninterrupted reduced channels coincide. This covers even tomography of each endpoint with a reference.

In the second device the first residual state given either input bit is $j=1$ with a fair $t$. It carries no record of that bit. This statement concerns the specified residual system. An external purification of the random sign, if present, stays outside the device and the experiment. With the same pulse on the low bit of $j$, the second visible result is zero when $g=0$ and $y$ when $g=1$. The guess succeeds half the time and $a=x$, giving $s=1/2$. Without a pulse the two scores are still $1$ and $1/2$. The interruption locates a difference that no extra endpoint counts could find.

## 5. One prospective decision with failures allowed

Freeze the circuit, source, randomization and thresholds. Interleave fresh trials, blind the scorer to the settings until the raw records are fixed, and count missing or invalid readouts as unsuccessful. Assume an independently supported absolute allowance of $0.02$ on **each whole-trial success probability**, conditional on earlier records. This is a design assumption, including preparation, replacement, pulse and readout errors in aggregate. Exclude the cost of establishing it from these counts.

| Trials | Scoring and decision | Upper tail under the stated null, rounded up |
|---|---|---|
| 400 uninterrupted | Choose one step with probability $4/5$ and reward agreement with $x$, otherwise two steps and reward disagreement. At least 344 successes reject $p_2\le4p_1$. | 0.019445 |
| 64 interrupted | At least 59 joint successes reject $s\le0.80$. | 0.018030 |
| 20 erased | At least 16 joint successes veto the interpretation and trigger a control investigation. | 0.009604 if ideal erased success is at most half |

The first score has mean $4/5+(p_2-4p_1)/5$. For the first two nulls the observed conditional success ceiling is therefore $0.82$, and for the last it is $0.52$. With ceiling $u$ the chance of at least $k$ successes among $n$ is bounded by $\sum_{i=k}^n\binom ni u^i(1-u)^{n-i}$. To prove this, represent each success by a fresh uniform random number below the conditional success probability. Counting those same numbers below $u$ can only increase the count. A conditional floor reverses the bound. Fix all sample sizes before observing any outcomes.

The sum of the three error bounds is below $0.0471$, including an unnecessary veto. Under the ideal early copy with the stated allowance the three relevant success probabilities have floors $0.88,0.98$ and a control ceiling $0.52$. The probability of both rejections and no veto is at least $0.891$ by a union bound. For the delayed copy the interrupted pass probability is below $3.74\times10^{-12}$. These are prospective risks for 484 trials. No outcomes were collected.

An interrupted rejection supports residual distinguishability above $0.60$, movement of the joint state above $0.30$ and a pulse contrast above $0.60$ under the model. A direct rejection alone cannot locate the record. A failed test can reflect noise or a different encoding. A veto suspends interpretation of the combined result.

## 6. Scope

The experiment assumes an identified qubit and a trusted separation of the controller, stored readout and residual system. A side channel, a changing step or an invasive reset can defeat the attribution. The measured record is classical. The working circuit on bit inputs can be simulated by reversible classical logic. The [R544 interaction test](README.md) addressed operator leakage with tracial weighting and an energy bound. Here a particular preparation reveals information transfer across a replacement. There is no estimate of Hamiltonian strength, proof of general isolation, certification of quantum memory or test against ordinary quantum mechanics.

Run **python -B test.py** with Python 3.11, NumPy and assertions enabled. The calculation checks the channels on matrix units, sums measurement branches, tests further finite matrices and computes binomial tails by rational arithmetic. These checks are separate from the general derivations.
