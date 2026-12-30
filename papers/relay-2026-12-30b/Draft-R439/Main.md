# The memory needed to imitate fresh noise

**Daniel John Murray · Bounded Observer R439 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [Lower bound](Witness.md) · [Finite catalogue construction](Haar.md) · [Long records](Scripts.md) · [Exact tests](Exact.md) · [Antecedents](Context.md)

Consider a finite world with a qubit that looks as if a fresh random event happens at every tick. The competing explanation is a single hidden system that never resets and evolves reversibly. How large must that system be for the observers inside the experiment to see the same behavior?

The cost has three ingredients. How much information does the noise produce? How much could reach the observer? How mixed was the hidden system allowed to be initially?

## 1 · A test with all the stored information counted

At each of $n$ ticks the reference applies an independent Pauli $I,X,Z,Y$ to one specified qubit with distribution $p$. Write $H(p)=-\sum p_i\log_2 p_i$ in bits, ignoring zero terms. The proposed replacement has private dimension $m_n$, private state $\sigma_n$ independent of the examiner, and one fixed joint unitary on the port and private space, repeated each tick. No fresh supply, erasure or outside randomness enters this replacement during a run.

An **examiner** is a finite laboratory containing the port. It applies a fixed unitary before each tick. Its dimension $d$ counts any reference, clock, stored results and workspace. Already being in one of $d$ states is a resource. An allowed experiment starts in any state of that laboratory and ends after any chosen $1\le j\le n$ with any binary effect on it. There is no other register. A coherent internal record or control conditioned on a retained result is allowed. Free disposal of records and access to a new external laboratory between ticks change the question.

Give the device designer a catalogue of $J_n$ such laboratory designs with maximum dimension $d_n$. The designer must serve all designs at once and every input, stopping tick and final measurement within each. Take the error to be the **supremum difference of event probabilities**, equivalently the supremum trace distance of examiner states, with trace distance equal to half the trace norm. The design can depend on the catalogue, the reference law and the horizon. It cannot adapt to the experiment that will be selected from them.

We allow $\ln J_n$ to grow polynomially in $n$, and require $\limsup_n n^{-1}\log_2 d_n\le b$. In particular, all polynomial-length programs over a fixed finite alphabet of commands can be covered at once for any fixed polynomial length bound if the workspace and scheduling assumptions hold. The catalogue restriction concerns **which dynamics the laboratory can implement**. The input state and final effect inside its stated dimension are unrestricted. We do not charge gate synthesis, precision, execution time between ticks or the description length of a listed unitary. The designer and examiner are separate resources. No spatial metric enters this model.

## 2 · The rate

Fix $0\le\epsilon<1$ and $s\ge0$. Allow a limiting error at most $\epsilon$ and private initial von Neumann entropy at most $s$ bits per tick, both as upper limits. Put

```math
 R=\min\{b,H(p)\}.
```

The least upper rate of $\log_2 m_n$ per tick sufficient for **every** admitted catalogue sequence is

```math
 \boxed{\displaystyle a_*(b,p,s,\epsilon)
  =\max\!\left\{\frac R2,\ R-\frac{s}{1-\epsilon}\right\}.}
```

More precisely every catalogue sequence admits devices with these upper limits and dimension rate at most $`a_*`$. There exists a sequence with just one design per horizon for which no smaller rate works. The theorem concerns an asymptotic rate. It allows sublinear overhead and error tending to zero when $\epsilon=0$. Requiring literally zero error at each finite $n$ is a [different condition](Exact.md).

Three useful cases follow.

* **Pure launch.** The optimal rate is $R$. Purity can be imposed exactly in the upper construction.
* **Maximally mixed private launch.** When the initial entropy is allowed, the optimal rate is $R/2$, attained with the entire private register maximally mixed, including its clock.
* **All private purifying states counted.** If a purification of the launch is included and held out of contact, the minimum rate of the combined private space returns to $R$. The lower proof counts private dimension times initial rank. The pure construction attains this rate directly.

A bound on entropy differs from a bound on rank. Replacing the entropy budget with $`\limsup n^{-1}\log_2\mathrm{rank}\,\sigma_n\le s`$ gives $`\max\{R/2,R-s\}`$ for all fixed $\epsilon<1$. The extra saving at positive error under an entropy budget comes from concentrating allowed failure on an initially specified fraction of the mixture.

## 3 · Proof in four steps

**A single examiner forces the rate.** [The construction](Witness.md) uses an internal cyclic clock and reversible permutations of a list containing a Bell pair. For $R>0$ it has a pure launch and produces an ideal final state $\rho_n$ such that for every $\delta>0$

```math
 \sup_{\mathrm{rank}\,P\le 2^{n(R-\delta)}}\mathrm{Tr}(P\rho_n)\longrightarrow0 ,
```

where the supremum is over orthogonal projections. The choice of examiner can be made independent of $\delta$ and of the competing device. The construction is not a separate examiner for each possible replacement.

**What rank can reach the examiner?** A pure private input gives a pure joint output, hence a reduced output of rank at most $m_n$. With private rank $r_n$ the rank is at most $m_n r_n\le m_n^2$. Testing its support in the preceding display forces
$$
 \liminf_n\frac{\log_2(m_n r_n)}{n}\ge R .
$$
If the inequality failed on a subsequence the error would tend to one there. This proves the rank and half-rate lower bounds, including the purification statement.

**An entropy budget.** Let $a$ be the upper dimension rate. If $`a<R`$, fix $`0<u<R-a`$. The eigenvalues of $\sigma_n$ larger than $2^{-nu}$ number at most $2^{nu}$. Each associated pure branch contributes an output of rank at most $m_n$. Their combined support therefore has vanishing ideal mass. Testing that support bounds the total weight of those eigenvalues by $\epsilon+o(1)$. Each remaining eigenvalue contributes at least $nu$ bits per unit weight. Consequently
$$
 \liminf_n S(\sigma_n)/n\ \ge\ u(1-\epsilon).
$$
Let $u$ increase to $R-a$. This gives the other lower bound on $a$. The case $a\ge R$ is immediate. [Entropy.lean](Entropy.lean) proves finite scalar estimates behind this step in natural logarithms.

**Matching devices.** For every $0\le v\le R/2$ we first give devices with vanishing error, flat initial spectrum on their support, upper rank rate $v$ and upper dimension rate $R-v$.

* If $b\le H(p)$, use [the random projection construction](Haar.md) with error $1/(n+1)$. Choose $r=\lceil 2^{nv}\rceil$ and take $m$ at least $r$ and large enough to meet the displayed product bound there, rounding up after division by $r$. Its right side has upper log rate at most $b$ since $\ln J_n$ is polynomial. The clock brings the total dimension to $nm$. The launch can be pure for $v=0$. For $v=R/2$ one can instead take $r=m$ with $m$ at least the square root of the required product, then mix the clock uniformly as well. This covers $b=0$ with subexponential memory.
* If $`H(p)<b`$, use [two lists of typical histories](Scripts.md), one of rate $v$ and the other of rate $H(p)-v$. A cyclic version gives the fully mixed endpoint. Deterministic noise needs just one private dimension.

For the rank constraint take $`v=\min\{s,R/2\}`$. For the entropy constraint take $`v=\min\{s/(1-\epsilon),R/2\}`$. With probability $1-\epsilon$ use the stated device. For $\epsilon>0$ add one orthogonal private state of weight $\epsilon$ on which the interaction is identity. The direct sum is a fixed unitary. The upper error is at most $\epsilon$ by convexity. The entropy of the mixture is the binary entropy of $\epsilon$ plus $1-\epsilon$ times the entropy of the good launch. One additional dimension has zero rate. For $s=0$ the pure construction by itself suffices. The maximally mixed endpoint without a failure state needs entropy rate $R/2$. This proves the theorem.

## 4 · What the rate measures

For a fair phase flip and a lab with a quarter qubit of storage per visit in the limit, the required private space grows at a quarter qubit per visit for a pure launch and an eighth for an unrestricted mixed launch. The missing eighth reappears if we count a purification. Every rate refers to a sequence of devices. The polynomial overhead in the construction can dominate short experiments.

[The room calculation](Room.md) explains what the founding law supplies, how shared controls can identify a subsystem and which physical assumptions remain. Neither the alphabet of noise nor the selection of a dynamics by nature follows from this resource bound.
