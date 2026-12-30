# How much memory is hidden by a zero rate?

**Daniel John Murray · Bounded Observer R446 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [From duration to probabilities](Time.md) · [Device](Device.md) · [Witness](Witness.md) · [Exact finite results](Sharp.md) · [Identical decay curves](Echo.md)

A zero cost *per visit* is consistent with a private register whose size grows without bound. At fixed total duration we can determine the precise polynomial degree for a family of rare phase flips and permanent warnings. The integer is set by the number of events whose timing an observer could still force the apparatus to account for at a specified accuracy.

## 1 · The experiment

Fix the horizon $N$. Start the [closed laboratory of R443](../Draft-R443/Main.md) in any working state with a quiet visible flag. Its fixed unitary acts before each active visit. At each such visit the reference independently does one of three things to the port qubit.

| Operation | Probability |
|---|---:|
| Return unchanged | $r_N=1-p_N-q_N$ |
| Apply $Z=\mathrm{diag}(1,-1)$ | $p_N$ |
| Discard the port, return zero, retain this first warning time and freeze the visible laboratory | $q_N$ |

Assume nonnegative probabilities and $Np_N\to\lambda$, $Nq_N\to\mu$ with finite nonnegative limits. [Time.md](Time.md) derives an example from the composition of duration laws. The reference defines the statistics. An alternative simulator has an independent **pure** private start of dimension $m_N$ and one repeated unitary on port, flag and private registers. All private clocks, work registers and retained records count. Its design can depend on the horizon. Nothing else enters or leaves during the run.

The uniform error is the largest absolute probability difference, over the laboratories allowed, all starts, terminal times through $N$ and all effects on the visible laboratory and flag. The flag starts quiet and is read-only to the examiner. A terminal effect may mix different time labels. We do not condition on survival. Description length, the cost of time resolution, and gate synthesis are outside this dimension question.

## 2 · Count only events up to stopping

Let $E$ count phase flips before stopping or the horizon, plus one if a warning occurs. Put $h_N=p_N+q_N$ and let $T_{N,k}=\Pr(E>k)$ for integers $k\ge0$. If $h_N>0$,

```math
 T_{N,k}=\left(\frac{p_N}{h_N}\right)^k
 \Pr\{\mathrm{Bin}(N,h_N)>k\}.
```

Imagine continuing the random choices after warning for this calculation only. There must be at least $k+1$ nonidentity choices, and the first $k$ must all be flips. The next event may be either kind. Conditional on the positions, the probability of those first $k$ types is the prefactor. Use the empty product one and put the tail zero if $h_N=0$.

Equivalently for fixed parameters and remaining time $n$, split at the first visit. At $k=0$ the recursion is $T_{n+1,0}=p+q+rT_{n,0}$. At $k+1$ it is $T_{n+1,k+1}=pT_{n,k}+rT_{n,k+1}$. The [Lean proof](Tail.lean) factors this recursion into a power and the unstopped Bernoulli recursion. It also proves the initial, monotonicity and range bounds.

Let $h=\lambda+\mu$. If $h>0$ then
$$
 T_k=\lim_{N\to\infty}T_{N,k}
 =\left(\frac{\lambda}{h}\right)^k
 \left(1-e^{-h}\sum_{j=0}^k\frac{h^j}{j!}\right).
$$
Indeed the $`j`$th binomial mass tends to $e^{-h}h^j/j!$ for fixed $j$ by expanding the binomial coefficient and taking the limit of $(1-h_N)^N$. If $h=0$ all tails vanish since the chance of any event is at most $Nh_N$.

## 3 · Exact polynomial degree

For a fixed $0<\epsilon<1$ define

```math
 k_*=\min\{k\ge0:T_k\le\epsilon\}.
```

**Theorem.** With error required to have upper limit at most $\epsilon$, a private dimension $`O(N^{k_*})`$ suffices against every finite closed laboratory, simultaneously. Every such simulator sequence needs $`\Omega(N^{k_*})`$ dimensions in the worst case. If $`k_*\ge1`$ a single laboratory per horizon with working dimension $`2\max(2N,N^{k_*})`$ already forces the lower bound. The visible flag dimension $N+1$ is counted separately. The exponent concerns dimension. Private storage measured in qubits grows as $`k_*\log_2 N+O(1)`$ at the optimum.

**Upper bound.** [Device.md](Device.md) constructs a unitary with at most
$$
 1+3\sum_{j=1}^k\binom Nj
$$
private dimensions and event error at most $T_{N,k}$ for $k\le N$. It separates runs that will warn within the horizon from runs that will remain quiet. In the first part one event is reserved for warning, so an explicit clock fits. In the second, flip ages suffice. Orthogonal private records separate histories at each possible terminal time. The split is made in the initial state independently of the examiner. Take $`k=k_*`$ for sufficiently large $N$.

**Lower bound.** If $`k_*=0`$ at least one dimension is necessary. Otherwise fix $`k=k_*`$. The [rotating laboratory](Witness.md) uses a superposition of offsets of one binary table. With $C>\max(\lambda,\mu)$ its terminal test forces
$$
 \epsilon_N\ge T_{N,k-1}-\sqrt{(1+C^k)m_N/N^k}
$$
for all sufficiently large $N$. The limit $T_{k-1}$ is strictly greater than $\epsilon$. Thus the lower bound is a positive constant times $N^k$. This works even if the device is designed specifically for this laboratory. The effect can be chosen after the device is specified.

If $`T_{k_*}<\epsilon`$, the same upper bound meets the tolerance eventually at each finite horizon. At equality the result states a limiting tolerance only. [Sharp.md](Sharp.md) supplies exact finite dimensions at certain finite tail values using an examiner with room for $N$ entangled pairs.

## 4 · A consequence for inference

With $\lambda=1$, $\mu=0$ and accuracy one percentage point, the fresh process needs order $N^4$ private dimensions. A static random frequency gives exactly the same undisturbed channels at every time and can be imitated with bounded private dimension at that tolerance. [Echo.md](Echo.md) proves both statements and separates the models with a one-qubit intervention. The test of the two named processes costs much less than enforcing agreement against all the tests used for the memory bound.

With $\lambda+\mu=2$ and the same tolerance, changing the fraction of events that terminate a run can take the degree from one to six. [Check the table](degree.txt). With a warning only, a visible time still distinguishes order $N$ possibilities. With flips only, an earlier event need not destroy the records that follow it.

The pure launch, complete family of allowed readouts and independent reference increments are essential to the stated proof. In particular a simulator whose flag is measured by a free external apparatus would have access to a further environment. The result refines the polynomial bound in [R442](../Draft-R442/Time.md) for this family. Neither the probability law nor the available clock is determined by the founding equivalence alone.
