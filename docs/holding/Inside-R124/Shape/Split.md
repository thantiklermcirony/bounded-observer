[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R124/Shape/Split.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# One spare bit separates two rules for observation

**Daniel John Murray · Bounded Observer R124 · Research draft · 25 December 2026**

[Overview](../README.md) · [Balanced summaries](Merge.md) · [Exact bounded alternative](Cap.md) · [Lean](../../../../papers/records-2026-12-25/Inside-R124/Shape/Split.lean) · [Calculation](../../../../papers/records-2026-12-25/Inside-R124/Shape/split.py)

Write either 0 or 1. Have a machine append a fresh fair coin to the record. A second machine can read the original bit perfectly by ignoring the coin. Does forgetting which original was sent still cost the same?

An observer balancing the two losses of merging records can answer **half as much**. An observer who values only information about the original must answer **exactly the same**. We give a four-symbol test, then derive the information law that survives this requirement. We assume a space of physical preparations and its mixing operation. Deriving quantum states themselves is a separate problem.

## 1. A common rule for both problems

A finite ensemble $E=(p_i,\rho_i)$ lists alternative states and the probabilities of preparing them. Here states are probability vectors or finite-dimensional quantum density matrices. They mix by ordinary weighted averaging. The observer pays $V(E)$ to give up the distinction among them. We study finite, nonnegative scores that vanish on identical states. Zero-weight entries may be dropped. Order does not matter.

**Grouping.** Break preparations into groups of masses $q_g$, and denote each within-group ensemble by $E_g$ and its mean by $\bar\rho_g$. Require

```math
 V(E)=V((q_g,\bar\rho_g)_g)+\sum_g q_g V(E_g). \tag{1}
```

Thus forgetting first the details and then the groups has the same total price as forgetting in one step. This is substantive. It uses the physical mean as the complete state after the first step. Repeated copies of the same entry can be combined by (1).

For example, let actions be reported states $z$. Assume finite regrets $c(\rho,z)\ge0$, zero for $z=\rho$, with differences between two actions affine in $\rho$. The average cost of using $z$ equals the average cost of using the mean plus $c(\bar\rho,z)$, by comparing those two actions. Thus the mean is optimal and the common-action infimum satisfies (1). The results below also treat abstract ensemble scores. They need no finite price for an impossible individual report.

## 2. What balance predicts

Suppose the hypotheses of [the merge theorem](Merge.md) hold in addition to (1). Normalize the cost of each equal pair of distinct orthogonal pure records to one unit. On such a list the pair table has $D_{ij}=4$ off the diagonal and zero on it. The merge theorem gives
$$
 V_{\rm pair}(p)=2(1-\sum_i p_i^2).
$$
These assumptions have a joint example. Take $`c(\rho,z)=2\,{\rm tr}[(\rho-z)^2]`$. Arithmetic means preserve all comparisons and split the two losses equally. In a classical register this is twice ordinary squared distance between probability vectors.

Replace the $`i`$th pure record with the mixed record $(i,j)$ where $j$ is independent with law $s$. The cost for the **outer** list of those mixed records comes from grouping a pure list with probabilities $p_i s_j$ by $i$. Subtract the within-group price in (1). The result is
$$
 V_{\rm pair}(p\otimes s)-V_{\rm pair}(s)
 =V_{\rm pair}(p)\sum_j s_j^2 . \tag{2}
$$
For a uniform flag of size $k$ this is exactly $V_{\rm pair}(p)/k$. The same scaling holds for arbitrary ensembles under the explicit squared-matrix loss by multiplicativity of the trace of a tensor product. Two equiprobable binary inputs padded by one fair coin give total price $3/2$, internal price $1$, outer price $1/2$.

**Lossless recoding.** Require $V$ to be unchanged if a physical channel acts on every member of an ensemble and one common recovery channel restores every original state. This tests the states and the label they encode. It never asks to recover the particular draw of the discarded coin. Adding an independent flag and discarding it satisfies this condition in both directions on the family. Even a fixed four-symbol register suffices. Start on 00 and 10 and randomize the second bit. Reset it to 0 to recover the two initial preparations.

Thus exact grouping, the normalized balanced pair law and lossless recoding are incompatible. Each remains meaningful for its own task. If the cost is a physical movement of material, discarding a register might itself cost something. In that case the recoding requirement needs an independent justification.

**An error threshold.** Let $V,I,U,R$ be the original, average internal, total and padded outer prices for this four-symbol test. By the triangle inequality
$$
 |V-1|+|I-1|+|U-3/2|+|U-I-R|+|R-V|\ \ge\ 1/2 .
$$
Consequently one of the five errors is at least $1/10$. The numbers $V=I=0.9,U=1.6,R=0.8$ attain this bound as scalar accounts. If the two binary calibrations are exact the three remaining errors must reach at least $1/6$ somewhere. If grouping is also exact the two remaining errors must reach $1/4$ somewhere. These are bounds on measured prices and identities. They do not calibrate an underlying merge error.

## 3. What recoverability forces instead

**Theorem.** Assume the ensemble rules of section 1 in all finite dimensions within either theory, lossless recoding under stochastic channels or quantum channels as appropriate, and one unit for a fair distinguishable bit. Then
$$
 \boxed{V(E)=S(\bar\rho)-\sum_i p_i S(\rho_i)} \tag{3}
$$
where $S$ is the Shannon entropy of the probability vector or the eigenvalues in bits. In quantum theory this is the Holevo quantity. Neither a smooth loss, a specific scoring rule, nor continuity in the states is an additional premise. The result concerns a family of systems closed under the encodings used below. A single finite laboratory does not supply this family.

### A. The classical scale

Perfectly distinguishable states can be read out and re-prepared by common channels. Their price depends only on the weights. Denote it by $H(p)$. Grouping a list of orthogonal alternatives into disjoint blocks, the mixed block states remain perfectly distinguishable, so (1) is exactly the entropy recursion for $H$.

The function $H$ is concave in the weights. Form the union of two differently weighted copies of the same list. Combining duplicates gives the price at the mixed weights. Grouping first by copy gives at least the mixture of the two prices, by nonnegativity. Averaging permutations now shows that the uniform distribution maximizes $H$ at fixed size. Padding by zeros gives monotonicity of $f(n)=H(1/n,\ldots,1/n)$. Uniform blocks give $f(mn)=f(m)+f(n)$ and normalization fixes $f(2)=1$.

For positive integers $r$, put $k=\lfloor r\log_2 n\rfloor$. Monotonicity gives $k\le r f(n)\le k+1$. Divide by $r$ and take the limit. Hence $f(n)=\log_2 n$. For rational probabilities $p_i=a_i/N$ group $N$ equally likely records into sets of sizes $a_i$. Subtraction gives $H(p)=-\sum p_i\log_2 p_i$. Finite concavity gives continuity on the relative interior of each face. Restrict to positive weights there and approximate by rational weights on that face. This covers zeros by deletion. The argument is in the tradition of [Faddeev's grouping theorem](https://arxiv.org/abs/1106.1791).

### B. Why quantum decompositions cannot introduce an extra price

Pure states from different quantum decompositions need not be jointly distinguishable. The classical refinement trick alone would leave a gap. Here is a finite averaging proof.

In dimension $d$ choose $N$ reversible transformations $W_j$ including the identity such that the equally weighted mean of their outputs on **every** state is the same state $\tau$. For classical states use all cyclic shifts. For quantum states in a chosen orthonormal basis use each cyclic shift preceded by each of the $d$ diagonal phase operations multiplying basis vector $l$ by $\exp(2\pi i kl/d)$, $k=0,\ldots,d-1$. Averaging over phases kills all off-diagonal entries by the finite geometric sum. Averaging the shifts then equalizes the diagonal, giving $\tau=I/d$ with $N=d^2$.

Define $`A(x)=V((1/N,W_j x)_j)`$ where $W_j x$ denotes the transformed state. Consider the single list of states $W_j\rho_i$ with weights $p_i/N$.

* Group first by input $i$. The outer list is all $\tau$, so the total is $\sum_i p_i A(\rho_i)$.
* Group first by transformation $j$. Each inner list has the original price because the transformation is reversible. Its mean is $W_j\bar\rho$. The total is $V(E)+A(\bar\rho)$.

Equating gives a Jensen gap for every ensemble. In particular $A(\tau)=0$. It remains to prove that $A$ has one value on pure states. Write $a=\inf_{\psi\ {\rm pure}} A(\psi)$, finite by nonnegativity. Given any pure target $\phi$ and $\epsilon>0$, choose pure $\psi$ with $`A(\psi)<a+\epsilon/N`$. Choose a reversible permutation or unitary $U$ taking $\psi$ to $\phi$. The equally weighted list $UW_j\psi$ has mean $\tau$, still costs $A(\psi)$ and contains $\phi$. Its Jensen gap gives

```math
 A(\phi)+(N-1)a\le \sum_j A(UW_j\psi)=N A(\psi)<Na+\epsilon .
```

Hence $A(\phi)=a$ without assuming an attained minimum or continuity. Decomposing $\tau$ into $d$ orthogonal pure states shows $a=\log_2 d$. A spectral decomposition of any state now gives $a-A(\rho)=S(\rho)$. Substitute into the Jensen gap to obtain (3), even for noncommuting states. Every pure decomposition of a given mean has the same price. Mixed decompositions can have different prices.

Conversely (3) obeys grouping by cancellation. Its expression as the weighted sum of relative entropies to the mean gives nonnegativity and monotonicity under channels. Applying monotonicity in both directions proves equality on recoverable families. See [Müller-Hermes and Reeb](https://arxiv.org/abs/1512.06117) and the [Holevo information discussion](https://www.preskill.caltech.edu/ph219/chap10_6A_2025.pdf). Related characterizations start from [sufficiency of regrets](https://arxiv.org/abs/1701.01010) and [quantum scoring rules](https://arxiv.org/abs/2203.07469). We claim no priority for characterizing entropy.

## 4. Where the observer enters

Under relative entropy loss, the mean still preserves expected comparisons between full-rank reports. But the pure classical state $(1,0)$ and the fair state $(1/2,1/2)$ pay different prices at their midpoint, about $0.4150$ and $0.2075$ bits. Balance is genuinely lost. For weights $t,1-t$ on orthogonal records $x,y$, a finite direct charge $c(x,y)$ would give $H(t,1-t)\le t c(x,y)$ by always choosing $y$. The ratio on the left to $t$ diverges. The [bounded cost theorem](Cap.md) computes the unavoidable deviation exactly.

For two equally likely qubit records with Bloch vectors $(x,\pm y,0)$ the squared-matrix price is $y^2$. The recoverable information price is
$$
 h_2((1+|x|)/2)-h_2((1+\sqrt{x^2+y^2})/2)
$$
where $h_2$ is binary entropy. The best single-shot sign success is $(1+|y|)/2$. These three quantities answer different questions. In the [paired witness](../Reference/README.md), either spin on its own can be completely uninformative while the pair retains the sign. For a closed reversible evolution (3) stays constant on the entire available state. Changing what the reader can access can change (3) drastically. No direction of cosmic evolution follows from this fact alone.

[Formalized scalar and finite probability steps](../../../../papers/records-2026-12-25/Inside-R124/Shape/Split.lean) · [Dependencies](../../../../papers/records-2026-12-25/Inside-R124/Shape/Split-log.txt) · [Calculations](../../../../papers/records-2026-12-25/Inside-R124/Shape/split.txt) · [The exact limit on bounded reports](Cap.md)
