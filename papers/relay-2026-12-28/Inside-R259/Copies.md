# A test that does not need the hidden phase

**R259 · The exact cost of a one-sided decision in a twelve-slot model**

[Guide](README.md) · [Capacity theorem](Escape.md) · [Try the test](index.html) · [Calculation](copies.py)

A probability gap can depend on **which** superposition the experimenter tests. Here is a single experiment that works without knowing that direction. It needs repeated preparations and joint measurements of stored outputs.

## 1 · Two hypotheses and an ideal detector

Each run supplies the specified four outgoing slots from a twelve-slot state of total charge three. All other slots are inaccessible. Under each hypothesis, runs are independent and identically prepared.

* **Pure preparation.** One unknown pure state of the twelve slots is prepared every time, with no additional purifying system. Every state in the fixed sector is allowed. The four-slot marginal can be mixed.
* **Benchmark.** Each outgoing packet has the marginal obtained from the uniform mixture on the 220 fixed-charge words. Only the marginal is prescribed.

A click is required to have exactly zero probability for **every** pure preparation above. Among all such tests, maximize click probability under the benchmark. This one-sided condition is essential. It does not describe minimum average error with an allowed rate of false positives.

Measure the total $j$ in each packet without resolving the word. Keep the packets with $j=3$. They have four possible words, distinguished by the position of the zero. On this branch all eight hidden slots must be empty. Therefore the retained branch is pure under the first hypothesis, whenever it occurs. Under the benchmark it appears with probability $4/220=1/55$ and gives $I_4/4$ conditionally.

## 2 · A simple test, and a better use of memory

If two independent packets both meet the condition, project onto the antisymmetric subspace of their four-level records. Two copies of the same pure state never click. The benchmark clicks conditionally with probability $6/16=3/8$ and unconditionally with probability $3/24200$. If we discard each pair unless both packets qualify, a 95% chance of a click under the benchmark requires 24,165 independent pairs.

A more efficient procedure saves **all** qualifying packets. For $\ell$ saved packets project onto the complement of the fully symmetric subspace of $(\mathbb C^4)^{\otimes\ell}$. Identical pure copies lie in that subspace. For the maximally mixed benchmark the conditional probability of missing is

$$
g_\ell=\frac{\binom{\ell+3}{3}}{4^\ell}.
$$

The numerator counts symmetric occupation words of degree $\ell$ in four variables. This is the standard one-sided purity measurement, discussed for example by [Matsumoto](https://arxiv.org/abs/1009.3121). We apply it inside the branch selected by total charge.

With six accepted packets the conditional click probability is $1003/1024$. The mean number of preparations needed to accumulate six under the benchmark is 330. This variable-length protocol may never stop on a pure input that does not emit this branch. A fixed budget avoids that problem.

## 3 · Why no other zero-false-positive test beats it

The capacity calculation gives exterior and interior block dimensions $(1,56),(4,28),(6,8),(4,1)$. In the first three blocks the interior is wide enough to purify any full-rank exterior state. In the last block a pure twelve-slot preparation can realize any chosen line. For every unit vector $v$ in the last block one can realize **one pure input** with positive weights on all blocks, full rank on the first three and support $\mathbb C v$ on the last. Choose the Schmidt pairs independently and add the four orthogonal vectors.

Let $E$ be a positive click effect on $m$ packets. Zero probability on a state forces $E$ to annihilate its entire support, by positivity. Apply this to the product of $m$ copies of each preparation just described. For any fixed ordered pattern of block labels with $\ell$ qualifying packets, the effect must vanish on the full product of the other factors tensored with $v^{\otimes\ell}$ for **every** $v$. Those powers span the symmetric subspace by polarization. Equivalently a symmetric tensor orthogonal to every such power has a polynomial with every coefficient zero.

Consequently the permitted support of $E$ is contained in the direct sum of the complementary spaces selected by our test, even if the instrument is free to mix block labels. Since $0\le E\le I$, our orthogonal projection attains the largest possible click probability. An unknown hidden vector does not have to be estimated.

## 4 · Exact finite budget

The number of qualifying packets under the benchmark is binomial with parameters $m$ and $1/55$. Averaging $g_\ell$ gives the miss probability

$$
F_m=\frac{1}{220^m}\sum_{\ell=0}^m\binom m\ell 216^{m-\ell}\binom{\ell+3}{3}
=\frac{1}{220^m}\sum_{i=0}^{\min(3,m)}\binom3i\binom mi 217^{m-i}.
$$

The second equality follows by expanding $\binom{\ell+3}{3}=\sum_i\binom3i\binom\ell i$ and using $\binom m\ell\binom\ell i=\binom mi\binom{m-i}{\ell-i}$. More packets cannot hurt since a detector can discard one. The exact integer comparisons at 404 and 405 in [Lean](Record.lean) and [Python](copies.py) establish the first budget reaching 95% under the benchmark.

| Independent preparations | Optimal benchmark click probability |
|---|---|
| 404 | 0.949938503 |
| 405 | 0.950438360 |

**What would a click mean?** In an ideal instrument it rules out repeatable, unpurified twelve-slot pure inputs with this exact charge and this cut. An independently varying input can also click. A uniform mixture over the four Fourier directions in the qualifying branch gives exactly the benchmark there. An overlooked environment, a fluctuating preparation, charge leakage or detector error also changes the test. The zero false-positive property concerns the stated ideal model only. No measurement of a real astrophysical object is proposed.
