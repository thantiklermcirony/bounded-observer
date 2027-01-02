# One walk with a hard deadline

**R574 · What a count of the states buys.** A single trajectory can support a finite test with an honest option to return no verdict. This version needs a certified count of states and the ability to recognize a state on a later visit. It needs neither the transition probabilities nor a map. Even with these extra observations, a perfectly calibrated volume bit under a hard time cap is impossible in general, including with permission to abstain.

## 1. The observables

Start a finite irreducible reversible discrete-time Markov chain at the shared port $o$. The two nonempty sides $x,y$ have no direct connection. The stationary law is $\pi$. Let

$$
 p=\frac{\pi(y)}{\pi(x)+\pi(y)},\qquad
 q=\Pr(\text{hit the marked target on }y\mid
       \text{hit either target before returning to }o).
$$

Here $\pi(y)$ sums the masses of the nonport states of $y$. Fix one reachable target per side. Each excursion starts with a departure step from $o$ and ends at the next visit to $o$. A hold at $o$ counts as a failed excursion. An excursion visits at most one side. By the Markov property at returns, the successful excursion labels in an indefinitely continued walk are independent bits of probability $q$.

Calling $p$ a volume bit assumes nonport stationary mass represents the intended volume. In the setting of the four-bit comparison in R573, put

$$
 g(q)=\frac{q^2}{q^2+(1-q)^2}.
$$

The directed mean has sign $\mathrm{sign}[(2p-1)(g(q)-p)]$. The underlying odds balance is $p=g(q)$. A separate physical argument is required to identify that balance with dimension four.

## 2. Even abstention cannot make a general exact bit by a deadline

Take three visible states. From $o$ choose $x$ or $y$ with unknown positive probabilities $a,b$ summing to one. At $x$ return to $o$ with probability $u$, otherwise hold. At $y$ use $v$ instead. Take $`0<u,v<1`$. Detailed balance gives stationary odds $p/(1-p)=bu/(av)$.

**Claim.** For any deterministic step limit $T$, a procedure valid for this whole family that outputs $y$ with probability $p$ conditional on giving an answer must always abstain. It may randomize internally and stop early.

**Proof.** Extend every trajectory to step $T$ after recording its output. Write $P_y,P_x$ for the two unconditional answer probabilities. They sum probabilities of finite paths with nonnegative, parameter-independent coefficients. Exactness says $avP_y=buP_x$. Suppose an answer is possible and let $m$ be the fewest completed returns among paths supporting either answer. Set $u=\epsilon s$, $v=\epsilon t$ for arbitrary positive $s,t$ and let $\epsilon$ decrease to zero.

A path with $m$ returns and $i$ of them from $x$ contributes a leading factor $\epsilon^m a^i b^{m-i}s^i t^{m-i}$. Holds tend to probability one. The path can have one more launch into $x$ or $y$, or end at $o$ where we insert $1=a+b$. Thus the coefficient of $\epsilon^m$ in $P_y$ is

$$
 \sum_{i=0}^{m} a^i b^{m-i}s^i t^{m-i}(A_i a+B_i b)
$$

with nonnegative coefficients. Write $C_i,D_i$ for the corresponding coefficients of $P_x$. Compare terms of $\epsilon^{m+1}s^i t^{m+1-i}$ in the exactness identity. The two extremes force $A_0=B_0=C_m=D_m=0$. For $1\le i\le m$ cancellation gives

$$
 a^2(A_i a+B_i b)=b^2(C_{i-1}a+D_{i-1}b).
$$

By homogeneity this holds for all positive $a,b$. The two sides use disjoint cubic monomials, forcing every coefficient to vanish, contrary to the choice of $m$.

This obstruction concerns an exact bit from a single trajectory. It leaves room for signed statistics, confidence bounds and procedures that can wait arbitrarily long. A second independent walk would also change the path counting argument.

**One extra symmetry can suffice.** With a known equal launch probability $a=b=1/2$, keep only launches that return immediately on the next step. Report the opposite side. In two steps the unconditional answer probabilities for $y,x$ are $u/2,v/2$, as required. Among independent excursions the retained bits are independent even conditional on all excursion lengths, since the retained excursions have identical length. The argument also works with several states per side if the probability of exiting to the port is constant throughout each side. The constant-hazard assumption is essential for this particular construction.

## 3. A hidden state can defeat all finite evidence

Suppose no certified state count or comparable guarantee excludes undiscovered states. For any given chain attach an unmarked state $z$ to a nonport state $j$ on $y$. Multiply the original transition row at $j$ by $1-\epsilon$, allocate the remaining $\epsilon$ to $z$, and at $z$ return to $j$ with probability $\epsilon^2$, otherwise hold. Keep the old unnormalized stationary masses except for

```math
 w'_j=\frac{w_j}{1-\epsilon},\qquad
 w'_z=\frac{w_j}{\epsilon(1-\epsilon)}.
```

Detailed balance holds. The added mass sends $p$ to one. Attaching to $x$ sends it to zero. The excursion target law $q$ stays unchanged, since the detour only delays a return to the same state. Couple the two walks up to the first detour. Their observed histories through $T$ steps differ with probability at most $T\epsilon$. This assumes visits reveal no list of possible neighbors.

Consequently a uniformly valid confidence interval in $[0,1]$ with failure probability at most $\delta$ over this unrestricted class returns the whole unit interval with probability at least $1-2\delta$ on **every** base chain. To see this, the event that the upper endpoint is at most $1-\eta$ by time $T$ has probability at most $\delta+T\epsilon$ for all sufficiently small $\epsilon$. Send $\epsilon$ to zero, then $T$ to infinity and $\eta$ to zero. Apply the same argument to the lower endpoint. Count abstention or no eventual answer as the whole interval. This also rules out any nontrivial uniformly exact bit at a finite random stopping time in this unrestricted class. A positive chance of outputting $x$ by some finite $T$ would persist under the modification on $y$, whereas exactness bounds that chance by $1-p$, tending to zero.

## 4. A bounded monitor when the state count is known

Supply a certified count $N$ including the port, stable state identities, the side of each visited state and recognizable targets. Withhold a verdict until all states are seen. For horizon $T$ set $K=1+\lfloor\log_2 T\rfloor$. At departure counts $m=1,2,4,\ldots$ from state $i$ record the first $m$ destination frequencies. At the same dyadic counts of completed successful excursions record the frequency of $y$ hits. Use the latest available band for each row and for $q$, starting at $[0,1]$. For count $k$ use

$$
 \left[\frac{k-\lceil\sqrt{hm/2}\rceil}{m},
       \frac{k+\lceil\sqrt{hm/2}\rceil}{m}\right]\cap[0,1].
$$

The probability of **any** miss is at most $2(N^2+1)K e^{-h}$. Indeed imagine in advance independent infinite stacks of successor draws for each state. On each visit consume the next draw from that state's stack. This gives precisely the Markov law. Each row prefix obeys the fixed-sample Bernoulli bound $2e^{-h}$, as does the prefix of successful target bits in the infinite walk. A union bound over all prefixes works even though the observed counts at the deadline depend on the draws. No independence between estimated rows and target bits is used. Conditioning a confidence claim on actually obtaining a verdict would need further justification.

Let the row bands be $[L_{ij},U_{ij}]$. Detailed balance bounds $\pi_j/\pi_i$ above by $U_{ij}/L_{ji}$ whenever $L_{ji}>0$. Multiply along observed paths, taking the smallest upper bound $D_{ij}$, with the empty path supplying one. A product below one around a closed path contradicts any reversible fit within the bands. If a required path bound is missing, abstain. Otherwise

$$
 1/D_{io}\le\pi_i/\pi_o\le D_{oi}.
$$

Sum these lower and upper bounds separately on each side to obtain $x_-,x_+,y_-,y_+$. Then

$$
 \frac{y_-}{x_++y_-}\le p\le\frac{y_+}{x_-+y_+}.
$$

Since $g$ is increasing, transform the two endpoints of the $q$ band. Disjoint bands for $p$ and $g(q)$ reject balance. Report a directed sign only when the $p$ band also excludes $1/2$. Overlap calls for abstention. The monitor stores finite transition counts and the flag for the current excursion. No transition matrix, clock rate, minimum mixing speed or reset is supplied. Its accuracy can deteriorate along long paths.

## 5. An exact sampler if the deadline is lifted

With the same extra information first see all $N$ states. Choose a candidate root uniformly among nonport states. After choosing it, record one fresh successor for each other state, taken on its first departure during this attempt. Wait until all required rows have been read. Accept the root if every recorded arrow path reaches it. Otherwise start another attempt. Each root proposal can use fair bits obtained by pairing successive nonholding port launches and keeping the order of the first unequal pair. Finish those excursions before using the successor draws. Uniform finite choices follow by binary rejection sampling.

The first successor in every required stack is independent of the others at the start of an attempt. Irreducibility of a fixed finite chain guarantees their collection almost surely. For root $i$ the success probability sums the products of directed transition probabilities over trees pointing toward $i$. Put $c_{jk}=\pi_jP_{jk}=\pi_kP_{kj}$. Each undirected spanning tree has one such orientation and contributes

```math
 \prod_{j\ne i}P_{j,\mathrm{parent}(j)}
 =\frac{\pi_i}{\prod_j\pi_j}\prod_{\{j,k\}\ \mathrm{in\ tree}} c_{jk}.
```

The remaining tree sum is positive and independent of the root. Accepted roots therefore have stationary probabilities conditioned on being outside the port. Return to the port before beginning a fresh trial. The resulting side bits are independent. Neither completion time nor the number of attempts has a general hard bound. Discarding runs that miss a deadline can bias the accepted law.

## 6. Checks

Run `python stopping.py` using the Python standard library. The [script](stopping.py) uses exact rational arithmetic for the path and tree calculations, with seeded synthetic walks. The [transcript](stopping.txt) rounds interval endpoints outward. Five designs use at most five states each, $T=2^{20}$ and $h=14$. The simultaneous probability bound across designs is below 1%.

Four controls use two paths of length two from the port. Conductances along the paths are respectively $1$ and $t$, with relative state masses $(2,1)$ and $(8,4)$. Holding fills the unused mass. Thus $p=4/5$ and $q=t/(1+t)$. The $t=3/2$ and $t=3$ runs resolve opposite signs after 131,072 and 65,536 steps. Reversing the labels preserves the first sign. The $t=2$ balance stays unresolved. The script independently sums the tree probabilities for each root.

The last run attaches a trap to a symmetric three-state walk with $\epsilon=10^{-10}$. In 524,288 successful excursions the walker never finds the fourth state. The hit band narrows to $[0.4970,0.5044]$, but the volume band stays $[0,1]$ even though the true $p$ exceeds $1-10^{-10}$. The missing state is exactly why the monitor refuses to decide.
