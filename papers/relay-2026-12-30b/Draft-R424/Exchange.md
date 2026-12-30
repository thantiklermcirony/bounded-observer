# What does the direction of the current buy?

**Daniel John Murray · Bounded Observer R424 · 30 December 2026 · Written result for review**

[Supply](Supply.md) · [A counterexample](Pairing.md) · [Calculation](exchange.py) · [Output](exchange.txt)

The uncertainty of a random supply changes the running time of the marked particle machine. Here is a second lower bound that explains the dependence on the density difference. Part of it survives interactions. A separate step is needed to apply it to a selected particle.

## 1. An identity independent of free propagation

Start with independent occupations of probability $`0<p<1`$ on the left and $`0<q<1`$ on the right. No tag is forced in this comparison. Let $\rho$ denote this full-rank diagonal state, $N$ the conserved total count and $N_R$ the count on the right. Write

$$
 \gamma=\log\frac{p(1-q)}{q(1-p)},\qquad
 \log\rho=cI+\log[p/(1-p)]N-\gamma N_R.
$$

For **any** number-conserving unitary $U$ let $Q$ be the change of the right count between initial and final occupation readings. The launch is diagonal, so the first reading leaves its ensemble unchanged. For $\rho'=U\rho U^\dagger$ the quantum relative entropy satisfies

```math
 D(\rho'\Vert\rho)=\mathrm{tr}[(\rho-\rho')\log\rho]=\gamma\,\mathbb E Q .
```

Unitary invariance of the spectrum proves the first equality. Count conservation proves the second. At equal densities the unforced ensemble is exactly stationary. At unequal densities the mean signed current has the sign of $\gamma$ or is zero. This identity uses no specified particle dispersion or spatial metric.

Compare the probability of an ordered pair of occupation configurations $(s,t)$ with the probability of its reverse under the inverse evolution from the same ensemble. The weights are $\rho_s |U_{ts}|^2$ and $`\rho_t |(U^\dagger)_{st}|^2`$. Their ratio on the common support is $e^{\gamma Q}$. It is constant on every fixed increment. Thus
$$
 P_U(k)=e^{\gamma k}P_{U^\dagger}(-k).
$$
Summing after taking the log ratio loses no relative entropy. This supplies a precise example of a **sufficient record**. One integer retains all evidence available to this test of direction from both complete configurations. This is specific to that pair of hypotheses. It does not imply that the unobserved configurations are determined.

If $|U_{st}|=|U_{ts}|$ in the occupation basis, as for the real symmetric autonomous Hamiltonian here, write $P=P_U$ and $P^-(k)=P(-k)$. Then

```math
 D(P^-\Vert P)=D(P\Vert P^-)=\gamma\,\mathbb E Q .
```

This is a finite exchange fluctuation relation. Background on probability ratios for particle exchange is given by [Andrieux, Gaspard, Monnai and Tasaki](https://arxiv.org/abs/0811.3687). See also [Klich](https://arxiv.org/abs/cond-mat/0209642) for determinant counting of noninteracting particles. These established ideas have a distinct role from the selection of the mark below.

## 2. A reliability bound for the actual device

Now impose the ordered evolution, choice $x\le0$ and flag of [Supply](Supply.md). Let $e$ be the failure probability with a forced tag in the low band at a single time. Conditional on initial occupancy at $x$, the unforced ensemble has the same distribution of the other sites as the marked launch. A successful crossing requires $Q>0$, so
$$
 P(Q>0)\ge p(1-e).
$$
A different argument gives
$$
 P(Q<0)\le e .
$$
Indeed forcing the tag in an empty position increases its required rank by one. The [insertion coupling](Supply.md) increases the final count by at most one. A negative unforced transfer leaves insufficient particles to reach the required rank, even after this change. This step needs an insertion property. A symmetric transition matrix by itself does not supply it.

Grouping the reversed and forward laws by sign gives, for $u=P(Q>0)$ and $v=P(Q<0)$,

```math
 \gamma\,\mathbb E Q\ \ge\ (u-v)\log(u/v).
```

The zero mass cancels. If $p(1-e)>e$, the right side is at least $(p(1-e)-e)\log(p(1-e)/e)$ by monotonicity. The inequality remains meaningful in the infinite limit. For equal densities $u=v$, so $e\ge p/(1+p)$. [The sharp equilibrium result](Symmetry.md) strengthens this in the free model.

In particular for $`1/4\le q<p\le3/4`$ and $e\le\epsilon\le 2^{-40}$, the simpler binary event $Q<0$ gives
$$
 \gamma\mu\Delta\ge p(1-\epsilon)\log(1/\epsilon)-\log2
 \ge \tfrac15\log(1/\epsilon).
$$
Here $\Delta=p-q$, $\mu$ is the transmission sum and $\mathbb E Q=\mu\Delta$ by [Supply](Supply.md). The binary bound uses $D_{\rm B}(u\Vert v)\ge u\log(1/v)-\log 2$. Apply the mean value theorem to $\log[p/(1-p)]$ to get $\gamma\le(16/3)\Delta$. This proves the stronger constant
$$
 \boxed{\mu\Delta^2\ge\tfrac{3}{80}\log(1/\epsilon).}
$$
Only the mean and insertion property of the free model enter this last argument. An interacting replacement satisfying the two probability inequalities, reciprocity and a mean-current bound $\mathbb E Q\le C\Delta t$ has the same order of reliability lower bound.

## 3. Which resource is this?

The entropy is measured in nats against a specified unforced reference. It is neither the von Neumann entropy increase of the whole isolated apparatus (zero) nor a calorimetric reading of heat. A record of the net transfer suffices for the forward versus inverse test above. Recording only its sign generally loses evidence if distinct nonzero magnitudes occur on one side and $\gamma\ne0$. The one-bit flag is tasked with a different decision, namely distinguishing two signal ranges. Its cost is constrained by the direction test because of the insertion comparison. The two tests need not have the same optimal statistic.
