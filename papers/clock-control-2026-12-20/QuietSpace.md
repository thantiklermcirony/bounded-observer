# A pulse forces a small gap in the local checks for silence

[Illustrated guide](What-the-Sensor-Keeps.pdf) · [Start with the measurement](Quiet.md) · [Earlier circuit bound](Range.md) · [Tidal interpretation](Tides.md) · [Measurement errors](Tolerance.md) · [Lean algebra](QuietSpace.lean) · [Computations](QuietSpace.py) · [Output](QuietSpace.txt)

**Question.** Could the right response and the right quiet readings coexist in an array of finite systems if only some states are physically allowed?

**Result under the conditions below.** A large enough box rules out a whole class of implementations, including arbitrary commuting local pass tests for the quiet readings. In the more general case the tests can interfere. Then there have to be states outside the space that passes perfectly, yet close to passing every test. A sum of local failure probabilities has a small first positive eigenvalue. Even exponentially many perfectly passing states cannot avoid the bound at fixed local dimension.

This is a statement about the **checks on the idle probes**. The operator that counts failures need have no relation to the energy or to the clock that advances the system. The derivation starts from the specified wave response. It neither derives that response from finite memory nor demonstrates it in a physical vacuum.

## 1. Result and a measurement

Take a periodic cube of side $L$ and volume $V=L^3$. Distances count cells in the maximum norm with periodic wrap. No physical length is assigned to a cell. Matrices act on a finite-dimensional Hilbert space. They can be restrictions to an invariant physical sector. Operators assigned to disjoint regions must commute there. We use the following data.

* Six Hermitian input probes $X_i(x)$ and six evolved readouts $Y_j(y)$ in the staggered convention of [LocalTensor](LocalTensor.md). Labels $i,j$ run over the six independent components. Radii are at most $a,b$ respectively, with $a\le b$. All probe norms are at most $B>0$ after scalar shifts.
* A finite family of local orthogonal projectors $Q_z$ of radius at most $d$. The label includes its centre and any type index. They represent failures. Let $P$ be the orthogonal projector onto the common kernel, with rank $D\ge1$. The tested state is supported on $P$.
* For each elementary gradient $G\xi$ on either side, $X(G\xi)P$ and $Y(G\xi)P$ are scalar multiples of $P$. For the input trace $T(x)=X_{11}(x)+X_{22}(x)+X_{33}(x)$, require $T(x)P=t_x P$. Only the input needs this trace condition. The conditions concern actions on vectors, including the absence of transitions out of $P$ for those particular combinations. The individual probes may take a state out of $P$.

Such checks exist whenever the corresponding local connected variances vanish in the state. Use the complement of the projector onto the observed eigenvalue of each local combination. A zero variance means the state is supported on that eigenspace. Stationarity supplies the later gradient tests from the initial ones. If the gradient identities already hold on an invariant physical space, only the input trace tests are needed there. No tensor basis of the restricted space, preparation circuit or translation invariance is assumed.

Write $w(y,x)$ for the fourth power of the signed shortest displacement along axis 2. Its value is unambiguous at an antipode. With the kick and readout convention of [Quiet](Quiet.md) define
$$
 F=\frac{i}{V}\sum_{x,y}w(y,x)[Y_{11}(y),X_{11}(x)],\qquad f=|\langle F\rangle|.
$$
This is one spatial moment of a measured impulse kernel, averaged over all input origins. The calibrated first-tick comparison gives $f=3$ on $L>4$. Its axial polynomial is $(2-2\cos\kappa)^2/8$, with coefficients $(1,-4,6,-4,1)/8$. The fourth derivative at zero is three. With separated matched pulses at lag $n$ as in [Tides](Tides.md), $f=3n$ provided the indicated spatial response fits without wrap. An observed lower bound on $f$ can replace the model value. Simultaneous errors on the individual derivatives propagate with weights $w/V$.

### Compatible checks

**[P]** If the $Q_z$ commute pairwise and
$$
 L>4(a+b+2d)+2,
$$
then $PFP=0$. For instance $a=2,b=3,d=2$ suffice for the contradiction at $L=39$ and above when gradient identities already hold and the trace tests commute. For local tests of all the gradients and the trace one may instead take $d=b+1=4$, giving the contradiction at $L=55$ and above if all those tests commute. These are sufficient sizes. Setting $P=I$ needs no extra check or radius.

### Interfering checks

**[P]** Let $H=\sum_z Q_z$, and let $\Delta$ be its smallest positive eigenvalue. Group checks into $g$ layers, each internally commuting. Write $\nu\ge1$ for an upper bound on the number of other checks failing to commute with any one check. Let

```math
 p=\max(1,\lceil\log_2 D\rceil),\qquad
 \epsilon_*=\frac{f^2}{130^2 B^4 p L^{15}} .
```

For any positive integer $m$ obeying $L>4(a+b+4dgm)+2$, a nonzero $f$ requires

```math
 \boxed{\Delta\le \nu^2\sinh^2\left(\frac{\log(4/\epsilon_*)}{2m}\right).}
```

There must be a nonempty complement of $P$. Here and below $\log$ without subscript is natural. The constants aim for a direct proof. For small boxes the numerical bound can be vacuous.

For a fixed finite local dimension with $\dim\mathcal H\le q^{L^3}$ for fixed $q$, $p=O(L^3)$ even with arbitrary degeneracy. For fixed $a,b,d,g,\nu,B$ and $f$ bounded away from zero, take $m$ proportional to $L$. The necessary gap is then $O((\log L)^2/L^2)$ or smaller. The estimates also tolerate polynomial growth of $B$ and $p$ and a polynomially small signal. A bounded number of checks of fixed support per cell gives bounded $g$ and $\nu$ by colouring the overlap graph. The result puts a condition on growing families of devices. The existence of a family attaining it is open.

## 2. A local polynomial identity

Use cell units with the actual half offsets of [Range](Range.md). A spatial difference evaluates at plus and minus one half. A profile annihilates gradients when pairing it with every symmetrized difference $G\xi$ gives zero. In a contractible coordinate box, a pure 11 setting with value $A+C v$ in coordinates $(u,v,w)$ is the gradient of
$$
 \left(u(A+C v)/2,\ -C u^2/4,\ 0\right).
$$
A pure 11 setting of $v^2$ is the sum of $G\xi$ and the trace setting $\phi I$, where
$$
 \xi_1=u(v^2+w^2)/4-u^3/12+u/48,\qquad
 \xi_2=v(-u^2+w^2)/4-v^3/12+v/48,
$$
$$
 \xi_3=-w(u^2+v^2)/4+w^3/12-w/48,\qquad
 \phi=(u^2+v^2-w^2)/2 .
$$
Direct differencing gives the claims, including all three mixed slots. The linear terms with denominator 48 correct the finite difference of a cube.

Here is a useful consequence. Let $K_{ji}(y,x)$ be a matrix-valued array annihilating gradients in both slots and the trace in the input. Suppose all nonzero pairs unwrap together around a centre $z$ so both centres lie within $2R$ of it and the lifted difference is the true short displacement. Assume $L>4R+2$. Expand $(y_2-x_2)^4$ in coordinates relative to $z$. Each term contains either an input power at most two or an output power at most one. Replace that factor in its 11 slot by the appropriate field above, evaluating on the torus with coordinates centred on $z$. All required neighbours fit in the chart. The terms vanish separately after summing against $K$. Thus the fourth moment vanishes. This uses identities in **independent** slots before any translation average.

For later use allow exceptional pairs, where the chart may fail, and suppose every entry of $K$ there has norm at most $e$. The same replacements still sum to zero globally. Indeed each replacement is a periodic gradient or a periodic gradient plus trace. For a power of degree $j$ the fields have component magnitudes at most $L^{j+1}$ for $\xi$ and $2L^j$ for $\phi$ on centred coordinates. The six absolute coefficients of the replacement sum to at most $30L^{j+1}$, even across a seam. The other, unreplaced factor costs at most $L^{4-j}$. The five binomial coefficients sum to 16. Including the original weight gives a discrepancy of at most $481L^5$ per exceptional pair. Thus

```math
 \left\|\frac1V\sum_{x,y} w(y,x) K_{11,11}(y,x)\right\|\le 481 L^8 e .
```

## 3. Separate transitions out of the quiet space

Write $\bar X=PXP,\bar Y=PYP$ on the range of $P$. Let $A$ be a Hermitian linear combination of products of at most $k$ layers of pass projectors $I-Q_z$. Within each layer all factors commute. The coefficients sum to one and the empty product is allowed. Put

```math
 R=a+b+2dk,\qquad
 \epsilon=\max_{i,x}\frac{\|(A-P) X_i(x)P\|}{B}.
```

Assume $L>4R+2$. The error is needed only on input excitations. We will take $0\le\epsilon\le1$. If every check commutes, $A=P$ in one layer. The case without checks uses $A=P=I$.

Consider $P Y_j(y)(I-A) X_i(x)P$. For each word $V_s\cdots V_1$ of individual pass factors use
$$
 I-V_s\cdots V_1=\sum_{\alpha=1}^s Q_{z_\alpha} V_{\alpha-1}\cdots V_1 .
$$
Each summand in the resulting kernel annihilates input and output gradients and the input trace. A scalar action on $P$ leaves a failure projector acting on a passing vector on one side. The output must be within $b+d$ of $z_\alpha$. The input must be within $a+d+2d(k-1)$ of it. To see the latter, apply the earlier complete layers to $X_i(x)P$. Within a commuting layer move every factor disjoint from the current support rightwards, where it fixes $P$. The remaining factors enlarge the radius by at most $2d$. In the last partial layer commute $Q_{z_\alpha}$ through the preceding factors in its own layer before using disjointness. These arguments concern operator products, with no assumption on correlations in the state.

Both profiles therefore fit the chart at the failure centre, and every contributing separation is at most $R$. Section 2 kills the weighted sum of this kernel, including for arbitrary signs in the linear combination. The adjoint has the same cancellation. For $k=0$ the kernel is zero directly.

Inserting $I=P+(I-P)$ between the two operators in a commutator, put
$$
 S=\frac{i}{V}\sum_{x,y} w(y,x)[\bar Y_{11}(y),\bar X_{11}(x)] .
$$
Replacing $I-P$ by $I-A$ in the complementary terms costs at most $2B^2\epsilon$ per pair. Hermiticity gives the same estimate for the reversed product. It follows that

```math
 \|PFP-S\|\le 2B^2 L^7\epsilon .
```

Also, at distance greater than $R$, the uncompressed pair commutes and each word contribution to the complementary kernel vanishes. Thus

```math
 \|[\bar Y_j(y),\bar X_i(x)]\|\le 2B^2\epsilon .
```

The same holds with an input in place of the output since $a\le b$. No commutation estimate for two outputs is needed.

## 4. Why an apparently central response must be small

For an arbitrary input $Z=\bar X_h(z)$ form
$$
 K_{ji}(y,x)=[Z,[\bar Y_j(y),\bar X_i(x)]].
$$
The compressed gradients and input traces are scalar. Thus $K$ obeys both cancellation conditions of section 2. Call a pair good if its separation is at most $R$ and at least one centre is within $R$ of $z$. Lift that centre first and its partner second. Both lifts are within $2R$, and uniqueness in the chart makes the difference the short one. For other pairs, either the inner bracket is small by section 3, or both inputs to that bracket nearly commute with $Z$. In the latter case use the Jacobi identity. In both cases $`\|K_{ji}(y,x)\|\le8B^3\epsilon`$. Section 2 gives

```math
 \|[Z,S]\|\le4096 B^3 L^8\epsilon=:c .
```

When $\epsilon=0$, this suffices. Multiply the defining sum for $S$ by $S$ and take its matrix trace. By cyclicity each summand contains a bracket of an input with $S$, so $\mathrm{Tr}(S^2)=0$. Hermiticity gives $S=0$. This proves the commuting result. It also proves the obstruction for any exact pass projector of the stated bounded layer form. Finiteness here is substantive. A trace per unit volume on an infinite algebra has not been assumed.

**Controlling a large quiet space.** The same argument with even powers avoids a factor proportional to the entire dimension. Write $M_j=\mathrm{Tr}|S|^j$ for $j>0$ and $M_0=D$. For $q\ge1$ insert the defining sum in $\mathrm{Tr}(S^{2q})$. Cyclicity replaces each term by the trace of $[\bar X,S^{2q-1}]\bar Y$ times its coefficient. Expand the power commutator. Each of its $2q-1$ terms has trace of magnitude at most $c B M_{2q-2}$.

For clarity, in an eigenbasis of $S$ the absolute sum to bound has terms

```math
 |\lambda_i|^t|\lambda_j|^{s-t}
 |[\bar X,S]_{ij}|\,|\bar Y_{ji}|,\quad s=2q-2,\quad 0\le t\le s.
```

For $s>0$ bound the first two factors by the weighted arithmetic mean of $|\lambda_i|^s$ and $|\lambda_j|^s$ with first weight $t/s$. For each fixed row or column, Cauchy–Schwarz bounds the sum of the other two factors by $cB$. For $s=0$ only the row bound is needed. The sum of absolute coefficients in $S$ is at most $L^7$. Consequently

```math
 M_{2q}\le (2q-1)\,4096 B^4 L^{15}\epsilon\,M_{2q-2}.
```

Iterate to $q=p$. Since $D^{1/(2p)}\le\sqrt2$, we obtain

```math
 \|S\|\le128 B^2\sqrt{p L^{15}\epsilon},\qquad
 \|PFP\|\le130 B^2\sqrt{p L^{15}\epsilon}.
```

The last step uses section 3 and $\epsilon\le1$. In particular $`\epsilon\ge\epsilon_*`$ for **every** pass polynomial of the specified reach. With the empty word this also gives $`\epsilon_*\le1`$. A bound on the dimension enters only through its logarithm.

## 5. From filtering to states that almost pass

Let $U$ be one ordered sweep through all $g$ layers of pass checks and put $C=U^\dagger U$. The eigenspace of $C$ at one is precisely $P$, because every intervening projection must preserve the norm. The following estimate is the local projection argument of [Anshu, Arad and Vidick, Lemma 2 and Corollary 3](https://arxiv.org/pdf/1602.01210#page=3). For every vector $v$,

```math
 \langle Uv,H Uv\rangle\le \nu^2(\|v\|^2-\|Uv\|^2).
```

Indeed let $\delta_i$ be the norm discarded at step $i$ on that vector. The sum of their squares is the total squared norm loss. Immediately after step $i$, its own failure amplitude is zero. A later commuting pass cannot increase that amplitude. A later noncommuting pass increases it by at most its own $\delta_j$. Square the sum of at most $\nu$ such terms using Cauchy–Schwarz, then sum over $i$. Each $\delta_j$ enters at most $\nu$ of those sums. This gives the inequality.

We use polynomial filtering as in [Gosset and Huang, Correlation Length versus Gap in Frustration-Free Systems](https://arxiv.org/pdf/1509.06360#page=2). Here the filter must control a weighted commutator rather than a single two-point function. For any $\eta>0$ choose the degree $m$ polynomial
$$
 A=\frac{T_m(2(1+\eta)C-I)}{T_m(1+2\eta)},\qquad T_m(\cos t)=\cos(mt).
$$
It equals one on $P$. On $0\le C\le1/(1+\eta)$ the absolute multiplier is at most

```math
 \frac1{\cosh(2m\,\mathrm{arsinh}\sqrt\eta)}
 \le 2\exp(-2m\,\mathrm{arsinh}\sqrt\eta).
```

This follows from $T_m(\cosh t)=\cosh(mt)$. From there to one the absolute multiplier stays at most one. The expansion in powers of $C$ has coefficients summing to one and uses at most $k=2gm$ layers. Their magnitudes never enter section 3.

Set $`\eta=\sinh^2(\log(4/\epsilon_*)/(2m))`$. The displayed bound is now $`\epsilon_*/2`$. Let $E$ be the spectral projection of $C$ for the **open** interval $(1/(1+\eta),1)$. By section 4 and the triangle inequality,

```math
 \max_{i,x}\|E X_i(x)P\|\ge B\epsilon_*/2 .
```

Thus a single local input has some overlap with a slow component on at least one passing vector. This vector need not be the originally tested state. Choose a nonzero such component $v$. Then $Uv$ is orthogonal to $P$ and $`\|Uv\|^2>\|v\|^2/(1+\eta)`$. The sweep inequality makes the failure sum in the normalized $Uv$ at most $\nu^2\eta$. This proves the claim and explicitly distinguishes an almost passing state from a different perfectly passing state.

### Imperfect preparation with known checks

If the projectors and their nonempty joint space are established independently, one can allow the actual state $\rho$ to leave that space. Write $e=\mathrm{Tr}(\rho H)$ and $f_{\rm obs}=|\mathrm{Tr}(\rho F)|$. Let $s=a+b$. Locality gives $`\|F\|\le K=2B^2(2s+1)^3 s^4`$ by counting noncommuting pairs and bounding their weights. Then
$
 f_{\rm obs}\le \|PFP\|+2K\sqrt{e/\Delta}.
$
Indeed $I-P\le H/\Delta$. Purify the state and project its system part by $P$. The squared overlap with the normalized projected vector is $\mathrm{Tr}(\rho P)$. The difference of the two rank-one density matrices has opposite eigenvalues of magnitude $\sqrt{1-\mathrm{Tr}(\rho P)}$ on their span. This bounds the change of the expectation by the displayed error. With zero overlap the inequality holds directly. If the checks commute and the size condition holds, the first term vanishes and any nonzero gap is at least one. Thus $e\ge(f_{\rm obs}/(2K))^2$ for $K>0$. With no failed subspace the response is zero. This is a bound on the **total** failure expectation. It can be loose. It is not a noise model for uncertain operators.

### A small gap on its own is insufficient

Take a periodic spin chain with even length $L\ge 8$ and project each adjacent pair onto its symmetric subspace to pass. In the one-excitation subspace a pass averages the two amplitudes. Sweep first over even bonds and then odd ones. Start with amplitudes equal on each even pair $j$, proportional to $\cos(4\pi j/L)$. After both layers, applying the even layer again gives the initial vector times $\cos^2(2\pi/L)$. This follows from the three-point average with weights $1/4,1/2,1/4$ on the pairs. In the normalized swept vector the sum of failure probabilities is $\sin^2(2\pi/L)$ since the odd bonds already pass. The vector is orthogonal to the passing uniform mode. This illustrates the slow mode in the proof. This chain supplies no three-dimensional tensor response.

For a separate scale illustration take $a=2,b=3,d=1,g=\nu=2,B=1,f=3$ and use $p=L^3$ as an upper bound on the logarithmic dimension. The finite inequality gives gap ceilings about 1.77 at $L=4096$, 0.1305 at $L=16384$, and 0.01039 at $L=65536$. The parameters are hypothetical. They do not describe the spin chain or an experiment.

## 6. What would change the conclusion?

The stationary wave vacuum supplies the target readings in the comparison. It uses unbounded oscillators and a transverse projection. A physical detector has to justify the support of the actual conjugate probes, gain, and the gradient and trace tests. Exact zero variances cannot be certified by a finite run. [A different finite test with errors](Tolerance.md) excludes a specified class of shallow preparations. It does not certify this gap theorem with noisy constraints. A small gap of the failure sum alone supplies no matching dynamics, particle content, physical energy spectrum or continuum limit.

[QuietSpace.lean](QuietSpace.lean) checks twelve algebraic steps including the finite matrix vanishing argument, splitting a compressed commutator, Jacobi and the staggered polynomial identities. The support, trace-power and spectral arguments are written proofs. [QuietSpace.py](QuietSpace.py) checks the coordinate replacements, a counterexample to simply discarding transitions out of the space, the power estimate and filter, and finite size examples. [Transcript](QuietSpace.txt).

**Next measurement.** [Two meters](Pair.md) compares the joint test with separate controls. [Actuator](Actuator.md) gives a positive source history and [Radiate](Radiate.md) tracks the escaping record. [Soft](Soft.md) treats bounded probes at minimum noise without a restriction on preparation depth.
