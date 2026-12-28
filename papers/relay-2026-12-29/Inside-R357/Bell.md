# Can a clock discover its own mistakes?

**Daniel John Murray · Bounded Observer · R357 · 29 December 2026**

[Illustrated paper](Bell.pdf) · [Guide](README.md) · [Full derivations](Ticks.md) · [Reproduction](Checks.md)

## 1. Four chances to ask what moved

Imagine a clock that sometimes counts two steps as one. The signal you are studying also changes at every step. You do not know how fast either one moves. How can you tell which one made the mistake?

Start a signal at home and wait for the bell. Ask whether it came back. Repeat after two bells, then three. Finally try two bells with a sign reversal at home between them. No reading of elapsed time is needed. Each question must be repeated to estimate a probability.

**The first three answers can identify an unknown clock error in a particular model.** They can also be exactly imitated by a larger system with a regular clock. The fourth answer rules out that imitation, even if we give its designer unlimited extra sites while keeping the launch and detector fixed.

This tests regular motion with a pure launch and one exact return direction. It leaves open other causes of lost coherence.

The qualification matters. Change what counts as a return and just one additional bit can reproduce all four answers. This paper follows the consequences of that distinction.

## 2. One turn and two turns

Assume each bell independently follows one microscopic step with probability $1-q$ or two with probability $q$. The step is a fixed unitary $U$. An eigenmode of its action on density matrices has phase $z$, with $|z|=1$. The average multiplier is

$$
w=(1-q)z+qz^2 .
$$

Both the turn and the reduction in magnitude carry information. A single nonconstant $w$ fixes both $q$ and $z$ if $0\le q\le1/3$. For $q>0$, set $\mu=|w|^2$. The measured ratio satisfies

$$
\frac{2(1-\Re w)}{1-\mu}
=\frac{1+3q}{q(1-q)}-\frac{1-\mu}{q(1-q)^2}.
$$

For fixed $\mu\ge1/9$ the right side decreases strictly through the allowed interval. The phase is the direction of $w+q$, with the special value $z=-1$ when the sum vanishes. A nonconstant response of unit magnitude indicates $q=0$.

**One third is sharp for this universal guarantee.** The same average motion can arise from a double-step chance of 0.30 or 0.375 and two different microscopic frequencies. Two distinct observed magnitudes below one can identify the probability beyond this boundary, though a phase ambiguity can remain.

In a finite system the ordinary returns are a finite sum of powers of these multipliers. Taking first differences removes the constant term. The remaining powers can be identified from a sufficiently long exact sequence as shown in the calibration proof.

## 3. Three answers, with a promise

Suppose the launch overlaps exactly two eigenphases of $U$. Write $h=2p(1-p)$ for their unknown weights $p,1-p$, and put $w=a+it$ for the averaged relative phase. In separate trials the chance of return after $k$ bells is

$$
s_k=1-h(1-\Re w^k).
$$

Use the loss $\ell_k=1-s_k$ and form $R=\ell_2/\ell_1$ and $S=\ell_3/\ell_1$. The two equations are

$$
R=1+a+t^2/(1-a),\qquad S=1+(3R-2)a-2a^2 .
$$

There is exactly one admissible root for $a$ in ideal data. It must be below one and at most $R-1$. On that range the quadratic is strictly increasing. This fixes $t^2$ and $h$, hence the mixing probability $q$, the unordered weights and the gap phase up to conjugation.

For the example below, $q=1/4$, the weights are equal and the microscopic gap has cosine $-4/5$. A regular clock with a different gap and different weights matches the first two answers. Its third answer is far larger. Allow a third energy level and a regular system can match all three exactly.

The green bars show the fluctuating clock. The red bars use an entirely regular two-level model with gap cosine $-319/425$ and $h=867/1984$. This is a second possible explanation of the first two answers.

## 4. What a sign reversal tells us

Try any fixed unitary step, even on an infinite space. Launch a unit vector $v$. Count a return only on that same ray and let the sign switch act on precisely that ray. Write $p_j$ for the three ordinary returns and $e$ for the switched two-step return. Set

$$
L=1-p_1,\qquad \delta=L^2+p_1^2-(p_2+e)/2,
$$

$$
D=L(1-p_3)-(p_1-p_2)^2 .
$$

**Every such fixed step satisfies $0\le D\le4\delta$.** Project the first and last of the four consecutive state vectors off the middle two. Their remaining squared lengths are both $\delta/L$ for $L>0$. Their inner product cannot exceed this in magnitude. The resulting disk of possible third amplitudes gives the bound. If $L=0$ every answer is one.

The clock mixture in our example instead gives $\delta=0$ and $D=0.265629375$. A regular three-level system fitted to the first three readings gives a switched probability near 0.10010. No regular model of this form can reach 0.66250 while keeping all the other answers fixed.

The full disk test also solves the converse. Any acceptable four probabilities can be realized in at most four dimensions. The companion proof constructs that motion and tells us how many directions it actually needs.

## 5. The smallest change in what counts as home

Suppose returning to the same site counts even if a clock bit has changed. The detector now accepts two independent directions. The sign switch acts on both. This is physically different from adding more sites outside a single return direction.

**One hidden bit suffices to copy the four answers.** At each tick toggle that bit. On its first value use a two-state motion $A$, on its other value use $B$. Choose the two stay probabilities equal to $p_1$. Set one phase in $B$ to obtain the two-step answer. The echo follows automatically. A remaining phase in $A$ gives the required third answer. The joint operation is a single four-dimensional unitary.

Test this explanation with a third step after the echo. Then try a sign between both pairs of steps. The target gives 0.413875 for each new question. These two answers, taken with the previous four, cannot come from any sequence of predetermined two-state unitaries in this example. The proof would require three vectors in a plane with a strictly positive Gram determinant.

The calculation excludes that schedule. A machine keeping a more detailed record of its history remains possible.

## 6. What could be checked in a laboratory?

The four-setting test uses counts of returns after one, two and three bells and after the switched second bell. In that order call the counts $A,B,C,E$. For the ideal design use 4,000, 1,200, 800 and 2,000 launches respectively. Reject the fixed unitary with the specified rank-one detector if

```math
\begin{aligned}
3(A-1840)^2 &+10(B-984)^2+15(C-216)^2\\
&+6(E-1720)^2\le4\,800\,000 .
\end{aligned}
```

The score defines a region that contains the proposed target and misses every fixed probability table permitted by the bound on page four. Its centre was chosen for separation. It differs from the target itself.

Under stable ideal probabilities the worst-case false rejection bound is 0.8711 percent. The power at the chosen target is at least 99.0227 percent. The separate design allowing conditional deviations up to 0.005 uses three times as many trials. The six-setting test allows a changing schedule and has its own rule.

**Choose one design in advance.** Readout losses, drift and leakage of the planned intervention can change these guarantees. There are no measured counts in this report.

## 7. How much of yesterday must the clock keep?

A finite reversible apparatus can produce apparently fresh timing choices. The cost depends on what the observer can do between bells.

If the observer can remove every answer, supply a fresh input and retain arbitrary references, exact independent choices through $m$ calls need $2^m$ hidden dimensions from a pure launch. This holds when the unitary is nonscalar and both durations occur. One can supply a timing qubit per call. For necessity, repeated pure probes can give a retained state of rank $2^m$. A pure closed simulator can leave that many directions only if its hidden space is at least as large.

For a restricted swap experiment, 420 hidden states reproduce every allowed sign instruction through 20 steps. That costs far less than the 1,048,576 dimensions required to promise fresh independent responses to arbitrary interventions.

With a nonzero tolerated error some histories can be represented more economically. The quality of the physical distinction between one step and two now matters. A supplied mixed initial memory also changes the accounting. Reusing a bit does not generally restore a clean register.

## 8. Building the clock into the experiment

The preceding study inferred a network from one return detector using a source of exponential waits. A finite companion construction now runs a related three-site experiment with a 24-state internal clock and ten timing flags. One fixed reversible operation advances the clock and executes the appropriate controlled motion. Orthogonal records of the timing alternatives remain in the apparatus.

The experiment predicts a seven by seven table with rank seven. A six-state classical register at the handoff cannot supply that table if no other information crosses. A proposed batch of 7,056 independent trials has calculated error bounds below two percent for the specified alternatives. This test uses a different statistic and different delays from the preceding study.

**What changed?** Timing can be inferred under a stated model. Hidden records can also make timing look unreliable. Putting the clock back inside the apparatus tells us why both explanations are possible and what an observer would have to change to distinguish them.

The supply of blank registers, gate operations and reset mechanism still require a physical account. No universal dynamics or subjective experience follows from these finite constructions.
