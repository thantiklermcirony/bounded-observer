# Measure the copying error directly

[Overview](../README.md) · [Six-term device](../Pair/README.md) · [Old bound](../../R83/Calibration/README.md) · [Exact matrices](check.py) · [Rates](results.txt) · [Lean](Read.lean) · [Axioms](Lean-log.txt)

**The old test can cost more than the property it was meant to certify.** A perfect integer-weight copy needs six terms. Driving the R83 three-rate bound to zero takes at least 351 under the same [integer constraints](../Integer/README.md). We can avoid the extra phase requirement by changing the preparations and the axes used to read out the spins. The new test returns the error sum itself. Its sampling uncertainty is substantial.

## Two groups using individual spin preparations

Write $S$ for the singlet projector and $T=I-S$. Use the following [R83 mixtures](../../R83/Calibration/Recovery.md). For each pair choose a shared axis uniformly from x,y,z, randomize the first sign fairly, and prepare the second spin either opposed or aligned. Use independent axis and sign choices for the two pairs.

* Opposed gives $A=(S+B)/2$.
* Aligned gives $B=T/3$.

The group labels are plus and minus. They refer to these probabilities of selecting the **input ensembles**, with pair 12 listed first.

| Group | $AA$ | $AB$ | $BA$ | $BB$ |
|---|---:|---:|---:|---:|
| Plus | 2/3 | 0 | 0 | 1/3 |
| Minus | 0 | 1/3 | 2/3 | 0 |

After the writer acts, choose another fresh axis uniformly from x,y,z **independently for each output pair**. Read both spins within each pair on their own pair's axis. Keep one binary answer. Yes means both spins of pair 12 agree, and both spins of pair 34 agree. Ask for the yes frequencies $h_+,h_-$.

Define $F$ as the probability of two triplet labels for an input triplet and singlet blank. Define $K$ as the probability of two singlet labels for an input singlet and singlet blank. Under the stated assumptions,

$$
\boxed{(1-F)+(1-K)=1+\frac{27}{2}(h_+-h_-).}
$$

Divide by two for the error probability with equally likely input labels. For the six-term device in the scattering limit the two rates are $2/9$ and $8/27$. For the identity channel both are $2/9$ and the error sum is one. These are calculated benchmarks. No hidden label or entangled input is required to *test* the writer. Performing an actual write still uses a singlet blank.

## Proof and physical conditions

Use a fixed four-spin channel with a spin-preserving dilation in which the environment carries zero angular momentum, as in R83. The settings must be hidden except through the preparations. The spin axes, sign randomization and measurements are trusted. This argument allows radial motion entangled with the spin sector. Merely requiring symmetry after averaging over a spin-carrying environment is insufficient.

The two input density operators satisfy

$$
6(\rho_+-\rho_-)=S\otimes S-B\otimes S.
$$

Averaging the equality effect over a single pair's three axes gives $2T/3$. Averaging independently for both gives $4T\otimes T/9$. At input $SS$ the joint total spin is zero. Failure to return to $SS$ must put the two pairs in $TT$ with probability $1-K$. On $BS$ the $TT$ probability is $F$, the same for all triplet orientations by spin symmetry. Linearity gives $h_+-h_-=2(1-K-F)/27$.

The [old loss](../../R83/Calibration/README.md) exceeds this answer by $4a+w/3$, where $a$ measures transfer to two triplets from the opposite input $ST$ and $w$ compares spin-two and spin-zero phases. The six-term candidate has $a=0$ and $w=4$ in the limit. Its old bound reads $4/3$ although both copies are correct. The two protocols answer different questions.

## Why the multiplier is large

Restrict attention to affine estimators from two groups mixing $AA,AB,BA,BB$ and the same binary output effect. Require exactness across the whole class of scalar-environment spin-preserving channels. The four $TT$ rates for $SS,SB,BS,BB$ can vary independently on an open set. To see this, tag multiplicity columns with orthogonal environmental flags. Each spin-zero input column can vary its return to the $TT$ multiplicity independently. The three spin-one input columns can do likewise within spin one. The always-triplet spin-two sector contributes a fixed part of the $BB$ rate. Varying the spin-zero $TT$ column varies the remaining $BB$ response without changing the other three rates. This construction uses one consistent action for all magnetic components.

The change of basis to $AA,AB,BA,BB$ is invertible. The coefficient vector for the error sum, apart from its constant one, is forced to be $(9/4)(4,-2,-4,2)$ on their yes rates. Its positive and negative masses are both $27/2$. A difference of probability mixtures has positive mass at most one. Thus any such scaled difference needs multiplier at least $27/2$ and the displayed design attains it. Other effects, more information per run or narrower physical assumptions change this optimization.

If each rate has uncertainty $\epsilon$, propagate up to $27\epsilon$ to the error sum. With $n$ independent trials per group a simultaneous 95% radius for the sum by a direct two-sided bounded-sum inequality is $(27/2)\sqrt{\log(40)/n}$. Resolving an error sum of 0.01 this way requires about 6.73 million shots **per group** before systematic allowances. A negative point estimate is possible. Report the uncertainty and check consistency with the physical range $[0,2]$. For discriminating a prescribed drive from responsive motion use the [separate two-probe test](../Probe/README.md).

The [Lean file](Read.lean) proves the scalar recovery, zero criterion, comparison with the R83 bound, coefficient inequality and propagation of rate errors. [Exact matrices](check.py) verify the input and output operators, inverse change of basis and six-term rates. The physical interpretation and independent-response construction are given above.
