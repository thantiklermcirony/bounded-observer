# What repeated exchange leaves in the records

**R579 · The entropy cost of a speed difference**  
[Exact support theorem](Carrier.md) · [Calculations](entropy.py) · [Transcript](entropy.txt)

A machine can leave correlations in a succession of apparently correct readings. Conservation alone accounts for their total energy covariance. Here entropy gives a second accounting, valid even if inspecting two readings at a time misses the dependence. A closed finite machine with arbitrarily reliable *reciprocal* operation has a particularly strong constraint. On the specified fresh input states, the same conversions must already be possible by a unitary on the record alone.

## 1. A standard whose display returns exactly

Use finite complex spaces, natural logarithms, von Neumann entropy $S$ and relative entropy $D$. Let $H$ be the record energy and $K$ the energy of a memory of dimension $d$. A unitary preserving $H\otimes I+I\otimes K$ maps $\rho\otimes\tau$ to $\xi$ with marginals $\sigma,\tau$. Conservation of entropy gives the **exact** identity

```math
 I(\text{record}:\text{memory})_\xi
 =D(\xi\Vert\sigma\otimes\tau)=S(\sigma)-S(\rho).
```

Thus equal-entropy inputs and outputs require exact product return. The same holds on any directed cycle of such conversions because entropy is nondecreasing at every step. Each edge can have its own returned memory. This argument uses the prepared independent input and complete accounting of every discarded degree of freedom. For background on entropy and correlations in catalytic state transformations see [Wilming](https://arxiv.org/abs/2205.08915). We impose the additional conserved quantity throughout. No sufficiency of entropy increase for the energy-constrained problem is assumed.

The energy law then follows immediately when the right side vanishes. In fact a single unitary commuting with $H$ can take $\rho$ to $\sigma$. The complete proof below also covers approximate repeated delivery with an unrestored memory.

## 2. A sharp quantitative cost

Write $`L=\mathrm{diam}\, H`$, $`J=\mathrm{diam}\, K`$ for spectral widths and $`v_\eta=\mathrm{Var}_\eta H`$. The mean record energies agree. Conservation of the total second moment gives

```math
 \delta=\mathrm{tr}[(\rho-\sigma)H^2]
 =v_\rho-v_\sigma=2\mathrm{Cov}_{\xi}(H,K).
```

Measuring both energies yields classical variables $X,Y$. Their covariance is the quantum covariance because the observables are on different systems. Conditional on $X=x$, the difference of the mean of $Y$ from its unconditional mean is bounded by $J$ times the total variation distance of the corresponding distributions. By Pinsker's inequality its square is at most $J^2 D(P_{Y|x}\Vert P_Y)/2$. Multiply by the probability of $x$ and sum. Cauchy–Schwarz on the remaining covariance and monotonicity of relative entropy under measurement give

$$
 \boxed{\quad |\delta|\ \le\ J\sqrt{2v_\sigma [S(\sigma)-S(\rho)]} .\quad}
$$

The covariance bound applies to any joint state if the entropy difference is replaced by the actual mutual information. Either zero factor in the bound forces equality of the variances. A large energy spread in the auxiliary memory weakens the constraint.

### An exactly soluble family

Take $H=mI+\mathrm{diag}(-1,0,1)$ and a fair bit of energy $K=\mathrm{diag}(0,1)$. Use the energy-preserving permutation that exchanges $(0,1)$ with $(1,0)$ and $(1,1)$ with $(2,0)$, with the record label first. For $0\le a\le1/2$ take diagonal record probabilities

$$
 \rho=(a,1-2a,a),\qquad
 \sigma=((1-a)/2,a,(1-a)/2).
$$

The permutation sends the first marginal to the second and leaves the auxiliary bit fair. Here $\delta=3a-1$, $v_\sigma=1-a$ and $J=1$. Define $f(x)=\ln 2-h((1+x)/2)$ using binary entropy in nats. Direct measurement gives

$$
 S(\sigma)-S(\rho)=(1-a) f\big((3a-1)/(1-a)\big).
$$

This is the smallest mutual information possible at those marginals and covariance. Indeed let $u_j$ be twice the conditional probability of the bit being one given output $j$, minus one. The difference $u_2-u_0=2\delta/(1-a)$ is fixed. By convexity and evenness of $f$, the two outer terms in $\sum_j \sigma_j f(u_j)$ alone cost at least the displayed amount. The permutation has $u_0=-u_2$ and $u_1=0$ where defined, attaining it. For any coherent candidate with the same measured distribution constraints, measurement cannot increase mutual information. Since $f(x)=x^2/2+O(x^4)$, the quadratic coefficient in the boxed bound is sharp near $a=1/3$.

At $a=1/2$ this is the successive coin example. The marginal entropy increase is one half bit. At $N$ uses two alternating input strings give the same sequence of all ones, while every other output string of positive probability identifies its input string uniquely. Indeed a noncentral sum fixes both adjacent bits, then propagation along the chain determines every bit. Thus the joint output entropy in bits is $N+1-2^{-N}$ and the total correlation among the records is exactly

$$
 N/2-1+2^{-N}\ \text{bits}.
$$

The final bit holds the remaining $1-2^{-N}$ bits of mutual information with the sequence. Reusing a single bit can therefore create an extensive information cost in the delivered records.

## 3. Fresh records, one finite memory, no requirement to return it

Let a fixed finite alphabet of states $\rho_a$ arrive with fixed positive probabilities $p_a$, independently of previous uses and of the memory. Prescribe targets $\sigma_a$. Each step acts unitarily on the new record and the same memory alone, commuting with the same additive total energy. The unitary at step $j$ can vary, but is common to all current letters. No earlier outputs may be touched. An external system controlling the gate by the unknown letter or carrying information about past records changes the model.

Write $\tau_{j-1}$ for the unconditional incoming memory state and

```math
 \xi_{j,a}=U_j(\rho_a\otimes\tau_{j-1})U_j^\dagger,\qquad
 \eta_{j,a}=\mathrm{tr}_{C}\xi_{j,a},\qquad
 \tau_j=\sum_a p_a\mathrm{tr}_{R}\xi_{j,a}.
```

All marginal comparisons average over prior input histories. Introduce

$$
 I_j=\sum_a p_a D(\xi_{j,a}\Vert\eta_{j,a}\otimes\tau_j).
$$

This counts both record-memory mutual information conditioned on the letter and distinguishability of the conditional memory states. Replacing $\tau_j$ by the separate memory for each letter would lose the second term. Expanding the logarithms of product states and using unitarity gives the telescope

$$
 \sum_{j=1}^N I_j
 =\sum_{j,a}p_a\big[S(\eta_{j,a})-S(\rho_a)\big]+S(\tau_N)-S(\tau_0).
$$

The identity is valid when the memory is correlated with previously delivered records. Independence of the fresh arrival is crucial.

Let $`\varepsilon_{j,a}=\|\eta_{j,a}-\sigma_a\|_1/2`$, $e=N^{-1}\sum_{j,a}p_a\varepsilon_{j,a}$ and $\Delta=\sum_a p_a[S(\sigma_a)-S(\rho_a)]$. For record dimension $n\ge2$ put $x=\min(e,1-1/n)$ and $g_n(e)=h(x)+x\ln(n-1)$. This monotone concave envelope follows from [Audenaert's sharp entropy continuity inequality](https://arxiv.org/abs/quant-ph/0610146). Jensen's inequality gives

$$
 0\le N^{-1}\sum_j I_j\le B_N=\Delta+g_n(e)+\ln(d)/N .
$$

A negative upper bound is an impossibility certificate for the requested task. For arbitrarily long protocols with mean error tending to zero and fixed memory size, $\Delta\ge0$. If the reverse task is achievable in the same sense with the same input weights and possibly different apparatus, then $\Delta=0$. A cycle of such tasks works too. A single task with known equal average entropies needs no reverse assumption.

**Information among the records.** For a single letter, let $\omega$ be the total final state, including all output registers and memory. Unitarity and fresh independent inputs imply

```math
 \sum_j I_j =
 \underbrace{\sum_j S(\eta_j)-S(\omega_{R^N})}_{\text{total correlation of outputs}}
 + I(R^N:C)_\omega .
```

This global expression, with the entropy telescope on the right of the earlier identity, also works for a collective block unitary. In particular, at exact output marginals, the total correlation lies between $N\Delta-2\ln d$ and $N\Delta+\ln d$. For the lower bound use $I(R^N:C)\le 2 S(\tau_N)$ and $S(\tau_0)+S(\tau_N)\le2\ln d$. This measures quantum dependence. Measuring just the individual energies need not reveal it all.

## 4. Exact conclusion from vanishing mean error

**Streaming equivalence theorem.** Suppose $\Delta=0$ and arbitrarily long closed protocols have $e\to0$, with the same finite $H,K$ and the stated fresh inputs. There exists a single unitary $V$ on the record, commuting with $H$, with $V\rho_aV^\dagger=\sigma_a$ for all letters. Conversely such a unitary suffices. This requires no lower bound on memory occupation, no stationarity, no exact successes and no independent output assumption.

**Proof with a finite estimate.** For a word of $m$ letters $a_1,\ldots,a_m$ and real times $t_1,\ldots,t_m$ put

```math
 F_\rho=\mathrm{tr}\,\prod_{\ell=1}^m(e^{it_\ell H}\rho_{a_\ell}),\qquad
 G_j=\mathrm{tr}\,\prod_{\ell=1}^m(e^{it_\ell K}\tau_j).
```

Shift $K$ by its spectral midpoint so that $`\|K\|_{\rm op}=J/2`$. This does not change commutation. Quantum Pinsker plus the triangle inequality bounds

```math
 \|\xi_{j,a}-\sigma_a\otimes\tau_j\|_1\le
 \sqrt{2 D(\xi_{j,a}\Vert \eta_{j,a}\otimes\tau_j)}+2\varepsilon_{j,a}.
```

The corresponding joint trace word in $\xi_{j,a_\ell}$ is exactly $F_\rho G_{j-1}$ by conservation and product input. Replacing the states by $\sigma_{a_\ell}\otimes\tau_j$ gives $F_\sigma G_j$. Every remaining factor is an operator norm contraction, so telescoping the replacements costs at most the sum of the displayed trace norm errors over the $m$ letters. After averaging over uses, each fixed letter costs at most $\sqrt{2B_N/p_a}+2e/p_a$. No simultaneous preparation of multiple unknown states is being assumed here. These are identities of the maps on required inputs.

Near zero, $`G_j(0)=\mathrm{tr}\,\tau_j^m\ge d^{1-m}`$. Replacing its exponentials by identities one at a time gives $|G_j(t)-G_j(0)|\le (J/2)\sum_\ell |t_\ell|$ because at least one density factor has trace norm one. Hence $`\mathrm{Re}\,G_j(t)\ge c=d^{1-m}-(J/2)\sum_\ell|t_\ell|`$. Sum the joint-word comparison over steps. Its memory term telescopes to the endpoints. Since $|F_\sigma|,|G_j|\le1$, for every $c>0$ we obtain

$$
 |F_\rho-F_\sigma|\le
 \frac{\displaystyle 2/N+\sum_{\ell=1}^m
       \big(\sqrt{2B_N/p_{a_\ell}}+2e/p_{a_\ell}\big)}{c}.
$$

At fixed word length this tends to zero on a neighbourhood of zero. Equality of derivatives there yields equality of every trace word in $H$ and the density matrices, including adjoints since the matrices are Hermitian. The simultaneous trace criterion explained in [Carrier](Carrier.md) supplies exactly the asserted single unitary. This is an algebraic existence assertion. It does not provide a controlled implementation or a dimension-independent tomography procedure.

## 5. An explicit speed bound for a single letter

The mean energy change of one record equals the opposite change of the memory mean. Summing over uses, and allowing output error, gives

$$
 |\mu_\rho-\mu_\sigma|\le J/N+Le,\qquad
 \mu_\eta=\mathrm{tr}(\eta H).
$$

Let $w_j$ be the energy variance of the memory after step $j$. At each step the variance of the fresh product input is preserved. Thus

```math
 N v_\rho-\sum_j v_{\eta_j}
 =w_N-w_0+2\sum_j\mathrm{Cov}_{\xi_j}(H,K).
```

The variance is the minimum of $`\mathrm{tr}\,\eta(H-xI)^2`$ over $x$ in the spectral interval of $H$. Hence $|v_{\eta_j}-v_\sigma|\le L^2\varepsilon_j$. Using section 2, Cauchy–Schwarz over steps and $0\le w_j\le J^2/4$ gives

$$
 |v_\rho-v_\sigma|\le
 L^2 e+\frac{J^2}{4N}+J\sqrt{2(v_\sigma+L^2 e) B_N}.
$$

For the difference of the second moments add $(|\mu_\rho|+|\mu_\sigma|)(J/N+Le)$. The bounds can be applied separately to each momentum setting with its own calibrated errors. For $H(s)=M+sB(u)$ and the same states at $s=0,\pm h$, the sum of the two outer second-moment bounds plus twice the central one, divided by $2h^2$, bounds $|\mathrm{tr}((\rho-\sigma)B(u)^2)|$. For arbitrary alphabet protocols the word bound in section 4, rather than this single-letter variance formula, should be used.

At zero error the same variance bound gives a lower information cost when $J>0$ and $v_\sigma>0$,

```math
 \Delta\ge
 \frac{(\,|v_\rho-v_\sigma|-J^2/(4N)\,)_+^2}{2 J^2 v_\sigma}
 -\frac{\ln d}{N}.
```

The ternary example realizes the asymptotic coefficient near equality. A closed bounded standard cannot keep performing the unequal-variance task at vanishing entropy cost. When a reset exports entropy or work outside the accounted system the hypothesis fails. A proof that a physical community must supply the stated reciprocal conversions, and a justification of the sector coverage needed to turn moment equality into a universal geometry, remain open.
