# Can the clock come back untouched after every pass?

**Daniel John Murray · R537 · Proof with a direct formal implication of the One Law**  
[Lean](Reuse.lean) · [Axioms](Reuse-log.txt) · [Finite comparison](Clock.md)

An observer wants to check many records against the same physical reference. Even if the clock can be sacrificed after a failure, returning it perfectly on every pass can make the test blind. This is a requirement on the post-measurement state, stronger than a condition on the statistics of successful tests.

## 1. Exact classification for a pure reference

Take possible reference vectors $r_i$ and corresponding target vectors $y_i$, all unit. They need not be orthogonal. The input may combine any reference with any submitted data. Connect $i$ to $j$ when $\langle r_i,r_j\rangle\ne0$ and use paths of finite length to define components. For each component $C$ let $R_C$ be the closed span of its reference vectors and $Y_C$ the closed span of the corresponding target vectors.

Assume that a single instrument always accepts $r_i\otimes y_i$, and that whenever it accepts, it returns the supplied pure reference exactly. For the necessity proof it suffices to require this on every pair $r_i\otimes y_j$ with nonzero success chance. The instrument may have additional hidden outputs. There is no constraint on failure.

**The smallest possible acceptance effect is**

$$
                         \sum_C P_{R_C}\otimes P_{Y_C}.
$$

To prove necessity, fix one proposed target $y$ and dilate the instrument to an isometry with two orthogonal flags. For each possible reference the output on this target has form

$$
 r_i\otimes a_i\ \oplus\ b_i .
$$

The accepted vector must factor because its reference marginal is pure. A zero accepted branch means $a_i=0$. Taking inner products yields

```math
 \|a_i\|^2+\|b_i\|^2=1,\qquad
 c_{ij}=c_{ij}\langle a_i,a_j\rangle+\langle b_i,b_j\rangle,\qquad
 c_{ij}=\langle r_i,r_j\rangle .
```

If $i$ passes with certainty then $b_i=0$. For every neighbour $j$ the second equality forces $\langle a_i,a_j\rangle=1$. Since both norms are at most one this implies $a_i=a_j$ and $j$ passes with certainty. Iterate. Apply the argument to each tested $y_j$ as the fixed target. A positive contraction accepting every such product is the identity on their closed span. Different reference components are orthogonal, so the span projection has the stated form. Measuring this projection attains the bound, preserving each permitted reference on the pass branch. A translation action permuting the pairs makes the projection invariant.

In a continuous orbit of a pure finite clock, neighbouring times always have nonzero overlap by continuity. A compact interval is traversed by finitely many such steps. Thus a perfectly reusable pass test accepts the **whole target orbit** against any clock reading. Already the three equatorial phases of a two-level clock are connected. Under the weaker promise that the reference comes back only on genuinely aligned inputs, the projection in [Clock](Clock.md) works and can reject misalignment.

## 2. The One Law link

Use the [project law](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) on complex return weights $W$ for a monoid of journeys with echo. Take named journeys $a_i,b_i$ representing the residual accepted part and the failed part for the fixed proposed target. The extra calibration needed is exactly the two displayed identities with the inner products replaced by $`W(a_j a_i^*)`$ and $`W(b_j b_i^*)`$, using real parts for the masses. Nonzero overlap paths are supplied as data.

The law reconstructs finite matrices $Q$ with $`W(x)=\mathrm{tr}\, Q(x)`$. Vectorizing them gives $`\langle Q(x),Q(y)\rangle_{\rm HS}=W(yx^*)`$. [Reuse.lean](Reuse.lean) derives the vanishing failure cross term, the unit norm conclusion and propagation along any finite path directly under this calibration. It does not assume a dimension or a spatial coordinate. The law alone does not provide the split or prove that the reference was isolated. The physical interpretation of the split and the minimal effect on the entire product space are separate paper steps.

## 3. Mixed states and a robustness test

The obstruction to passing along a path extends to mixed references without assuming that correlations with a hidden purification are preserved. Fix the same proposed data and let $\Phi$ be the accepted operation on the reference, discarding everything else. If the reference returns exactly on a pass then $\Phi(\rho_i)=p_i\rho_i$. If $p_i=1$ and $p_j<1$, repeating this map $m$ times yields a difference $1-p_j^m$ in the chance of all passes. This cannot exceed $`\tfrac12\|\rho_i-\rho_j\|_1`$ for any $m$, forcing orthogonal supports in the limit. The iterations are a proof about the fixed map. The theorem does not presume that the actual world provides fresh registers. It requires the same map for each reference. A hidden input correlated with the reference could violate this premise.

For approximate return let $`\tfrac12\|\Phi(\rho_i)-p_i\rho_i\|_1\le p_i\epsilon_i`$, where the error is conditioned on success. Trace nonincrease on positive inputs gives trace-norm contraction on Hermitian differences by splitting into positive and negative parts. Telescoping the powers, or inserting the single-step deviation at each possible stage, gives

```math
 |p_i^m-p_j^m|\le
 \tfrac12\|\rho_i-\rho_j\|_1+
 \sum_{s=1}^m (p_i^s\epsilon_i+p_j^s\epsilon_j).
```

Indeed each inserted deviation is traceless immediately after insertion, so its effect on any eventual success probability is at most half its trace norm. This bound requires the same fixed submitted target for both inputs.

There is also a single-use sharp pair bound. For pure references with overlap magnitude $c$ let the first pass certainly and return exactly. On the second input let the pass probability be $p$ and let the returned reference conditional on passing have squared fidelity $1-e$ with its original state. Taking the overlap of the two accepted outputs and splitting the first reference along the second and its orthogonal complement gives

$$
 c\le\sqrt p\big(c\sqrt{1-e}+\sqrt{1-c^2}\sqrt e\big).
$$

In particular, $p\ge c^2$ irrespective of reference return. On the branch $0\le e\le 1-c^2$ equality is attainable for the two fixed inputs. Tilt the second accepted reference through angle $\arcsin\sqrt e$ toward the first, use the same remaining accepted vector, and set $p$ to give the original overlap. Fill the second failure branch to unit norm. The input and output Gram matrices coincide. Attainment on this one pair need not be simultaneous for an entire orbit or compatible with an additional energy constraint.

This argument concerns an instrument allowed to disturb the reference on failure. For context compare [degradation of quantum references](https://arxiv.org/abs/quant-ph/0602069), [Marvian and Spekkens on approximate broadcasting](https://arxiv.org/abs/1812.08766) and [Lostaglio and Müller](https://arxiv.org/abs/1812.08214). No priority claim is made.
