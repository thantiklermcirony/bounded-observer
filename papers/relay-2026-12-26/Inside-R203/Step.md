# One laboratory and two yes-or-no tests

**Daniel John Murray · The Bounded Observer · R203 · 26 December 2026**

[Guide](README.md) · [Lean](Step.lean) · [Dependency report](Step-log.txt) · [Physical premises](Clocks.md) · [Geometry](Cone.md)

Must we assume a stable observer can already follow the fastest signal? There is a way to ask a different question near just **one** clock. Do small changes of that clock admit comparisons that preserve two binary facts about displacements? The local question concerns the amount by which the reference clock is changed. The two facts must remain valid on all directions, including arbitrarily short displacements in those directions.

## 1 · State the test without a speed or an angle

Let $C$ be the future propagation cone and $P$ the cone of stable translations as in [Clocks](Clocks.md). There $P\subseteq C$. Choose an interior clock $`e\in\mathrm{int}\,P`$. Write $a\preceq_C b$ if $b-a\in C$. Pick any sufficiently small fixed number $r>0$.

**Comparison hypothesis.** For each $0\preceq_C u\preceq_C r e$, some invertible linear comparison $g$ sends $e$ to $e+u$ and obeys

$$
 \boxed{\quad gP\subseteq P,\qquad g^{-1}C\subseteq C.\quad}
$$

Read the first test forward. A stable displacement must remain stable. Read the second backward. A displacement that passes the propagation test after the change must already have passed it before. These tests refer to the full cones. There is no assumption of equality of spectra, rates, masses, probabilities, cone shapes or quantum states between laboratories. Different changes may use unrelated comparisons.

Linearity can be replaced by a continuous reversible comparison near zero preserving concatenation whenever the small displacements and their sum stay in the comparison neighborhood. It extends by setting $g(x)=n g_{\rm loc}(x/n)$ for sufficiently large positive integers $n$. Subdivision at a common multiple gives independence of $n$. The extension is continuous and additive, hence real linear, and the inverse extends likewise. Cone tests in a neighborhood of zero then extend by positive rescaling. A comparison limited to directions near $e$ alone would **not** give those tests.

## 2 · Small comparisons force the entire cone

The following implication is independent of dimension and quantum theory. It uses a closed stable cone $P$, a convex propagation cone $C$ and an order unit $e\in P$, meaning each $x\in C$ satisfies $x\preceq_C M e$ for some $M>0$. This is automatic when $e$ is interior to $C$. In a finite-dimensional pointed closed cone the order intervals $`[0,r e]_C`$ shrink to zero as $r$ decreases.

Call $v$ reached when $v=g e$ for a comparison obeying the boxed inclusions. The identity reaches $e$. Suppose $v$ has been reached and $0\preceq_C u\preceq_C r v$. Pulling both inequalities back by $g^{-1}$ gives

$$
 0\preceq_C g^{-1}u\preceq_C r e .
$$

The hypothesis at the **original laboratory** supplies $h$ sending $e$ to $e+g^{-1}u$. The product $gh$ is a valid comparison and sends $e$ to $v+u$. If $u\preceq_C re$, then $u\preceq_C r(e+n u)$ for every integer $n\ge0$. Induction therefore reaches every $e+n u$. All are stable. Divide by $n>0$ and take the limit to get $u\in P$. Finally apply this to $u=(r/M)x$ for arbitrary $x\in C$. Thus $C\subseteq P$.

[Step.reachCone](Step.lean) proves this implication including the limit. A normed vector space is used in Lean to express convergence. No inner product or particular norm enters the comparisons. Combining [Step.equal](Step.lean) and the separate quantum argument in [Clocks](Clocks.md) gives $P=C$ and the Lorentz form in four dimensions.

**Converse in this setting.** If $P=C$ under the quantum and locality assumptions of Clocks, [Cone](Cone.md) shows they are Lorentz cones. In such a cone $e$ and $e+u$ are interior. A Lorentz boost followed by positive rescaling maps the former to the latter while preserving the cone. For instance normalize both to unit time length and use the boost in their spanning plane, or the identity for coincident normalized vectors. Thus the comparison hypothesis is an equivalent characterization under those assumptions. It is a substantive relativity condition on two tests. Whether the laws inside a laboratory obey more extensive symmetries remains a separate question.

## 3 · A finite obstruction

Let $p$ be any spectral reading, so $p$ is linear and nonnegative on $P$. At every step one must have

$$
 n(-p(u))\le p(e).
$$

This is [Step.budget](Step.lean). If $p(u)<0$, the first integer strictly above $p(e)/(-p(u))$ suffices to contradict successful repetition. Each step in the proof uses the current pullback of the increment, which can change. This does not say a single device must implement the same boost repeatedly.

For the nested-speed example take clock $e=(1,0)$, fast front $x=(1,2)$ and $r=1/10$. Then $u=x/20$ obeys the smallness test since $re-u=(1,-2)/20$ is on the opposite future boundary. In the slower massive field take the spectral point of momentum $3/4$ and mass one, so $p(t,z)=5t/4-3z/4$. Then $p(e)=5/4$, $p(u)=-1/80$ and the inequality fails at step **101**. The number depends on the witness. Another momentum could reveal failure sooner. It is a bound on a chain of mathematical comparisons, not a count of particle detection events. With per-reading errors $\epsilon_e,\epsilon_u$, rejection requires $n(-\widehat p(u)-\epsilon_u)>\widehat p(e)+\epsilon_e$, assuming exact motion and comparison tests.

## 4 · Why the directions of the two tests matter

If both tests are only forward, they impose almost no restriction on these shapes. For a proper closed pair $P\subset C$ with common interior point $e$ choose a strictly positive linear functional $\ell$ on $`C\setminus\{0\}`$, normalized at $e$. For sufficiently small $u$ and fixed $0<\alpha<1$ set

$$
 g(x)=\alpha x+\ell(x)\big((1-\alpha)e+u\big).
$$

The second summand lies in both cones for inputs in either. The map sends $e$ to $e+u$ and is invertible, since it scales $\ker\ell$ by $\alpha$ and acts on the quotient by $1+\ell(u)>0$. It passes both forward tests even in the two-speed world. Its inverse can fail the causal test. A comparison allowed to discard distinctions can therefore give a misleading impression of agreement.

**What has been replaced?** We have traded an assumption about physically approaching every extreme speed for an assumption about which small changes preserve two kinds of records. [Local records](Records.md) shows how agreement of short ordered correlations and coverage can imply the two tests. The comparison can fail at ordinary speeds. Neither follows merely because an observer has finite memory. A physical derivation would have to show why a comparison preserves the signs on all the required directions.
