# One distance law from equal densities to steady flow

**Daniel John Murray · Bounded Observer R425 · 30 December 2026 · Main written theorem for review**

[Guide](README.md) · [Equilibrium proof](Graph.md) · [Decision rule](Reader.md) · [Checks](crossover.py) · [Output](crossover.txt)

## 1. Question and result

Let $\Delta=p-q$ with $1/4\le q\le p\le3/4$. Place a marked particle at zero, and independently occupy each other position through zero with probability $p$, and each positive position with probability $q$. The flag is initially blank. On a finite ordered line require these conditions.

* Particles move only by adjacent exchanges with vacancies. The rank of the mark is passive. Its side of the cut at $D\ge2$ is recorded exactly on one flag. Erasing colors and flag on a fixed rank sector recovers the same number-conserving uncolored evolution for all ranks. The controlled flips for [Flow](../Draft-R423/Flow.md) are an example.
* The time-independent physical generator has a decomposition into terms of bounded position span $b_0\ge1$ and bounded arity $k\ge4$. Each physical site has incident norm sum at most $J$, and there are at most a fixed number of physical sites per position. Assign the flag position $D$ and both bits of a split zero position zero. Each local term must respect the passive description, also when terms meeting a boundary are deleted. Local occupancy-dependent hoppings and diagonal energies are allowed. A term can act on the flag only to implement the recording rule.
* A single signal term $dB$ on an occupancy qubit at zero is the only input dependence. Require the budgets on both bands $|d|\le1/8$ and $|d-1|\le1/8$. Measure just the binary mark-side flag at one time in $[3T/4,T]$ with a fixed possibly randomized decision rule. No discards. Both preparations and the interpretation are independent of signal and time.

Allow sufficiently many sites per position to realize Flow (two suffice with the flag at $D$). Optimize over finite devices, line lengths, horizons and decision rules. Require worst error at most $0.44$. For all sufficiently large $D$,

```math
 \boxed{ JT_{\min}=\Theta\!\left(\frac{D^2}{1+\Delta D}\right). }
```

The constants can depend on the fixed local budgets but are uniform in the stated densities. A positive fixed contrast of occupancy costs order $D$ time. Equal occupancies cost order $D^2$. The change of regime occurs at $\Delta D$ of order one. This statement is about a fixed decision accuracy. [R424](../Draft-R424/Supply.md) covers a different question of very high accuracy for the specified free device.

## 2. Limit how much of the preparation the reader can use

At time $T$ the output probabilities at $d=0,1$ must differ by at least $0.12$. Thus at one of those inputs the flag is lit with probability at least $0.12$ by [Reader](Reader.md). The [overlap bound](../Draft-R423/Paths.md) also gives $JT\ge cD$ for some fixed $c>0$, since a chain of interactions of span $b_0$ must traverse $D$ positions. In detail, a path with $n$ common terms has contrast bounded by $(2ekJT/(n+1))^{n+1}/k$ when $n$ is the shortest length. Here $n\ge D/b_0$.

Restrict to $[-m,m]$ with $m=\lceil K(D+1+JT)\rceil$, $K$ sufficiently large depending only on the local budgets. Delete terms crossing either boundary of this interval. The flag probability changes by at most $0.01$. To verify this, use the Duhamel estimate of Paths separately on each deleted term against the evolution with the cuts. All those terms together have norm sum at most $C J$, since each touches one of a bounded number of positions next to the cuts. For large $K$ the first $n=\lfloor(m-D-b_0)/b_0\rfloor$ overlap steps are required for each term to reach the flag. The bound on the change is at most

```math
 CJT\,(2kJT)^n/(n+1)! .
```

The path iteration permits stopping before the shortest path. Take $K$ large enough that $n\ge4ekJT$ and $n\ge D$. The bound is then at most $`CJT\,2^{-n}/(n+1)`$ and is below $0.01$ for all sufficiently large $D$. If an end occurs earlier, no cut is needed on that side. Thus $m=O(JT)$, and the retained machine has a crossing probability at least $0.11$ at the selected setting.

## 3. Pay for the change of preparation

In the truncated uncolored machine, start for comparison with homogeneous **unforced** density $q$. Both the initial and final configuration have that law by conservation. Write $R_+$ for the number of positive positions, so $D\le R_+\le m$. The initial count on $[1,R_+]$ and final count on $[D,R_+]$ have binomial marginals whose means differ by $q(D-1)$. Let $E$ be the event that the final count on the shorter interval strictly exceeds the initial count on the longer one. At least one count deviates in the required direction by at least half the difference of the means. The one-sided Hoeffding bounds give
$$
 \Pr_{q,q}(E)\le 2\exp[-q^2(D-1)^2/(2m)] .
$$
No independence across time is used. Conditioning on initial occupancy at zero multiplies the bound by at most $1/q$. Under that condition the event is exactly the crossing of the initial rank at zero.

Change the remaining left sites to density $p$. For the likelihood ratio $L$ of these initial configurations relative to the conditioned homogeneous law, independence gives
$$
 \mathbb E_{q,q\mid0}L^2
 \le \left(1+\frac{\Delta^2}{q(1-q)}\right)^m
 \le e^{m\Delta^2/[q(1-q)]} .
$$
The notation after the bar means site zero occupied. The conditional transition probabilities are unchanged. Apply Cauchy–Schwarz to $L\mathbf1_E$ to get

```math
 0.11^2\le \frac2q
 \exp\!\left(\frac{m\Delta^2}{q(1-q)}
                -\frac{q^2(D-1)^2}{2m}\right).
```

Taking logs gives $D^2\le C'(m+\Delta^2m^2)$. Hence either $m$ is at least a constant times $D^2$ or $\Delta m$ is at least a constant times $D$. With $m=O(JT)$ this gives the lower bound, including $\Delta=0$.

## 4. One construction covers all contrasts

Use the free line and hopping strength of Flow, set $U=JT/2$, and choose its horizon by

```math
 qD=0.01\,\Delta U+0.14\sqrt{q(1-q)U}.
```

There is a unique positive solution. Since one of the two nonnegative terms is at least $qD/2$ and neither exceeds $qD$, we get $U=\Theta(D^2/(1+\Delta D))$. Use $M=\lceil100U\rceil$, which includes the cut, and keep the mark at zero. As in Reader, report low on crossing and otherwise report low with probability $19/50$.

To verify the guarantee uniformly take any sequence $D\to\infty$, allowing both densities, the input and the inspection time to vary. Pass to a subsequence along which the band is fixed and $\Delta D$ converges in $[0,\infty]$.

**Bounded $\Delta D$.** Pass further to limits $p,q\to r$, $\Delta\sqrt U\to\kappa$ and $D/\sqrt U\to\beta$. Such subsequences exist by the order estimate above. Our choice gives
$$
 r\beta=0.01\kappa+0.14\sqrt{r(1-r)} .
$$
In [the normal limit](../Draft-R424/Transition.md) the standardized crossing argument becomes
$$
 \frac{\kappa(v-0.01)-0.14\sqrt{r(1-r)}}{\sqrt{2r(1-r)v}}.
$$
Here $v=(t/T)\nu(d)$. Since $v>0.04$ on the low band and $v<0.0041$ on the high band, the term involving $\kappa$ only improves the corresponding margins in [Reader](Reader.md). Consequently the limiting worst errors are bounded by $0.434$ and $0.4358$ respectively.

**Diverging $\Delta D$.** Then $\Delta^2 U\to\infty$, $qD=(0.01+o(1))\Delta U$ and $pD\le3qD$. The unforced net transfer $Q$ has mean $(v+o(1))\Delta U$ and variance $O(U)$ by [Supply](../Draft-R424/Supply.md). The final count $N$ in the intervening $D-1$ sites has mean in $[q(D-1),p(D-1)]$ and variance $O(D)$ by the compressed occupation matrix calculation in [Transition](../Draft-R424/Transition.md). Hence $Q-N$ is positive by a margin of order $\Delta U$ on the low band with probability tending to one, and negative by such a margin on the high band. This follows from Chebyshev separately on both variables. Conditioning on the initial occupation at zero costs at most $1/p\le4$ in the vanishing exception probabilities. With that occupation the mark is across exactly if $Q-N\ge1$. The two limiting decision errors are zero and $19/50$.

Every putative sequence of violations of the $0.44$ bound has a subsequence contradicting one of these alternatives. This proves the uniform result. The high-contrast limit could use a better decision rule for smaller error. The single rule here keeps the question and readout identical throughout.

The calculation compares physical resources in a declared class of instruments. Neither the existence of such a supply nor these dynamics follows from bounded observation alone.
