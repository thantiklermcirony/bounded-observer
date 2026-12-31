# If the verifier chooses imperfectly

**R530 supplementary paper argument · No experimental data · Outside the formal inventory**  
[Exact question law](Draft-R530/Noise.md) · [Reader protocol](Draft-R530/Delay.md) · [Test](Draft-R530/Delay-test.md) · [Calculation](R530-calibration.py) · [Results](R530-calibration.txt)

The sharp distinction between eight and nine qubits would be fragile if a tiny error in the mask frequencies made it disappear. Here we give a version allowing biased, word-dependent masks. A separate assumption is still needed to exclude advance information at the readers.

## 1. Cost at the verifier

Keep the storage assumptions of the [verifier problem](Draft-R530/Verifier.md), with a uniform fresh word $U$. Allow a general output law. Let $\delta$ be the mean over words of the total variation distance between the mask distribution conditioned on that word and the uniform distribution. Put $p_v=\Pr[V=v]$ and $b=\mathbb E[Y\chi_U(V)]$. Then

```math
|b|\le 1/N + 2\delta+
\sqrt{\frac{(D-(1/N-\delta)_+)(D-1)}{2N}} .
```

For $N=65{,}536$ and $D=256$ even $\delta\le0.01$ requires over **13.71% errors**. These are verifier errors relative to the true answer. A uniform pooled mask histogram alone gives no such calibration guarantee.

**Proof.** Use $F_v,R_v,c_v,z_v,X$ as in the [uniform-mask proof](Draft-R530/Noise.md), with inverses restricted to supports. Set $`s=\|X\|_1`$, $`h_v=|\mathrm{Tr}\,X|`$, $`t_v=\mathrm{Tr}\,F_v`$ and $A=\sqrt{p_v t_v z_v/2}$. Positivity of the two sign effects gives $|c_v|\le s\le p_v$. For the latter inequality, $X$ is an average of signed positive matrices with total average trace $p_v$.

For $s>0$ the maximal eigenvalue of $\sigma=|X|/s$ is at most $(s+h_v)/(2s)$ because the larger of the positive and negative trace masses is $(s+h_v)/2$. Thus $\mathrm{Tr}(\sigma F_v)\le t_v(s+h_v)/(2s)$. Apply the same trace duality and Jensen estimates as in the uniform proof. The upper bound on $`\|R_v\sqrt{F_v}\|_1^2`$ becomes $p_v z_v$. These bounds give

$$
s^3\le A^2(s+h_v),\qquad s\le A+h_v/2.
$$

The second inequality is immediate for $s\le A$. Otherwise use $\sqrt{1+h_v/s}\le1+h_v/(2s)$. For $p_v>1/N$ multiply the bound by $1/(Np_v)$, and use $s\le p_v$ on the remainder. Combining with the direct bound for smaller $p_v$ gives

```math
s\le\sqrt{t_v z_v/(2N)}+h_v/2+(p_v-1/N)_+ .
```

Sum over nonzero masks. For $v\ne0$, character cancellation lets us subtract $1/N$ from each conditional mask probability inside $`\mathrm{Tr}\,X`$. Hence $\sum_{v\ne0}h_v\le2\delta$. The excess terms across **all** masks sum to at most $\delta$ by convexity of total variation. At zero use $`|c_0|\le p_0\le1/N+(p_0-1/N)_+`$ and $`t_0\ge p_0\ge(1/N-\delta)_+`$. Cauchy–Schwarz and $\sum_{v\ne0} z_v\le D-1$ give the displayed claim.

## 2. What this changes for the readers

Assume the stored verifier and reader states are product conditional on the word, the two auxiliary masks are independent and uniform, and there are no other leaks. Let $\epsilon$ be the verifier sign error probability. Couple the verifier mask to a truly uniform mask for each word. The probability of a difference is $\delta$. Even when the masks agree the sign can be wrong, with total error probability at most $\epsilon$ on these matched outcomes. Thus the actual loss rate $\ell$ differs from the ideal-question loss rate by at most $\delta+\epsilon$. For any upper bound $a\ge\delta+\epsilon$ we obtain

```math
G\ge (1-2\ell-2a)_+^2
```

for the same reader states under the ideal alternative readout. No postselection is used. The verifier's own dimension lower bound does not supply the required upper bound on its error.

**Prospective example.** Suppose an independent calibration or physical guarantee establishes that the mean of the conditional error budgets across the 1,200 attempts is at most $0.002$ along the realized history. If average simultaneous recovery is at most 95%, the conditional mean observed loss must be at least $0.01266-0.002=0.01066$. With a preselected threshold of **three or fewer losses**, the same product argument as in the [original design](Draft-R530/Delay-test.md) bounds the probability of a pass together with low recovery and a valid budget by

$$
3^3(1-2(0.01066)/3)^{1200}<0.005182.
$$

An uncertain calibration requires accounting for its own failure probability as well. Choose the design before collecting outcomes. The threshold cannot be substituted after seeing the data. This calculation does not infer calibration or isolation from test outcomes. A hidden route giving advance information to the readers can still defeat every score-based conclusion here.
