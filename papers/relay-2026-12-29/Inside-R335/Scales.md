# A single calibration has a stricter limit

**R335 · Main theorem** · [Guide](README.md) · [Two settings](Cycle.md) · [Tree lemma](Blocks.lean) · [Classical bound](Local.lean) · [Checks](blocks.py)

Three instruments are manufactured together. Each has a dial. A site sees the number on its own dial. It does not learn which two ranges the experimenter hopes to compare. Can an entangled source make these instruments obey one law of rankings over their entire range?

## 1. Statement

For positive settings $a,b,c$ the target assigns the middle label at the first site probability

$$
p_I(a;b,c)=\frac1\pi\arccos
\frac{a^2+I[a(b+c)-bc]}{\sqrt{(a^2+b^2+2Iab)(a^2+c^2+2Iac)}},\qquad 0\le I\le1.
$$

Use cyclic permutations for the others. These are the triangle angles divided by $\pi$ for squared sides $a^2+b^2+2Iab$ and cyclic variants. They sum to one. For full ranks each of the two orders with a given middle takes half its probability. These targets are hypotheses.

A source distributes a quantum state to three sites before the settings. Each site can use any measurement with a real output depending on its own setting. The recorder merely compares the three outputs. Allow an arbitrary shared seed independent of all settings. It may select the state and the entire apparatus. We use ordinary spatial tensor products of separable Hilbert spaces, density operators and local positive operator-valued measures (POVMs). Randomized choices must be measurable. The same rules apply at all settings.

**Theorem.** Such a source and three response rules reproduce every positive triple exactly if and only if $I\le1/2$. Necessity already holds for the strict-middle probabilities. Sufficiency gives the full ranks. If their absolute error is at most $e$ uniformly over all triples and labels, then

$$
2e\ \ge\ \frac{\arccos(-I)}{\pi}-\frac23 .
$$

Optimality of the error is open. The argument also characterizes uniform approximability to arbitrary accuracy by finite classical registers. No smooth dependence on the dial or bound on the real outputs is imposed.

## 2. The easy direction

Take three unit vectors $u_i$ with mutual dot products $-I$. Their Gram matrix has eigenvalues $1+I,1+I,1-2I$, so this works through $I=1/2$. Share a uniform direction $g$ on the unit sphere in three dimensions. Site $i$ returns $a_i(u_i\cdot g)$.

The first site is middle if the projections of $a u_1-b u_2$ and $a u_1-c u_3$ have opposite signs. By rotational symmetry the chance is the angle between the vectors divided by $\pi$. Its cosine is the expression above. Reversing $g$ exchanges polarities. Ties have probability zero. This is the direction-only version of R334's Gaussian construction.

For a finite register partition the sphere into finitely many measurable cells of diameter at most $\epsilon$ and replace $g$ by one representative in its cell. Each comparison can change only within a belt $|n\cdot g|\le\epsilon$ for a unit difference direction $n$. This has probability at most $\epsilon$ by uniformity of one coordinate on the sphere. All three comparisons are preserved except on mass at most $3\epsilon$, uniformly in the settings. This approximates the entire rank distribution, counting ties separately.

## 3. Two widely separated ranges

For $T>1$ take an ordered list of $2^h$ settings $T^j$, starting at $j=0$, for a positive integer $h$. Consider any internal node of its equal binary subdivision. Call its lower half S and upper half L. Draw each site's numerical setting uniformly in its designated half, independently across sites and independently of the source. The apparatus sees only its own numerical setting.

Let $Z$ be the mean over three positions of the probability that the lone S is strictly middle. Let $V$ be the analogous quantity for a lone L. Write $\delta=1/T$ and $\alpha=\arccos(-I)/\pi$. Every split gives these target bounds, **even when the two settings in the same half differ greatly**.

$$
Z\ge A_T=\frac{\arccos(\min(1,-I+4\delta+2\delta^2))}{\pi},
\qquad
V\le B_T=\frac{\arccos((1-\delta)/(1+\delta))}{\pi}.
$$

Indeed, when $a$ is small put $x=a/b,y=a/c$. Both are at most $\delta$. The cosine is $[xy+I(x+y-1)]/D$, with $1\le D\le(1+\delta)^2$. Adding $I$ gives a numerator at most $4\delta+2\delta^2$ over $D$. For large $a$ take $x=b/a,y=c/a$. The cosine is $[1+I(x+y-xy)]/D$ with the same bounds on $D$ and numerator at least $1-\delta^2$. Thus $A_T\to\alpha$ and $B_T\to0$.

In a classical shared-seed experiment $Z-V\le2/3$. Fix all random choices, including a possible numerical setting for each half at each site. If any lone S misses the middle, at most two net hits are possible. Otherwise the three L readings have a strict order. The S replacements for the outer L readings must straddle the central L reading. Hence at least one lone L hits the middle too. This proves the bound with ties allowed. See [the inherited Lean proof](Local.lean).

## 4. The finite quantum inequality

Fix local quantum dimensions at most $d$, padding smaller spaces if needed. Choose integer $K\ge2$, $m=2K-1$ and $0<\eta\le1$. Set

$$
M=(1+\lceil 4dm/\eta\rceil)^{2d^2m}.
$$

For **at least one** binary split, the isolated quantum apparatus satisfies

$$
Z-V\le\frac23+\frac{12d}K+3\eta+\sqrt{M/h}. \tag{1}
$$

This is a finite resource bound. The number of scales can be enormous.

### A. Compress the measurement

Fix one setting, one site and the common seed. The normalized trace of its POVM is a probability measure on the real line. Take the $K-1$ quantiles at $j/K$ as cut points, keeping each distinct cut point as a singleton. The intervening open intervals, including tails, each have trace probability at most $1/K$. Repeated quantiles cause no problem. Replace the numbers in each interval by one representative inside it and keep the singletons unchanged. Pad the ordered list of effects to length $m$ with zeros.

For any fixed pair of other reports, rounding here can affect their comparisons only in at most two nonsingleton intervals, those containing the other reports. The sum of their effects is bounded by $(2d/K)\mathbf 1$ because each positive effect is bounded by its trace times identity. Integrating against the other two sites' measurements gives the same probability bound even with entanglement. Rounding the three sites successively costs at most $6d/K$ per context and $12d/K$ in $Z-V$. This also controls creation and destruction of ties.

### B. Classify effects while leaving score values free

Group the real and imaginary parts of every entry of the ordered effects into bins of width $\eta/(2dm)$ on $[-1,1]$. Call this list of bins a class. There are at most $M$ classes. Two measurements in one class have sum of operator norm differences at most $\eta$, by the entrywise bound and the Frobenius norm. The binned matrices never have to serve as physical effects.

Replacing one measurement by another in its class and **keeping the score assigned to each label for that setting** changes any event probability by at most $\eta$. For each local label the event selects a remote effect between zero and identity. Sum the resulting bounds in operator norm. Arbitrarily large changes in score values between settings are allowed.

### C. Find two halves with matching measurement distributions

At each setting concatenate the three unit coordinate vectors indicating its three sites' classes. Regard this vector as a function of the shared seed in the real Hilbert space of square-integrable vectors of length $3M$. Its squared norm is three. The vector at a node is the average over its settings. For children $U,D$ the parent is $(U+D)/2$ and

```math
\frac{\|U\|^2+\|D\|^2}2-\left\|\frac{U+D}2\right\|^2=\frac{\|U-D\|^2}4 .
```

At some split $`\|U-D\|^2\le12/h`$. Otherwise a path choosing the larger squared norm at every step gains more than $3/h$ at each of $h$ steps, impossible at a leaf. The chosen split is common to the entire population of seeds. For each seed each site's two class histograms are probability vectors. By Cauchy–Schwarz the sum of their three total variation distances, averaged over the seed, is at most

```math
\frac12\sqrt{3M}\,\|U-D\|\le3\sqrt{M/h}.
```

### D. Couple the two possible dials

Conditionally on the seed, pair the two histograms at each site by matching the minimum mass of each class and coupling the remainders arbitrarily. Within each selected class draw the actual scale uniformly among its members in the specified half. Do this independently across sites given the seed. It produces, before any S or L choice, two potential scales per site. Whichever half is chosen, the three selected scales have exactly the desired independent uniform law, also conditional on the seed.

Except with probability at most $3\sqrt{M/h}$ all three sites have matching classes. On a match replace each L measurement by the site's S measurement, retaining the L assignment of scores. Averaged over the contexts in $Z$ there are two replacements and in $V$ there is one. The cost for $Z-V$ is at most $3\eta$. Now there is just one measurement per site. Its three labels have an ordinary joint distribution that can be sampled once before the S or L choices. The two score maps at each site therefore give an ordinary six-number assignment. The classical bound applies. No joint measurement of incompatible quantum observables was assumed.

On a mismatch use only $Z-V\le1$. The extra allowance over $2/3$ is one third of the mismatch probability. Adding the rounding errors proves (1).

## 5. Finish the proof and locate its limits

For uniform error $e$, every split has $Z-V\ge A_T-B_T-2e$. Compare with (1), let $h$ grow at fixed $K,d,\eta,T$, then take $K$ large and $\eta$ small, and finally let $T$ grow. This proves the lower bound in finite dimension.

A fixed density operator on a tensor product can be approximated in trace norm by a state on a product of finite-dimensional subspaces. Indeed truncate its spectral sum, approximate each of the finitely many vectors by finite sums of simple tensors, and normalize. Compress every local POVM to the chosen subspaces. The error for any event is bounded uniformly by the trace norm difference, irrespective of settings. For a measurable shared mixture on fixed separable spaces, project onto increasing finite local basis spans and normalize, using a fixed replacement state for zero mass. The mean trace norm error tends to zero by bounded convergence. This includes arbitrary mixtures of finite dimensions by embedding in countable basis spaces. The finite argument thus passes to the limit.

Publicly announcing the two possible scales can select a different apparatus for each pair. A [Bell-pair construction](BellPair.md) then works for every pair all the way to $I=1/\sqrt2$. Giving the three sites the same hidden random seed in the fixed-apparatus problem has already been allowed.

The proof concerns fixed spatial sources. It leaves open a family whose quantum resources and number of output labels may both grow with each finite list. The proposed [information supplement](Information.md) extends the obstruction when either output counts or conditional pair information stay bounded, even for commuting measurements. The fully unrestricted case remains open. The requirement of independent numerical choices within the ranges is crucial. The proof does not say that equal-pair tests alone on a single apparatus force this stricter threshold.

## 6. What this closes for the programme

The same inequality $I>1/2$ that permits a strictly positive neutral insertion in the [R333 family](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/relay-2026-12-28c/Inside-R333/Intersection.md) precludes one isolated three-site quantum implementation of the entire angular law. The observer's ability to switch scales without telling the other observers now has a mathematical consequence.

The geometry is a premise of that consequence. The theorem does not tell us which geometry occurs in nature. A joint apparatus can trivially sample the ranks from the three inputs. The unresolved physical question is whether dynamics fixed independently of the desired angles produces them and, if so, what actually travels between sites.
