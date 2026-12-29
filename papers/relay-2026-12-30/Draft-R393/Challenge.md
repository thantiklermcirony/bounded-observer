# One experiment against an entire class of cheaper dynamics

**Daniel John Murray · R393 · Proposed test and impossibility result**

[Memory theorem](Access.md) · [Reader costs](Reader.md) · [Reproduction code](challenge.py) · [Calculated results](challenge.txt)

The exact experiment in [Access](Access.md) knows two candidates in advance. Here the alternative may have any Hamiltonian and hidden dimension subject to the stated interface. The test can exclude **all** models with initial excess free energy below a given price, in the specified units. A counterexample shows why the treatment of time matters.

## 1. An observable tied to a thermal reference

A system in an unknown state $\rho$ evolves under a fixed finite Hamiltonian $H$. Let $\tau=e^{-\beta H}/\mathcal Z$, $C=D(\rho\Vert\tau)$ in nats, and $\hbar=1$. The experimenter supplies a blank $D$-dimensional register, decoupled during the waits, and one fixed isometry $V$ from the system into system plus register. This can be a unitary on both with that initial blank. The same operation must act coherently at every selected time. A separate register of $m$ pure control bits and the specified phases and schedules are supplied. There is no other path for the unknown dynamics to act on the controls.

Choose a target energy **drop** of $\lambda/\beta$ and nonnegative dimensionless durations $s_1,\ldots,s_m$. In equal superposition over binary words $z$ define $s(z)=\sum_j z_j s_j$ and $S=\sum_j s_j$. Each branch waits $\beta s(z)$, applies $V$, then waits $\beta(S-s(z))$. Apply phase $e^{i\lambda s(z)}$ to that branch. Accept on projecting the controls back onto the uniform superposition. An ideal implementation with controlled waits uses $m$ initial controlled intervals and $m$ complementary intervals after $V$. Alternatively use one time line and switch $V$ conditioned on the time label. All branches finish at the same time. This requires coherent control and genuine free waits. The theorem supplies no autonomous realization of these controls.

For an incoming energy eigenvector $a$ and outgoing eigenvector $b$ including register multiplicity put $x=\beta(E_a-E_b)$. The amplitude through the accepted port is
$$
 V_{ba} e^{-i\beta E_b S}\prod_j \frac{1+e^{-i(x-\lambda)s_j}}2.
$$
The probability multiplier is
$$
 f(x)=\prod_j\cos^2((x-\lambda)s_j/2).
$$
Related techniques include [work interferometry](https://arxiv.org/abs/1301.7030) and the [rodeo eigenvalue filter](https://arxiv.org/abs/2009.04092). Here the target is a difference of energies across the same intervention.

For input $\tau$, take the classical probability weights $e^{-\beta E_a}|V_{ba}|^2/\mathcal Z$. They satisfy
$$
 \mathbb E_\tau e^x\le D
$$
by summing over $a$ first, since each row of the isometry has squared norm at most one. This is a direct exponential work bound for this interface. Let $a_0>0$ be a tolerance, and suppose that the filter, averaged over any random schedule independent of the input, is at most $\ell$ outside $`|x-\lambda|<a_0`$ on the allowed spectrum. The thermal acceptance probability is at most
$$
 Q=D e^{-\lambda+a_0}+\ell. \tag{1}
$$
Indeed acceptance inside costs a Gibbs tail probability at most $D e^{-\lambda+a_0}$.

Let $p$ be the actual acceptance probability, averaged over the same schedule. If $p>Q$ then
$$
 \boxed{C\ \ge\ d(p\Vert Q)
 =p\log\frac pQ+(1-p)\log\frac{1-p}{1-Q}.} \tag{2}
$$
This is [data processing for quantum relative entropy](https://arxiv.org/abs/2208.12194) under the common binary measurement and monotonicity of the binary divergence in its second argument below $p$. Only the calculation of the **reference** probability needed an energy-diagonal input. The actual $\rho$ may have coherence, arbitrary hidden memory and no stationarity. The controls and register are supplied identically in the reference calculation. This prices the source alone. The quantity $\beta$ specifies a thermal comparison standard, not a measured heat release.

## 2. Two schedules

**A continuum without a bandwidth assumption.** Draw the $s_j$ independently and uniformly on $[0,L]$. The average multiplier is
$$
 \left[\tfrac12(1+\mathrm{sinc}(L(x-\lambda)))\right]^m
 \le \left[\tfrac12(1+1/(L a_0))\right]^m
$$
outside the tolerance interval, with $`\mathrm{sinc}\,v=\sin(v)/v`$ and value one at zero. The ideal distribution includes arbitrary precision. Without a spectral bound, rounding the draws to a digital grid cannot be justified by a small rounding interval alone.

**A finite schedule with a certified span.** Suppose $\beta(E_{\max}-E_{\min})\le W$ on the full system. Choose $P\ge2(W+\lambda)$ for positive $\lambda$, $N=2^r$ and use $s_j=2\pi 2^j/P$ for $`0\le j<r`$. Repeat this block $h$ times on the same coherent time label with separate bits, so $m=hr$. The normalized geometric sum for each block gives the multiplier
$$
 \left|\frac{\sin(\pi N(x-\lambda)/P)}{N\sin(\pi(x-\lambda)/P)}\right|^{2h}
 \le\left(\frac{P}{2Na_0}\right)^{2h}
$$
off target, by the chord bound on sine up to $\pi/2$. The two protocols both use a single insertion of $V$ per branch. They differ in the timing resources required.


**A finite readout with unresolved timing variation.** Exact real-valued time labels are unnecessary in the continuous protocol. Suppose each actual dimensionless duration $s$ is drawn independently of the device, together with a displayed bin center $\hat s$. The same realized duration applies in the two complementary paths, with no information about the path leaking to the timing device. The control applies the phase for $\hat s$, so a single factor becomes
$$
 \cos^2((xs-\lambda\hat s)/2).
$$
Assume $|s-\hat s|\le h_0$ and the marginal distribution of $s$ is within total variation $\nu$ of uniform on $[0,L]$. Independent duration and display pairs suffice, with no independence assumed between a duration and its own display. Outside the target band the averaged filter is bounded by
$$
 \ell\le\left[\tfrac12(1+1/(La_0))+\nu+\lambda h_0/2\right]^m .
$$
Indeed removing the display error changes each factor by at most $\lambda h_0/2$, independently of $x$, since the derivative of $\cos^2(v/2)$ has magnitude at most $1/2$. Changing the law of a variable in $[0,1]$ changes its mean by at most total variation. At $x=\lambda$ the failure probability is at most $m(\lambda h_0/2)^2$, by summing the individual losses.

For example take $L=5$, 4,096 equal bins, $h_0=5/8192$, $\nu\le0.02$, $\lambda=12,a_0=1,m=18$. The off-target bound stays below $1/4096$ and the on-target loss is less than $0.000242$. Thus the trial rule below still works with $0.009$ allowed for all other implementation errors. This uses eighteen 12-bit time labels, supplied separately from the coherent register. The display can be coarse relative to hidden periods because actual time varies inside the bins. A digital generator taking only the bin centers has total variation one from a continuous uniform distribution even if its bin counts are perfect. The required variation cannot be certified from those counts alone. Common timing in the two paths is essential. Independent timing errors on the two arms could instead destroy interference at high energy.

## 3. A finite design with a numerical rejection rule

Consider eight independent tracial clocks with $H=-g\sum_iY_i$ and $\beta g=3$. Use $D=32$ (five blank bits) and target $\lambda=12$. In the word basis of $Y$ the layer with $k$ plus signs has $\binom8k$ words. Map the entire layer to the layer $k+2$ plus register for every $k\le6$, ranking the words and taking quotient and remainder as in [Access](Access.md). The largest required dimension ratio is 28. Images of different layers are orthogonal. Complete the isometry arbitrarily on the other nine words. The specified transitions all drop exactly $12/\beta$, so
$$
 p_{\rm independent}\ge 247/256.
$$
This prediction follows from the supplied model and control. The source price in that model is $8\log\cosh3$. The exclusion below is much weaker and applies to all the admitted competitors.

Take $a_0=1$ and $m=18$. Choose either the continuous schedule with $L=4$ or the finite schedule with $W=48,P=128,r=9,h=2$. The latter uses a total duration $\beta\cdot 4\pi(511)/128$ excluding control overhead. In either case
$$
 Q\le 32e^{-11}+1/4096<0.000779 .
$$
There are **23 initialized bits** besides the source, plus the settings, control operations and final readout. On each trial any source with $C\le5$ must have $p<0.774$ by (2). Assume the net implementation error in acceptance probability is at most $0.01$ under every tested hypothesis, including errors in timing, state preparation for the intended model and the intervention. This is a guarantee to be established independently.

**Rejection rule.** Use 256 independent trials under a preselected schedule protocol and reject the entire $C\le5$ class if at least **226 accept**. Under the null the individual pass probabilities are at most $0.784$. Under the independent model they are at least $247/256-0.01$. One-sided binomial tails with these adverse endpoints, calculated by direct summation in [challenge.py](challenge.py), give false rejection below **0.0030%** and missed detection below **0.000075%** in [the log](challenge.txt). These bounds require fresh independent trials. Unknown correlations, a different intervention in different arms, or an uncounted energy-carrying register can invalidate them. No physical trial has been performed.

The finite schedule is an example where a timing allowance can be translated into a machine specification. At exact $V$ and exact phase settings, if the durations implemented in both complementary paths differ from plan by $e_j$ in dimensionless units with the same realized list on all paths, the norm of the isometry change is at most $W\sum_j|e_j|$ after removing an irrelevant global phase. Shift the energy origin to midrange and use the unitary derivative bound on the two legs of each branch, then take the maximum over controls. This bounds the change of any event probability. For instance an allocation of $0.005$ to timing alone is guaranteed by $|e_j|\le0.005/(18\cdot48)$. The other controls and the other $0.005$ remain to be verified separately.

## 4. A false pass with no independent spectral limit

A fixed finite set of schedules, even incommensurate ones, cannot certify this thermal claim without a further restriction. Keep the same intervention on eight clocks. Reverse the generator to $\beta H=+A\sum_iY_i$ and launch its exact Gibbs state. Its cost is zero. As $A$ grows the all-minus input has probability tending to one. Its transition has $x=-4A$. For any finite list of durations there are arbitrarily large $A$ for which $(4A+\lambda)s_j$ is simultaneously as close to a multiple of $2\pi$ as desired for every entry. To see this, subdivide the finite torus into equal small boxes and compare the multiples of $`(s_j/(2\pi))_j`$ up to the number of boxes. A repeated box gives a positive integer difference approaching a return as the partition is refined. Either there are arbitrarily large such differences or an exact return can be multiplied. Set $4A+\lambda$ equal to the returning integer. The acceptance probability tends to one despite $C=0$.

For the displayed digital schedule take $4A+\lambda=128$ exactly, so $A=29$. The ground input alone already passes with probability exceeding $1-8e^{-58}$. This violates the specified $W$ and illustrates the reason for that assumption. The counterexample concerns the filter alone. Independently established source properties or additional incompatible evidence could exclude it.

## 5. Relation to the leading price

A sharp asymptotic variant uses the same experiment. For fixed $q\in(0,1)$ shift a word with $k$ plus signs to one with $k+\lfloor qn/2\rfloor$ plus signs whenever $|k-n/2|\le n^{2/3}$. Choose the register dimension as the ceiling of the maximum multiplicity ratio on these layers. Then $\log D=nI(q)+o(n)$ by binomial counts. The target is $\lambda=2G\lfloor qn/2\rfloor$. The reference acceptance tends to one. For $d=Gq-I(q)>0$ take tolerance one and any fixed $L>1$ in the continuous design. Choose $m$ linear in $n$ with
$$
 (m/n)\log(2/(1+1/L))>d
$$
by a fixed margin. Then $Q\le e^{-nd+o(n)}$. Since $d(p\Vert Q)\ge p\log(1/Q)-\log2$, any sequence producing acceptance tending to one has $\liminf C/n\ge d$. At $q=\tanh G$ this forces the entire independent price per site from one binary statistic in the limit, even with unknown hidden dynamics. This is an alternative to [Access section 1](Access.md) with explicit extra control memory and a finite-sample version. It uses stronger intervention capabilities than the local questions in [Layers](Layers.md).

The [energy store](Pointer.md) and [autonomous theorem](Inside.md) replace this phase comparison with a different experiment. The task left by this particular comparison is physical. Can a finite system provide its own trusted time choices, coherent interventions and restored records at the same time as it sustains the motion it is asked to verify?
