# Two 87.5% readings can disagree in two different ways

**Daniel John Murray · Bounded Observer R512 · Written result and proposed test**

[Guide](README.md) · [Interaction theorem, §7](Interaction.md) · [Exact code](spectator.py) · [Results](spectator.txt)

## Reuse one output

Take three independent copies of one pure visible product. Compare the first two using a swap measurement. Keep one output, compare it with the third and retain both signs $`S_1,S_2\in\{\pm1\}`$. Keep every trial. The following devices give identical first comparison means for every pair of visible inputs, even after any visible unitary motion.

* **Independent reporting noise.** The ideal comparison acts on visible records. Flip each reported sign independently with probability $1/8$, leaving the actual retained system unchanged. This multiplies each conditional mean by $3/4$.
* **An extra two-level system.** Attach a fresh independent spectator $\sigma=\mathrm{diag}(a,1-a)$ to every source record, with $a=(1+1/\sqrt2)/2$. Apply the ideal comparison to the entire pair including the extra systems. Every visible gate leaves those systems alone. The first overlap is multiplied by $`\mathrm{Tr}\,\sigma^2=3/4`$. The three-copy factor is $`\mathrm{Tr}\,\sigma^3=5/8`$.

Both match the product calibration $\kappa=4/3$ of [Interaction](Interaction.md), for example with local scale factors $1,4/3$. The identical visible pure factors can be omitted in the second circuit. The script simulates three spectator qubits and two sign ancillas by exact sums over computational inputs. For the first model the ideal pure outcomes are both plus, before reporting noise.

| Input model | $++$ | $-+$ | $+-$ | $--$ | Agreement |
|---|---:|---:|---:|---:|---:|
| Independent flips | 49/64 | 7/64 | 7/64 | 1/64 | 25/32 |
| Uneven spectator | 50/64 | 6/64 | 6/64 | 2/64 | 26/32 |

Each reading separately gives plus with probability $7/8$ in both models. The agreement rates are **78.125% and 81.25%**. Forgetting the first sign leaves the second input distribution unchanged because the unconditional return on identical inputs is their common state. The product of the two signs has mean $9/16$ versus $10/16$.

For just these hypotheses, classify by which side of $51/64$ the empirical agreement falls on. Hoeffding gives one-sided error at most $\exp(-n/2048)$ under either exact alternative. Thus 6,136 independent triples suffice for a bound below 5% each. This is a conservative design calculation. It excludes apparatus drift and assumes the two stated models. No physical trials were performed.

## Why one pure source suffices

Use the [interaction result](Interaction.md), including its joint R510 assumptions. In its notation $F(X)=\sum_s\alpha_s\phi_s(X)$ is an embedding of the visible quantum records in mutually annihilating corners with distinct positive $\alpha_s$. The weight of $\phi_s(X)$ is $`d_s\mathrm{Tr}\,X`$. Write $\pi_s=d_s\alpha_s$ and $\mu_r=\sum_s\pi_s\alpha_s^{r-1}$, with $\sum_s\pi_s=1$. Put $u=\mu_2=1/\kappa$. For any rank-one projector $P$ and any $r\ge1$,
$$
t(F(P)^r)=\mu_r=N^{r-1}t(w^r),\qquad w=F(I/N).
$$
This follows by idempotence in each corner. The ideal signed comparison tree measures the left side by multiplying all signs. Thus the triple excess
$$
\Delta=\mathbb E[S_1S_2]-u^2=\mu_3-\mu_2^2
$$
is a variance. Its exact vanishing on one calibrated pure product forces signed closure on all inputs by §7. With arithmetic forgetting this covers both branches. For a neutral source the observable excess is $\Delta/N^2$, increasing the corresponding Hoeffding count by $N^4$ at fixed error. A reference of known purity matters.

## All the generated blocks are available in closure

Let $D'=\bigoplus_s\phi_s(H_N(\mathbb C))$ for $N\ge2$, and $C'=C\cap D'$ in the ambient comparison algebra. **Then $C'$ is the whole positive cone of $D'$.** In particular $d_s\ge1$ whenever normalized self-comparisons are physical signs.

The span of $C'$ contains the visible inputs and is product closed by [square availability](Faces.md) and polarization. By the generation statement in §7.3 it equals $D'$. Hence $C'$ has interior relative to $D'$. The support of $F(P)$ gives the available diagonal projection $(P,\ldots,P)$ in these coordinates. The face argument applies to $C'$ too. It gives every upper spectral projection of a positive available record. Indeed the maximal subtraction of the supported unit equals its smallest positive eigenvalue. A smaller subtraction would leave the same support, still dominated by a multiple of the remainder, allowing further subtraction. Repetition removes the lowest level at each step.

Approach $F(P)$ by interior records in $C'$. All $k$ leading eigenvalues, one per block, exceed all the other eigenvalues for sufficiently close records, since the limiting leading values are $\alpha_s>0$ and all remaining values tend to zero. By arbitrarily small perturbations within the interior, make the $k$ leading rays $P_s$ pairwise distinct. For instance rotate each simple top eigenvector by an independently small angle in its own block. Their upper spectral projection $(P_1,\ldots,P_k)$ is available. Add the available diagonal projection $(P_s,\ldots,P_s)$. Its sum with that upper projection has eigenvalue two in exactly one block. Taking the top projection isolates $\phi_s(P_s)$. In the limit this gives $\phi_s(P)$ for every $s,P$. Spectral expansion finishes the proof. Its normalized self-mean is $1/d_s\le1$. This is a cone statement. It supplies no preparation cost or implementation by comparison trees alone.

## The largest possible excess

Put $`a_*=\max_s\alpha_s`$. Since $\pi_s\ge\alpha_s$, $`u\ge a_*^2`$. For $r\ge2$,

```math
\mu_r\le a_*^{r-2}u\le u^{r/2},\qquad
0\le\Delta\le u^{3/2}-u^2\le27/256.
```

The scalar maximum occurs at $u=9/16$ by differentiation. Equality at the upper endpoint would require every positive $\alpha_s$ equal to $`a_*`$, giving zero excess instead. The supremum is sharp. Take spectator probabilities $3/4$ followed by $k$ equal weights $1/(4k)$ and let $k$ grow. Then $u=9/16+1/(16k)$ and $\mu_3=27/64+1/(64k^2)$. Equivalently two abstract blocks with $d=(1,k)$ suffice. The excess in agreement probability is half $\Delta$.

## What even a perfect history cannot establish

A uniform spectator with $q$ levels gives $\alpha=1/q$ and only one distinct weight. It has exactly the same comparison histories as independent reporting attenuation $1/q$ for visible preparations, visible gates and arithmetic forgetting. The physical carrier can be larger even at zero excess.

There is a stronger ambiguity. Every spectral model above has a **classical label implementation** for these comparison trees. Attach label $s$ independently to each visible input with probability $\pi_s$. At a join with different labels emit a fair sign and retain one of the two labeled inputs uniformly. With equal labels run the ideal visible comparison, retain its output and label, and independently flip the reported sign with probability $(1-1/d_s)/2$.

To verify this, represent a normalized record with definite label $s$ by $\phi_s(X)/d_s$. Different labels have zero product. Equal labels give $\phi_s(X\circ Y)/d_s^2$, the usual visible signed return attenuated by $1/d_s$ on that block. Both rules have the arithmetic average. The sum and difference fix the two branches, hence their agreement at every tree depth by bilinearity. Visible gates acting identically in every block preserve the equivalence. Gates that can access or mix hidden blocks call for a new test. The label replaces the extra degree of freedom. The visible system can still require quantum operations. On identical pure inputs this entire simulation is classical.

There is a useful control against a simpler mimic. Suppose a single random reporting rate is shared by a whole trial, with conditional sign mean $\alpha_s$ drawn with probabilities $\pi_s$ and independent signs given $s$. This reproduces all products of consecutive signs on fresh pure-input chains. For a chain of four identical inputs **ignore the middle sign**. With $x=F(P)$, averaging that middle comparison on the signed return gives $(x^2+ux)/2$. Thus
$$
\mathbb E[S_1S_3]=(\mu_3+u^2)/2
$$
for the arithmetic instrument, versus $\mu_3$ for the shared-rate model. In the example these are $19/32$ and $20/32$. The full label simulation survives this control too. This is why an excess identifies a missing distinction under the contract and leaves its physical origin open.
