# An autonomous reader and a sharp limit on its speed

**R378 · Written argument for review · 29 December 2026**

[Five votes](Cross.md) · [Renewal assumption](Restart.md) · [Exact calculations](machine.py) · [Recorded output](machine.txt)

The reader has to choose a port, hold a sign, tally pairs, count a wait, repeat the test and store its answer. Here is a finite model in which all those operations occur under time-independent rates. A second result limits how quickly **any** device in a specified reversible class can traverse the required stages. Adding unobserved parallel machinery cannot evade the limit if the same stage structure, speed cap and equilibrium weights apply.

The clock, memory, signal source and fuel coordinate are parts of one finite Markov process. A prepared start, a thermal environment, the prescribed transition graph and the physical meaning of a reversal are still supplied. The model implements a particular experiment. It does not derive the apparatus or the laws of physics from observation.

## 1. What changes when the observer is included

There are two different uses of reversal here.

* The **source test** examines the law of a stationary stream of potential reports under a specified measurement protocol. A reversible source law gives a fair vote at a fresh start. The noisy ring alternative has a preferred order for two complementary reports.
* The **whole machine** is a time-homogeneous system initialized in a special ready state. We give its rates ordinary detailed balance. The relaxation of a prepared device can implement either source law. A vote against the first hypothesis does not refute detailed balance for that larger machine.

This distinction is experimentally important. A recording apparatus that drives the source as it records can itself supply the observed direction. The constructions below incorporate that possibility deliberately. They are models of generated data and their reader. They cannot certify that an independently built detector is passive.

## 2. A bounded program

There are $L=143$ advances. Five blocks of 26 marks alternate with four waits of 3, 3, 3 and 4 ticks. The current level identifies the mode and the position in the schedule. A microstate contains the level, source state, most recently used port, last sign, number of positive comparisons in the current block, and one bit recording whether all completed blocks passed. Ready and finished levels use blank working registers.

For the noisy ring, four sites carry ideal sign pairs $(+,-),(+,+),(-,+),(-,-)$ in order. At a mark, move clockwise with probability $9/10$ and anticlockwise otherwise. On the destination site the selected sign is flipped independently with probability $1/10$. For a second device, the reversible limiting example, use a uniform phase and a fair orientation. One orientation moves clockwise and reports the destination exactly. The other moves anticlockwise and reports the origin exactly. This is the reversed marked word law of the first branch. Averaging the two gives a reversal-symmetric source.

The first mark of each block splits equally into the two port choices. Each later mark switches ports. Add one to the count for a positive product of consecutive signs in order $AB$, or a negative product in order $BA$. At the 26th mark keep the pass bit only if the count is at least 13. Clear the working registers. There is no external sequence of instructions during the run. The transition table includes both the stochastic and deterministic parts of each advance.

In a gap, a rate-one renewal replaces the source by an independent uniform phase and, where relevant, a fresh fair orientation. A rate-one tick advances the level. These two rates are in a common time unit. Integrating out one gap tick gives the kernel $(I+\Pi)/2$ on the source, with $\Pi$ the uniform resampling kernel. It leaves the pass bit unchanged. This identity concerns records that ignore elapsed durations. A later construction retains the continuous race.

Write $K_j$ for the stochastic update from level $j$ to $j+1$. Initialize the source uniformly and all registers ready. The ideal forward state laws are $p_{j+1}=p_j K_j$. The program in the accompanying script propagates integer masses through the full updates. It also calculates the noisy vote probability by tracking just the shared reporting error and total. It obtains

| Source | Forward probability of all five votes positive |
|---|---:|
| Reversible limiting rotor | $12393/262144=0.04727554\ldots$ |
| Noisy ring | $0.957468799078\ldots$ |

Neither probability is used as an input to the forward machine.

## 3. A reversible realization with an exactly calibrated clock

Retain the support of $p_j$ at each level. For positive level weights $w_j$, set equilibrium probabilities $\pi(j,x)=w_j p_j(x)/Z$, $Z=\sum_j w_j$. In time units with forward rate one, include edge rates
$$
 q_{(j,x),(j+1,y)}=K_j(x,y),\qquad
 q_{(j+1,y),(j,x)}
 =\frac{w_j}{w_{j+1}}\frac{p_j(x)K_j(x,y)}{p_{j+1}(y)}.
$$
The second factor is the conditional probability of the predecessor, known as the Bayes reverse. It sums to one for each successor. Each pair of rates satisfies detailed balance with $\pi$. The forward and backward totals depend only on level. Consequently, conditional on the entire level path up to any fixed time, the state at level $j$ has law $p_j$. To see this, a forward step maps $p_j$ to $p_{j+1}$, a reverse step maps it back, and holding times carry no further information about the register. Induction proves the claim even after many reversals.

Thus whenever the terminal level is read at a scheduled time, the answer has exactly the forward distribution. The machine may revise its history. An external observer logging every microscopic move would see a different process. In particular the calibrated machine reproduces the decision distribution and the integrated schedule, not every physical waiting time or an immutable record tape.

**Calibration matters.** These reverse rates are constructed for each source model. Implementing them uses the intermediate state laws, including information about the answer distribution. This is an existence and optimization construction for an engineered device. It would be circular to use it as a universal instrument for learning an unknown source. Section 7 gives a less economical realization which avoids that calibration.

## 4. A sharp traversal theorem for an arbitrary hidden network

Consider a finite continuous-time Markov chain with a strictly positive detailed-balance law $\pi$, using the ordinary symmetry $\pi_x q_{xy}=\pi_y q_{yx}$. Split its states into levels $0,\ldots,L$, $L\ge2$. Jumps may stay within a level or go to an adjacent one. From each state the **total rate to the next higher level** is at most $\nu>0$. There is no cap here on internal or reverse rates. The process starts in $\pi$ conditioned on level zero. Put
$$
 a=\pi(\text{level }0),\qquad b=\pi(\text{levels }1,\ldots,L-1),
 \qquad n=L-1,\qquad \tau=\text{first arrival at level }L.
$$
Assume $a,b>0$. For $h=\Pr(\tau\le t)>0$ we have

```math
 \boxed{\quad
 \nu\,\mathbb E[\min(\tau,t)]\ \ge\
 h^2+\frac{hn}{1-\big(ha/(ha+b)\big)^{1/n}} .\quad} \tag{1}
```

In particular the right side bounds $\nu t$ from below. If arrival is certain, taking $t\to\infty$ gives

```math
 \boxed{\quad
 \nu\,\mathbb E\tau\ \ge\
 1+\frac{n}{1-\big(a/(a+b)\big)^{1/n}} .\quad} \tag{2}
```

An infinite mean makes (2) automatic. Equality in (2) is attainable for every positive choice of the three equilibrium masses. No claim of sharpness is made for the finite-horizon bound (1).

### Occupation and current

Kill the process at first arrival and write $m_s(x)=\Pr(X_s=x,\tau>s)$. Define

```math
 v_x=\int_0^t m_s(x)\,ds/\pi_x,\qquad c_{xy}=\pi_x q_{xy}=c_{yx}.
```

The terminal level has $v=0$. The forward equation integrated in time gives net outflow $\sum_y c_{xy}(v_x-v_y)=m_0(x)-m_t(x)$ at each nonterminal state. Terminal vertices receive total mass $h$. Orient positive currents from larger to smaller $v$, with magnitude $J_{xy}=c_{xy}(v_x-v_y)$. The resulting graph has no directed cycle. Its only possible sources are initial states, each supplying at most $\pi_x/a$.

Split the current into weighted source-to-sink paths. One can follow a positive edge from a source to a demand, subtract the smallest available supply, demand or edge flow along that path, and repeat. At each subtraction some positive quantity vanishes. Finite acyclicity ensures exhaustion. Keep just paths reaching the terminal level. Their combined weight is $h$. Denote expectation over these paths normalized by $h$ by $`\mathbb E_*`$.

These paths are a decomposition of net flow. They are not the original microscopic trajectories. They can cross backwards in level while descending in $v$.

### Charging one crossing at each level

On each retained path take the first upward edge $e_j=(x_j,y_j)$ across boundary $j$ to $j+1$. They occur in increasing order of $j$. Define
$$
 u_j=\frac1{\nu(v_{x_j}-v_{y_j})}>0.
$$
The weight of paths selecting a particular edge is at most its current. Multiplying by $u_j$ cancels the voltage drop. The sum of upward conductances from a vertex is at most $\nu\pi_x$. Thus

```math
 h\mathbb E_* u_0\le a,\qquad
 h\mathbb E_*\sum_{j=1}^{n}u_j\le b .
```

Let $s$ denote the source vertex of a retained path. The bound on its supply and the same conductance estimate with an additional factor $v_x$ give

```math
 \mathbb E[\min(\tau,t)]=\sum_x\pi_x v_x\ \ge\
 h\mathbb E_*\left[a v_s+\sum_{j=1}^n u_j v_{x_j}\right].
```

Voltage decreases along the path. Therefore $\nu v_s\ge\sum_{k=0}^n1/u_k$ and $\nu v_{x_j}\ge\sum_{k=j}^n1/u_k$. Substituting and grouping by $k$ gives

```math
 \nu\mathbb E[\min(\tau,t)]\ge
 h\mathbb E_*\left[\frac a{u_0}+\sum_{k=1}^n
 \frac{a+\sum_{j=1}^k u_j}{u_k}\right].
```

The first term contributes at least $h^2$ by Jensen. Write $U_k=a+\sum_{j=1}^k u_j$, $U_0=a$. Each remaining fraction is $\phi(\log(U_k/U_{k-1}))$ where $\phi(z)=1/(1-e^{-z})$ is decreasing and convex for $z>0$. The mean log increment over the $n$ boundaries and the path distribution is

```math
 \frac1n\mathbb E_*\log(U_n/a)
 \le \frac1n\log(1+b/(ha)).
```

Jensen and monotonicity give (1). This proof places no assumption of Markovianity on the level process alone.

### Equality and the physical budget

For the calibrated machine of Section 3 choose $w_0=1$ and

```math
 R=\left(\frac{a+b}a\right)^{1/n},\qquad
 W_j=\sum_{i=0}^j w_i=R^j\quad (0\le j<L),\qquad
 w_L=(1-a-b)/a .
```

Scale both directions by $\nu$. The mean hitting times $T_j$ solve the birth-death first-step equations with $T_L=0$. Multiplying by $w_j$ and summing through $j$ gives $\nu(T_j-T_{j+1})=W_j/w_j$. The first difference is one in these units. Every later difference is $R/(R-1)$. This attains (2). The same choice works for a single hidden state at every level. The intermediate cumulative equilibrium weights form a geometric progression.

For a bath at absolute temperature $T_{\rm bath}$, choose fixed state energies $E_x=-k_B T_{\rm bath}\log\pi_x$ up to a common shift. The initial excess free energy in units of $k_BT_{\rm bath}$ is
$$
 D_{\rm init}=D(\pi(\cdot\mid0)\Vert\pi)=\log(1/a).
$$
This follows by subtracting the equilibrium free energy from the prepared mean energy minus temperature times entropy. It prices the initial state at the chosen energies. It excludes fabrication, calibration and control of the bath.

If equilibrium must put at least $1-\delta$ of its weight on finished states, $a+b\le\delta$. For positive intermediate mass we require $D_{\rm init}>\log(1/\delta)$. The sharp bound then implies
$$
 \nu\mathbb E\tau\ \ge\
 1+\frac{n}{1-\exp[-(D_{\rm init}+\log\delta)/n]} .
$$
At fixed positive excess $D_{\rm init}+\log\delta$, the leading large-$`n`$ term grows as $n^2/(D_{\rm init}+\log\delta)$. Small preparation budgets are possible at the price of long waits and potentially fast reverse transitions. The theorem does not claim a limit if one can skip levels or if a different description eliminates the need for those operations.

## 5. One concrete clock

Take $L=143$, $\nu=1$, $R=33/32$ and $`w_L=1023\,W_{142}`$. The terminal equilibrium probability is $1023/1024$. The initial relative entropy is $\log(1024)+142\log(33/32)=11.301047\ldots$. Even equilibrium conditioned on the terminal level already has law $p_L$. The preparation cost excludes engineering this distribution into the energies and reverse rates. The level serves as the fuel coordinate. No separate battery or autonomous readout trigger is supplied. The largest backward rate is 32. The exact mean first arrival is $1+142\cdot33=4687$ time units.

First arrival alone is an inadequate guarantee for an internal reader. The backward rates remain positive and the terminal result can be lost. To inspect at a specified time, use the following two estimates.

1. The mean first-arrival time from any level is at most 4687. Markov's inequality applied conditionally at the beginning of each interval of length $2\cdot4687$ shows that the probability of no arrival after ten such intervals is at most $2^{-10}$.
2. Starting at the terminal level, its probability of occupation after any further time $u$ is at least its equilibrium mass. For the reversible **level** semigroup $P_u$ with law $\bar\pi$, use $P_u(L,L)=\sum_i P_{u/2}(L,i)^2\bar\pi_L/\bar\pi_i\ge\bar\pi_L$ by Cauchy-Schwarz.

Applying the strong Markov property at first arrival, at any scheduled time at least 93,740 the probability of a valid terminal record is at least $(1023/1024)^2$. Even if absence counts as an error under either hypothesis, the resulting error caps are below 0.04923 for the reversible limiting rotor and 0.04449 for the ring. This is a guarantee at a selected time. It is not a permanent memory or a guarantee for every later inspection simultaneously.

## 6. Why a reliably readable answer needs preparation

Here is a separate short bound for an arbitrary initial law $p$ supported on ready states $A$ disjoint from the finished states. With ordinary detailed balance, let $f_x=p_x/\pi_x$, $P=P_{t/2}$ and $g=Pf$. Then $g$ is the density of $pP$ relative to $\pi$. Jensen for the logarithm gives

```math
 \begin{aligned}
 D(p\Vert\pi)-D(pP\Vert\pi)
 &=\sum_xp_x[\log f_x-(P\log g)_x]\\
 &\ge \sum_xp_x\log(f_x/(Pg)_x)
 =D(p\Vert pP_t)\\
 &\ge-\log[(pP_t)(A)] .
 \end{aligned}
```

The last inequality is the log-sum bound on the initial support. Zero entries can be handled by continuity or by retaining only states reached from positive initial mass. This is the classical version of a known entropy production and recovery inequality, discussed below. A finished state present with probability $1-\epsilon$ or more at a fixed time requires loss of at least $\log(1/\epsilon)$ in dimensionless excess free energy by half that time. It does not apply to an externally stopped process evaluated exactly on arrival. Heat alone need not equal this free-energy decrease.

## 7. A second implementation without intermediate state laws

The following construction uses only local forward edge rates and a common bias. It implements the actual continuous gap races up to a controlled error. Use unit total forward rate at every nonterminal microstate. On a mark, advance and update according to the rule of Section 2. In a gap, let the level advance alone at rate one. Within that layer allow a separate uniform source renewal at rate one. Null self-renewals may be omitted in the generator. The register is unchanged during a renewal. Enlarge each gap layer to include all source states at each reachable register setting. Same-layer rates are symmetric for these examples.

For every upward edge of rate $k$, add its reverse of rate $\eta k$ with $\eta=2^{-28}$. Assign every microstate of level $j$ the same unnormalized equilibrium weight $\eta^{-j}$. This gives detailed balance, even for many-to-one logical updates. The backward total can depend on the microstate. A reverse move can change which answer is reached. No predecessor posterior is needed.

There are at most 1,600 states per layer because there are at most eight source states, two ports, two signs, 25 possible counts before the final mark and two pass flags. The program finds smaller maxima in both examples. Hence the sum of rates into one state from the previous layer is at most 1,600, so the hazard of any backward move is at most $1600\eta$. Couple the device to the ideal forward process until its first backward jump. The probability of a backward jump by time 240 is at most $240\cdot1600\eta$. In the ideal device the level advances on a rate-one Poisson clock until it reaches 143. The probability of fewer than 143 advances available by 240 is bounded by
$$
 \exp[-(240-143)^2/(2\cdot240)]<10^{-6},
$$
by the Poisson lower-tail Chernoff inequality. Adding the two error events gives less than $0.001432$. The error caps are below 0.04871 and 0.04397 respectively. This statement uses one selected horizon. More waiting can increase the chance of a reverse move.

The uniform start on the initial layer has dimensionless excess free energy at most
$$
 143\cdot28\log2+\log(400/(1-\eta))<2782 .
$$
Indeed the initial layer has at least four states and $Z\le1600\eta^{-143}/(1-\eta)$. This is an explicit, deliberately loose finite budget. It is not an optimum. The mechanism still depends on the forward rates, even though no intermediate posterior probabilities enter its backward rates. A physical implementation would have to realize those paired transitions.

## 8. Checks and boundaries

Run [machine.py](machine.py) using standard Python 3.11. Compare with [machine.txt](machine.txt). The script propagates both source models and checks the incoming mass normalizations for every occupied Bayes reverse column. It solves the time recursion, checks a rational form of equality in (2), and bounds the error events with rational arithmetic. Numerical logs and decimal output are approximate.

Eighty additional small networks check the argument without presupposing a birth-death level process. The script solves the killed occupation and mean hitting equations separately, decomposes currents, verifies the capacity inequalities and clears the fractional power in (2). It also checks (1) in discrete ticks after uniformization, using the corresponding duration per tick. Some decompositions cross a level backwards. These tests support the algebra. The general proof is written mathematics, independent of the numerical checks.

The two machine examples run autonomously after a special initialization. Neither proves that an observer inside an arbitrary world can identify a hidden reset, see every surviving correlation, or infer the physical parity of every channel. A closed repeated cycle still needs a way to prepare the machine again. The fixed-time benchmark presumes a scheduled readout. No external commands are used by the dynamics once initialized. The thermal reservoir and Markov approximation are physical inputs. These are model results without hardware data or a claim of priority.

For the relation between net flow and expected occupation, see [Doyle and Snell, Random walks and electric networks](https://arxiv.org/abs/math/0001057). For Brownian computation and autonomous stochastic implementations see [Thermodynamics of stochastic Turing machines](https://arxiv.org/abs/1506.00894) and [Computation time and thermodynamic uncertainty relation of Brownian circuits](https://arxiv.org/abs/2205.10735). Section 6 gives a direct classical argument related to [Alhambra and Woods, Dynamical maps, quantum detailed balance and Petz recovery map](https://arxiv.org/abs/1609.07496). Their quantum result has its own dynamical hypotheses. The traversal bound here assumes ordinary classical detailed balance. A physical reversal that exchanges hidden states need not satisfy that assumption.
