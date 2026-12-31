# Can a shared answer be read from one carrier?

**Bounded Observer R533 · Mathematical draft for review**  
[Deterministic checks](local.py)

In the R532 source test four sites recover the same privately written word. If a single physical carrier responds to four named sets of controls, what survives? We prove a recovery bound using positive histories, reversible ports and a specified order of questions. **No interchange of two readers' operations is assumed, even on the initial state.**

Each decoder uses only its own controls. It can run first, and all four can be run on the same carrier in any order with the guarantee below. This says something operational about access to a record. It does not count separate memories. A four-state example per source word shows why the distinction matters. Every pair of raw question orders gives identical answer statistics, yet reversing two ordinary word readouts takes success from certainty to zero.

## 1. A serial version of the experiment

Take composable histories with identity, complex linear combinations, adjoint reversal and a weight $W$ positive on $`f^*f`$. Use the inner product $`\langle f,g\rangle=W(f^*g)`$ modulo null vectors. Positivity gives Cauchy–Schwarz. Left composition preserves null vectors since $`\|af\|^2=\langle f,a^*af\rangle`$. Conditional on the written word $u\in\mathbb F_2^n$, let $h_u$ be a unit launch history. All controls are fixed independently of $u$. Mixtures can be included by an orthogonal direct sum with the same controls on each summand.

The names $A_s,B_t,C_r,Z_j$ denote reversible operations, each unitary in this history space. They need not be involutions. A port $D$ with reported sign $a=\pm1$ uses branch

$$
K_a(D)=(I+aD)/2 .
$$

The two branches sum to the identity **as amplitudes** and preserve squared length in sum. Sequence probabilities are squared norms of the composed branches, with the first acting on the right. For recovery we also allow private finite path registers, coherent control of a named family's operations, their inverses and ordinary finite unitary mixing of the paths. These are additional physical access assumptions. Positivity alone does not promise them. Path registers serve the decoder and impose no factorization of the initial carrier.

As in the R532 source test, let $N=2^n$, $\chi_u(s)=(-1)^{u\cdot s}$, and fix a finite list of verifier questions with masks $v_j$ and positive probabilities $\pi_j$. Assume

$$
\delta=\tfrac12\left(1-\max_{x\ne0}\left|\sum_j\pi_j\chi_x(v_j)\right|\right)>0 .
$$

Thus $0<\delta\le1/2$. Choose $j$ by $\pi$ and $s,t$ independently uniformly, all independent of the joint preparation and word. The trusted reference is $T=\chi_u(v_j)$. Ask the verifier $Z_j$ **first**, then $A_s,B_t,C_{s+t+v_j}$ in that order. Each port gets its indicated question only. The ordering is part of the protocol. Denote the reported signs by $z,a,b,c$. Count every trial and define

$$
p=\Pr[z\ne T\ \text{or}\ abc\ne T],\qquad e=\Pr[z\ne T].
$$

The reference and the scorekeeper must be trustworthy. None of the four decoders is given the questions, answers or reference during extraction. The setting-independence assumption pertains to the whole preparation. Marginal independence at each named control is insufficient.

**Theorem.** Put $q_0$ equal to the error of the same three reader questions starting directly on the launch, omitting the verifier. There are fixed local readouts, one per family, that can be applied to a new launch in any order. If $G$ is the probability all four return the true word,

$$
\boxed{\quad
1-G\le\frac{4(8q_0+n e)}{\delta}
\le\frac{4(n+16)p}{\delta}.
\quad}
$$

A bound above one can always be capped at one. The same readouts work for every input distribution. The first bound uses a randomized verifier basis independent of the launch. Section 4 also gives a deterministic basis for a fixed ensemble. The recovery procedure has depth at most $2(n+3)$ in coherent forward or reversed port calls, excluding path mixing. The three readers use coherent access to all $N$ input settings. A classical black-box sign query does not supply this access.

At $p=0$ each correct readout fixes each positive-probability launch with its private paths initialized. The wrong readouts kill it. Thus arbitrary repetitions and order changes of these constructed readouts succeed. Neither arbitrary untested interventions nor the bare ports inherit this property.

For a finite history space with the local algebra access specified in Section 6, a second bound has **no factor of $n$**. It gives $1-G\le72p/\delta$ for any order, or $26p/\delta$ in a prescribed order. For sharp ports the latter improves to $10p/\delta$. The tensor-product result of R532 has stronger constants and different premises.

## 2. Removing the verifier from the reader score

For fixed $u,s,t,j$, let $L$ stack the four reader branch products with $abc\ne T$ into separate answer slots. This is a contraction since all eight branches together preserve length in sum. By amplitude addition,

$$
Lh_u=LK_T(Z_j)h_u+LK_{-T}(Z_j)h_u .
$$

Taking the norm of this array over the experiment and using the triangle inequality gives

$$
\sqrt{q_0}\le\sqrt{p-e}+\sqrt e,\qquad q_0\le2p .
$$

The first term corresponds to a correct verifier followed by a wrong reader product. The second is at most the norm of the wrong verifier branch. This is the only removal of an earlier measurement from the score. It uses no assumption that the verifier leaves the carrier undisturbed.

**Other fixed scoring orders.** If the verifier is inserted after $k$ reader questions, the same bound for $q_0$ holds. For each fixed reader answer history, sum the two verifier branches where they actually occur. Let $e_{\rm init}$ denote the verifier error on the launch alone. For each fixed question tuple, sum the $2^k$ preceding reader histories as amplitudes to recover the launch. Applying the wrong verifier branch and Cauchy–Schwarz gives $e_{\rm init}\le2^k e$, with $e$ the observed verifier error. Later reader branches preserve this probability in sum. The proof below then gives $1-G\le4(16+2^k n)p/\delta$ in any fixed scoring order. The order must be common across question choices, since the Fourier calculation uses that fact.

## 3. Four ordered amplitudes

Fix $u$, abbreviate $h=h_u$, and use Fourier coefficients

$$
a_x=N^{-1}\sum_s\chi_x(s)A_s,\quad
b_x=N^{-1}\sum_t\chi_x(t)B_t,\quad
c_x=N^{-1}\sum_r\chi_x(r)C_r .
$$

Each is a contraction and character orthogonality gives $`\sum_x a_x^*a_x=\sum_x a_xa_x^*=I`$, with the same identities at B and C. These statements use unitarity within each family only.

Expand the squared lengths of $K_c(C)K_b(B)K_a(A)h$, multiply by $abc$ and sum over the eight signs. Exactly the complementary pairs of subsets of the three operations survive. The mean product is

$$
\tfrac14\mathrm{Re}\big[
\langle h,CBAh\rangle+
\langle Ah,CBh\rangle+
\langle Bh,CAh\rangle+
\langle Ch,BAh\rangle\big].
$$

The order in each term is essential. For each of the four terms average over $s,t$ with $r=s+t+v_j$ and multiply by $T$. Orthogonality leaves a common frequency $x$ in all three factors. After averaging over $j$, the four resulting scores are

```math
w_k=\sum_x\lambda_{x+u}\mathrm{Re}\, t_{k,x},\qquad
\lambda_y=\sum_j\pi_j\chi_y(v_j),
```

where the four $t_{k,x}$, indexed from 0, are

$$
\langle h,c_xb_xa_x h\rangle,\quad
\langle a_xh,c_xb_x h\rangle,\quad
\langle b_xh,c_xa_x h\rangle,\quad
\langle c_xh,b_xa_x h\rangle .
$$

For each $k$, $\sum_x|t_{k,x}|\le1$. In the first term move $c_x$ to the left as $`c_x^*`$, use Cauchy–Schwarz on the two lists and use $`\sum_x\|b_xa_xh\|^2\le\sum_x\|a_xh\|^2=1`$. For each other term use the same argument with the singleton already on the left. Put $\epsilon_k=(1-w_k)/2\ge0$. Then $\sum_k\epsilon_k=4q_0(u)$ for the conditional bare-reader error. Since $\lambda_0=1$ and $|\lambda_{y\ne0}|\le1-2\delta$,

```math
w_k\le\mathrm{Re}\,t_{k,u}+
(1-2\delta)(1-|t_{k,u}|),\qquad
1-\mathrm{Re}\,t_{k,u}\le\epsilon_k/\delta .
```

For example $`1-\|a_u h\|^2\le2(1-\mathrm{Re}\,t_{1,u})`$ since the other vector in that inner product has norm at most one. The three singleton terms prove

```math
\sum_{d=a,b,c}(1-\|d_u h\|^2)\le 8q_0(u)/\delta .
```

Thus each family separately already has a successful word effect on the **original** launch. The next step makes these readouts safe to compose.

## 4. Local projections and a basis of verifier questions

For A introduce a blank register $|0\rangle$ of $N$ paths, let $F$ be the normalized binary Fourier transform and apply $`W_A=F\,\mathrm{diag}(A_s)\,F`$. The block from blank to $x$ is $a_x$. Use the projective readout

```math
P_{A,x}=W_A^*(|x\rangle\langle x|\otimes I)W_A .
```

It is implemented by the forward transform, recording $x$ and reversing the transform including the controlled operations. Its launch success probability is $`\|a_u h\|^2`$. Keep the path register. The other two readers use the same construction with their own controls. The reversal matters even when every individual operation is its own inverse.

For the verifier, draw a basis by accepting one mask at a time from $\pi$ conditional on lying outside the span of those already accepted. This can be done entirely in classical preprocessing. Every proper subspace has a nonzero annihilator $y$, and the mass outside is at least $\Pr[\chi_y(v_j)=-1]\ge\delta$. Thus $n$ steps suffice. At each accepted index measure its sign using a private two-path register with transform

```math
W_j=F_2\,\mathrm{diag}(I,Z_j)\,F_2,\qquad
P_{j,b}=W_j^*(|b\rangle\langle b|\otimes I) W_j ,
```

where the two paths are labelled by signs. The block from blank to $b$ is $K_b(Z_j)$. Solve the $n$ binary parity equations for the returned word. The correct sequence consists exactly of the $n$ true signs.

If $e_j$ is the launch error of that question averaged over the input, the expected sum of the $n$ launch errors is at most $ne/\delta$, since each rejection step divides by probability at least $\delta$. The basis is independent of the preparation and of all answers. A deterministic basis with that cost exists too, for example the one obtained by taking a least-error available index at each step when the $e_j$ are known.

## 5. A bound valid in every order

For any ordered list of correct projections $P_1,\ldots,P_r$ and initial unit vector $g$ including all initialized path registers, put $g_0=g$, $g_i=P_i g_{i-1}$, and $`s=\sum_i\|(I-P_i)g\|^2`$. Telescoping gives

```math
\begin{aligned}
1-\mathrm{Re}\,\langle g,g_r\rangle
&=\sum_i\mathrm{Re}\,\langle (I-P_i)g,(I-P_i)g_{i-1}\rangle\\
&\le\sqrt{s(1-\|g_r\|^2)} .
\end{aligned}
```

The left side is at least $`(1-\|g_r\|^2)/2`$. Thus failure is at most $4s$, including the zero-failure case. Apply this to the three reader projections and the $n$ verifier sign projections in any fixed order and average over inputs and basis choices. Sections 2–4 give the stated theorem. The claim is uniform in the chosen order, so a fixed basis minimizing the error sum works for all orders at once. At zero loss, every supported verifier question is correct on every supported launch, so every basis works.

**Which identities need checking?** For a fixed finite menu the proof can be run on a finite positive Gram table of histories. The scored branches use depth four. The constructed projections use one forward and one reversed port per step. A sufficient conservative check is positivity of the Gram table of words through depth $2(n+3)+2$ on each launch, including reversed letters, with unitary cancellations, identity and adjoint inner-product identities whenever the words fit in that table. All displayed expansions and the projection telescoping then fit. This is a sufficient finite certificate for the bound on the indicated readout, not a theorem extending an arbitrary truncated table to all future operations. Repetitions of unlimited depth require the full history model. Interference entries are part of the certificate. Ordinary classical answer frequencies alone do not determine them.

**If only the original sharp questions can be asked.** There is a weaker operational conclusion for a single reader acting first on a launch. Assume its ports are reflections, so its original branches are projections. Pick a uniform mask $s$, read it, then ask $s+e_i$ for every unit vector $e_i$. Decode bit $i$ from the product of that answer and the first answer. For A, the error in a two-question run at $s,t=s+e_i$ is

```math
\frac14\|(A_t-\chi_u(e_i)A_s)h_u\|^2 .
```

This follows by summing the two wrong projection branches. The average over $s$ is at most $`1-\|a_u h_u\|^2`$ since the vectors $\chi_u(s)A_s h_u$ have mean $a_u h_u$ and the squared distance between two of them is at most twice the sum of their squared distances to the mean. Conditional on the first answer, apply the projection estimate to the remaining $n$ questions and sum over the two first branches. The full-word failure is at most $`4n(1-\|a_u h_u\|^2)`$ on average over $s$. The same holds for B and C separately. At zero loss each reader therefore needs only $n+1$ ordinary questions on a fresh launch. This argument does not guarantee that another family can still read the same carrier afterward. For a sharp verifier the basis queries above are already ordinary projections.

## 6. An alternative with unrestricted local algebra access

Suppose the occupied history space is finite-dimensional, of dimension $d$. Assume each decoder can realize complete finite branch families in its own generated matrix algebra, with private paths. This stronger access premise gives constants independent of word length at fixed code distance. It is not a claim of an efficient circuit.

Let $\mathcal Z$ be the unital adjoint-closed matrix algebra generated by the verifier controls. It acts on the same carrier as the readers. Take the Hilbert–Schmidt orthogonal projection onto $\mathcal Z$ of the subnormalized input matrices $\mu(u)|h_u\rangle\langle h_u|$, with $\mu$ the source prior. The projection respects adjoints since the algebra does. The resulting matrices $\sigma_u$ are positive. If one had a negative spectral part, its negative spectral projection would belong to $\mathcal Z$ by finite interpolation, contradicting agreement on that projection. Identity belongs to $\mathcal Z$, so traces are preserved. Every verifier effect in this algebra has the same expectation on the original and projected ensemble.

Let $\sigma=\sum_u\sigma_u$. On its support take the square-root decoder $P_u=\sigma^{-1/2}\sigma_u\sigma^{-1/2}$. Assign the complementary support arbitrarily to one label. The entire POVM belongs to $\mathcal Z$ by finite spectral calculus. For completeness, put $H_j=\sum_u\chi_u(v_j)\sigma_u$ and $`D_j=(Z_j+Z_j^*)/2`$. The mean bias $`b_j=\mathrm{Tr}\,D_j H_j`$ is that of the original binary response, since $`K_b^*K_b=(I+bD_j)/2`$. Hilbert–Schmidt Cauchy–Schwarz gives

```math
b_j^2\le\mathrm{Tr}\,H_j\sigma^{-1/2}H_j\sigma^{-1/2}=1-2f_j .
```

Here $f_j$ is the probability that the input and decoded word disagree on mask $v_j$. Indeed the two factors for Cauchy–Schwarz are $\sigma^{1/4}D_j\sigma^{1/4}$ and $\sigma^{-1/4}H_j\sigma^{-1/4}$. The first has squared norm at most $`\mathrm{Tr}\,\sigma D_j^2\le1`$ by $2\sqrt{ab}\le a+b$ in an eigenbasis of $\sigma$. Expanding the second gives the signed input and output correlation. If the full-word decoder error is $f$, then $2\delta f\le\sum_j2\pi_jf_j\le 1-(1-2e)^2\le4e$.

A projective realization on private paths uses the isometry $Wg=\sum_x |x\rangle\sqrt{P_x}g$ and the disjoint blank embedding $Vg=|\mathrm{blank}\rangle g$. The unitary $`I-VV^*-WW^*+VW^*+WV^*`$ exchanges their ranges and fixes the complement. Conjugating the path projections gives the desired projective readout. Assign the unused blank outcome to a fixed word. Each matrix entry of this unitary belongs to $\mathcal Z$. The algebra is spanned by words of degree at most $d^2-1$, since the increasing spans stabilize forever at their first equality and have dimension at most $d^2$. This is an algebraic representation bound, not a coherent query count.

Combining this single verifier projector with the three buffered reader projections in Section 5 gives $1-G\le4(8q_0+2e)/\delta\le72p/\delta$.

**Prescribed order, smaller constant.** Instead let A, B, C use just their forward Fourier branches in that order, followed by the verifier decoder. For fixed $u$ put $z=c_u b_u a_u h$ and let $P$ be the correct verifier projection on the enlarged space with its path initially blank. Write $`\alpha=1-\mathrm{Re}\,\langle h,z\rangle`$, $`f_u=\|(I-P)h\|^2`$, suppressing blank embeddings. Then

```math
1-\|Pz\|^2
=2\alpha-\|z-h\|^2+\|(I-P)z\|^2
\le(\sqrt{2\alpha}+\sqrt{f_u})^2 .
```

Averaging with the triangle inequality and $\mathbb E\alpha\le4q_0/\delta$ from the zeroth term of Section 3 gives

$$
1-G\le(\sqrt{8q_0}+\sqrt{2e})^2/\delta\le26p/\delta .
$$

The last step uses $\sqrt{q_0}\le\sqrt{p-e}+\sqrt e$. If the three reader ports are all sharp, $`A_s=A_s^*`$ and likewise for B and C, two pairs of the four real terms coincide. Their mean is the average of the real amplitudes of $CBA$ and $BCA$. Choose the forward order ABC or ACB with a fair independent coin, followed by the verifier. Then $\mathbb E\alpha\le q_0/\delta$, giving $(\sqrt{2q_0}+\sqrt{2e})^2/\delta\le10p/\delta$. A better of the two orders exists for the fixed ensemble. The order coin affects no local response rule.

## 7. What bare order checks miss

Here is a sharp-port example. For each word $u$ use a four-dimensional block with basis labelled by $0,b,c,g=b+c$ in the two-bit group. Launch at $0$ in block $u$. Fix a nonzero word $d$. B and C answer their characters $\chi_u(t),\chi_u(r)$ times translation by $b,c$ respectively. A translates by $g$. Multiply that translation by $\chi_u(s)$ on $`\{0,g\}`$ and by $\chi_{u+d}(s)$ on $`\{b,c\}`$. Each operation is a reflection. The verifier acts as $\chi_u(v_j)I$ on that block.

On the launch $CBA$ and $BCA$ give precisely the target sign. The scored experiment passes every time. Every pair drawn from different reader families among A, B and C has uniform two-sign statistics in either order, since the four possible translated endpoints are distinct. Within a family the same translation is used, so two answers need not be uniform jointly. Nevertheless the forward Fourier extraction ABC recovers $u$ perfectly, while BAC returns the wrong A word $u+d$ with certainty. For any mask separating $u$ and $u+d$, the commutator of A and B on the launch has norm two. The buffered projections of Section 4 recover the input perfectly in every order.

Thus even a perfect score supplemented by pairwise order-frequency comparisons does not establish operator commutation on the launch. The positive theorem locates a different guarantee, the existence of readouts that return the written word without requiring commutation in the first place. There can still be one physical memory shared by all four control families.

## 8. Boundary of the assumptions

Dropping the amplitude rule can destroy the conclusion. A classical sequential machine can answer the verifier with the true parity, write that sign into a shared temporary slot, reply plus at A and B, then repeat the slot at C. All scored products pass. On the initial launch the permitted A controls always return plus and leave the machine unchanged. A acting alone can learn nothing about a uniform word. The first sign has written a later answer, and its ordinary probabilities supply no amplitude-addition or reversal identities.

The serial protocol changes the physical contract. The score is for an explicitly ordered experiment. No observation here proves that simultaneous data from an unmodelled apparatus have that implementation. Spatial separation, independent persistent copies and a physical explanation of why a source wrote its label require separate evidence.
