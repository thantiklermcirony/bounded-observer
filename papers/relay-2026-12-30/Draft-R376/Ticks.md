# Can two faulty clocks reveal their own miss rate?

**R376 working note · [Continuous clocks](Same.md) · [Exact examples](clocks.txt)**

Give the target an unknown fixed discrete tick $\Phi$, a unital completely positive map with a faithful stationary state. At each attempt a controller tries to ring immediately, before any tick. A miss advances the target by one tick and the controller tries again. Attempts are fresh and independent of the state. In a race the tick occurs only when everybody misses. Use an exchangeable pair of clocks with marginal miss probability $`0<q<1`$ and joint miss probability $`h<q`$. No relation between $h$ and $q$ is initially required. Perfectly simultaneous outcomes count as one ring and can optionally be marked as a tie.

## Three comparisons

Use the signed correlation of a repeated sharp sign $A$ with the same update as in the [continuous study](Same.md). Let $r,s,c$ denote the mean sign products for one clock, the pair racing, and one clock followed by the race with no intermediate measurement. In the stationary real inner product these are $\langle A,RA\rangle,\langle A,SA\rangle,\langle A,RSA\rangle$ with
$$
 R=(1-q)(I-q\Phi)^{-1},\qquad S=(1-h)(I-h\Phi)^{-1}.
$$
Both sums include zero ticks. Put $B=(I-\Phi)(I-q\Phi)^{-1}(I-h\Phi)^{-1}$. Direct multiplication gives $S-R=(q-h)B$, $R-RS=h(1-q)B$. Hence for a changing sign,
$$
 x=\frac{r-c}{s-r}=\frac{h(1-q)}{q-h}.
$$
For independent racers $h=q^2$ so the three comparisons recover $q$ without a stopwatch. The formula alone cannot verify independence.

Here the denominator is strictly positive whenever $\Phi A\ne A$. To check this set $U_z=(\Phi-zI)(I-z\Phi)^{-1}$ for $0\le z<1$. It is a contraction because

```math
 \|(I-z\Phi)v\|^2-\|(\Phi-zI)v\|^2=(1-z^2)(\|v\|^2-\|\Phi v\|^2)\ge0 .
```

The maps commute and $U_h-U_q=(q-h)(I-U_qU_h)/(1-qh)$. Thus $m_z=\langle A,U_z A\rangle$ is nonincreasing in $z$. Using $1-r=q(1-m_q)/(1+q)$ yields
$$
 s-r\ge\frac{q-h}{q(1+h)}(1-r)
 \ge\frac{q-h}{(1+q)(1+h)}(1-\langle A,\Phi A\rangle)>0 .
$$
A fixed sign instead gives $s=r=c=1$. An exact sign flip attains both non-strict inequalities. If each measured correlation is within $\epsilon$ of its true value and $s-r>2\epsilon$, then $|\widehat x-x|\le 2(1+x)\epsilon/(s-r-2\epsilon)$. Weak changes can be very poorly conditioned.

## What a tie adds

Let $d$ be the probability that the terminal event is a tie. At the terminal attempt $d=(1-2q+h)/(1-h)$. Set $t=(1-d)/(1+d)=(q-h)/(1-q)$. Then
$$
 h=xt,\qquad q=\frac{t(1+x)}{1+t}.
$$
Within these premises pair independence is equivalent to $x=t$. For example with a sign flip and $q=1/2,h=1/5$, the three correlations give $x=1/3$. The tie frequency $1/4$ corrects this to the true $q=1/2$. Recording a single extra fact per comparison can change what the observer can identify.

## Two ways the clock can fool the observer

**An unmarked race of any size.** Pick $`0<p,k<1`$. At each attempt draw a shared positive integer $N$ with probability $k(1-k)^{N-1}$. Conditional on $N$, racers miss independently with probability $p^N$. The probability all $m$ miss is
$$
 h_m=\frac{kp^m}{1-(1-k)p^m}.
$$
A fixed tick $\Phi$ with this mechanism gives exactly the same race maps as independent clocks of marginal miss rate $p$ with tick $\Psi=(1-k)I+k\Phi$. Indeed $h_m/(1-h_m)=kp^m/(1-p^m)$ and a race map is $[I+h_m(I-\Phi)/(1-h_m)]^{-1}$. Thus even unlimited adaptive protocols composed of such maps and common interventions cannot distinguish the two solely by their unmarked records. The true marginal $h_1$ differs from $p$. The tie record separates these examples.

**Even with complete winner records.** Now relax the fixed tick condition. At each attempt, with probability $a$ all clocks silently miss and the target stays unchanged. Otherwise run the independent $p$ model. For any winning subset with nominal terminal weight $w$ per attempt, summing retries gives
$$
 (1-a)w[I-aI-(1-a)p^m\Phi]^{-1}=w[I-p^m\Phi]^{-1}.
$$
The apparent experiment is unchanged even with winner marks, although the marginal failure probability has risen to $a+(1-a)p$. This mechanism correlates failures with inactivity. Counting a hidden step during which no accessible quantity changes requires extra physical content.

## A check using the moving part of the target

There is another route if $h\ge q^2$ and $`0<x<1`$. These imply $x\ge q$. Let $V=((1+x)R-I)/x=\alpha U_q+(1-\alpha)I$ with $\alpha=q(1+x)/(x(1+q))\le1$. Its real moments $\langle A,V^j A\rangle$ are obtained by linear combinations of the signed correlations for $j$ or fewer successive single waits. Form the matrix $T_N$ with these moments at indices $|i-j|$ for $0\le i,j\le N$. For $N\ge1$,
$$
 \det T_N\ \ge\
 \left[\frac{(x-q)(1+x)(1-r)^2}{q x^2}\right]^N .
$$
Indeed $V$ is a contraction. Write $`D=(I-V^*V)^{1/2}`$ on the real Hilbert space and take the Gram vectors $(V^j A,DV^{j-1}A,\ldots,DA,0,\ldots)$. Telescoping gives $T_N$. Every vector after the first has a fresh coordinate $DA$, hence the determinant is at least $`\|DA\|^{2N}`$. Convexity with its exact quadratic remainder gives $`\|DA\|^2\ge\alpha(1-\alpha)\|A-U_qA\|^2`$. Project onto $A$ and use $1-m_q=(1+q)(1-r)/q$ to obtain the bound.

Thus exact singularity and $r<1$ force $q=x$ and $h=q^2$, even against dissipative targets satisfying the premises. For independent clocks and an isometric finite active orbit on which $\Phi$ is orthogonal, $V=U_q$ is orthogonal there, so the moments eventually give such a singular matrix. This is an exact comparison. A small noisy determinant requires a separate statistical analysis.

An exchangeable bank of arbitrarily many consistent copies implies $h\ge q^2$ by nonnegativity of the variance of the empirical miss fraction. At equality that fraction converges in mean square to $q$. Its fixed powers then give all joint probabilities of all misses by sampling with replacement and taking the limit. Thus the bank is independent within each attempt by inclusion and exclusion. A fixed finite bank can violate this conclusion. Three uniform even-parity miss bits, for example, are pairwise independent with probability zero that all three miss.

These conditional results do not supply the repeated attempts, the common tick or its state-independent coupling. [The checks](clocks.py) verify examples and scalar identities. This argument has not been formalized in Lean.
