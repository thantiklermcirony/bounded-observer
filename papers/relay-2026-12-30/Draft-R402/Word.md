# How much agreement can be arranged in advance?

**Daniel John Murray · Bounded Observer R402 · 30 December 2026 · Written proof**

[Local intervention](Cause.md) · [Calculation](word.py) · [Report](word.txt)

When two observers agree, a common past could have supplied both answers. Can one test that possibility without trusting a fresh coin? Here is a test on a single record. It allows the whole challenge to have been chosen in advance, even by an adversary. The decisive physical limit is how many distinct situations the receiving apparatus can carry from one reading to the next.

With two persistent memory states and three distinct labels, a classical receiver can make all three matches without contact with probability at most $1/4$. A qubit can reach $8/27$. With enough room both can fake perfect agreement indefinitely on a repeated cycle. These are exact optima under the rules below.

## 1. What must be counted

Use $m\ge1$ slots. Each time Alice records a label $x_i$ and Bob records $y_i$ from the same finite alphabet of size at least $m$. A win requires **all $m$ labels on Alice's record to be distinct and every pair to agree in order**. All slots count. A repeated label or missing entry fails the test. Comparison happens only after the two records are closed.

Bob carries at most $d$ persistent dimensions between slots. If every interaction across the Alice–Bob cut is removed, his local apparatus in every slot implements the same quantum instrument, with effects $E_x\ge0$ and $\sum_x E_x\le I$ on that space. The shortfall allows a failure symbol. Bob can have arbitrarily large identical fresh local workspaces in a fixed independent state. Output and spent workspaces are isolated from later operations. Any variable program, clock phase, correlated future workspace or readable history available to Bob has to be in $d$. Alice may use arbitrary memory. Initial correlations, including entanglement, across the cut are allowed. A fixed choice of apparatus for the whole run can itself be mixed over common causes if these hypotheses hold in each branch.

We first allow no contact. Next we charge each actual slot $`a_i=\int\|J_i(t)\|_{\rm op}\,dt/\hbar`$, where $J_i$ is the difference from a specified product evolution. Local terms may be free but their removal benchmark must obey the same receiver restriction. Local operations and records may be dilated to isometries on fresh inputs with isolated outputs. The charge includes every crossing path, including the controller. A bound on $a_i$ applies to the whole slot operator, even on branches that fail.

## 2. Exact agreement without contact

Put $`w_x=\|E_x\|_{\rm op}`$. Then $0\le w_x\le1$ and $`\sum_x w_x\le\sum_x\mathrm{Tr}\, E_x\le d`$. Suppose first there is no contact. Alice's instrument for her **entire record** commutes with all Bob's operations. Evaluate her record first. Conditional on it Bob starts in some state, possibly steered by Alice's result. Given each preceding correct answer, the next conditional probability of matching label $x_i$ is at most $w_{x_i}$, whatever his current state. For a distinct record this gives
$$
 \Pr(\text{win}\mid x_1,\ldots,x_m)
 \le\prod_{i=1}^m w_{x_i}
 \le \min(1,d/m)^m .
$$
A repeated record contributes zero. Thus the same bound holds unconditionally, with no independence or distribution assumption on Alice's choices. The final term is attained below.

For a classical receiver with $d\le m$ persistent states the sharp no-contact bound is smaller when $d$ does not divide $m$. Write $m=qd+r$, $`0\le r<d`$. Then

```math
 \boxed{\quad P_{\rm classical}^*=q^{-q(d-r)}(q+1)^{-(q+1)r}.\quad}
```

Indeed $w_x$ is now the largest emission probability over the $d$ states. Assign each of the $m$ distinct labels to a maximizing state. For a group containing $k$ labels its product is at most $k^{-k}$ by the arithmetic–geometric mean, with empty product one. Convexity of $k\log k$ gives the displayed balanced group sizes. To attain this, let Alice use a prescribed ordered list of the $m$ labels. Partition it into balanced groups and start Bob in the group of the first label. Emit uniformly within the current group. On emitting label $x$ switch to the group of its successor on the cyclic list. This **same rule on failures** requires no separate position counter. Conditional on each success the state for the next slot is exactly right.

## 3. Exact contact threshold for a sealed list

Suppose Alice's entire classical list is fixed and sealed at launch. It may be public, deterministic, random or correlated with the initial joint state. It cannot be selected or revised in response to Bob's performance. An accessible local copy on Alice's side may control the contact. If $a_i\le a$ throughout, define

```math
 h_a(w)=\sin^2\!\left(\min\{\pi/2,\,a+\arcsin\sqrt w\}\right).
```

The largest possible win probability, maximizing also over the list and preparation, is

```math
 \boxed{\quad P^* = h_a\big(\min(1,d/m)\big)^m .\quad}                 \tag{1}
```

In particular with $`d<m`$ the smallest uniform per-slot allowance for certain agreement is $\arccos\sqrt{d/m}$. This is the price with a cap on **each** slot. An optimization over unequal allocations under a total budget alone is a different question.

Condition on the sealed list and any history up to a given slot. Even if that history involved communication in both directions, the incoming state gives probability at most $w_{x_i}$ for the required Bob answer in the product benchmark. Purify and compare this one slot with and without $J_i$ from the same incoming state. In the interaction picture the unit-vector distance in angle is at most $a_i$. The distance of a unit vector to the subspace of a successful record is $\arccos\sqrt p$ when its probability of success is $p$. The triangle inequality gives $p_i\le h_a(w_{x_i})$ for the actual conditional probability. This is the angle argument of [R365](../Draft-R365/Challenge.md), applied to a memory-dependent chance of imitation.

For $0\le a<\pi/2$ the rising branch of $h_a$ is
$$
 \sin^2 a+w\cos(2a)+\sin(2a)\sqrt{w(1-w)}.
$$
It is concave and nondecreasing up to $w=\cos^2 a$ and then joins the constant one. Larger allowances give the constant one everywhere. Multiply the conditional bounds, apply the arithmetic–geometric mean and concavity, and use $\sum_i w_{x_i}\le d$ for distinct lists. This proves the upper bound.

The same argument tolerates mistakes. Still require a distinct list. For $`p_*=h_a(\min(1,d/m))`$ and $`p_*<\gamma\le1`$, the probability of at least $\gamma m$ matches on such a list is at most

```math
 \exp[-m D(\gamma\Vert p_*)],
 \qquad D(u\Vert v)=u\log(u/v)+(1-u)\log[(1-u)/(1-v)].
```

Indeed given a distinct list, the exponential moment of the number of matches at $\lambda>0$ is at most $\prod_i[1+(e^\lambda-1)h_a(w_{x_i})]$ by conditioning. This is at most $`[1+(e^\lambda-1)p_*]^m`$ by the same averaging. Exponential Markov and minimization over $\lambda$ prove the assertion with endpoint values by limits. No independent trials are needed. This tail bound need not be sharp away from perfect matching.

## 4. One instrument that reaches the bound for every dimension

For $1\le d\le m$ use labels $0,\ldots,m-1$ cyclically, ignoring any surplus. Set $p=d/m$, $\omega=e^{2\pi i/m}$ and
$$
 v_x=d^{-1/2}\sum_{j=0}^{d-1}\omega^{jx}|j\rangle .
$$
These unit vectors are successive powers of a single diagonal unitary applied to $v_0$. Finite Fourier orthogonality gives $\sum_x p|v_x\rangle\langle v_x|=I$. Use the same local isometry each slot,
$$
 W=\sqrt p\sum_x |x\rangle\otimes |v_{x+1}\rangle\langle v_x|.
$$
The first factor is the newly written label, the second is the persistent memory. Its no-contact effect is $E_x=p|v_x\rangle\langle v_x|$. The isometry can be extended to a unitary with a fresh label register. Begin in $v_0$ and let Alice list the labels in order. After emitting any $y$, the memory is $v_{y+1}$. This also holds on a wrong answer. Along the successful path the next memory is always the right one and the probability of the whole path without contact is $p^m$.

For $p<1$ put $f_x=|x\rangle\otimes v_{x+1}$ and $g_x=(Wv_x-\sqrt p f_x)/\sqrt{1-p}$. They are orthogonal unit vectors. Before recording the label, rotate from $g_x$ towards $f_x$ through $\theta=\min(a,\arccos\sqrt p)$ in their real plane, acting as identity on its orthogonal complement. Alice's current label controls this unitary. The generator per unit angle has norm one, also on the full direct sum of control sectors. The amplitude on $f_x$ is now $\sqrt p\cos\theta+\sqrt{1-p}\sin\theta$. All other $f_y$ with $y\ne x$ have different labels. Every possible memory update, including on failure, remains in the same rule $y\mapsto v_{y+1}$ since the span of the $f_y$ is preserved. Thus (1) is attained, without assuming that equal groups fit an integer number of times.

For $d\ge m$ an ordinary $m$-state cyclic counter attains certainty for free. The control list itself can be a finite counter at Alice. A finite queue of identical blanks with a one-way shift can supply the local record slots, provided they never recirculate in the trial. The construction uses a repeated circuit with specified slots and local gates. Taking a logarithm of a complete step does not imply the same interaction price for one constant Hamiltonian.

## 5. When the list itself can change during contact

Now let both parties choose adaptively. The actual dynamics can make Alice adopt Bob's answers, so the inference can only be about contact in **some** direction. Neither party may read back its sealed output registers, although each may retain copies within its allowed memory. Alice can use her local history freely. There is a weaker extensive bound with no assumption that any list was fixed. Define

```math
 \delta_i=2\sin\big(\min(a_i,\pi)/2\big),\qquad
 b_k=\min\{1,(d/k)^{k/2}\}\ (k>0),\qquad b_0=1.
```

Then

```math
 \boxed{\quad
 \sqrt{\Pr(\text{win})}
 \le\sum_{S\subseteq\{1,\ldots,m\}} b_{m-|S|}\prod_{i\in S}\delta_i
 \le\left(\sqrt{d/m}+\sqrt e\,\bar\delta\right)^m ,
 \quad}                                                        \tag{2}
```

where $\bar\delta=m^{-1}\sum_i\delta_i$ and $e$ is Euler's number. In particular a sure win with $`d<m`$ requires
$$
 \sum_i a_i\ge m(1-\sqrt{d/m})/\sqrt e .
$$
Here we used $\delta_i\le a_i$. The general contact bound need not be sharp. The first sum gives the exact no-contact optimum.

**Expand the motion.** Use a unitary dilation with unused outputs isolated and purify the initial state. In this argument local instruments and all conditional controls are fixed physical maps acting on their actual control registers. The slot bound holds for the whole map. Write its isometry as $U_i=U_i^0+\delta_i V_i$ with $U_i^0$ the local product benchmark and $V_i$ a contraction. For any input unit vector, going to the interaction picture bounds the angle between the two output vectors by $\min(a_i,\pi)$ on the real unit sphere. Their chord length is at most $\delta_i$. This proves the operator norm statement. When $\delta_i=0$ put $V_i=0$. The maps have the same memory boundary and output conventions, so the difference cannot add a feedback wire.

Project the product of the $U_i$ onto the winning records. Expand over slots $S$ at which $V_i$ is used. We bound each resulting vector separately **before** applying the triangle inequality. In a single term the contractions, though possibly entangling, have total outcome probability at most one per slot. The record projectors are on isolated registers, so their outcome probabilities can be summed by conditioning sequentially. No interference between different terms is discarded in computing the upper bound.

**Count the untouched slots.** With $k$ untouched slots still to go, condition on any previously successful labels. The squared success norm from a unit state is at most the largest product of $k$ weights $w_x$ on distinct unused labels, with empty product one. Prove this backwards. At a touched slot the total output mass is at most one. A successful pair can only remove a label from the available set. At a maximal consecutive untouched segment, evaluate Alice's complete local segment first, as in section 2. Given this segment, Bob's probability of all the requisite labels is bounded by their product of weights, regardless of the incoming state. A repeated or forbidden label fails immediately. Multiply by the bound on the remaining suffix and sum over Alice's outcomes, whose probabilities sum to at most one. This proves the induction even if a preceding contact changed the whole state.

The product is at most $b_k^2$. Summing the vector norms proves the first part of (2). For $s=|S|$ and $k=m-s>0$, use $k\log(m/k)\le s$ to obtain $b_k\le(\sqrt{d/m})^k e^{s/2}$, also valid at $k=0$. The sum is bounded by $`\prod_i(\sqrt{d/m}+\sqrt e\,\delta_i)`$. The arithmetic–geometric mean finishes the proof.

**Counting partially successful records.** Let $Z$ be the number of distinct labels that occur in matched positions. For $1\le k\le z\le m$ and $\delta_i\le\delta$, one also has
$$
 \Pr(Z\ge z)\le \frac{\binom mk}{\binom zk}
 \left[\sum_{s=0}^k\binom ks \delta^s b_{k-s}\right]^2 .
$$
Indeed score a fixed subset of $k$ slots for distinct matches. Treat all other slots as arbitrary contractions with no score. The same expansion on the scored slots gives the squared bracket. If $Z\ge z$, at least $\binom zk$ such subsets have succeeded. Take expectations. This bound may be capped at one.

## 6. What the observer learns

Suppose there are 32 slots with 32 distinct labels and Bob has at most four persistent dimensions. With no contact the ceiling on perfect agreement is $2^{-96}$. With a sealed list the uniform cap required for certainty is $\arccos(1/\sqrt 8)$ per slot. Those limits include a common past, arbitrary initial entanglement and a list with no intrinsic randomness at all. If a separate slot counter is allowed to select Bob's instrument for free, even a one-state receiver can emit the prearranged list exactly. A clock, an externally changed setting or a forgotten tape connection can therefore be decisive.

The test can exclude a class of prearrangements. It does **not** prove the choices were fresh. A common finite program holding a sufficiently long pair of scripts can generate any finite distribution of observed pairs by choosing both scripts at launch and reading them locally. To infer direction one still needs a certified causal asymmetry such as a local intervention. The apparatus must justify the memory bound, fixed operations and availability of isolated output storage. The test prices interaction across a given cut. It does not identify fundamental partitions or a universal Hamiltonian.

The single-use dimension inequality and tight-frame idea have precedents in [Elron and Eldar, sections IV–V](https://arxiv.org/abs/quant-ph/0601010). Their objective is average retrieval of one encoded symbol. Here one continuing receiver must realize a whole ordered record with a fixed update. [R397](../Draft-R397/Tape.md) used long deterministic schedules to compare preparations. [R365](../Draft-R365/Challenge.md) bounded influence with a calibrated fresh choice. The present task tests diversity and agreement together, retaining the cost of prescheduling Bob's responses. No priority claim is made.

Run the [numerical check](word.py) with Python 3 and NumPy. It inspects the whole cyclic memory update, including incorrect labels, checks the classical grouping, tests steering of the initial state and compares the contraction expansion with explicit two-way motions. These are synthetic checks. No independent experiment is reported.
