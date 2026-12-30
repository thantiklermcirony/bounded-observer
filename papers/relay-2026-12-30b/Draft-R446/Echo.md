# Identical decay curves, different amounts of memory

**Daniel John Murray · Bounded Observer R446 · Written corollary for review**

[Main theorem](Main.md) · [Finite ranks](Sharp.md) · [A finite observer](Witness.md) · [Calculation](echo.py) · [Output](echo.txt)

Here are two processes on a qubit with exactly the same evolution at **every** undisturbed reading time, for every input including one entangled with a passive reference. In one, the private space required to imitate the process at fixed accuracy stays bounded. In the other, even a polynomial-size laboratory can force the private dimension to grow as a power of the number of visits. The observer needs just the qubit to reveal that the processes differ.

## 1 · Fix the time, subdivide the experiment

Take total duration one, $N$ equal intervals and $\lambda>0$. Use no warnings. Let $\rho=e^{-2\lambda/N}$.

* **Fresh flips.** At each visit apply $Z$ independently with probability $(1-\rho)/2$ and identity otherwise.
* **Static frequency.** Choose a real frequency $w$ once per launch with density $h(w)=a/(\pi(a^2+w^2))$, $a=2\lambda$. At every visit apply $U_w=\mathrm{diag}(1,e^{iw/N})$.

Both preserve populations. Without interventions the $01$ entry after $j$ visits is multiplied by $\rho^j$. For the flips multiply the independent expectations. For the static model integrate $e^{-ijw/N}h(w)$ to get $e^{-aj/N}$. For example, for $t>0$ the integral of $e^{itw}h(w)$ follows by closing the contour on an upper semicircle. The arc tends to zero by the quadratic denominator, and the pole at $ia$ has residue $e^{-at}/(2\pi i)$. Use conjugation for negative time and normalization at zero.

The exponential free evolution with a Cauchy spectrum and failure of quantum regression under interventions are established phenomena. See [Lonigro and Chruściński, Example 2 and the commuting case](https://arxiv.org/pdf/2202.11056). We use this distinction to compare **minimum private dimensions** under explicit laboratory and precision conditions.

## 2 · A one-qubit decision

Prepare $|+\rangle$. Before **every** visit use the same flip $X$. Read the minus outcome at the largest even $n\le N$. No time-dependent pulse program or auxiliary qubit is needed. For a fixed frequency $(U_wX)^2=e^{iw/N}I$, so the outcome has probability zero. In the fresh process $X$ preserves the two $X$ eigenstates up to phase and $Z$ swaps them. The probability is $(1-\rho^n)/2$.

For even $N$ and $\lambda=1$ this is **43.2332% versus zero**. It is a model calculation. A discrepancy in a physical echo experiment would not identify a unique mechanism without separate checks of the timing, control errors, drift and readout.

## 3 · Exact memory for the static process

The continuous density is only a convenient specification of a reference process. For a horizon of $N$ visits, the exact minimum pure private dimension against all finite laboratories is $N+1$.

**Sufficiency.** In the space of functions of $w$ with inner product given by $h$, take $v_j(w)=e^{ijw/N}$ for $0\le j\le N$. Their Gram is $\rho^{|i-j|}$. It is strictly positive since a nonzero polynomial cannot vanish on the entire unit circle. The map sending $v_j$ to $v_{j+1}$ for $`j<N`$ preserves every inner product on that span. Complete it to a unitary $V$ on the full $N+1$ dimensional span. Start in $v_0$. At every call apply $V$ to the private register only if the port is one. On any pair of basis histories, the interference multiplier is the overlap of $v_i,v_j$ where $i,j$ count the ones. This equals the static average. Expanding arbitrary intervening controls in the port basis proves equality for the entire experiment. The same gate works at all ticks.

**Necessity.** Prepare a uniform superposition of $N+1$ labels. On label $j$ send a basis history with exactly $j$ ones by a clock and controlled port flips. Terminal laboratory vectors of distinct labels are orthogonal. The reduced state has rank $N+1$ by strict positivity of the same Gram. A pure closed simulator needs that many private dimensions. In comparison, all $2^N$ distinct flip patterns are orthogonal on the [Bell laboratory](Sharp.md) and have positive probability. Exact fresh flips need $2^N$ dimensions, attained by the [device](Device.md) with $k=N$ and no warning.

## 4 · At one percentage point, constant versus fourth power

For any fixed $0<\epsilon<1$ truncate the frequency to $|w|\le W=4a/(\pi\epsilon)$. The omitted probability is at most $2a/(\pi W)=\epsilon/2$ by integrating the density bound $a/(\pi w^2)$. Give that mass to one extra frequency. Partition the retained interval into at most $\lceil 2W/\epsilon\rceil$ pieces of width at most $\epsilon$ and round to their midpoints. The operator norm error in each call is at most $\epsilon/(2N)$. For any joint state this bounds the trace distance error, by expanding the two unitary factors. A telescoping sum over calls, including arbitrary laboratory controls, gives another $\epsilon/2$ at most.

Start a private label in the pure superposition with squared amplitudes equal to those masses. Keep it unchanged and control the port phase with it. Tracing the register implements the finite mixture. The private dimension is at most $1+\lceil 8a/(\pi\epsilon^2)\rceil$, independent of $N$. This is a sufficient constant, potentially a large one.

For fresh flips with $\lambda=1$, the probability of more than three flips tends to $0.018988\ldots$ and the probability of more than four to $0.0036598\ldots$. At $\epsilon=0.01$ the [degree theorem](Main.md) gives private dimension $\Theta(N^4)$. Its lower bound needs only a working laboratory of dimension $2\max(2N,N^4)$. The upper bound on the static model works even for that laboratory. This is an asymptotic separation. It does not order all finite implementations.

## 5 · Why the distinction matters

The two free evolution laws agree even for all intermediate observation times in a series of separate undisturbed runs. Inserting an operation changes which histories can be told apart. A single controlled experiment distinguishes these models. The larger family of tests is needed to infer the memory bound. Agreement on an exponential decay curve alone cannot justify the fresh-choice assumption in [the clock calculation](Time.md).

The same argument for the even echo would apply to many other static frequency distributions. Its value alone does not force a Cauchy distribution. The proofs specify time slicing, independence or persistence, permitted interventions and private initial purity. The cost of delivering more and faster controls is outside the dimension calculation.
