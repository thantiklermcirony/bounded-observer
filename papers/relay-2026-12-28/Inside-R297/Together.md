# Can all the modes leave in one step?

Daniel John Murray · Bounded Observer · R297 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](together.py) · [Results](together.txt)

Yes, in a finite model with a specified initial state at each mass. One energy-preserving interaction couples the empty radiation register to all allowed outputs together. The interaction needs no order of emission. In the six-mode example, **counting how often nothing leaves** distinguishes this model from every ordering of the isolated one-mode rule, including a randomly chosen ordering.

The distinction is in the normalization. A probability ratio for adding one piece while holding all the other occupations fixed differs from the probability of seeing that piece before asking about any of the others.

## A unique law given the conditional odds

The body has $D_m\ge1$ orthogonal states at integer energy $m$, with $D_m=0$ for $m<0$. Take a finite list of positive integer mode energies $e_i$. A binary word $x$ records which modes are occupied and costs $E(x)=\sum_i e_i x_i$. The input radiation is empty. The energy-$`m`$ space is the orthogonal sum, over affordable words, of a body space of dimension $D_{m-E(x)}$ times the word ray.

**Premise.** Hold every other occupation fixed, with $r$ units left before paying for mode $i$. The odds of occupied against empty are $D_{r-e_i}/D_r$. Equivalently require the two joint word probabilities in this ratio, with unaffordable words excluded. Then the only normalized law is

$$
p_m(x)=\frac{D_{m-E(x)}}{Z(m)},\qquad
Z(m)=\sum_x D_{m-E(x)} .
$$

Delete the occupied bits one at a time. Every deletion stays affordable and the ratios telescope to $D_{m-E(x)}/D_m$ relative to the empty word. Normalization finishes the proof. Conservation alone leaves many other laws.

When a group of $g$ distinct binary modes has the same cost, observing only its count $n$ adds the factor $\binom gn$ to the weight, independently for each group. A single mode with one state for each occupation number is a different counting problem. Equal emitted energies need not correspond to the same radiation state.

## One reversible interaction with a sharp width

Choose one normalized body vector $|r\rangle$ in each energy space. For example use the uniform coherent vector over a prescribed orthonormal basis. In the total energy-$`m`$ space write

$$
\lvert a_m\rangle=|m\rangle|0\rangle,\qquad
\lvert b_m\rangle=\sum_{x\ne0,\ E(x)\le m}
\sqrt{\frac{D_{m-E(x)}}{Z(m)-D_m}}\ |m-E(x)\rangle|x\rangle .
$$

For an empty sum use the identity operation. Otherwise the vectors are orthonormal. In radians per interaction set

$$
\theta_m=\arccos\sqrt{D_m/Z(m)},\qquad
K_m=i\theta_m\big(|b_m\rangle\langle a_m|-|a_m\rangle\langle b_m|\big).
$$

Use their direct sum, zero on unused spaces. It commutes with the bare total energy. Exponentiating once gives $\cos\theta_m|a_m\rangle+\sin\theta_m|b_m\rangle$. Reading the word gives exactly $p_m$. Even without a reading each word component leaves the body in the chosen vector for its remaining energy. Apply the same operation to the body and another empty register to continue. Earlier words remain orthogonal. The remaining energy along each record is the initial energy minus that record's cost. Subsequent beats still require fresh modes and a means of bringing them into contact.

This generator commutes with permutations of equal-cost binary tensor factors. It is a collective interaction, possibly involving many modes at once. The body vectors and the couplings are supplied. The factors $D_r$ enter the interaction design. Their presence in the law is no independent measurement of a density of states.

The spectral width of the interaction restricted to this shell is exactly $2\theta_m$. This is minimal for a static, energy-preserving unitary giving the stated vacuum probability on that input. The return amplitude to the initial ray is at most $\sqrt{D_m/Z(m)}$ in magnitude since that ray lies in the vacuum event. If the generator has width $B<\pi$, centering its spectrum makes the real part of this amplitude at least $\cos(B/2)$. Thus $B\ge2\theta_m$, also automatic for $B\ge\pi$. The price refers to the interaction in a fixed energy shell. It excludes the physical cost of preparing the input and fresh modes.

## Exactly when the serial rule forgets its order

Consider a different rule. Visit each offered mode once. At remaining energy $r$ use the isolated odds $D_{r-e_i}/D_r$ before sampling later modes. All visit orders have identical labelled word probabilities **if and only if** for every pair of different modes costing $a,b$ and every $r\ge\max(a,b)$ left by an affordable subset of the other modes,

$$
D_rD_{r-a-b}=D_{r-a}D_{r-b}.
$$

Indeed put that subset first, then the two modes. The specified prefix has positive probability. Write $d=D_r$, $A=D_{r-a}$, $B=D_{r-b}$ and $C=D_{r-a-b}$. The difference between orders $ab$ and $ba$ in the conditional probability of taking $a$ only is

$$
\frac{A(AB-dC)}{(d+A)(d+B)(A+C)} .
$$

It vanishes exactly on the displayed condition. Interchanging the labels handles the other single emission. The empty probability is identical and normalization fixes the double. If either mode is unaffordable it stays so and their order is irrelevant. All permutations are connected by adjacent exchanges, proving sufficiency. When all orders agree, putting each mode last in turn gives the conditional odds above, so the common law must be $p_m$. Even a geometric level count fails the test when two affordable choices compete for the last unit.

There is also an exact serial implementation of the **probabilities** for arbitrary $D_r$. For the set $S$ of still unvisited modes after $i$, use odds $Z_S(r-e_i)/Z_S(r)$ where $Z_S$ sums the remaining completions. The identity $`Z_{S\cup\{i\}}(r)=Z_S(r)+Z_S(r-e_i)`$ makes the product telescope in any order. Observing $p_m$ alone cannot establish simultaneity.

## A comparison that needs just the vacuum count

Take the six modes of R280 with costs $1,1,3,3,5,5$, initial energy $14$ and $D_r=\mathrm{round}(2^{10(r/14)^2})$. Here $D_{14}=1024$, with 58 affordable words and $Z(14)=2464$. The earlier work used this space for a random isometry and an entanglement test. This calculation specifies the interaction and compares normalization rules.

| Rule | Mean energy carried | Probability of empty radiation |
|---|---:|---:|
| All modes together | 1.434253 | 0.415584 |
| Isolated odds, light first | 1.306484 | 0.439633 |
| Isolated odds, heavy first | 1.187516 | 0.439633 |

On the empty branch the body never loses energy. Thus **any** serial order using the isolated odds gives the same empty probability

$$
p_{\rm serial}(0)=\prod_i\frac{D_{14}}{D_{14}+D_{14-e_i}}
>\frac{32}{77}=p_{14}(0).
$$

This includes mixtures and choices based on past outcomes, provided each mode is visited once with the indicated conditional probability. The gap of about 0.024049 is a lower bound on total variation distance. On 24,000 independent starts at the specified energy, prefer the simultaneous law for at most 10,262 vacuum outcomes, the isolated rule otherwise. This threshold rounds down the midpoint times the trial count. The one-sided Hoeffding bound in either direction is $`\exp(-12000\,\mathrm{gap}^2)<0.001`$. This is a proposed two-model comparison, with perfect detection assumed. No measured trials enter the table.

## What degeneracy can and cannot buy

**Unknown coherent input.** Suppose every unit vector in an input code of dimension $k$ must give the same probabilities $p_m(x)$. With no unused registers in the output, this is possible for a single step exactly when

$$
k\le \min_{E(x)\le m}D_{m-E(x)} .
$$

The block $V_x$ from the code into the residual space must satisfy $V_x^\dagger V_x=p_m(x)I_k$ by polarization. This proves necessity. Conversely take a scaled isometry into each block. Stacking these maps gives an isometry by normalization, extendible to a unitary within the shell. If only the energy of radiation must have input-independent probabilities, replace each dimension by $g_eD_{m-e}$ where $g_e$ is the number of words of energy $e$. The test resolves fewer blocks. In the example one fully exhausting word already limits the individual-word code to a single dimension. A law averaged over random bodies does not imply the same law on each coherent input of a fixed body.

**Physical exchanges.** Relabelling modes in a probability table is weaker than requiring a symmetric Hamiltonian. For actual fermionic doublets an exchange fixes the empty state but negates the doubly occupied state, since reversing two creation operators gives a minus sign. Consider three commuting doublet exchanges, fix an invariant initial ray vector, and require an invariant unitary. Allow the residual body at each energy its own representation of the three exchanges. For this one-step question its dimension has a sharp additional constraint.

Each simultaneous eigenvector of the three body exchanges carries a sign triple. For every doublet count pattern $(n_1,n_2,n_3)$ at an emitted energy $e$, at least one body sign triple at $m-e$ must have

- a plus wherever $n_i=0$,
- a minus wherever $n_i=2$,
- either sign wherever $n_i=1$.

Necessity follows by looking at the swaps that fix a word up to sign. For sufficiency, on each singly occupied doublet take the equal-amplitude single-particle vector with the chosen swap sign. Its two occupations are equally probable. Use the prescribed empty or double state elsewhere. Tensor with a matching body eigenvector. The signs cancel and the product is invariant. Superpose these orthogonal count sectors with the square roots of their required probabilities. A single body vector may serve several patterns. Rotating from the invariant vacuum vector to the resulting invariant state within the same energy shell commutes with all exchanges. Hence the minimum required dimension per emitted energy is the smallest number of sign triples covering all its patterns, when the representation can be chosen freely. This statement concerns one specified input and permits distinct residual vectors for distinct patterns.

For the six modes, emitted energy 11 allows $(0,2,1)$ and $(1,0,2)$. They demand opposite signs on the second exchange. The residual space has dimension one. The [enumeration](together.py) finds the same shortage at 12 and 13. Therefore a strictly invariant fermionic implementation under these three physical swaps is impossible with the stated dimensions, although the tensor-bit implementation and the symmetric occupation law are valid. Anticommutation alone does not require a swap-invariant interaction. For the odd costs here total fermion parity can be conserved by assigning body parity $(-1)^r$ to energy $r$.

The finite construction answers how an order-free beat can be normalized and implemented under stated controls. It does not derive the mode list, the body spectrum, a local falling field, gravitational dynamics or the return of information in late radiation.
