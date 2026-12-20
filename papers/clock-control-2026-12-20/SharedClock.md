# How far apart can two readers share one quantum clock?

[Guide](A-Signal-From-Inside.pdf) · [Previous locality test](Mass.md) · [Clock return](ReturnTest.md) · [A local replacement](LocalSignal.md) · [Proof checks](LocalSignal.lean) · [Calculation](SharedClock.py) · [Output](SharedClock.txt)

Two devices can easily display the same time. Give each a copy of a classical schedule. Here the demand is stronger. Each should read the **same arbitrary quantum input**, including the phase one could have chosen differently. We can bound how well this works using only the interval over which the two readings can coexist. There is no spatial distance formula in the bound.

**[P] Conditional result.** Let the two binary readers have sinusoidal contrast at least $\eta$ on one rotating qubit of period $T$. Suppose their outcomes are jointly available for an interval of relative delays of width $D$. The individual phase settings may be unknown. Then
$$
 \boxed{\displaystyle
 \eta\le\left(1+\sin\big(\min(\pi D/T,\pi/2)\big)\right)^{-1/2}.} \tag{1}
$$
For instance, contrasts at least 0.98 require $D/T\le0.0132$. If the interval is supplied by spacelike separation, it is the sum of the signal times in the two directions. A clock offset moves the interval but does not change its width. This limit concerns simultaneous access to the encoded phase. It does not bound the distance over which two classical clocks can be synchronized.

## 1. What is being compared?

Take a common quantum preparation channel from a qubit into the complete apparatus. It can use shared entanglement, a code and unobserved memories. Exclude any extra message identifying the input. Fix the reading at A and vary the time at B. Assume that for every delay in the stated interval the two binary readings admit a joint measurement on the input with the specified individual marginals. This follows for commuting spacelike measurement effects since their products are positive and sum to the identity, and the preparation channel pulls them back to qubit effects. No simultaneous implementation of **all** delays on one trial is assumed.

Write the first positive effect as $(\alpha I+a\cdot\sigma)/2$, the second as $(\beta I+b(t)\cdot\sigma)/2$. The Bloch vectors describe probability differences under opposite pure inputs. Restrict to a great circle of inputs. The peak-to-trough variation of the positive probability is just the length of the projected Bloch vector. We call that variation the contrast here. Biases and out-of-plane components are allowed.

Assume the projected direction at B advances uniformly through angle $\omega t$ with $\omega=2\pi/T$. Its initial phase is arbitrary. The magnitude can vary as long as it stays above $\eta$. A stationary two-dimensional energy code with gap $\hbar\omega$, a time-independent reader and the equatorial circle perpendicular to the energy axis give exactly this rotation by conjugation. The code need not be preserved by the reader. Without a rotation law one can test individual pairs directly, as in section 3.

## 2. The two-reader bound

For clarity we give the needed part of the [qubit compatibility argument of Busch and Heinosaari](https://arxiv.org/abs/0706.1415). Write the four joint effects as $(s_{ij}I+v_{ij}\cdot\sigma)/2$, $i,j=\pm$. Positivity gives $|v_{ij}|\le s_{ij}$ and $\sum s_{ij}=2$. Adding and subtracting the two marginal Bloch vectors gives
$$
 a+b=v_{++}-v_{--},\qquad a-b=v_{+-}-v_{-+}.
$$
Consequently $|a+b|+|a-b|\le2$. The same inequality holds after orthogonal projection to the input circle's plane. This Euclidean norm is the qubit state geometry already assumed in quantum mechanics. It does not assign a Euclidean metric to the locations of the devices.

With their directions fixed the sum of the projected lengths of the sum and difference is convex and even in each individual magnitude. It cannot decrease with either positive magnitude. Reduce both to $\eta$. At angle $\theta$ we get
$$
 \eta\big(|\cos(\theta/2)|+|\sin(\theta/2)|\big)\le1,
 \qquad \eta^2(1+|\sin\theta|)\le1 .
$$
Whatever the offset, an interval of angle length $\omega D$ contains, at least in its closure, a point with $|\sin\theta|\ge\sin(\min(\omega D/2,\pi/2))$. The components of the strict sublevel set around multiples of $\pi$ have width twice the arcsine of the threshold. This proves (1). Inverting it for $\eta>1/\sqrt2$ gives the upper bound $\arcsin(\eta^{-2}-1)/\pi$ on $D/T$.

The bound is sharp for **pairwise measurement compatibility**. Centre the interval at zero angle and choose unbiased planar effects of equal length equal to the right side of (1). For each pair let $p=|a+b|/2$, $q=|a-b|/2$. With probability $p$ measure along the normalized sum and report equal outcomes. With probability $q$ use the difference and report opposite outcomes. Spend the residual probability on two fair coins. The required marginals follow by addition. This construction can depend on the delay. It does not exhibit a single local matter dynamics attaining every pair.

**Calibration as a switch.** If each effect approximates the appropriate ideal rank-one clock position with probability error at most $e$ on every state, opposite inputs give contrast at least $1-2e$. Take $D=T/6$, for instance when both flight times are $T/12$. Then
$$
 e\ge(1-\sqrt{2/3})/2>0.0917 .
$$
There is a separate direct proof in the synchronized stationary case. Use coordinates in the plane in which the target at zero points along axis 1. At angles $\pm\theta$ with $0\le\theta\le\pi/2$, take the projections of the sum and difference onto their ideal bisectors. With $c=\cos(\theta/2)$, $s=\sin(\theta/2)$ this gives
$$
 (c+s)(a_1+b_1)\ \pm\ (s-c)(a_2-b_2)\le 2
$$
for the two signs, where $a,b$ now denote the projected vectors at time zero. Average to remove the transverse errors. [LocalSignal.lean](LocalSignal.lean) checks this last elimination and the resulting rational threshold at $\theta=\pi/6$.

**Unbounded local stress.** A stress itself need not be a binary effect. Suppose instead a two-level code with projector $C$ is invariant under the time evolution. Two commuting Hermitian local operators have exact clock compressions $P(t)$ and $P(0)$. Define the escape amplitudes $`u=\|(1-C)A(t)C\|`$ and $`v=\|(1-C)B(0)C\|`$. Assume finite second moments and commuting forms on these vectors. Inserting $C+(1-C)$ into the compressed commutator gives

```math
 |\sin(\omega t)|/2=\|[P(t),P(0)]\|\le2uv .
```

At a twelfth of a period at least one squared escape amplitude is at least $1/8$. This measures transitions out of the proposed code on some input, in units of the squared clock step. Exact compression does not remove that fluctuation. For local effects with sharp projective compression it is impossible since $0\le A^2\le A$ would imply zero escape.

## 3. A test with four input states

Test one pair of readings at a fixed delay. Choose two unit directions $v,w$ in advance, for instance the normalized sum and difference of the two target Bloch vectors. Choose a fair sign $s$ and independently a fair input polarity $z$. Prepare the pure input along $zv$ when $s=1$ and $zw$ otherwise. Read both devices once, giving $I,J=\pm1$. Keep
$$
 Z=z(I+sJ),\qquad
 \mathbb E Z=[(a+b)\cdot v+(a-b)\cdot w]/2\le1 .
$$
A pair that reproduced the separate ideal marginals at angle $\pi/6$ would instead require $\sqrt{3/2}$. Such marginals cannot actually be read jointly on that input. The point is to expose a mistaken account of how the records were made.

Predeclare 8,192 independent trials and a total systematic allowance of 0.02 on the mean. Include failures by a fixed rule within that budget. Under the common-input joint model the probability that the sample average reaches 1.12 is at most

```math
 \exp(-8192\,(0.10)^2/8)<0.000036 .
```

Indeed $Z\in[-2,2]$ gives a centred log moment-generating function bounded by $2t^2$ by integrating the tilted variance bound of four twice. A violation would challenge at least one premise including isolation of the preparation labels, fair choices and the joint qubit description. Joint records already imply the bound even if the two readers are timelike. A violation by itself cannot establish superluminal propagation. The signal-time inference (1) uses the existence of a whole interval with unchanged marginal calibrations.

**Why this matters to a physical source.** [Mass, section 7](Mass.md) excludes an instantaneous remote response to a freely flippable central switch. Here even a distributed preparation with no such local flip faces a tradeoff. A common unknown phase, a preassigned sign and many autonomous oscillators have distinct physical requirements. [LocalSignal](LocalSignal.md) uses a preassigned sign with local oscillators. [FreeCenter](FreeCenter.md) retains the effective two-state switch while testing the body's recoil.

No experiment in this note has been run. [SharedClock.py](SharedClock.py) checks the thresholds and a grid of pairwise joint effects.
