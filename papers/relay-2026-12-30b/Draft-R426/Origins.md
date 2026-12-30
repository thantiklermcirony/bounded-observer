# How many starting points can one instrument serve?

**Daniel John Murray · Bounded Observer R426 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [A controller](Active.md) · [Finite tests](origins.py) · [Output](origins.txt)

The location of a single marked particle can be used by the dynamics. In that case a subtle issue is whether the physical machine needs a privileged point of departure. We can bound how many starting positions could benefit at once. This gives the exact order of the waiting time for a common machine with an uncertain starting point. The logarithmic gap for one prescribed point remains a separate problem.

## 1. Same sites, same apparatus, different launches

Use the bounded-strength, finite-range line in [R425](../Draft-R425/Bridge.md). All particles move by adjacent exchanges with vacancies. They cannot pass one another. Allow the motion to depend on the **mark itself**, including its effect on nearby particles. Take one mark, a true flag of its side of the cut at $D$, and additional registers of bounded total dimension. The evolution conserves particle number and the rank of the mark counted from the right. As in [Active](Active.md), these conditions and faithful recording must hold after deleting terms at the two ends of any retained interval containing the experiment. At fixed total number and marked rank the states can be indexed by ordinary occupation sets and register states. Include the two values of the flag in the register when necessary. Denote a common dimension bound by $K$. There are no other free ancillas.

Take $1/4\le q\le p\le3/4$, $\Delta=p-q$. Choose the starting point $x$ in

```math
 I_D=\{-\lfloor D/8\rfloor,\ldots,0\}.
```

At $x$ place the marked particle. Every other position through zero is independently occupied with probability $p$ and each positive site with probability $q$. A bounded register can be prepared conditionally on the initial configuration and mark, independently of the signal. The Hamiltonian is the **same** for every start, with its only signal term still at zero. No register may direct the flag to lie about the mark's position.

Require the same signal decision as in R425, with worst error at most 0.44, one visit in the final quarter, and a common fixed randomized decision from the binary flag alone. In one version every $x$ must work. In another version the start is uniformly random and the error averages over $x$ for each signal and time. Under either requirement,

```math
 \boxed{JT_{\min}=\Theta\!\left(\frac{D^2}{1+\Delta D}\right)}
```

uniformly over these densities for sufficiently large $D$. The bounds on the local terms must accommodate the [free construction](../Draft-R423/Flow.md). In particular at equal density the time is of order $D^2$, even though the local rules can react to the mark.

## 2. A finite inequality for any distribution of starts

Fix the signal and time on $[-m,m]$, $m\ge D$. Shorter ends can be padded with isolated sites with the specified independent occupations. For starting site $x\le0$ let $c_x$ be the chance the mark is at or beyond $D$ at inspection. Let $\alpha_x$ be any probabilities on the allowed starting sites. Define $W=1/\sum_x\alpha_x^2$, equal to the number of choices for a uniform draw. Then

```math
 \boxed{\ \sum_x\alpha_x c_x
 \le e^{-q^2D^2/(2m)}
 +\left[
 \frac{K\sqrt{\pi m}}{qW}
 \exp\!\left(\frac{m\Delta^2}{q(1-q)}-\frac{q^2D^2}{4m}\right)
 \right]^{1/2} .\ }
```

The inequality needs number and rank conservation on this finite interval. It does not need locality within the interval. It applies to coherent interactions, not just permutations.

**A stationary counting measure.** For every possible mark location $y\in[-m,m]$ give mass one to an ensemble with that site occupied and marked, all other sites independently occupied at density $q$, and the register maximally mixed. Sum these ensembles without normalizing. A basis configuration with $n$ particles and one mark has mass $q^{n-1}(1-q)^{2m+1-n}/K$, independent of the marked position or rank. This measure with total mass $2m+1$ is invariant. If necessary complete unused register sectors with identity evolution inside each particle-number sector. Equivalently work on every valid rank sector with all position sets and a common register.

**Split by rank.** Let $j$ be the number of particles strictly to the right of the mark. This is conserved even when the tagged particle affects the dynamics. If $j\le q(m-D/2)$, at launch the positive sites together contain at most that many particles. Their count is binomial with parameters $m,q$ for every start on the left. The lower tail from Hoeffding bounds this part by the first exponential.

For the remaining event, the mark must end at some $y\ge D$ with $j>q(m-D/2)$. Under the invariant measure, conditional on final position $y$, the count to the right is binomial with parameters $m-y,q$. The required upward deviation is $q(y-D/2)\ge qy/2$. For $y=m$ the event is impossible. Its full mass over those positions is at most

```math
 \sum_{y=D}^m e^{-q^2y^2/(2m)}
 \le e^{-q^2 D^2/(4m)}\int_0^\infty e^{-q^2 u^2/(4m)}\,du
 =\frac{\sqrt{\pi m}}q e^{-q^2D^2/(4m)}.
```

**Change the launch law.** At each classical launch basis state diagonalize its actual register state. This gives the same uniform register probabilities in the reference measure in that basis, and the same conditional transition rule in both tests. If $L$ is the likelihood ratio of the actual initial ensemble to the counting measure, then
$$
 \int L^2\le K\sum_x\alpha_x^2
 \left(1+\frac{\Delta^2}{q(1-q)}\right)^m.
$$
Indeed the forced site matches, there are $m$ other sites through zero, and the register contributes at most $K$ by [the purity estimate](Active.md). Different launch positions have disjoint marked supports. The use of the invariant measure requires the **same** propagator for all starts. Cauchy–Schwarz with the preceding reference mass proves the box. No joint law for a continuous trajectory is assumed.

## 3. A local observer has limited time to exploit a special launch

Contrast between signals zero and one must be at least $0.12$ at time $T$. The average crossing probability must therefore be at least $0.12$ for one of the two signals because the fixed rule uses only the flag. This applies also to an apparatus required to work separately from every start.

The [local truncation in R425](../Draft-R425/Bridge.md) uses the physical generator, including all bounded active terms. It gives $JT\ge cD$ and $m=\lceil C(D+1+JT)\rceil=O(JT)$ such that deleting interactions across the two cuts changes the flag probability by at most $0.01$ for each input. The start and detector are inside this interval. Tracing out removed independent occupations merely averages any conditional register states. All starts still see the same truncated apparatus. Section 2 therefore bounds a probability at least $0.11$.

For $W\ge c_0D$ with fixed $c_0>0$, if $m\ge D^2$ we already have the desired lower order. Otherwise $\sqrt m/W\le1/c_0$. Either the first term of the box is at least $0.055$, giving $D^2=O(m)$, or taking logarithms of the squared second term gives
$$
 D^2\le C_1(m+\Delta^2m^2).
$$
The claimed lower order follows as in R425. A uniform draw on $I_D$ has $W>D/8$. More generally put $\log_+ z=\max(0,\log z)$. The same proof with $\sqrt m/W\le D/W$ gives

```math
 JT=\Omega\!\left(\frac{D^2}{1+\log K+\log_+(D/W)+\Delta D}\right).
```

Allowing $K$ to vary here still requires the same fixed local budgets.

**Consequence for exceptional origins.** At equal density, bounded $K$ and $JT=o(D^2)$, any common instrument can meet the stated error requirement at only $o(D)$ starts in $I_D$. Otherwise choose a uniform draw on those good starts and apply the lower bound. This does not rule out a single exceptional point.

## 4. One apparatus for every start in the interval

Take the passive free line with the same time scale as [R425](../Draft-R425/Bridge.md),
$$
 U=JT/2,\quad qD=0.01\Delta U+0.14\sqrt{q(1-q)U}.
$$
Its size $M=\lceil100U\rceil$ suffices. Set the tag at whichever $x\in I_D$ is supplied. Read low on crossing and low with probability $0.39$ on a blank flag, independent of $x$. The change from the earlier probability $0.38$ allows for the more distant starts.

Use the same subsequence argument as in Bridge, now also taking $(D-x)/D\to a\in[1,9/8]$. For bounded $\Delta D$, along a convergent subsequence let $p,q\to r$, $w=r(1-r)$ and $\Delta\sqrt U\to\kappa$. The [normal-limit argument](../Draft-R424/Transition.md) becomes
$$
 \frac{\kappa(v-0.01a)-0.14a\sqrt w}{\sqrt{2wv}},
 \qquad v=(t/T)\nu(d).
$$
The bounds from [Reader](../Draft-R425/Reader.md) give $v>0.04$ for low signals and $v<0.0041$ for high ones. The first argument is therefore greater than $-0.56$ and the second less than $-1.54$. The low crossing probability has limiting lower bound $0.28$, since
$$
 \Phi(-0.56)\ge 1/2-0.4(0.56-0.56^3/6+0.56^5/40)>0.28 .
$$
Integrate the quadratic upper bound for $e^{-y^2/2}$ as a function of $y^2$. The high crossing probability has limiting upper bound $0.08$ by $0.4e^{-1.54^2/2}/1.54<0.08$. Thus the limiting errors are bounded by $0.61(1-0.28)=0.4392$ and $0.39+0.61(0.08)=0.4388$.

If $\Delta D\to\infty$, then $\Delta^2 U\to\infty$ and $qD=(0.01+o(1))\Delta U$. Work before forcing the tag. The mean of the sum of the initial count in $[x,0]$ and the final count in $[1,D-1]$ lies between $qD$ and $p(D-x)\le (27/8)qD$. Its standard deviation is $O(\sqrt D)$ by the two count bounds in [Transition](../Draft-R424/Transition.md), without requiring independence. The net transfer has mean $(v+o(1))\Delta U$ and standard deviation $O(\sqrt U)$. Since $0.03375<0.04$ and $0.0041<0.01$, the sign of transfer minus that sum separates the two bands with probability tending to one. Conditioning on occupancy at $x$ costs a factor at most four in the exception probability. On this condition the sign with equality counted on the crossing side is precisely the flag rule. Limiting errors are zero and $0.39$. This proves the uniform result. The limiting constants are for a single visit and a specific preparation.
