# What a warm reader can see

**Daniel John Murray · R394 · Written proof and synthetic checks**

[Inside the dynamics](../Draft-R393/Inside.md) · [Energy record](../Draft-R393/Pointer.md) · [Checks](storage.py) · [Output](storage.txt)

A finite memory has two sizes. One counts its possible configurations. The other counts how many **additional** distinctions it can carry once its initial thermal uncertainty is paid for. The second size sets an exact limit on one family of observations. It can be reached even when the proposed energy transfer is too large to fit the memory at that entropy.

Two different restrictions matter. Here each reader site has bounded dimension and bounded incident energy in its **own** generator. The joint coupling still has arbitrary order with bounded operator norm. The proof uses that freedom. A restriction on the number of sites the coupling can touch at once poses a separate problem.

## 1. Which question has an exact answer?

Use natural logarithms, thermal units, $`\tau_H=e^{-H}/\mathrm{Tr}\,e^{-H}`$ and $`\mathrm{tr}_d=\mathrm{Tr}/d`$. As in [R393](../Draft-R393/Inside.md), the reference has $A_0=-G\sum_{i=1}^n Y_i$ on $d=2^n$ dimensions, $G>0$, with $Y_i$ single-site Pauli operators. Compare it to any Hermitian $A$ on the same space. Both start tracial. Price the source by

```math
 C(A)=D(I/d\Vert\tau_A)=\mathrm{tr}_d A+\log\mathrm{tr}_d e^{-A}.
```

Give the reader $m=\lfloor rn\rfloor$ qubits, $r>0$, and a generator $B=\sum_e B_e$ with supports of size at most a fixed $k\ge1$. For every site $i$ impose

$$
 \sum_{e\ni i}\mathrm{osc}(B_e)\le w,\qquad
 \mathrm{osc}(H)=\lambda_{\max}(H)-\lambda_{\min}(H),\qquad 0\le w<\infty .
$$

There is no spatial metric. The reader starts independently in any $\sigma$ of price $C_R=D(\sigma\Vert\tau_B)=o(n)$, including states with correlations or coherence. Count every accessible preparation label in the reader. Charging the initial product relative to the Gibbs state of $A+B+K$ instead of the bare sum changes the total $C(A)+C_R$ by at most $2\eta$ by the mean-energy and log-partition bounds for $`\|K\|\le\eta`$.

Use one constant generator $A+B+K$ per run, implicit tensor identities, $\eta>0$ fixed. The same design runs on the reference. Allow arbitrary final measurements at a selected time $0\le t\le T_n$, where $\liminf T_n/n>0$ and $\log T_n=o(n)$. A sequence of rivals **passes** if total variation tends to zero for every sequence of allowed designs, measurements and times. For any family with a common sublinear price bound this includes uniformity over that family, by choosing a near-worst design at each $n$. No promise about a single inspection at an unknown late time is made here.

Write $h$ for binary entropy,
$I(q)=\log2-h((1+q)/2)$ and
$R_G(b)=\max_{0\le q\le1,\ I(q)\le b}(Gq-I(q))$.

**Theorem.** Suppose $B$ is diagonal in a product basis. It can include arbitrary classical interactions within the stated bounds. Then

$$
 \boxed{\inf_{\text{passing sequences}}\liminf_n C(A)/n
  =R_G(b_{\rm eff}),\qquad
 b_{\rm eff}=r[\log2-h(v)],\qquad v=(1+e^w)^{-1}.}
 \tag{1}
$$

In particular this covers every one-site generator. The result is an infimum. We allow *every* sublinear preparation budget without fixing its rate. The witnessing experiments need at most $2\log2$ nats of initial price. Section 6 gives the exact variational version for unrestricted quantum terms and a positive entropy floor.

For $G=w=r=1$ the reader has $0.693147$ nats of nominal space per clock and $0.110944$ nats of usable space. The forced source price drops from $\log\cosh 1$ to about $0.35117$ nats. These are model predictions about discrimination between generators.

## 2. Why correlations cannot give a free blank

Each Gibbs bit conditioned on all other bits has both probabilities in $[v,1-v]$, since changing the bit changes energy by at most $w$. Conditioning on just a prefix averages such laws. Thus $S(\tau_B)\ge m h(v)$, attained by independent gaps $w$. Also, for $\theta>0$, summing powers along the conditional probability tree gives

```math
 \mathrm{Tr}\,\tau_B^{1+\theta}
 \le [v^{1+\theta}+(1-v)^{1+\theta}]^m .
```

Put $s=h(v)$. For any fixed $`0<\delta<s`$, a projection $P$ of rank at most $\exp[m(s-\delta)]$ has Gibbs mass $p\le e^{-c_\delta m}$ for some $c_\delta>0$. Indeed Hölder gives $`p^{1+\theta}\le (\mathrm{rank}\,P)^\theta\mathrm{Tr}\,\tau_B^{1+\theta}`$ and the derivative at zero of the log bracket is $-s$. Measuring $P$ and using binary relative entropy gives

```math
 \mathrm{Tr}\,\sigma P\le(C_R+\log2)/\log(1/p)=o(1)
```

for nonzero $P$. This allows **any** eigenbasis of $\sigma$. Discard the eigenvalues of $\sigma$ above $e^{-m(s-\delta)}$. The discarded spectral subspace satisfies the rank bound, so the lost mass is $o(1)$. In particular $S(\sigma)\ge ms-o(n)$ in the limiting rate sense. A pure blank costs at least $m\log(1+e^{-w})$ by the same conditional probability bound on the largest Gibbs eigenvalue. Independent gapped bits in their ground state attain this.

For rivals agreeing outside a common reducing source subspace of fractional rank $f$, the deletion proof in [R393, equation (1)](../Draft-R393/Inside.md) now gives contrast at most

```math
 o(1)+f\left[1+4\eta T_n\,2^m e^{-m(s-\delta)}\right].
 \tag{2}
```

Indeed the retained joint input has operator norm at most $e^{-m(s-\delta)}/d$, preserved by either evolution. The deleted cross term has trace norm at most $`2\eta f d\,2^m`$. Integrating the trace-distance change for both installations gives the second term inside the bracket. The exceptional initial mass costs at most $f$ and the discarded part costs at most its mass.

If $b_{\rm eff}<\log2$, take any fixed $b'\in(b_{\rm eff},\log2)$ and fix $\delta$ sufficiently small. The [R393 alternatives](../Draft-R393/Layers.md) $`A_a=-GS+G(|S|-a)_+`$ with $S=\sum_iY_i$ and $a$ rounded up to the next allowed count above $nI^{-1}(b')$ have $f\le2e^{-nb'}$. They pass (2) and have limiting price $R_G(b')$. Let $b'$ decrease to $b_{\rm eff}$ to bound the infimum. For $b_{\rm eff}\ge\log2$ the reference itself suffices. When $w=0$, nonnegativity completes (1).

## 3. What fits, and what cannot be deposited?

Take $w>0$ and fix $`0<q<1`$ with $`I(q)<b_{\rm eff}`$. Let $P_q$ be the reference source layer with plus count nearest $n(1+q)/2$. Its rank $d_q$ satisfies $\log(d/d_q)=nI(q)+o(n)$ by Stirling. Put $M=m-2$ reader bits in the Gibbs state of independent gaps $w$. In the typical layers $|j-Mv|\le M^{2/3}$ the multiplicity $r_j=\binom Mj$ has $\log r_j=M h(v)+o(n)$ uniformly. The omitted mass tends to zero. Use a tag bit initially zero and a zero-energy control bit initially $|+\rangle$. Their price is at most $2\log2$.

Choose a fixed open interval $J$ with closure sufficiently near $rw(1/2-v)$ that, throughout it,

```math
 0<v+\chi/(rw)<1,\qquad r[h(v+\chi/(rw))-h(v)]>I(q).
 \tag{3}
```

Take $J$ bounded away from $Gq$ and zero by shrinking and moving within this open set. For each $\chi\in J$ take $\ell=\lfloor n\chi/w\rfloor$ and tag gap $n\chi-w\ell\in[0,w)$. The tagged reader layer of weight $j+\ell$ has energy exactly $n\chi$ higher than the untagged layer $j$. By (3) it can supply

$$
 a_j=\lceil d r_j/d_q\rceil
$$

orthogonal labels for every typical $j$ at large $n$. Different $j$ use disjoint layers. Use any fixed isometry $V_j$ from the entire source times the $r_j$ input labels into $P_q$ times those $a_j$ labels. In abstract label coordinates it is independent of $\chi$. The physical assignment of those labels changes with $\chi$. Let $V$ be their direct sum, zero elsewhere. Set $`K=\eta |1\rangle\langle1|_{\rm control}\otimes(V+V^\dagger)`$. The tag makes the initial and final spaces orthogonal, so $`\|K\|=\eta`$.

**Capacity is achievable as entropy gain.** On the normalized typical input, applying the isometry puts the source inside rank $d_q$. Joint entropy is preserved. Subadditivity forces the reader entropy to increase by at least $\log(d/d_q)$. This is a statement about the map. Its implementation as a real energy deposit demands a further test.

For this independent-gap memory, raising mean energy by $n\chi+o(n)$ allows final entropy at most $M h(v+\chi/(rw))+o(n)$ by subadditivity and concavity, counting $O(1)$ extra bits. Thus (3) with weak inequality is necessary for that gain. Strict slack permits the label assignment above. For $G=w=r=1$ and $q=0.4$, $I(q)\simeq0.08228$ fits the entropy budget, yet a deposit of $0.4n$ would permit only about $0.053$ nats per clock in entropy gain. The largest allowed shift is about $0.350n$. The phase experiment below still tests this source layer.

**Where a real deposit works.** If (3) holds strictly at $\chi=Gq$, an energy-conserving variant attains the gain on the reference. Omit the control and pair each typical source count $k'$ with $k'+l$, $l=\lfloor nq/2\rfloor$, using the [R393 shift](../Draft-R393/Pointer.md). Restrict to $|k'-n/2|\le n^{2/3}$. The log ratio of source multiplicities is $nI(q)+o(n)$ uniformly. Use the same tag construction with $n\chi=2Gl$. For each typical pair of source and memory counts, output multiplicity exceeds input multiplicity, and different pairs have disjoint outputs. Matching their basis vectors gives a partial isometry preserving bare total energy. With $K=\eta(V+V^\dagger)$ the pairs transfer exactly at $t=\pi/(2\eta)$. The inactive input mass is $o(1)$, so the mean deposit is $nGq+o(n)$. The active source output occupies at most $\exp[n(\log2-I(q))+o(n)]$ dimensions. Entropy of mixing adds $o(n)$ for the inactive tail, hence the reader entropy rises by at least $nI(q)-o(n)$.

## 4. An off-resonant test against arbitrary hidden frequencies

Read the control in $X$ or $Y$ on separate designs. These expectations determine the complex overlap between the free arm and the coupled arm. We may analyze the memory conditioned on the typical layers because changing the input by vanishing trace distance changes either arm's observed statistics by $o(1)$ uniformly. The installed preparation stays thermal apart from the two extra bits.

In each active block include the **whole source** on the output labels. A rival may mix $P_q$ with its complement. After subtracting the common initial reader energy of that block, the free generator is $A+n\chi Q$ with $Q$ the output tag projection, on fixed abstract input and output spaces. Inactive labels never couple. Write $\omega$ for the normalized typical input including the tracial source and tag, suppressing the control. The overlap, with the sign chosen by the order of the arms, is

```math
 F_A(z,t)=\mathrm{Tr}\,\omega\, e^{iAt}
 e^{-it(A+n z Q+\eta(V+V^\dagger))}.
 \tag{4}
```

For real $z=\chi\in J$ the formula uses that the free arm stays on the input. This is why the first exponential contains no tag energy. The same $\omega,V,Q$ in these coordinates work for every $\chi$. No bound on $`\|A\|`$ is required.

**Extending a comparison.** At fixed $n,t\ge0$, (4) is analytic and bounded in modulus by one in the lower half-plane, since the derivative of the squared norm in the second evolution is $2n\mathrm{Im}(z)\langle Q\rangle\le0$ on the evolving vector. For $t=\lambda n$ at any sufficiently small fixed $\lambda>0$, passing forces $\epsilon_n=\sup_{\chi\in J}|F_A-F_{A_0}|\to0$. At $`z_*=Gq-i`$ it follows that

```math
 |F_A(z_*,t)-F_{A_0}(z_*,t)|
 \le 2(\epsilon_n/2)^\alpha,\qquad
 \alpha=\int_J\frac{d\chi}{\pi(1+(\chi-Gq)^2)}>0 .
 \tag{5}
```

Indeed map the unit disk to the lower half-plane with center sent to $`z_*`$. The preimage of $J$ occupies fraction $\alpha$ of its boundary. Apply the submean inequality to the modulus of the difference raised to any power $p>0$, take radii to one by bounded convergence, then take $p\downarrow0$ for the geometric mean bound. A zero bound follows by approximation. Only real $\chi$ are installed. The complex point is a tool in the proof. Small $\alpha$ can make this inference extremely poorly conditioned at finite precision.

**Which frequency difference was tested?** Draw an input eigenvector of $A$ and a reader label with their input probabilities. Apply $V$, measure $A$ on the source and write $\mu_A$ for the probability law of $x=(E_{\rm out}-E_{\rm in})/n$. These draws describe squared matrix elements in the proof. They are not extra physical interventions in (4).

Expanding the second propagator in the coupling, the odd orders vanish by the tag. The order-two term at $`z_*`$ is

```math
 -\eta^2\int_0^{\lambda n^2}(\lambda-y/n^2)
 e^{-y}\int e^{-i(x+Gq)y}\,d\mu_A(x)\,dy .
```

In fact for a visit of duration $u$ to the output, the phase between the two coupling events is $`e^{-i(E_{\rm out}-E_{\rm in}+nz_*)u}`$ and the first event has placement length $t-u$. Set $y=nu$. Extending the integral and replacing the weight by $\lambda$ costs at most $\eta^2/n^2$, using $\int_0^\infty y e^{-y}dy=1$.

At order $2a$, the $a$ visits to the output have lengths $u_j\ge0$ and attenuation $e^{-n\sum u_j}$. The intervening input durations, including initial and final stretches, have simplex volume $(t-\sum u_j)^a/a!$ at fixed visit lengths. All other factors have norm at most one apart from the couplings. Extending each visit integral to infinity bounds this term by $(\eta^2\lambda)^a/a!$. Consequently

```math
 \left|F_A(z_*,\lambda n)-1+
 \eta^2\lambda\int\frac{d\mu_A(x)}{1+i(x+Gq)}\right|
 \le \eta^2/n^2+e^{\eta^2\lambda}-1-\eta^2\lambda .
 \tag{6}
```

The reference has $x\to -Gq$ in probability because its tracial input energy divided by $n$ tends to zero and its target layer has a single energy. By (5) and (6), first taking $n\to\infty$ at fixed $\lambda$ and then $\lambda\downarrow0$, the real part of the rival integral tends to one. The real kernel $1/(1+(x+Gq)^2)$ is bounded away from one outside every neighbourhood of $-Gq$. Thus the rival must have $x\to-Gq$ in probability, even if it contains arbitrarily high hidden frequencies.

## 5. From a phase comparison to the source price

For each typical input layer $j$, its post-isometry source marginal has operator norm at most $a_j/(d r_j)\le2/d_q$. Indeed the joint image of the uniform mixture on that layer is a projection divided by $d r_j$, and the output has $a_j$ available labels. Mixtures preserve the bound.

For $`L(E)=E+\log\mathrm{tr}_d e^{-A}`$, tracial input gives $\mathbb E e^{-L_{\rm in}}=1$, $\mathbb E L_{\rm in}=C(A)$. The marginal bound gives $\mathbb E e^{-L_{\rm out}}\le2d/d_q$. By Markov's inequality, for every $\varepsilon>0$,

$$
 \Pr[L_{\rm out}/n<-I(q)-\varepsilon]\to0.
$$

Since $(L_{\rm out}-L_{\rm in})/n=x$, with probability tending to one $L_{\rm in}/n\ge Gq-I(q)-2\varepsilon$. The negative part has expectation at most $1/e$ by $`(-L)_+\le e^{-L}/e`$. This proves $\liminf C(A)/n\ge Gq-I(q)$. Approximate the optimizing $q$ from within the strict entropy budget and use nonnegativity. Combined with (2), this proves (1).

The converse uses a family of detunings, control readouts and times. It establishes what matching all such observations costs. A single phase reading does not certify a deposit or a price. For a true energy record see [R393](../Draft-R393/Pointer.md).

**Why the preparation budget matters.** In the diagonal case any fixed positive price cap gives the same infimum as (1). Mix the witnessing input with $\tau_B$ at a small fixed witness weight $p>0$. Convexity bounds the mixture price by $2p\log2$. Matching both the mixture and the Gibbs experiment forces matching the witness by linearity. This argument does not apply to a cap tending to zero.

Conversely, for $w>0$ any fixed *positive extensive* cap $cn$ restores the nominal $R_G(r\log2)$ under the same passing criterion. Use independent gap bits prepared entirely in the ground state, plus the same tag and control. The price is $O(n)$, so a small fixed weight fits the cap. In Sections 3–5 there is now a single initial layer $j=0$ of size one. For every $`I(q)<r\log2`$ there is an open interval of shifts near $rw/2$ with $r h(\chi/(rw))>I(q)$. The same argument forces the full nominal lower bound. Equation (1) of [R393](../Draft-R393/Inside.md) gives the upper bound. This jump depends on asking for *vanishing* contrast against every preparation and charging the relative entropy of the actual mixed input.

## 6. Quantum interactions inside the reader

Allow noncommuting terms with the same support and incident bounds. Define the entropy per site

```math
 s_k(u)=\inf_{L\ge1,\,H}\frac{S(\tau_H)}{L},\qquad
 s_*=\lim_{u\downarrow w,\ u>w}s_k(u),
```

where $H$ ranges over all admissible $L$-qubit generators at strength $u$ and order $k$. The right limit exists by monotonicity. Then (1) holds with $`b_{\rm eff}=r(\log2-s_*)`$. This is a variational characterization. We have the explicit bounds

```math
 \boxed{\log(1+e^{-3w/2})\le s_*\le h((1+e^w)^{-1}).}
 \tag{7}
```

The exact value for general $k>1$ is left open. For $k=1$ the product-basis formula applies.

**Obstruction to a blank.** Start with a pure ground state of $B$ of energy $E_0$. Independently depolarize each qubit with replacement probability $t\in[0,1]$. The output $\rho$ has entropy at least $m h(t/2)$ by the additive minimum output entropy of the depolarizing channel, iterating [King, Theorem 3, equation (26)](https://arxiv.org/pdf/quant-ph/0204172). Each channel is a random Pauli with total nonidentity probability $3t/4$. For term $e$, only Pauli draws hitting its support can change its mean, each by at most $\mathrm{osc}(B_e)$. A union bound gives $`\mathrm{Tr}\,\rho B-E_0\le 3tmw/4`$. By the Gibbs variational inequality,

```math
 -\log\|\tau_B\|_\infty=E_0+\log\mathrm{Tr}\,e^{-B}
 \ge m[h(t/2)-3tw/4].
```

Optimize at $t/2=(1+e^{3w/2})^{-1}$. This bounds every preparation by $C_R\ge m\log(1+e^{-3w/2})-S(\sigma)$, even for an entangled blank. Gibbs entropy dominates minus log largest eigenvalue, yielding the left side of (7). Independent gaps give the right side. For a pure **product** blank the sharp lower bound remains $m\log(1+e^{-w})$ even for quantum $B$. Independently flip each factor to an orthogonal vector with probability $v$. The output entropy is $m h(v)$ and the energy rise over that blank is at most $mvw$. Apply the same variational argument relative to its mean energy.

The pure-state obstruction extends to sites of any fixed dimension $a\ge2$. Uniform Weyl randomization with probability $t$ changes a site by a nonidentity unitary with probability $t(1-a^{-2})$. The minimum output entropy per site is $h(p)+p\log(a-1)$ with $p=t(1-1/a)$. Optimizing gives the lower bound $\log[1+(a-1)e^{-(1+1/a)w}]$ per site for a pure blank. Thus a growing register of such sites cannot begin in a known pure state at vanishing cost per site.

**Why (2) still applies.** Put $`P(t)=t^{-1}\log\mathrm{Tr}\,e^{-tB}`$. Then $P'(t)=-S(\tau_{tB})/t^2$ and

```math
 \log\mathrm{Tr}\,\tau_B^{1+\theta}
 =(1+\theta)[P(1+\theta)-P(1)]
 \le-\theta m s_k(w(1+\theta)).
```

For small fixed $\theta>0$ this gives the required exponential suppression for ranks $`\le e^{m(s_*-\delta)}`$. At $w=0$ every Gibbs state is uniform. Section 2 now applies with $`s=s_*`$.

**Achieving the variational rate.** Suppose $w>0$ and $`I(q)<r(\log2-s_*)`$. Reserve the tag and control and a small fixed fraction $\gamma>0$ of the other qubits as independent gap-$`w`$ bits, choosing $`(1-\gamma)r(\log2-s_*)>I(q)`$. Use the remaining sites as identical finite blocks. Choose a sequence of blocks $H_j$ on $L_j$ sites with strengths at most $u_j\downarrow w$ from above and $`S(\tau_{H_j})/L_j\to s_*`$. In each block install $B_j=(w/u_j)H_j$ and start in $\tau_{H_j}$. The relative-entropy charge is at most $\mathrm{osc}(H_j-B_j)\le L_j(u_j-w)$ by bounding the log partition difference between the extreme energy changes. Thus the total price is $o(n)$ when the block index increases sufficiently slowly. Put any leftover sites at zero energy in the tracial state.

Here are the label and energy details behind the block construction.

1. Fix a block index first. In its common energy eigenbasis label all $D=2^{L_j}$ eigenvectors individually, with Gibbs probabilities $p_a$ under $H_j$ and installed energies $E_a$ under $B_j$. For $N$ blocks the typical count vectors $c$ obey $|c_a-Np_a|\le N^{2/3}$. Each class has a single installed energy and size $\exp[N S(\tau_{H_j})+o(N)]$. The union has probability tending to one.
2. Choose a single integer vector $l$ of sum zero within bounded rounding error of $`N(1/D-p_a)_a`$. The shifted classes $c+l$ are distinct, nonnegative for large $N$, and each has size $\exp[N\log D+o(N)]$. The energy increment $\sum_a l_aE_a$ is common to all classes. Both size formulas follow from multinomial counts. The shift per source site tends, for that block, to $(1-\gamma)r\sum_a(1/D-p_a)E_a/L_j$. This number is bounded because the installed block width is at most $w L_j$.
3. Take a subsequence of block designs for which those limiting shifts converge to $\chi_0$. Increase the block index by a diagonal choice. For index $j$ wait until **all** larger $n$ give atypical probability below $1/j$, leftover fraction below $1/j$, and errors below $1/j$ in both uniform log-size rates and the shift per source site. Each threshold exists by the fixed-block limits. This avoids any uniform assumption on the smallest block probability.
4. Pair each input block class with a typical layer of the reserved gap bits. Take a fixed open $J$ close to $\chi_0+\gamma rw(1/2-v)$, avoiding $Gq$ and zero. Use the gap bits and tag as in Section 3 to supply precisely the remaining shift $n\chi-\sum_a l_aE_a$. The required output fraction of these bits stays near $1/2$, so their multiplicity costs no exponential loss against their typical input. The block multiplicities alone have strict excess over $nI(q)$ in log size. Shifted classes remain disjoint and all active pairs have the same total shift $n\chi$.

The conditional input is uniform within each combined class. The embeddings and the argument of Sections 4–5 therefore go through with the combined class sizes as $r_j$. Initial conditioning is only for the analysis. The slight Gibbs tilt is allowed by the sublinear preparation bill and explains the right limit in the formula.

## 7. What this resolves

An exponentially large collection of labels can be useful at sublinear preparation price, even in an ordinary warm product memory. A pure blank of that scale carries an extensive price under the incident bound. In the diagonal model the number of useful new labels has exact exponential rate $b_{\rm eff}$. Observing a transition through its effect on a phase can use those labels without physically depositing the full energy. A real deposit must satisfy a separate entropy and energy budget.

The proof assumes a known sign basis for targeting the reference, arbitrary collective matrix elements of bounded norm, calibrated detunings, coherent control, selected linear observation times and access to a family of tests. Preparing the interaction, recovering the reader, calibrating the last inspector and proving the same power with bounded-order **joint** interactions remain additional tasks. A diverging gap per site, an uncharged purifying system or a fresh supply of memory changes the question. No microscopic law or laboratory result follows from this comparison alone.
