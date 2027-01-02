# The resolution cost of reading every move

**R561 · Independent lower bound and tight test family · Written proof for review**

[Scalar inequalities in Lean](Prefix.lean) · [Compiler report](Prefix-log.txt) · [Exact checks](prefix.py) · [Output](prefix.txt)

Grant the traveler a quantum instrument on **every** return. It may choose its input, keep an unlimited quantum memory, measure during the journey, and use the results to change what it does next. Does it now have enough information to locate itself?

In the weak-move regime a journey of order $1/\epsilon$ returns can give a visible signal. Yet even this generous instrument has worst-route probability of recovering the **integer destination** of order $\epsilon^4$ on that horizon, the same power as guessing without looking. Resolving a region much smaller than the traveled scale still has vanishing guaranteed success. This concerns the recovery of all destinations. One can still recognize a selected pair of distant alternatives.

## 1. What the reader receives

A return through door $i$ and back through $j$ acts by the unitary channel of $U_iU_j^\dagger$. A single use of the unknown channel is available per return. There is no move label, sensor of the environment, or controlled gate revealing an overall phase. The calibration of the five matrices, number of return slots and even the schedule of candidate pairs below may all be given to the instrument. Arbitrary causal processing between uses is allowed, with all errors, inconclusive answers and discarded trials charged against success.

A move adds $e_i-e_j$ to a four-coordinate signed tally, with $e_5=0$. The tally is the mathematical target, never an extra input. Measure the error of a reported integer vector by the number of returns needed to correct it,

$$
 \ell(a)=\frac{\sum_{i=1}^4|a_i|+|\sum_{i=1}^4a_i|}{2}.
$$

This equals the sum of the positive entries after restoring the fifth coordinate. Each coordinate magnitude is at most $\ell(a)$. No metric in physical spacetime is assumed.

Let $`p_*(R,r)`$ be the best achievable minimum, over all words of at most $R$ returns, of the probability of reporting within $r$ returns of the true tally. Take $r$ a nonnegative integer. Use a common terminal measurement for a given length, including any adaptive records in the input to that measurement. Fresh randomization independent of the path is allowed. The reader may be informed of the length, since the hard family has a common length.

For $i=1,\ldots,4$, let $\delta_i$ be half the length of the shortest arc containing the eigenvalues of $U_iU_5^\dagger$, capped at $\pi/2$. Put

```math
 h=2r+1,\qquad K=\left\lfloor R/(4h)\right\rfloor,\qquad
 s_i=\sin\big(\min\{\pi/2,h\delta_i\}\big).
```

**Bound.** For $K\ge1$,

```math
 p_*(R,r)\le
 \prod_{i=1}^4\frac{1+K s_i}{K+1}.
```

The right side is **attained as the uniform-prior mean** on the test family below with unrestricted processing. It need not be attained in the worst case or on arbitrary routes.

If the entire final readout has Hilbert dimension $d_{\rm out}$, counting accessible classical states as orthogonal dimensions, another necessary condition for $R\ge2$ is

```math
 p_*(R,r)\le d_{\rm out}\frac{B(r)}{B(R)},
 \qquad B(a)=|\{v\in\mathbb Z^4:\ell(v)\le a\}|.
```

For example, a uniformly error-free one-shot address at radius ten needs at least 35,751 mutually distinguishable terminal states even if sensing is perfect.

## 2. Four independent change points hidden in legal routes

Use four consecutive blocks of $Kh$ slots. In block $i$, choose any fixed door $c_i$ distinct from $i$ and 5. The first $hj_i$ slots implement $U_i U_{c_i}^\dagger$ and the rest implement $U_5U_{c_i}^\dagger$, with $j_i$ independent and uniform on $`\{0,\ldots,K\}`$. These are genuine non-idle moves. The destination is

$$
 h(j_1,\ldots,j_4)-Kh\sum_{i=1}^4 e_{c_i}.
$$

Any two possible destinations differ by at least $h$ in some coordinate. Their radius-$`r`$ answer regions are disjoint. Good localization would therefore identify every hidden change point jointly. In each slot composing on the input side with the inverse of its known second candidate turns the comparison into $U_iU_5^\dagger$ versus identity. This is a permissible control, even though the unknown change point is never disclosed.

The mean-optimal single-block formula is a case of [Nakahira, Theorem 1 and Appendix C, equation C3](https://arxiv.org/pdf/2305.18872#page=8). The independent product law is a case of [Chiribella, Theorem 2 and section 5.0.7](https://arxiv.org/pdf/1207.6172#page=12). The application here is the reduction from a route family, the resulting observer resolution bound, and its resource interpretation. No novelty claim is made for the general discrimination results. The needed special cases have short proofs.

### One block

Adjacent change points differ in $h$ successive slots. Purify the state and all adaptive operations, retaining their environments for an upper bound. For one differing slot the projective angle between the pure outputs for a common input is at most $\delta_i$. Indeed the overlap is a convex combination of eigenvalues and a centered arc of half-width $\delta_i\le\pi/2$ has real part at least $\cos\delta_i$ when the cap is inactive. A wider arc gives the trivial bound $\pi/2$. Replacing the slots one at a time and using the triangle inequality gives angle at most $\min(\pi/2,h\delta_i)$. The maximum probability difference on any measurement event is bounded by its sine, by the trace distance of two pure states. This argument permits entangled inputs and arbitrary earlier processing.

Write $t(j,k)$ for the probability of reporting an index at least $k$ under change point $j$. Then $t(j+1,j+1)-t(j,j+1)\le s_i$. Thus

$$
 \sum_{j=0}^K \Pr(\text{answer}=j\mid j)
 =t(0,0)-t(K,K+1)+\sum_{j=0}^{K-1}(t(j+1,j+1)-t(j,j+1))
 \le 1+K s_i.
$$

[Prefix.lean](Prefix.lean) checks this telescoping inequality and its normalization under the tail bounds.

### Why the probabilities multiply despite arbitrary memory

Write $x$ for all earlier indices, $y$ for the final index, and $\rho_x$ for the instrument state entering the final block. Retain all earlier controls and transcripts in this state. The rest of the strategy is a channel $\Phi_y$ followed by a joint measurement with effects $M_{x,y}$ for the reported labels. Define positive operators

```math
 Q_x=\frac1{K+1}\sum_y\Phi_y^*(M_{x,y}).
```

For **every** entering density matrix the sum $\sum_x Q_x$ tests the last label alone with the earlier outputs ignored. Hence $\sum_x Q_x\le p_{\rm last}I$ by the last-block bound. Dividing by $p_{\rm last}$ gives a valid possibly incomplete measurement on the earlier state. The average joint success is then at most $p_{\rm last}$ times the best earlier success. Iterate. This uses independence of the test labels and the requirement to get every index right. Prior processing may pass information to later blocks freely.

### Terminal size

Use one word of exactly $R$ slots for each reachable tally. For positive minimum length, any move can be split at a third door, increasing length by one without changing the tally. The origin has a path of length two and the same splitting rule applies. Thus all $B(R)$ targets occur at the same length for $R\ge2$. For the effect of a particular reported answer $y$, its expectation in any input is at most its trace. At most $B(r)$ distinct targets count that answer as correct. Sum over all target words, then over all reported answers. The sum of effect traces is at most $d_{\rm out}$, proving the second bound. A classical transcript or reference retained outside this count would be an additional resource.

## 3. Attainment on the test family

Group the $h$ identical uses in one chunk into a single effective operation, using swaps on probes if needed. We need a unit vector whose inner product with its active image has modulus $\sqrt{1-s_i^2}$. If $h\delta_i\le\pi/2$ and the shortest spectral arc is at most a semicircle, take an equal superposition of the two extreme eigenvectors with all probes in the same extreme. The extreme phases add. If a single use already has eigenvalues surrounding the origin, some convex combination gives overlap zero. Otherwise stop at $m=\lceil\pi/(2\delta_i)\rceil$ uses once $h\ge m$. The symmetric extreme pair then has nonpositive mean real part. The symmetric pair of products nearest the middle has positive mean real part since its centered angles have magnitude at most $\delta_i<\pi/2$. A convex mixture of the two pairs gives overlap zero. This is realized by a superposition of the corresponding orthogonal probe strings. Unneeded uses may act on separate discarded probes. Degenerate scalar channels give success $1/(K+1)$ by guessing.

To see the optimal sequence explicitly, set $s=s_i>0$, $z=(1-s)/(1+s)$. For hidden $j$ use target vectors in a readout basis $y=0,\ldots,K$ with nonnegative amplitudes

```math
 v_j(y)=\sqrt{w_y}\,z^{|j-y|/2},\qquad
 w_0=w_K=\frac1{1+z},\qquad w_y=s\quad(0<y<K).
```

These vectors have unit norm. The squared amplitudes are those of a two-sided geometric distribution clamped to the finite interval. For adjacent vectors the overlap is $2\sqrt z/(1+z)=\sqrt{1-s^2}$. To verify it, split the sum at the two adjacent indices and sum the two geometric tails, each contributing $\sqrt z/(1+z)$. For $s=1$ take the basis vectors.

Start with $v_0$. At chunk $a=1,\ldots,K$, a calibrated unitary sends $v_{a-1},v_a$ to the probe and its active image respectively, after a harmless phase choice. Such a unitary exists on a sufficiently large joint space by equality of the two Gram matrices. Apply the unknown operation and undo the calibration. An idle chunk leaves every state unchanged. An active chunk takes $v_{a-1}$ to $v_a$ up to phase. The hidden initial run of active chunks therefore leaves $v_j$ at the end. A basis measurement succeeds with probability $(1+s)/2$ at each endpoint and $s$ on each interior index. Its average is exactly $(1+Ks)/(K+1)$. Use four independent copies. This construction consumes an input schedule, stage-specific controls and probe space. It demonstrates sharpness of the test bound in the generous model.

[Exact rational checks](prefix.py) use the weighted basis with amplitudes $(\sqrt z)^{|j-y|}$ and weights $w_y$. They implement the active rotation on each consecutive pair and the identity on its orthogonal complement. This representative oracle has two opposite eigenphases and otherwise unit eigenvalues. All stages are conjugations of the same active gate on a padded space. The numerical examples check the target construction. The physical distance and product arguments above are written proofs.

## 4. The cost at the R560 scale

Suppose $\delta_i\le C\epsilon$ for a fixed $C$, $R$ of order $1/\epsilon$ and $h=2r+1=o(1/\epsilon)$. Then $1/(K+1)<4h/R$, so

```math
 p_*(R,r)\le (4h/R+C h\epsilon)^4.
```

Conversely, guessing uniformly in the radius $R+r$ integer ball succeeds for every destination with probability $B(r)/B(R+r)$. The ball sits inside the coordinate cube of radius $R+r$ and contains the cube of radius $\lfloor(R+r)/4\rfloor$. In particular $B(a)$ is of order $(1+a)^4$. Thus in this scaling regime

```math
 p_*(R,r)=\Theta\!\left(\left(\frac{1+r}{R}\right)^4\right).
```

For $r=0$ the optimal guarantee is of order $R^{-4}$. The same conclusion holds up to constants for any smaller diverging horizon with $R\epsilon$ bounded and $r=o(R)$. When the generators are random as in R560, the rescaled angles are tight, so the upper bound has the stated order **in probability** over calibrations. No moment estimate is implied for the calibration average.

This power four comes from choosing five doors. The argument gives power $D-1$ with $D\ge3$ doors. It does not select a spacetime dimension. The guarantee concerns all possible paths. It does not prohibit a coarse expectation value tracking a move, successful decoding of a small promised codebook, or a nonconstant route-independent response.

## 5. An explicit resource that changes the answer

If the same unknown move can be queried $n$ times before the next one, replace $h\delta_i$ by $nh\delta_i$. For exact noiseless localization the adjacent alternatives already require $n\delta_i\ge\pi/2$ for every $i$ with a nonscalar difference. An exactly scalar difference between two distinct moves prevents exact recovery for any number of such queries.

There is also a simple sufficient construction under this stronger access rule. Combine all identical zero-tally moves into one channel. For each unordered pair of distinct candidate move channels with relative half-width $\delta_{ab}>0$, allocate $\lceil\pi/(2\delta_{ab})\rceil$ queries to the perfect binary test of section 3. On the true input every pair test involving the truth identifies it with certainty. No rival can win every test, so the winning move is unambiguous. Apply the corresponding signed update to a register with $B(R)$ states. A partial translation on the reachable subset at each step is injective and can be extended to a permutation on the register. Measurement, preparation, timekeeping and discarded workspace remain charged resources.

For fixed five-door generators whose different signed moves have different traceless first-order generators, all the nonzero pair widths are of order $\epsilon$. The finite sum of these query costs is of order $1/\epsilon$, matching the necessity in power. This sufficient strategy presupposes stationary repeatable access to the same move and calibrated interventions. The original traveler crossing a door once has no such entitlement.

## 6. Verification and limits

Run python -B prefix.py using the standard library. [Output](prefix.txt) includes exact ball counts for lengths 2 through 6 and four-block success. A closed count used in the script is $B(a)=\sum_{k=0}^4\binom4k^2\binom{a+4-k}4$. One derivation groups five-component zero-sum vectors by the number $u$ of strictly positive entries and $v$ of strictly negative entries. For total positive sum $n>0$ the count for a pair of support sizes is $5!\binom{n-1}{u-1}\binom{n-1}{v-1}/(u!v!(5-u-v)!)$. Sum over $u,v\ge1$ with $u+v\le5$, then take the cumulative sum starting with the zero vector. The closed expression follows by comparing first differences, cubic polynomials agreeing at $n=1,2,3,4$.

Compile [Prefix.lean](Prefix.lean) under the existing Mathlib environment with Lean 4.37.0-rc2 and -DwarningAsError=true. The four checked declarations formalize the telescoping bound, its average, a scalar readout budget and the endpoint arithmetic. The quantum operations, exact geometric vectors, asymptotic statement and applicability to the microscopic model remain written arguments. This result addresses a defined information channel. It gives no conclusion about human perception, the existence of physical spacetime or the fundamental theory.
