# What the writer must supply

**R365 · One exact charge for a fresh answer and imperfect calibration**

[Main paper](Distance.pdf) · [Relay](Relay.md) · [Clock](Clock.md) · [Scalar proof](Send.lean) · [Writer identity](Links.lean)

## 1. The intervention

In the eight-address word A = 00112233, advance by two addresses. On label $2L+r$ this gives $2(L\oplus r)+(1-r)$. Indeed the address is $4L+2r+s$, and the unseen bit $s$ is unchanged. The two-step statement is invariant under the within-sector basis changes allowed by the [perfect-cycle result](../Draft-R364/Calibration.md). This predicts how a new preparation **inside a sector** should behave. One observed cycle does not certify perfect motion.

Record the old left and right bits. On the right make a complementary measurement by applying a Hadamard to the displayed bit and recording its new value $b$ in the ordinary basis. Keep the answer key isolated. Wait two steps, then record the new left and right bits. Ask whether the left changed exactly when $b=1$. Repeat 32 times without restarting the source. Keep every outcome and decide the number of trials and score in advance.

On the proposed source every test succeeds. The two-step map can be implemented by a controlled flip and a local right flip. With free local operations the controlled flip costs $\pi/4$ in integrated operator norm across that cut, in units of $\hbar$. This price is for a two-step implementation when the intermediate endpoint need not be preserved. Requiring both individual steps is a different optimization in [R364](../Draft-R364/Interaction.md).

## 2. Which past is allowed?

Allow arbitrary correlations, entanglement, hidden dimensions and plans before each challenge. Condition on the full previous **record** and include current boundary readings. Suppose the writer has known sector $P$, and outcome $b$ of the new local instrument has effect $E_b$ with

$$
P E_b P=\tfrac12 P .
$$

This holds when the visible bit was sharp and the Hadamard acts on that bit alone. The two sector dimensions can be arbitrarily large if this compression identity holds. Every observable $Y$ of the remaining apparatus has the same conditional expectation in both branches. Indeed each unnormalized branch expectation is $\mathrm{Tr}(\rho Y E_b)=\mathrm{Tr}(\rho Y)/2$, since the instrument is local and $\rho=P\rho P$. This holds on the **joint** complement, including every hidden relay, even conditional on the past. [Links.lean](Links.lean) proves the algebraic identity for a single Kraus operator, with the matrix law recovered by taking traces and summing over Kraus terms with their combined effect.

The assumption is physical. The apparatus must implement the stated operation and keep the challenge process on the writer's side until the charged interval. An observed frequency of one half cannot establish this. All clock phases, records and sources of control belong on declared sides of the cut. Comparing two complete notebooks can occur later, after the answer is fixed. Any action cost claimed here ends at the reader's decision and excludes that comparison.

## 3. Exact imperfect case across a cut

Let $0\le e\le\pi/4$ and $c=\cos^2(\pi/4-e)$. Require the weaker inequality $P E_b P\le cP$ for both outcomes. The subnormalized remote states obey $\sigma_b\le c\rho_{\rm remote}$. Test against any positive observable to see this. For the evolution with cross-cut interactions removed, every guessing measurement has success $q\le c$, even with all shared memories. This allows biased outcomes.

For $H=H_R+H_L+J$, let $`a=\int\|J(t)\|_{\rm op}dt/\hbar`$. Local terms are free. Include the sealed answer in a purification, and dilate the common binary decision to a projection on success. Evolve the same initial state with and without the crossing term. In the interaction picture the real-sphere distance is at most $a$. Distance to the unit vectors of the success subspace is $\arccos\sqrt{p}$ for success probability $p$. The triangle inequality yields

```math
\arccos\sqrt q\le \arccos\sqrt p+a,\qquad
p\le\cos^2\!\big((\pi/4-e-a)_+\big).
```

One can take the infimum over local subtractions. A bit-dependent remote Hamiltonian supplied by an external controller is a crossing channel and violates the baseline argument if left out.

**Sharpness even with fair marginal questions.** Let $t=\pi/4-e$ and share a hidden Bell pair, one qubit per side. At the writer use diagonal measurement operators with entries $(\cos t,\sin t)$ and $(\sin t,\cos t)$ on its half. The displayed bit and blank records can implement this instrument by a controlled rotation from the known sector. The recorded result $b$ is fair. The conditional shared vectors in the basis $|00\rangle,|11\rangle$ are $(\cos t,\sin t)$ and $(\sin t,\cos t)$. Rotate this plane by $-\min(a,t)$ in branch zero and the opposite angle in branch one. The generator is the plane Pauli $Y$ with sign controlled by the writer bit, zero off the plane. Its norm times duration is $\min(a,t)$. Reading the remote half attains the bound. A local XOR with the old left value converts this guess into the new displayed bit. Repetition can use one supplied Bell pair per trial.

## 4. A finite test against adaptation

If every continuation after any all-success history respects the same bounds $a_i,e_i$ for stage $i$, survival probabilities are bounded by the product of the single-stage limits. It is enough to bound the conditional probabilities given all previous successes. Zeros end the argument. For $0\le t\le\pi/4$ and $\sum_i(a_i+e_i)\le nt$, concavity of cosine on the allowed gaps followed by AM–GM gives

$$
\Pr(\text{all } n\text{ right})\le \cos^{2n}(\pi/4-t)\le \exp[-n(\pi/4-t)^2].
$$

[Send.lean](Send.lean) proves the scalar theorem. If individual budgets vary by path, require the total cap along every successful path, with budgets set before that stage's outcome. Condition on success at each node and use the largest remaining survival probability among successful children. By backwards induction on the finite tree this bounds root survival by the largest product along one successful branch. Expected spending alone is insufficient.

| Rival budget and calibration | Ceiling on 32 perfect responses |
|---|---:|
| No contact, perfect calibration | $2^{-32}$ |
| Mean combined allowance at most $\pi/8$ | 0.006301 rounded up |
| Mean combined allowance at least $\pi/4$ | 1 as a general upper bound |

These are one-attempt false-report bounds. They give no posterior probabilities. Discarding failures, searching for a good interval or recording a prediction after access to the answer invalidates the interpretation. A timing controller can send a real message while leaving the target source disconnected. The inference concerns **some path across the cut**. Identifying a chosen subsystem takes further interventions.

The [finite clock](Clock.md) supplies the logical comparisons. Its clock is shared across logical stages and the path evolves coherently. The entire Hamiltonian action cannot automatically be divided into 32 separate physical costs. The repeated bound requires actual stage intervals or an ordered circuit charge. The [one-relay theorem](ConstantRelay.md) uses an uninterrupted physical interval instead.
