# Can an unseen part hold the answer still?

**Daniel John Murray · Bounded Observer R544 · Testing isolation**

[Matrix checks](spectator.py) · [Transcript](spectator.txt)

The readers may have identified three systems while a fourth silently ties them together. Here is a way to test for such couplings without touching the fourth part. The quantitative result requires an upper bound on the **whole** energy range.

## 1. One wait

Assume six corrected, controllable Weyl operators identify three matrix factors. In some basis the space is $(\mathbb C^3)^{\otimes 3}\otimes\mathbb C^r$ with arbitrary finite $r\ge1$. Operators on factor $i$ alone form $\mathcal A_i$. Write $W_{u,v}=Z^uX^v$ with indices modulo three, $ZX=\omega XZ$, $\omega=e^{2\pi i/3}$ and $Z^3=X^3=I$. Use normalized full trace $\tau$ and $`\|B\|_2^2=\tau(B^\dagger B)`$. If central phases were corrected algebraically, implementing or evaluating those corrected words is additional work. The same factors must be used for storage and testing.

Take a repeatable autonomous evolution $U_t=e^{-itH}$ and write $H=H_0+\Gamma$ by orthogonal projection. Here $H_0$ is the sum of an arbitrary residual Hamiltonian, including the scalar, and three single-register traceless Hamiltonians. Thus $\Gamma$ contains every interaction between registers and every coupling to the residual system. Use units with $\hbar=1$. Assume an independently justified upper bound $\Lambda>0$ on the largest minus smallest eigenvalue of $H$.

For each $i$ and $P=Z_i,X_i$ ask what fraction of its evolved operator remains in $\mathcal A_i$. Sum the missing fractions

$$
 L(t)=\sum_{i,P}\left(1-\sum_{(u,v)\ne(0,0)}
 |\tau(W_{u,v;i}^\dagger U_t^\dagger P U_t)|^2\right).
$$

This takes **48 complex returns at a single wait**. The identity term vanishes by tracelessness. Each expectation can require many trials. Comparing coherent paths $P U_t$ and $U_t W_{u,v;i}$ suffices. Both paths evolve forwards. No second copy is required. The comparisons need full tracial weighting, for instance a maximally mixed joint input.

**The bound.** For $0<\Lambda |t|<\pi$, with $\mathrm{sinc}(x)=\sin(x)/x$,

```math
 3 t^2\mathrm{sinc}^2(\Lambda |t|)\|\Gamma\|_2^2
 \ \le L(t)\le\
 18 t^2\|\Gamma\|_2^2.
```

Exact zero loss forces independent evolution at **all** times. Given simultaneous complex estimates with error radii $e_j$, replace each $|z_j|$ by $\max(0,|\widehat z_j|-e_j)$ in $L$ to get an upper confidence bound. Divide by the left coefficient to bound squared interaction strength. Duhamel's formula then bounds $`\|U_s-e^{-isH_0}\|_2`$ by $`|s|\|\Gamma\|_2`$. This controls errors in normalized tracial returns by telescoping repeated uses. There is no uniform worst-input guarantee with unknown $r$.

## 2. Why two probes per register suffice

Fix one register and let $E$ project orthogonally onto its matrix algebra by normalized partial trace with identity restored. The channel $T(B)=E(U_t^\dagger B U_t)$ on the local algebra is unital and trace preserving. For local unitary $P$ its missing fraction is $`1-\|T(P)\|_2^2`$.

Expand $U_t=\sum_a\sqrt{\lambda_a} A_a\otimes B_a$ by singular value decomposition across this register and the rest, using orthonormal operators in normalized trace. The weights sum to one. Thus $T(P)=\sum_a\lambda_a A_a^\dagger P A_a$, and $T^\dagger T(P)=\sum_{a,b}K_{ab}^\dagger P K_{ab}$ with $K_{ab}=\sqrt{\lambda_a\lambda_b} A_b A_a^\dagger$. Expanding squares gives

```math
 1-\|T(P)\|_2^2=\frac12\sum_{a,b}\|[K_{ab},P]\|_2^2.
```

Expand the $K_{ab}$ in the nine Weyls. Let $k_w$ be the sum over $a,b$ of squared coefficients at index $w=(u,v)$. Then $\sum_w k_w=1$ and $k_0=\sum_a\lambda_a^2$ by orthonormality. A noncommuting pair of Weyls contributes squared factor $|1-\omega|^2=3$. Distinct input words shift to distinct output words for each fixed probe. A nonidentity word fails to commute with six of the nine probes, and with $m(w)=\mathbf 1_{u\ne0}+\mathbf 1_{v\ne0}$ of our two probes. Consequently the loss averaged over all nine probes is $F_i=1-\sum_a\lambda_a^2$, while the measured sum on this register is $(3/2)\sum_w m(w)k_w$. With $F=\sum_i F_i$,

$$
 \tfrac32 F\le L\le 3F .
$$

**Even for a single unknown gate.** View the gate as a normalized vector in the tensor product of the four operator spaces. Its largest squared Schmidt coefficient on cut $i$ is at least $\sum_a\lambda_a^2$. Project onto its leading vector on each of the three separate local spaces. These projections commute, so joint success is at least $1-F$ by the union bound. After normalization the resulting vector is a product, with overlap at least $\sqrt{\max(0,1-2L/3)}$ after adjusting phase. If this bound vanishes any product with nonnegative overlap suffices. The closest unitary to such a product in Hilbert–Schmidt norm may be chosen as a product of unitary polar factors, by taking tensor products of the individual singular value decompositions. Its error from the product is at most the error of the original gate from the product. Hence the triangle inequality puts a product unitary within

$$
 2\sqrt{2-2\sqrt{\max(0,1-2L/3)}}
$$

of the gate in normalized norm. This statement needs no energy bound and concerns only the gate tested.

## 3. From one wait to the generator

On the Hilbert space of operators let $K(B)=[H,B]$ and $A_t=e^{itK}$. For the orthogonal projector $E_i$ onto register $i$, the **ordinary**, unnormalized squared Frobenius norm on superoperators satisfies

```math
 18 F_i(t)=2\|(I-E_i)A_t E_i\|_{\mathrm F}^2
 =\|[E_i,A_t]\|_{\mathrm F}^2 .
```

The first equality sums the nine squared residuals from section 2. The second follows because the two off-diagonal blocks of a unitary have equal squared Frobenius norm. The eigenvalues of $K$ are energy differences in $[-\Lambda,\Lambda]$. For any two of them $x,y$,

$$
 |t|\mathrm{sinc}(\Lambda|t|)|x-y|
 \le |e^{itx}-e^{ity}|\le |t||x-y|.
$$

This uses monotonicity of sinc on $[0,\pi]$. Apply the bounds entry by entry to the commutator with $E_i$ in an eigenbasis of $K$.

Let $\Gamma_i$ include all terms of $\Gamma$ active on register $i$, meaning the component traceless there. Only these terms send a local word outside $\mathcal A_i$ by commutation. All such commutators have zero partial trace over the other parts. Expand $\Gamma_i$ in the eight nonidentity local Weyls with operator-valued coefficients on the complement. Summing over all nine input words again gives six noncommutations with squared factor three per coefficient. Since $K$ is self-adjoint on operators,

```math
 \|[E_i,K]\|_{\mathrm F}^2
 =2\sum_w\|[\Gamma_i,W_{w;i}]\|_2^2
 =36\|\Gamma_i\|_2^2.
```

Every interaction term is active on one, two or three of the visible factors. These supports are orthogonal after decomposing each operator space into scalar and traceless parts. Hence $`\|\Gamma\|_2^2\le\sum_i\|\Gamma_i\|_2^2\le3\|\Gamma\|_2^2`$. Combining the inequalities proves the result.

## 4. A six-setting validation test

First fit or specify a candidate product of three local unitaries $V$ at the chosen wait. Freeze it before validation. Draw $P$ uniformly among the six generators. Compare two coherent paths $P U_t$ and $U_t V^\dagger P V$ with equal phase. The mean probability of the negative control outcome is

```math
 p=\tfrac1{24}\sum_P\|U_t^\dagger P U_t - V^\dagger P V\|_2^2
 \ \ge L(t)/24.
```

Indeed $V^\dagger P V$ is one particular local approximation. Every such approximation costs at least the orthogonal projection error. For $t=\pi/(2\Lambda)$ this gives $`p\ge\|\Gamma\|_2^2/(8\Lambda^2)`$. Independently repeating the randomized validation **598 times** gives probability at most $(199/200)^{598}<0.05$ of no failures if $`\|\Gamma\|_2\ge\Lambda/5`$. The exact independent model with a correct fit never fails ideally. Wrong local fits can also cause failures. The six settings require local synthesis, a calibrated path comparison and an independently bounded energy range. This count excludes fitting and calibration. It concerns strong interactions in an already identified division, a different question from establishing dimension.

If the same fixed input density $\rho$ is only known to obey $\rho\ge a I/(27r)$, the failure lower bound for this comparison is multiplied by $a$ by positivity of each squared path difference. An absolute downward calibration allowance $b$ reduces that probability bound to $\max(0,a/200-b)$ for the displayed alternative. The zero-failure bound becomes $(1-\max(0,a/200-b))^N$ for $N$ trials when the promise holds conditional on all earlier observations. A promise with $a=0$ gives no guarantee against a coupling confined to unseen inputs.

## 5. Sharp examples and limitations

* Let $R=\mathrm{diag}(1,1,-1)$ act on the first register, and $S=\mathrm{diag}(1,-1)$ on a residual qubit. For $H=R\otimes S$ with identities suppressed, $\Lambda=2$ and $`\|\Gamma\|_2^2=8/9`$. The first local channel is $T(P)=\cos^2(t)P+\sin^2(t)RPR$. Only the shift loses weight, giving $L=(2/3)\sin^2(2t)$, exactly the lower curve. At $\Lambda t=\pi$ the evolution is a product gate despite a real coupling. With clocks alone it would pass at every wait.
* With $Q=(ZX)^{\otimes3}$ and $H=Q+Q^\dagger$, all six probes see the squared factor three. Thus $`L(t)/(t^2\|\Gamma\|_2^2)\to18`$. The upper coefficient is sharp.
* Without an energy bound, exact zeros at two nonzero waits with irrational ratio suffice. The times for which all three local algebras are preserved form a closed subgroup of the line. Two such times generate a dense subgroup, forcing zero loss at every small time. Approximate zeros need not do this. Taking $H=(\pi q/2)R\otimes S$ gives zero loss at time one and arbitrarily small loss at $\sqrt2$ along the integer solutions of $p^2-2q^2=-1$, while the interaction grows.
* With $H=R\otimes|0\rangle\langle0|$ on a residual system of size $r$, the loss at $\pi/2$ is $8(r-1)/(3r^2)$. It vanishes in the large-$`r`$ limit. Yet the two conditional operations on a balanced superposition of the first and third levels give orthogonal states. Full tracial control bounds an average. It cannot protect every prepared message uniformly with unknown $r$.

## 6. Optional short-time reconstruction

If slopes and curvatures are available, **18 functions** suffice. The six real curvatures $`-\mathrm{Re}\,\frac{d^2}{dt^2}\tau(P^\dagger U_t^\dagger P U_t)|_{t=0}`$ give $`\|[H,P]\|_2^2`$. For each register and each $w=(u,v)$ in $`\{(1,0),(0,1),(1,1),(1,2)\}`$, choose $p=(0,1)$ if $u\ne0$, otherwise $p=(1,0)$. The complex slope

```math
 b'_{i,w}(0)=\left.\frac{d}{dt}\tau(W_{w+p;i}^\dagger U_t^\dagger W_{p;i} U_t)\right|_{t=0}
 =i(\omega^{-v p_1}-\omega^{-u p_2})\tau(W_{w;i}^\dagger H)
```

recovers the indicated local coefficient. Hermiticity supplies its partner at $-w$. Subtract $`2\sum_{i,w}m(w)|b'_{i,w}(0)|^2`$ from the sum of the curvatures. The subtracted quantity is exactly the local contribution, using the factor three and the two opposite indices. What remains is $`\sum_{i,P}\|[\Gamma,P]\|_2^2=\lim_{t\to0}L(t)/t^2`$. Slopes determine the local spectra up to shifts even when interactions survive. Only after testing isolation can one interpret those spectra as governing separate readers. Obtaining derivatives is itself a limiting assumption.

## 7. What this permits

Exact autonomy lets the earlier storage argument run on the three visible factors. The hidden dynamics then drops out after taking the reduced state, even for initially correlated inputs. The decoder, capacity checks and preparations must refer to those visible factors. If a capacity trace is measured jointly, the visible trace for $K^\dagger K\otimes I_r$ is $27\tau(K^\dagger K\otimes I_r)$. The other message conditions and the reason to attain maximal storage remain separate. Ordinary measurement statistics do not automatically grant the ordered complex traces used here.

The relation between algebraic scrambling and interaction strength was developed by [Zanardi, Dallas, Andreadakis and Lloyd](https://arxiv.org/abs/2212.14340). See also [Zanardi and Lewis on leakage geometry](https://arxiv.org/abs/2612.07803) and [Wang on unitary property testing](https://arxiv.org/abs/1110.1133). The calculation here specializes to two generators per three-level factor, a finite-wait lower bound and an explicit residual system. No priority claim or physical validation is made.

Run **python -B spectator.py** with Python 3.11 and NumPy. The checks use floating-point matrices for identities, inequalities and counterexamples, and integers for the trial threshold. They do not certify the continuous theorem by enumeration.
