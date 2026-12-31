# How much of a record can one more comparison reveal?

**Daniel John Murray · Bounded Observer R515 · 31 December 2026 · Research draft**

[Guide](README.md) · [Finite classical memory](Letters.md) · [How long two models agree](Horizon.md) · [Formal scope](Kernels.md)

## 1. Starting at the apparatus

Give the device two independently made records. It reports a sign and returns one record. A recipe names an initial preparation or the survivor obtained by a finite history, possibly conditioned on the signs. Include independent randomized mixtures. A history of probability zero needs no conditional recipe.

We assume stable probabilities, fresh independent repetitions of a recipe, and compositional reuse. In particular, two independently prepared subtrees join by the same rule, with no other communication, trial memory or access to a hidden preparation label outside the supplied records. Randomizing input order symmetrizes this rule. These are physical assumptions. We supply an order of joining records, without assigning a time interval, spatial distance or geometric shape.

Take formal finite real sums of recipe names. This is bookkeeping for expectation values. A negative coefficient need never be prepared. The weight $t$ of a name is one. On a pair of names, $F_s$ returns the name of the corresponding conditioned survivor multiplied by the probability of sign $s$. Use zero for an impossible return. Extend bilinearly, set $N=F_++F_-$, $J=F_+-F_-$, and write
$$
G(x,y)=tJ(x,y).
$$
Actual mixtures can be represented by the corresponding positive sums because the source choices are independent and hidden. No state dimension has been assigned. Different names can still have the same experimental meaning.

## 2. A test for all future uses

Require the following two equalities for independent normalized inputs including the mixtures and returned preparations.

* **Grouping.** The mean product of two signs in a comparison of three records is the same in both orders. Thus $G(J(x,y),z)=G(x,J(y,z))$.
* **Reuse.** Ignore the first sign and compare the survivor with a fresh copy of the first source. Its sign mean equals the control that retains one of the two inputs at random. Thus $2G(N(x,y),x)=G(x,x)+G(y,x)$. Either label can be repeated.

**Theorem 1.** A difference $u$ of weighted preparations makes zero difference to every finite experiment with that input used once if and only if
$$
t(u)=0,\qquad G(u,z)=0\quad\text{for all available probes }z.
$$
This holds without finite rank, self-positivity, a norm or a bound on history length. For independently repeated normalized inputs, replacement one slot at a time gives the same conclusion. A correlated second copy is outside this statement.

**Proof.** Put $B(x,y)=2N(x,y)-t(y)x-t(x)y$ and $T(x,y,z)=G(B(x,y),z)$. Reuse gives $T(x,y,x)=0$ by homogeneity. Applying this with $x+z$ and subtracting the diagonal terms makes $T$ antisymmetric in its first and third slots. Symmetry in the first two then makes it zero by composing these interchanges. The argument extends to all signed sums by trilinearity.

Let $K$ be the common kernel in the display. For $u\in K$, grouping gives $J(u,y)\in K$. The weight equation $tN(u,y)=t(u)t(y)$ and $T=0$ give $N(u,y)\in K$. Thus each branch preserves $K$. In a fixed transcript follow the path of the chosen input to the root. At each step the other subtree supplies a weighted preparation. Induction shows zero probability difference at the end. This works separately for every path of an adaptive protocol. Summation covers discarded signs and classical choices. Conversely an empty continuation and a single plus comparison recover the two requirements. See [Raw.sameFutures](Inside.lean).

One comparison here means one *additional* comparison against any reproducible probe. Constructing that probe can be arbitrarily expensive. In particular this does not contradict the [long histories](Horizon.md) example.

## 3. When does the whole model become finite?

Let $d$ be the rank of the table $G$ indexed by all reachable preparations, defined by the supremum of finite submatrix ranks. Consider the span of the profiles
$$
x\longmapsto (t(x),G(x,\cdot)).
$$
Theorem 1 identifies its kernel precisely, so this is the minimal linear space of future distinctions. Every linear realization predicts all these quantities and must have at least this dimension. The product rules descend by invariance of the kernel. The ignored return there is the arithmetic return, since $B(x,y)\in K$.

If $d$ is finite, the history space has dimension $d$ or $d+1$. This uses no positivity of the comparison form. Equivalently there is a finite list of probes such that agreement on those columns determines the full normalized first-sign row, allowing one extra weight coordinate. Indeed the forward implication is a choice of basis columns. Conversely any two mixtures agreeing on that list agree everywhere, so a signed relation vanishing on the list and weight vanishes on all columns by separating its positive and negative parts.

**Theorem 2.** Suppose also that for all normalized recipes and their independent mixtures
$$
G(x,x)\ge c>0,\qquad 2G(x,y)\le G(x,x)+G(y,y)
$$
for one common constant $c$. If $d$ is finite, then the history dimension is exactly $d$. The normalized preparations have a compact completion there. R514's Jordan product, positive definite comparison geometry and unique neutral reference follow on this completion.

**Proof.** Choose finitely many evaluation coordinates plus weight separating the profile space. All normalized profiles have weight one and sign means in $[-1,1]$, so their closed convex hull is compact. The cone on this base is closed, generating, and has strictly positive weight away from zero. Branch positivity passes to the closure by continuity, as do grouping, reuse, the two inequalities and the uniform lower bound. Any weight-zero subspace preserved by the signed product is invisible against every record, hence zero by the profile definition. This proves all hypotheses of the R514 theorem **Inside514.Device.recordLaw**, using any auxiliary finite-dimensional norm. Its positive definiteness makes the map into $G$-rows alone injective. Thus the weight coordinate adds no dimension. The reference is a limit of admissible mixtures, with no bound on preparation cost.

This replaces a possible premise about a finite physical carrier with an exact rank condition on observable data. Establishing an upper bound on that rank is still a physical task. A finite sample can supply lower bounds. A small number of named preparations or responses gives no universal upper bound.

## 4. Two limits that matter

**Strict positivity at each finite step can be insufficient.** On two labels use $J((a,b),(c,d))=(ac,0)$ and arithmetic return. All basis branches are positive. Start with $(1/2,1/2)$. Every finite normalized return has a bright fraction $`0<s<1`$ because on inputs $s,r$ the bright component before normalization is proportional to $(s+r)/2\pm sr>0$ and the dark component to $(2-s-r)/2>0$. Its self-mean is $s^2$. Following the minus branch on independently repeated identical inputs sends $s$ to $s/(1+s)$, approaching zero. The first-sign rank is one, the history dimension two. [Calculation](experiment.py).

**Uniform positivity still allows infinite rank.** The [one-source construction](Horizon.md) has self-mean at least one quarter and every stated test, yet no finite profile space.

## Context

Minimal rank representations for general tree series are established mathematics. See [Marušić and Worrell, Theorem 3 and references](https://www.jmlr.org/papers/volume16/marusic15a/marusic15a.pdf). The specific reduction here is from all continuations to the weight and *one additional sign against a prepared probe*, using grouping and reuse. The origin of the device, the supply of stable independent preparations, and the applicability of the laws to nature remain open.
