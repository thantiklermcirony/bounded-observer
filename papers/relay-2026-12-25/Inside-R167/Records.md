# Can an equilibrium apparatus keep a record?

**R167 · Copying, control and readout in a finite laboratory**

[Overview](README.md) · [Checks](Checks.md) · [Replay](records.py) · [Results](records.txt)

An observer needs somewhere to put an answer. If every part of the laboratory begins at a common product reference and the motion preserves that reference, the answer can move. It cannot be left perfectly readable in two separate places. Relaxing either requirement changes the result.

* With three initially uniform bits, **all three can report the old first bit with 75% accuracy each** by a reversible rearrangement. No two output bits are correlated. If the first must stay correct, the other two can only guess.
* A separate reserve lets the first answer survive while new records are written. We give exact costs for that case and for the case where all reports may err.
* A controller with finitely many levels cannot perform a perfect coherent reversal across a nonzero gap in the conserved quantity. Its best accuracy is set by the longest run of matching gaps, even when the spectrum has holes or degeneracies.
* A single partially prepared meter can collect the scalar comparisons in R166 without keeping the individual signs. The resulting preparation cost has a sharp tradeoff with statistical precision.

We assume finite-dimensional quantum mechanics, specified tensor factors, unitaries and a rule for reading a pointer. A record here means information available at the specified time to a local reader. Its lifetime against further motion or damage is a separate question.

## 1. The account for the whole laboratory

Take a full-rank product reference $\omega=\bigotimes_i\omega_i$ and define

$$
Q=-\log\omega=\sum_i Q_i,\qquad Q_i=-\log\omega_i
$$

with tensor identities implicit. Use natural logarithms. Write $`D(\sigma\Vert\omega)=\mathrm{Tr}\,\sigma(\log\sigma-\log\omega)`$ for relative entropy. For any initial state $\sigma$ and global unitary $U$, let $\sigma'=U\sigma U^\dagger$. Then

```math
D(\sigma'\Vert\omega)
=D(\sigma\Vert\omega)+\mathrm{Tr}\,Q(\sigma'-\sigma).
\tag{1}
```

This is entropy conservation under a unitary. Starting from $\sigma=\omega$, preserving all reference marginals makes the last term zero. Strict positivity of relative entropy away from the reference then gives $U\omega U^\dagger=\omega$ and $[U,Q]=0$. The conclusion is about the **averaged input**. Branches labelled by an earlier event may evolve differently.

Separate all future reports $R$ from the remaining laboratory $C$. Define the budget available to the reports by

```math
b=D(\sigma\Vert\omega)-D(\sigma'_C\Vert\omega_C)
+\mathrm{Tr}\,Q(\sigma'-\sigma).
```

Expanding logarithms in (1) gives

```math
\boxed{b=D(\sigma'_R\Vert\omega_R)+I(R:C)_{\sigma'}.}
\tag{2}
```

Here $I(R:C)$ is the sum of marginal entropies minus joint entropy. For an initially independent reserve $\xi_C$ with the reports at reference and $[U,Q]=0$, the budget is exactly the decrease in the reserve's relative entropy. A controller returned in precisely its original marginal state in this setting supplies no budget. Initial correlations, fresh preparations and discarded registers must be accounted for. A unitary followed by throwing away $C$ does not erase its contribution to (2).

These are dimensionless quantities in nats. When $\omega\propto e^{-\beta H}$ for a separately specified physical Hamiltonian and inverse temperature, the last term in (1) is $\beta$ times the change in mean energy of that Hamiltonian. For strictly positive $\beta$, relative entropy divided by $\beta$ is the excess free energy relative to that reference. A relative entropy budget does not by itself specify how to prepare a state or how much work a particular reset dissipates. Neither an absolute energy sign nor a temperature is obtained by taking a logarithm.

## 2. A preserved answer and new copies

Suppose an original binary answer $X$ remains exactly readable in one register. We want $m$ additional reports $Y_i$ on separate binary pointers. Read each in a fixed basis, with a uniform bit as each pointer's reference distribution. The original need not be fair. Denote the probability of error $\Pr(Y_i\ne X)$ by $e_i$. The event $X$ can, for example, be a spectral label of a source in equilibrium. It must still be readable **at the final time** for this section.

By data processing of (2) under the local readings, followed by the classical chain rule,

```math
\begin{aligned}
b&\ge D(p_{X,Y}\Vert \omega_X^{\rm read}\otimes u_m)\\
&=D(p_X\Vert \omega_X^{\rm read})+m\log 2-H(Y\mid X)\\
&\ge \sum_{i=1}^m [\log 2-h(e_i)] .
\end{aligned}
\tag{3}
```

Here $u_m$ is the uniform law on binary strings of length $m$ and $h(e)=-e\log e-(1-e)\log(1-e)$, with $0\log0=0$. The last inequality follows since the conditional entropy of the reports is the conditional entropy of their error bits, at most the sum of the individual error entropies. For mean error at most $e\le1/2$, concavity gives $b\ge m[\log2-h(e)]$.

**Sharpness.** Take an original label with its reference distribution diagonal in the chosen basis and pointers with reference $I/2$. Give the reserve one independent bit per pointer, with probability $e_i$ of one. Swap these into the initially uniform pointers. Use $X$ as the control of a binary addition modulo two on each pointer. The original survives, errors have exactly the prescribed rates and the reserve finishes uniform and independent. All gates commute with the total $Q$ when the reserve bits have the same uniform reference as the pointers and the original control projections commute with the source reference. Equality holds in (3).

Thus perfect copying costs $\log2$ per new uniform-reference bit **in this preparation account**. It uses pure blanks. A full-rank joint state remains full rank under a finite unitary and cannot acquire a perfectly forbidden combination of two nontrivial local pointer values. The pure endpoint requires a resource supplied in advance or a limit. With no budget every one of these pointers has error $1/2$.

The same argument gives $m\log k$ for $m$ exact copies of a $k$-valued label into uniform $k$-level pointers. For example, the seven-bit disturbance message of [R75](https://github.com/thantiklermcirony/bounded-observer/blob/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/measure-2026-12-24/R75/README.md) would require $7\log2$ for one fresh exact copy **if** the sender retained that whole label and the destination used seven such pointers. R75's own cost concerned transport and the response of its clock. Sending the only copy or using a different pointer reference is a different task.

## 3. If every copy may be wrong

Now the old bit need only be known to a referee scoring the experiment. It need not survive at any particular output. Take $n\ge2$ binary reports with joint uniform reference $u_n$ and let $q$ be the distribution of the observed output string $y$. The source in the attaining protocol will be the original first bit, initially fair. Define

$$
\ell(y)=\min(|y|,n-|y|),\qquad
Z_\lambda=\sum_y e^{-\lambda\ell(y)},\qquad
q_\lambda(y)=e^{-\lambda\ell(y)}/Z_\lambda ,
$$

where $|y|$ counts the ones and $\lambda\ge0$. The number of wrong reports is always at least $\ell(y)$, whichever value the original bit has. For mean error per report $\bar e$,

$$
n\bar e\ge \mathbb E_q\ell,\qquad
b\ge D(q\Vert u_n)
=D(q\Vert q_\lambda)+\log(2^n/Z_\lambda)-\lambda\mathbb E_q\ell .
\tag{4}
$$

**Exact frontier.** At the budget $b_\lambda=D(q_\lambda\Vert u_n)$ the least achievable mean error is

$$
\boxed{\bar e_\lambda=\frac1{nZ_\lambda}
       \sum_{k=0}^n {n\choose k}\min(k,n-k)e^{-\lambda\min(k,n-k)} .}
\tag{5}
$$

The same value is optimal for the largest individual report error, even requiring equal error for each input value. For positive finite $\lambda$ the lower bound follows from (4) at any budget at most $b_\lambda$. At zero budget $q$ must be uniform. Differentiation gives $`b_\lambda'=\lambda\mathrm{Var}_{q_\lambda}(\ell)`$. These budgets run continuously from zero to $(n-1)\log2$, the latter as $\lambda\to\infty$. At and above that cost perfect reporting is possible.

### Construction attaining the bound

Pair each string $y$ with its bitwise complement $\bar y$. Prepare a reserve with one label per unordered pair, drawn with probability $2q_\lambda(y)$. Its departure from the uniform reference on $2^{n-1}$ labels is precisely $b_\lambda$. Swap it into the $n-1$ initially uniform positions following the first bit. The reserve is now uniform and independent. The first bit and the pair label together have exactly $2^n$ possible basis inputs.

* For a nontied pair send the input to the member whose majority agrees with the old bit. This is a bijection on those basis vectors.
* For a tied pair send the two inputs to $(|y\rangle+|\bar y\rangle)/\sqrt2$ and $(|y\rangle-|\bar y\rangle)/\sqrt2$ respectively, choosing either fixed order.

Different pairs occupy orthogonal spaces. The map is unitary and preserves the uniform reference. A final local basis reading has distribution $q_\lambda$. In every run the number of errors equals $\ell(y)$. Complement symmetry and permutation symmetry of the conditional reading laws give the same error for every position and each input. Each one-bit output remains uniform. If there are ties, reading the bits can destroy the phase that still identifies the input inside a tied pair.

At zero budget the output bits are even **jointly independent**, yet each predicts an earlier bit. The binomial sum in (5) gives

$$
\bar e_0=\frac12-2^{-n}{n-1\choose\lfloor(n-1)/2\rfloor}.
$$

For instance this follows by summing the absolute displacement from $n/2$ and telescoping $(n-2k){n\choose k}=n[{n-1\choose k}-{n-1\choose k-1}]$ over $`k<n/2`$. At $n=3$ the error is $1/4$. At $\lambda=\log3$ it is $1/6$ at cost $\log2-\tfrac12\log3\approx0.143841$ nats. Producing predictions about the past and leaving an intact original for repeated checks have different cost curves.

**Scope of this optimization.** The attaining operations use a degenerate binary reference for every logical bit. They can also run inside nonuniform physical blocks of the form $I/2\otimes\omega_{\rm other}$. In particular the two-spin Gibbs examples in R166 have a uniform first-spin label at fixed parity. The first-spin label and parity give these coordinates. Flipping both spins changes that label without changing parity. Other spectra can impose a stricter limit.

## 4. The optimum when the spectrum is fixed

Consider any binary input ensemble on the entire permitted laboratory with subnormalized conditional states $\rho_0,\rho_1$ of traces $p_0,p_1$, summing to total trace one. Let $0\le A\le I$ be the effect for answering one, for instance the weighted average of separate readers' one-effects with weights summing to one. Put $G=\rho_1-\rho_0$. Assume either $A$ or $G$ commutes with $Q$. For a distinct eigenvalue $z$ of $Q$, subscript $z$ means compression to that eigenspace.

If any unitary commuting with $Q$ is allowed, the maximum average success is

$$
p_{\rm opt}=p_0+\sum_z\sum_j
\lambda_j^\downarrow(G_z)\lambda_j^\downarrow(A_z).
\tag{6}
$$

Indeed the success is $p_0+\mathrm{Tr}(AUGU^\dagger)$. Off-diagonal blocks contribute nothing under the stated commutation assumption. Within a block the trace is a scalar product of the two eigenvalue lists through the doubly stochastic matrix of squared basis overlaps. A doubly stochastic matrix is a convex combination of permutations. Pairing both lists in descending order maximizes the sum by the rearrangement inequality, and identifying those bases is an allowed unitary. This proves the optimum, including attainability. A restricted gate library need not realize it.

**A counterexample to using (5) indiscriminately.** Take $n$ identical independent references $\mathrm{diag}(1-q,q)$ for $`0<q<1`$, $q\ne1/2$, with no further system. Read the original first bit and score all final bits equally in the same basis. The distinct $Q$ sectors now coincide with total numbers $k$ of ones. The average one-effect on sector $k$ equals $(k/n)I$. No allowed operation can alter the mean error, which is

$$
\bar e=\frac{2(n-1)}{n}q(1-q).
$$

Each of the other initial bits disagrees with the first with probability $2q(1-q)$. The sector fixes the total number of such disagreements for a given first bit. Even the individual errors can be equalized by a discrete Fourier unitary within each sector, whose squared entries are uniform. As $q$ approaches $1/2$ through unequal weights, the error for three reports tends to $1/3$. At exactly $1/2$ the sectors merge and $1/4$ is attainable. This discontinuity concerns **exact** conservation with a changing reference.

## 5. Can the controller be supplied internally?

A choice of gate is itself a physical resource if the controller belongs to the closed model. There are two distinct obstructions.

**Storing the choice.** In an exact deterministic programmable processor, program states for two different unitary channels must have orthogonal supports. For pure programs $p,q$ a fixed global unitary must act as $|\psi,p\rangle\mapsto U|\psi\rangle\otimes|p'\rangle$ and similarly for $V,q$. Purity of the data output forces a product for every input and linearity on superpositions forces a common remainder for each program. Taking inner products gives

$$
\langle p|q\rangle I=\langle p'|q'\rangle U^\dagger V .
$$

Distinct channels make both overlaps zero. For mixed programs, purity of each data output gives the same conclusion for every occupied program eigenvector. This is the deterministic programming obstruction of [Nielsen and Chuang](https://arxiv.org/abs/quant-ph/9703032).

For orthogonally supported program states $\xi_j$ selected with probabilities $p_j$, the average preparation relative entropy satisfies

```math
\sum_j p_j D(\xi_j\Vert\omega_C)
=D\!\left(\sum_j p_j\xi_j\middle\Vert\omega_C\right)+H(p).
```

Expand the logarithm on the disjoint blocks to obtain the identity. Thus a controller needs at least as many dimensions as distinct exact channels. A uniform random program can already be at reference on average. Selecting particular programs then involves conditional information. An orthogonal program can be reused without being erased after each gate. There is no unconditional dissipation charge of $H(p)$ per execution.

**Changing the conserved quantity.** Suppose an exact unitary channel $V$ on a system is implemented using a fixed independent finite controller and a unitary conserving $Q_S+Q_C$. The controller output is independent of the input by the same purity argument, purifying its initial state if necessary. Conservation for every input therefore gives $V^\dagger Q_S V-Q_S=cI$. The trace forces $c=0$. Thus even a prepared finite controller cannot implement a perfect unitary channel that changes the system's conserved operator. This tests performance on all inputs, including superpositions. A state transfer on selected inputs is a different task.

### A sharp bound for a coherent binary reversal

Let the system have two $Q_S$ levels $0,\delta$, with $\delta>0$, after a constant shift. Target the Pauli flip $X$. Let $L$ be the largest number of **distinct consecutive levels** in any run

$$
z,\ z+\delta,\ \ldots,\ z+(L-1)\delta
$$

of the finite controller spectrum. A missing level breaks a run. For a channel on the system, take the infimum over pure inputs on system and untouched reference of the probability of projecting the final system and reference onto the ideal flipped input. This is a squared fidelity. Optimize over arbitrary independent controller states and all total-$`Q`$ conserving unitaries. The exact result is

```math
\boxed{F_{\rm best}=\cos^2\!\frac{\pi}{L+1}.}
\tag{7}
```

**Upper bound.** For an implementing unitary $W$ let $T_-=\langle1|W|0\rangle$ and $T_+=\langle0|W|1\rangle$. These are contractions on the controller, lowering and raising its $Q_C$ level by $\delta$ respectively. For a Bell input with equal system weights and orthogonal reference labels, the target projection leaves controller amplitude $(T_-+T_+)/2$. For any vector $\xi$, write $v_z$ for its norm in the controller sector $z$, zero for missing levels. The output norm in that sector is at most $(v_{z-\delta}+v_{z+\delta})/2$. Thus the norm of this map is bounded by half the adjacency norm of a disjoint union of paths. On a path of length $l$ in vertices, the vectors $\sin(\pi kj/(l+1))$ for $1\le k,j\le l$ give eigenvalues $2\cos(\pi k/(l+1))$ by the addition formula. The longest run gives the claimed upper bound for any pure or mixed controller, regardless of degeneracies.

**Saturation for every input.** Select one vector $|j\rangle$ in each sector of a longest run, $1\le j\le L$. Exchange $|0,j\rangle$ with $|1,j-1\rangle$ for $2\le j\le L$ and fix every other basis vector. The two states in each exchange have equal total $Q$. Start with amplitudes

$$
x_j=\sqrt{\frac{2}{L+1}}\sin\frac{\pi j}{L+1}.
$$

Remove coherence between even and odd indices while keeping the coherences within each parity class. Concretely the controller state is $|x_{\rm even}\rangle\langle x_{\rm even}|+|x_{\rm odd}\rangle\langle x_{\rm odd}|$ using the two unnormalized pieces of $x$.

Write a general input as $|0\rangle a+|1\rangle b$ with reference vectors of squared norms $p$ and $1-p$. Projection onto the ideal output has a component $(pT_-+(1-p)T_+)$ acting on the controller. The other contributions come from the fixed endpoints and preserve the index parity. The shifts change parity, so the cross terms vanish for this controller state. The success probability is at least

```math
\|pT_-x+(1-p)T_+x\|^2.
```

For this norm the two input parities already contribute orthogonally. Reflection symmetry gives $`\|T_-x\|=\|T_+x\|`$, so the quadratic is minimized at $p=1/2$. At that point it equals (7) by the path eigenvector formula. The Bell input makes the endpoint contributions vanish. This proves sharpness.

For a controller state commuting with $Q_C$, the two shifts out of any one occupied level have orthogonal destinations. The Bell score is then at most $1/2$ for **any** number of levels. A middle level on a three-level run can flip both classical inputs perfectly while retaining information about which input was given and losing their relative coherence. A run of six levels with the prescribed state permits squared fidelity about $0.811745$. Making an equilibrium controller larger by itself misses the indispensable coherence.

These bounds apply to a specified additive conservation law. They supply no physical identification of the gap. For earlier analyses of conservation-constrained gates and optimized battery states see [Karasawa and Ozawa](https://arxiv.org/abs/0705.1880) and [Exact requirements for battery-assisted qubit gates](https://arxiv.org/abs/2506.11855). Equation (7) uses the finite spectrum supplied here and the worst-case reference-assisted projection probability just defined.

### How much control does the probe test require?

The [access test](Access.md) distinguishes the probes from the collisions. This matters even if one attempts to implement a probe by borrowing a finite auxiliary controller. Write $Q_S$ for the reference operator on the tested system and $w$ for its spectral width, the largest minus smallest eigenvalue. Let $\tau$ be the normalized trace on that system and $`\mathrm{Var}_\tau Q_S=\tau(Q_S^2)-\tau(Q_S)^2`$. For $l$ target unitary probes $B_a$ use the same walk as in the access test,

$$
\mathcal Q=\tfrac12\mathrm{id}+
\tfrac{1}{4l}\sum_a(\mathcal C_{B_a}+\mathcal C_{B_a^\dagger}),
\qquad \mathcal C_V(H)=VHV^\dagger .
$$

Let $g$ be the smallest eigenvalue of $\mathrm{id}-\mathcal Q$ on traceless matrices, assuming system dimension at least two. For target probe $a$, suppose its implementation conserves total $Q$, with an initially independent controller of spectral width $w_a$. Let $\epsilon_a$ be one minus the worst-case squared fidelity defined above, including an untouched reference. Then

```math
\boxed{\frac1l\sum_a \epsilon_a(w+w_a)^2
\ \ge\ 4g\,\mathrm{Var}_\tau Q_S .}
\tag{7a}
```

This uses the walk of the **target** unitaries. A trace $`t_k=\mathrm{Tr}_{\rm op}(\mathcal Q^k)<2`$ gives $g\ge1-(t_k-1)^{1/k}$ since the walk has nonnegative eigenvalues and fixes the identity. Estimating this trace for imperfect implementations would require separate error intervals. If the probes in Access are exact, their joint commutant can be scalar only if the conserving finite-controller model above fails or $Q_S$ is scalar.

**Proof.** Fix one probe $B$ and write $H=B^\dagger Q_S B-Q_S$. Choose orthogonal input vectors $x_0,x_1$ for the minimum and maximum of $H$, and put $y_j=Bx_j$. Purify the initial controller without acting on the purifying register. The two actual output vectors have the form

$$
|\Psi_j\rangle=|y_j\rangle |v_j\rangle+|r_j\rangle,\qquad
(\langle y_j|\otimes I)|r_j\rangle=0.
$$

Test the input $(|x_0\rangle|0\rangle+|x_1\rangle|1\rangle)/\sqrt2$ with untouched orthogonal flags. Projection onto the ideal output gives $`\|v_0+v_1\|^2/4\ge1-\epsilon`$. Hence $`\mathrm{Re}\,\langle v_0,v_1\rangle\ge1-2\epsilon`$. To compare the controller states, rotate the data part of one purification to align $y_1$ with $y_0$, choosing the phase of its orthogonal complement to make the real part of the remainder overlap nonnegative. This leaves that controller state unchanged. For $\epsilon\le1/2$ the aligned overlap has magnitude at least $1-2\epsilon$. The trace distance of the two controller states is at most $2\sqrt{\epsilon}$ by the pure-state distance formula and partial trace. The bound holds trivially for larger error. Here trace distance includes the factor $1/2$.

On each separate input the data output is within trace distance $\sqrt\epsilon$ of its pure target. Indeed one can purify the target along $v_j$ and use the same distance formula. The difference of two expectations is bounded by spectral width times trace distance, by shifting and rescaling the observable to an effect. Subtracting the two conservation equations thus bounds the width of $H$ by $2\sqrt\epsilon(w+w_a)$. Its trace is zero, so $\tau(H^2)$ is at most one quarter of the squared width, by centering at the spectral midpoint. Apply the gap inequality to $Q_S-\tau(Q_S)I$ and expand the quadratic form to get

```math
g\,\mathrm{Var}_\tau Q_S\ \le\
\frac{1}{4l}\sum_a\tau\big[(B_a^\dagger Q_S B_a-Q_S)^2\big].
```

This proves (7a). The constant is attained. Take a two-level system with $Q_S=Z/2$ up to a scalar and targets $(I+iX)/\sqrt2,(I+iZ)/\sqrt2$. The walk eigenvalues on $X,Y,Z$ are $3/4,1/2,3/4$. Use the identity in place of the first probe and implement the second exactly, with no controller. The first squared fidelity on any purified input is $(1+\langle X\rangle^2)/2$, whose minimum is $1/2$. Both sides of (7a) equal $1/4$. The imperfect pair itself would fail the full access test.

## 6. One meter for the exchange comparisons in R166

R166's **Source** procedure multiplies signs of sequential exchange measurements. It obtains moments $`\mathrm{Tr}\,\rho^j`$ of a repeatable source and, for two chains and two arms $U,V$, the real score

$$
f=\mathrm{Re}\left[\mathrm{Tr}(\rho^j W)
            \overline{\mathrm{Tr}(\rho^k W)}\right],
\qquad W=V^\dagger U .
\tag{8}
$$

These particular scalar quantities can be collected without storing the sign history. This route requires a **coherent controlled swap**, an extra control assumption beyond a destructive readout or even access to a Lüders instrument alone.

Use a meter qubit with uniform reference and initial density $(I+aZ)/2$, $`0<a\le1`$. For register exchange $S$ use the operation

$$
G=\frac{I+X}{2}\otimes I+\frac{I-X}{2}\otimes S
=I\otimes\frac{I+S}{2}+X\otimes\frac{I-S}{2}.
$$

Thus the minus sector of the exchange flips the meter. Equivalently, in the meter's $X$ basis one branch swaps and the other does nothing. The meter has $Q$ proportional to identity. When the compared registers have identical local references, $G$ conserves their total $Q$ because exchange preserves the reference product.

**Proof of the score.** Track the off-diagonal block in the meter's $X$ basis, from column minus to row plus. It starts at $a/2$ times the source state. Each use of $G$ multiplies that block on the right by $S$. On adding a fresh independent copy and discarding it immediately after the gate, the retained block changes as

```math
\mathrm{Tr}_2[(A\otimes\rho)S]=A\rho .
```

Thus a chain with $j$ copies gives $(a/2)\rho^j$. Measuring $Z$ on the meter gives twice the real trace of this block, namely $`a\mathrm{Tr}\,\rho^j`$. For (8), retain the first output and build the second chain with the **same coherent meter** and fresh copies. The block is now $(a/2)\rho^j\otimes\rho^k$. Use $G$ once on these outputs, apply $U\otimes V$, and use $G$ again. The resulting block is

$$
\frac a2(U\otimes V)(\rho^j\otimes\rho^k)S
  (U^\dagger\otimes V^\dagger)S .
$$

Cyclicity and $S(A\otimes B)S=B\otimes A$ give the final mean $\mathbb E Z=a f$. This needs one meter and at most three source registers simultaneously, independent of chain length. Each trial of (8) still consumes $j+k$ source copies and uses $j+k$ controlled swaps. A single bit holds the final outcome of one trial. An estimate from many trials still needs an accumulator, an external readout or another observer.

This circuit reproduces the indicated means only. In general, three noncommuting sign measurements cannot be replaced by a coherent parity meter in this way. On a qubit starting at $Z=+1$, sequential Lüders readings of $X,Z,X$ have zero mean sign product. The coherent meter with $a=1$ sees the real expectation of $XZX=-Z$, giving $-1$. The distinction matters if subsequent choices depend on intermediate outcomes.

### Sharp price of a noisy binary score

For $N$ independent trials of one unknown score $f$, suppose the only retained outputs are signs $z_i=\pm1$ with means $a_i f$. The polarizations $a_i$ are fixed in advance and known. Assume $f$ varies on an interval containing zero, possibly as its endpoint. The preparation relative entropy of meter $i$ is

$$
d(a_i)=\log 2-h((1-a_i)/2).
$$

For unbiased estimators based on these signs, the minimum total **fresh meter preparation** needed for worst-case variance at most $v$ is

```math
\boxed{B_{\min}(N,v)=N\,d\!\left(\frac{1}{\sqrt{Nv}}\right)}
\qquad(Nv\ge1).
\tag{9}
```

For $Nv<1$ the target is impossible in this class.

At $f=0$ the signs are independent fair bits. Differentiating unbiasedness there gives $1=\mathbb E_0[\widehat f\sum_i a_i z_i]$, directly from the product probabilities. Cauchy gives variance at least $1/\sum_i a_i^2$. The estimator $\sum_i a_i z_i/\sum_i a_i^2$ attains this at zero and its variance only decreases away from zero. The function $d(\sqrt x)$ is increasing and convex on $[0,1]$, as seen by integrating the power series for $`\mathrm{arctanh}\,a`$ to get $d(a)=\sum_{m\ge1}a^{2m}/[2m(2m-1)]$. Jensen's inequality gives (9), achieved by equal polarizations. At fixed $v$, the price decreases to $1/(2v)$ as the number of weak trials tends to infinity.

Equation (9) charges the incoming meters, without credit for their final states. It excludes the source copies, coherent gates, timing, estimation of the polynomial coefficients in Source, final storage and recovery. It is not a universal bound on thermodynamic work or on arbitrary quantum estimation. A fixed binary hypothesis test need not use an unbiased estimator.

### A commuting orientation test

One of R166's **Orientation** comparisons survives the explicit conservation requirement for all its register gates. Take $`K_\pm=\pm g\,Z\otimes Z`$, $g>0$, with reference and actual source

$$
\rho_\pm=(I\mp t Z\otimes Z)/4,\qquad t=\tanh(\beta g).
$$

On two independent copies use (8) with $j=k=1$ and $W=\exp[-i\pi(Z\otimes I+2 I\otimes Z)/6]$. This diagonal word and both controlled swaps preserve the product of the two references and the uniform meter reference. The actual meter has polarization $a$. The two equal-parity states have opposite phases summing to zero. The other pair has phases summing to $\sqrt3$. Consequently

$$
\mathbb E_\pm Z_{\rm meter}=\frac{3a}{16}(1\pm t)^2 .
$$

At $t=0.8$ and $a=1/2$ the two means are $0.30375$ and $0.00375$. With an equilibrium meter $a=0$ both vanish. The pulse duration, labelled controls, available copies and the charge placed in the meter are supplied. A positive inverse temperature or another independent direction for the population ordering is still needed to associate the distinction with a sign of the Hamiltonian. The comparison detects the orientation of the populations relative to the controls. Relabelling both the energy and its inverse temperature with opposite signs leaves the reference unchanged.

## 7. Scope, related work and verification

The equilibrium reference by itself supplies no fresh reliable copy of a retained answer. Degenerate sectors can transport a bit or spread imperfect predictions of it. A charged reserve can support a lasting correlation. A phase-sensitive comparison can work with a single prepared bit if only the final score is needed. The technology for doing those operations and for selecting when to run them is independent of the reference identity (1).

The correlation account sits within established work on [thermodynamic creation of correlations](https://arxiv.org/abs/1409.4647). The ideal blank in (3) is an explicit input, with no assertion of finite-time cooling to a pure state. The physical resources needed for accurate measurement are treated by [Guryanova, Friis and Huber](https://arxiv.org/abs/1805.11899). The exchange circuit is related to [one-bit quantum computation](https://arxiv.org/abs/quant-ph/9802037), [direct estimation with controlled swaps](https://arxiv.org/abs/quant-ph/0203016) and [multivariate trace estimation](https://arxiv.org/abs/2206.15405). No priority claim is made.

Run **python -B records.py** in this directory with assertions enabled. The reference run used Python 3.12 and NumPy 2.3.5. Compare standard output to [records.txt](records.txt).

* Rational arithmetic checks 45 report distributions including their conditional error probabilities, and 24 biased-sector optima. The entropy and logarithm comparisons use floating point.
* Matrix calculations follow the meter through 64 two-chain scores with noncommuting complex inputs and 16 power readings. They also check the failed three-sign substitution, the two orientation examples and the cost expression at four sample sizes.
* The conserving reversal is checked on 16 run lengths and 576 purified inputs. The replay includes a Bell input for every run length. It also computes the two-target walk and the equality example in (7a). Floating comparisons use absolute tolerance $2\times10^{-11}$.

The general proofs in this note are written arguments. The replay tests synthetic examples, with no laboratory measurements.
