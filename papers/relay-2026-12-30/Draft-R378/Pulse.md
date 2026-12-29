# Can a physical pulse replace five independent preparations?

**R378 · Finite classical apparatus · Written result for review**

[Exact checks](pulse.py) · [Output](pulse.txt)

Yes, if the pulse can act on the physical degrees of freedom that change under time reversal. We can allow arbitrary persistence of other hidden memory. A deterministic pulse can even preserve every bit of the original state information.

In the two-sign ring experiment, five consecutive blocks of 26 signs on **one device**, using four such pulses between them, give a false rejection bound of **3.125%** and a miss probability of **4.25312%** for the specified alternative. These are calculations under calibrated intervention assumptions. The passive experiment in which four independent starts cannot suffice gives the observer fewer controls.

## 1. What has to reverse?

Let $X$ be a finite space of physical states at block boundaries. Given the current boundary state, one block produces a vote and a new state by the same two nonnegative kernels $K_+$ and $K_-$ on every use. They act on columns of functions. Their sum is Markov with a strictly positive stationary probability row $\mu$. Include all memory affecting future trials in this Markov description. The controller uses fresh independent random choices where indicated and has no other effect on the measured system.

Start from $\mu$. Use the adjoint $`A^*(y,x)=\mu_x A(x,y)/\mu_y`$. The reversal of a boundary state is an involution $j$ preserving $\mu$. Write $Jf(x)=f(jx)$, so $`J^*=J`$ and $J^2=I$. The null hypothesis on the measurement block is

```math
 K_+^*=J K_- J. \tag{1}
```

In probability terms, a stationary positive block from $x$ to $y$ has the same mass as a negative block from $jy$ to $jx$. Summing (1) gives probability $1/2$ for each vote, even if some states force a particular vote.

**How (1) can arise.** Suppose the block experiment has the same law under joint reversal of physical endpoints, intervening marked trajectory and measurement mask, and its vote changes sign under that reversal. Summing the trajectory identity over positive blocks gives (1). For example, use a stationary discrete event kernel at every step with reversed endpoints related by $j$ and even event marks, and 26 consecutive steps. Reversal interchanges the two equally likely starting masks for alternating readouts and negates the vote. Continuous event times can be discarded when the resulting marked step kernels have this property.

**Boundary sampling is part of the premise.** Equality of forward and reversed visible word probabilities alone does not imply (1). A point just after a counted jump reverses to a point just before one. With hidden motion, state-dependent counting or selective starts, identifying those two surfaces can be wrong. Specify reversal-compatible boundaries and stationary initialization, or establish (1) directly for the actual kernels. The bounds below do not cover arbitrary stopping, training on future data or starting from a favorable observed phase.

## 2. A bound for correlated paths

Take a single nonnegative kernel $A$, with

```math
 p=A\mathbf1,\quad q=A^*\mathbf1,\quad
 h=\mu p=\mu q,\quad b=\max_x\sqrt{p(x)q(x)}.
```

The following path inequality holds for integers $m\ge1$,
$$
 \mu A^m\mathbf1\le h b^{m-1}. \tag{2}
$$
For $m=1$ use the identity, including when $b=0$.

To prove (2), let $F$ be the path law starting from $\mu$ and moving forward by $A(x,y)/p(x)$. Let $G$ be the path law starting from $\mu$ at the final endpoint and moving backwards by $`A^*(y,x)/q(y)`$. Complete zero-denominator rows by any probability distribution. Write both on the same coordinates $x_0,\ldots,x_m$. By telescoping the stationary weights,
$$
 Z=\mu_{x_0}\prod_{i=0}^{m-1} A(x_i,x_{i+1})
 =F\prod_{i=0}^{m-1}p(x_i)=G\prod_{i=1}^m q(x_i).
$$
A vanishing row gives zero path weight in the corresponding product. Multiplying the last two expressions and taking the nonnegative square root gives
$$
 Z=\sqrt{F p(x_0)}\sqrt{G q(x_m)}
       \prod_{i=1}^{m-1}\sqrt{p(x_i)q(x_i)}.
$$
Bound the interior factors by $b$. Summing and using Cauchy–Schwarz costs $\sqrt{(\mu p)(\mu q)}=h$ at the two endpoints because the forward initial and backward final distributions are exactly $\mu$. Neither normalized transition kernel has to preserve $\mu$.

In particular let $A,B$ describe positive and negative votes in a stationary Markov block process, $A+B$ Markov. A sufficient condition is

```math
 A\mathbf1+A^*\mathbf1=\mathbf1. \tag{3}
```

It gives $h=1/2$ and $b\le1/2$ for $A$. Thus the chance of all $m$ votes positive is at most $2^{-m}$. This includes $`A^*=B`$. More generally if $N$ counts positive votes, then for any $v,w>0$,
$$
 \mathbb E[v^N w^{m-N}]=\mu(vA+wB)^m\mathbf1
 \le ((v+w)/2)^m.
$$
Indeed the row sums of $vA+wB$ and its adjoint add to $v+w$, and both means are $(v+w)/2$. These moment bounds do not imply independence.

## 3. A deterministic control and its tolerance

Assume the laboratory has a physical control which, applied to the source between completed blocks, maps $x$ to $jx$. It leaves stored votes intact, preserves $\mu$ and introduces no additional disturbances. Applying this control changes the effective kernels to

```math
 A=K_+J,\qquad B=K_-J,\qquad A^*=J K_+^*=K_-J=B .
```

The last pulse may be omitted since $J\mathbf1=\mathbf1$. By Section 2, (1) implies the $2^{-m}$ bound with no mixing rate or restart. This is a claim about a controlled process. Its null hypothesis concerns the underlying block mechanism.

For a less exact protocol, at each gap independently apply that same exact pulse with probability $u$ and otherwise do nothing. Put $C_u=(1-u)I+uJ$. The following is the **exact worst-case bound** over the null models of Section 1, allowing states of either parity,
$$
 \boxed{\quad
 \mu(K_+C_u)^m\mathbf1 \le
 \tfrac12\max(1-u,\tfrac12)^{m-1}.
 \quad} \tag{4}
$$
The formula models missed pulses which leave the state alone. A faulty pulse that can prepare an arbitrary state requires separate analysis.

For $u\ge1/2$, let $R=(I+J)/2$ and

```math
 H=\sqrt{2u-1}\,I+(1-\sqrt{2u-1})R .
```

$H$ is a self-adjoint Markov kernel preserving $\mu$. Since $R$ is a projection and $JR=R$, we have $JH^2=C_u$. The kernels $H K_+J H$ and $H K_-J H$ are adjoints. In every word probability the outer factors $H$ disappear against $\mu$ and $\mathbf1$ and between votes $JH^2$ equals $C_u$. Section 2 proves (4) in this range.

For $u<1/2$, entrywise $C_u\le2(1-u)R$. Replace each of the $m-1$ actual intervening controls by this upper bound. Nonnegativity and the $u=1/2$ result give (4).

**Sharpness.** Consider a stationary fair choice between a noiseless clockwise rotor on four sites and its reversed copy. Reversal exchanges copies. The positive branch reports the arrival site's two signs from Section 5. The negative branch traverses reversed edges with the same reports on those edges, hence uses the departure site's signs. Use uniform phase. Every vote in the first branch is positive and every vote in the second is negative. Applying $J$ swaps branches, so all-positive probability is $(1-u)^{m-1}/2$. A device ignoring the pulse and emitting independent fair votes has probability $2^{-m}$. These devices achieve the two parts of the envelope. Independent unbiased signs also realize a fair vote by reversal of the mask and word.

At $m=5$, (4) gives a 5% false rejection bound whenever $u\ge1-0.1^{1/4}=0.4376586748\ldots$. The worst case at $u=0$ is $1/2$. At any $u\ge1/2$ it is $1/32$. For $m=4$ even the fair-vote device has all-positive probability $1/16$. The last comparison concerns this decision rule only.

## 4. An exact criterion when the reversal map itself is unknown

Suppose a finite group of calibrated, $\mu$-preserving state permutations can be applied to the source. At each gap independently sample one uniformly. Its kernel $R$ averages over the control orbit of the incoming state. Here $R$ denotes the general group average. It is a self-adjoint stationary Markov projection. The orbit is the set of states that the supplied permutations can reach from a given one. The control preserves orbit membership at each application and can leave information about earlier blocks intact.

For this fixed control group and a given physical reversal $j$, the following are equivalent.

1. Every $jx$ lies in the same control orbit as $x$.
2. $RJ=JR=R$.
3. For every pair of boundary kernels obeying (1) on this state space, the probability of all positive votes is at most $2^{-m}$ for a fixed $m\ge2$ when averaging controls between blocks.

The first two conditions are equivalent since $R$ averages uniformly on each orbit and $J$ is a permutation. The second gives $`(R K_+ R)^*=R K_- R`$. The two inserted copies of $R$ at each gap combine to $R^2=R$, and the outer ones disappear. Section 2 then proves the third condition for every $m\ge2$.

For the converse suppose $RJ\ne R$. Some indicator $h$ has $R(h-Jh)\ne0$. Put $f=h-Jh$, so $Jf=-f$, $|f|\le1$ and $\mu f=0$. Set $K_\pm=\mathrm{diag}((1\pm f)/2)$. This device leaves the state unchanged during a block. It satisfies (1). The gaps average within orbits, and the first state already has the uniform conditional law given its orbit by $\mu$-invariance. Hence
$$
 \mu(K_+R)^m\mathbf1
 =\sum_x\mu_x \left(\tfrac12+\tfrac12(Rf)(x)\right)^m
 >2^{-m}.
$$
The strict inequality follows from strict convexity because $Rf$ has mean zero and does not vanish identically. This proves necessity for the unrestricted class of paired **vote kernels**. A particular apparatus with additional structure may need fewer controls.

This criterion explains the issue with a hidden orientation flag. If the controls never move a state to its physically opposite orientation, a fair population can hide a persistent preference within each orbit. Conversely a finite set of candidate reversal permutations can all be addressed at once if the group they generate really can be implemented, preserves $\mu$ and includes the true reversal. Knowing the correct individual permutation is then unnecessary.

## 5. Power against the noisy ring

The alternative steps clockwise on four cyclic sites with probability $9/10$ and anticlockwise otherwise. Its two ideal signs on arriving at sites $0,1,2,3$ are respectively $(+,-),(+,+),(-,+),(-,-)$. At each of 26 consecutive marks retain one sign. Alternate the channels starting from a fair coin. Independently flip a reported sign with probability $1/10$. For each adjacent pair multiply the signs, with an additional factor $+1$ for channel order $AB$ or $-1$ for $BA$. A block votes positive if the sum of these 25 values is positive. The odd sum never ties. Reversing the word and mask changes the vote's sign.

For the ring the scored pair at position $i$ is the product of its step direction $d_i=\pm1$ and the two report error multipliers $e_i,e_{i+1}$. Thus it is $d_i e_i e_{i+1}$ regardless of starting site. Adjacent pairs share an error. Starting with $W_1(e,0)=p(e)$, $p(+1)=9/10,\ p(-1)=1/10$, add $W_i(e,s)p(b)p(d)$ to $W_{i+1}(b,s+ebd)$ for each new multiplier and direction $b,d$. Summing over positive terminal scores gives
$$
 v=0.991345241077\ldots
$$
per block. Suppose the same laboratory intervention, in the alternative model, changes at most the next starting site and does not alter the step bias or reporting law. If new direction and error variables are fresh conditional on every previous history, the all-positive probability is $v^5$. This gives miss probability $1-v^5=0.042531200922\ldots$. A real pulse that also reverses the source of the driven bias can change the power completely. Its effect on both hypotheses must be specified before using this comparison.

## 6. What could an observer actually check?

The physical control is an independent input. One candidate for a classical model is an engineered kick reversing the relevant momentum coordinate while keeping the other required boundary coordinates fixed. Verify the action on preparations of both momentum signs over the relevant range, the invariance of the boundary law and the subsequent mark statistics. Check for unaccounted changes in the clock, bath, controller or drive. Applying a formal involution to the underlying mathematical path or playing a recorded movie backwards does not implement such a kick. This argument provides no universal time-reversal operation on physical systems. The mechanism and energy cost of the control are additional questions.

A weaker test, for an actual stationary controlled process with known Markov boundary states, is to compare the conditional forward and backward vote probabilities
$$
 p(x)=\Pr(\text{next vote positive}\mid X=x),\qquad
 q(x)=\Pr(\text{previous vote positive}\mid X=x).
$$
The condition $p+q=1$ is exactly (3). It is equivalent to the quadratic inequality $`2\langle w,Aw\rangle_\mu\le\|w\|_\mu^2`$ for every real state function $w$, given mean vote probability $1/2$. Indeed (3) makes $`A+A^*`$ a stationary Markov contraction. Conversely, under the inequality $`I-A-A^*`$ is positive semidefinite. Its quadratic form vanishes on $\mathbf1$ by the mean assumption, forcing $`(I-A-A^*)\mathbf1=0`$.

For a calibrated response check it suffices to verify

```math
 \mathbb E[(1_{\text{previous }+}+1_{\text{next }+}-1)\,w(X)]=0
```

for probes whose conditional response functions $w$ span the boundary state functions, provided the probe noise is conditionally independent of both votes given the state and probing leaves the block law intact. With incomplete resolution these identities test only the accessible projection. A hidden flag can change $p,q$ while conditional means displayed by a coarse instrument still appear fair. Finite sampling needs its own uncertainty bounds. A single stationary record does not in general estimate a population of disconnected components.

If independent calibration supplies simultaneous upper bounds for $h$ and $b$ in (2), use them directly. For example $h=1/2$ and $p(x)+q(x)\le1+\delta$ everywhere imply the bound $\tfrac12[(1+\delta)/2]^{m-1}$. This is sufficient even if (1) fails after the intervention. Condition (3) is a convenient sufficient condition for the single apparatus. The necessity claim in Section 4 concerns a **universal** property of a group of available controls.

## 7. Verification and background

Run the supplied [Python script](pulse.py) with Python 3.10 or later, assertions enabled and no additional packages. Compare with [the report](pulse.txt). It checks 3,360 rational random-kernel inequalities, enumerates 5,152 individual paths including zero rows, constructs both equality devices and tests all 15 partitions of four states against the indicator countermodels. It also counts the exact noisy-ring vote distribution. Decimal displays are rounded. No physical data were used.

The standard involution algebra behind the deterministic pulse appears in [Andrieu and Livingstone, Definition 2.4 and Proposition 2.5](https://arxiv.org/pdf/1906.06197#page=4). Their paper treats modified reversibility in Monte Carlo methods. [Andrieu, Lee and Livingstone](https://arxiv.org/abs/2012.14881) discuss involutions and detailed balance more generally. The finite vote bound, tolerance formula and orbit criterion are argued directly here for review. No priority claim is made.
