[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R117/Mixed/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# What survives when the carrier is mixed?

**R117 · 25 December 2026 · Conditional finite-dimensional results**

[Matrix checks](../../../../papers/records-2026-12-25/Inside-R117/Mixed/check.py) · [Recorded results](../../../../papers/records-2026-12-25/Inside-R117/Mixed/check.txt)

A message can survive even when the physical state that carried it cannot be put back. A qubit could use two different speeds, with an entire encoding space available at each speed. In any one trial only one of those spaces need carry the message. No cloning is involved.

| What must come back? | Result at one calibrated delay |
|---|---|
| The original carrier and a finite clock in their original product state | Exactly the states with no coherence between distinct speeds can return. |
| An arbitrary unknown quantum message in a stationary output register | Every occupied speed must have room for the whole message. A finite independent clock cannot relax this condition, even if consumed. |
| The two original marginal states, with correlations allowed | A mixed carrier can recover its coherence. An explicit example leaves a detectable memory in correlations. |

## 1. Apparatus and assumptions

Work on a finite traveling band $S$ with $H=\sum_v v\Pi_v$, where $`0<v\le V`$ are speeds in energy units. The spectral projectors may be degenerate. The apparatus records a classical flag $b$ and returns the carrier. Omitting a known common evolution, its channel is

$$
 \mathcal N(\rho)=\bigoplus_{b=0,1} f_b(H)\rho f_b(H)^\dagger,\qquad
 f_0(v)=\cos(\kappa v),\quad f_1(v)=-i\sin(\kappa v).
$$

The flag has zero Hamiltonian. The coherence between flags is inaccessible. Take $0<\kappa\le\pi/(2V)$, so distinct speeds have distinct port probabilities. Only Section 4 considers aliases outside this interval.

A reader is a completely positive trace-preserving channel covariant under continuous time translations. For input and output generators $H_i,H_o$ this means

$$
 \mathcal D(e^{-itH_i}X e^{itH_i})=e^{-itH_o}\mathcal D(X)e^{itH_o}
$$

for every real $t$. Composite generators are sums. An optional finite clock $R$ with Hamiltonian $K$ starts in a fixed state $\tau$ independent of the prepared carrier. It bypasses the port. No other retained system supplies a phase or a message. We allow general covariant channels. Temperature, energy budgets, erasure costs and the control hardware could impose further restrictions.

## 2. Restoring the actual carrier

**Theorem 1.** A reader satisfying

$$
 \mathcal D(\mathcal N(\rho)\otimes\tau)=\rho\otimes\tau
$$

exists if and only if $[H,\rho]=0$. This includes mixed and rank-deficient $\rho,\tau$. It holds even if the channel is designed for one known state. Covariance gives the same return for the joint time orbit. Requiring return for the entire carrier orbit with the clock fixed has the same criterion, by necessity at time zero and the construction below.

**Proof.** For an energy difference $\omega$ put

$$
 X^{(\omega)}=\sum_{v-w=\omega}\Pi_v X\Pi_w .
$$

A covariant channel maps each component into the component of the same frequency by comparing the finite exponential expansions for all $t$. Its trace norm cannot increase. Indeed a channel is an isometry followed by a partial trace. The trace norm of any matrix contracts under partial trace by duality with the operator norm, since the dual embeds $B$ as $B\otimes I$. This uses the mode method of [Marvian and Spekkens](https://arxiv.org/abs/1312.0680).

For fixed $\omega$, the blocks $(v,w)$ in the sum have disjoint row spaces and disjoint column spaces. Their trace norms therefore add, even for repeated gaps. Norms also add across the recorded flags. In the specified quadrant,

```math
 \begin{aligned}
 \|\mathcal N(\rho)^{(\omega)}\|_1
 &=\sum_{v-w=\omega}\sum_b |f_b(v)f_b(w)|\,\|\Pi_v\rho\Pi_w\|_1\\
 &=\cos(\kappa\omega)\|\rho^{(\omega)}\|_1 .
 \end{aligned}
```

Every occupied positive frequency strictly loses norm. With no clock this already proves necessity. With a finite clock let $\omega,\nu$ be the largest frequencies actually present in $\rho,\tau$ respectively. Zero is allowed. At total frequency $\omega+\nu$ the product has exactly one contribution, $\rho^{(\omega)}\otimes\tau^{(\nu)}$. No larger carrier frequency is created by the port. The nonzero clock norm cancels between output and input, so exact return requires $\cos(\kappa\omega)=1$, hence $\omega=0$. Hermiticity excludes negative frequencies as well. Conversely, discarding the flag restores every energy-block-diagonal state and leaves the clock untouched.

This theorem concerns the generator being probed. A coherence between $|v,w\rangle$ and $|w,v\rangle$ can be stationary under **total** energy. A port acting on one member of that pair is generally not a function of the total generator. This limits the application to two-copy exchange tests.

### Exact error for two speeds

Use trace distance $`D(\rho,\sigma)=\|\rho-\sigma\|_1/2`$. Suppose the output must be $\sigma\otimes\tau$ but the carrier may be imperfect. For exactly two carrier energies $v>w$,

```math
 \boxed{\min D(\rho,\sigma)=
 [1-\cos(\kappa(v-w))]\,\|\Pi_v\rho\Pi_w\|_1 .}
```

The frequency $v-w+\nu$ gives $`\|\Pi_v\sigma\Pi_w\|_1\le\cos(\kappa(v-w))\|\Pi_v\rho\Pi_w\|_1`$. For a Hermitian difference $X$, its off-diagonal part is $(X-ZXZ)/2$ with $Z=\Pi_v-\Pi_w$, of norm at most $`\|X\|_1`$. This part has trace norm $`2\|\Pi_v X\Pi_w\|_1`$. The resulting lower bound is attained by ignoring the flag, which leaves both diagonal blocks intact and multiplies the other blocks by the stated cosine.

### A bound when the clock may change

Define $`T_s(X;H)=\|e^{sH}Xe^{-sH}\|_1`$ for $s>0$. This mathematical weight requires no imaginary-time control. It is multiplicative on products with additive generators. It cannot increase under a covariant channel because multiplying each frequency by $e^{s\omega}$ commutes with the channel, followed by trace-norm contraction. Write $W_S,W_R$ for the two energy widths. Any joint output $\Omega$ obeys

```math
 D(\Omega,\rho\otimes\tau)
 \ \ge\
 \frac{[T_s(\rho;H)-T_s(\mathcal N(\rho);H_{\rm flag+S})]_+}
 {2e^{s(W_S+W_R)}} .
```

Here $`[x]_+=\max(x,0)`$. The triangle inequality gives this bound since the norm after weighting an error is at most $e^{s(W_S+W_R)}$ times its trace norm, and $`T_s(\tau;K)\ge|\mathrm{tr}\,\tau|=1`$. For any nonstationary $\rho$ the numerator is positive for some finite $s$. After division by $e^{s\omega}$ and passage to large $s$ the difference tends to the strictly positive loss of the highest carrier mode. The bound is independent of clock dimension at fixed energy width. It can be very small. If both marginals return exactly, this lower bound measures departure from their product.

## 3. When a mixed state really carries an unknown message

Let $\mathcal E$ encode a $k$-dimensional quantum message $\xi$ into $S$. Require a channel left inverse before the port, so the encoding itself loses none of the unknown state, including correlations with an external spectator. The spectator is unavailable to the reader. Returning every $\mathcal E(\xi)$ as a product with the clock is equivalent to $[H,\mathcal E(\xi)]=0$ for every $\xi$ by Theorem 1.

**Theorem 2.** Exactly these reversible, fully returnable encodings have the form

$$
 \mathcal E(\xi)=\sum_{v,\alpha}p_{v\alpha} U_{v\alpha}\xi U_{v\alpha}^\dagger ,
 \qquad
 \Pi_v U_{v\alpha}=U_{v\alpha},\qquad
 U_{v\alpha}^\dagger U_{w\beta}
 =\delta_{vw}\delta_{\alpha\beta}I_k .
$$

The weights are positive and sum to one. The carrier chooses an orthogonal encoding space at random, with distribution independent of the message. For every occupied speed, $`d_v=\mathrm{rank}\,\Pi_v\ge k r_v`$, where $r_v$ counts its positive weights.

**Proof.** Since the output is stationary, splitting each encoding Kraus operator into its projections on the speeds gives a Kraus list $A_{va}$ for the same channel. Let $B_j$ be Kraus operators of a left inverse. Each $B_j A_{va}$ is a scalar multiple of identity because a Kraus list for the identity must map every pure vector into its own line, and linearity fixes the scalar. Summing products over $j$ shows $A_{va}^\dagger A_{vc}=g^v_{ac}I_k$ with $g^v$ positive semidefinite. Different speeds are orthogonal. Diagonalize each $g^v$ by mixing its Kraus list and normalize the nonzero columns. This gives the displayed form. Conversely a projective read of the orthogonal ranges followed by the corresponding inverse isometry decodes exactly. This is the reversible-channel criterion of [Knill and Laflamme](https://arxiv.org/abs/quant-ph/9604034) applied after the stationarity test.

**Sharp count.** If a prescribed set of speeds must all participate, the largest possible $k$ is $\min_v d_v$ over that set. Choose one isometry in each required sector to attain the bound. With total dimension $D$, at most $\lfloor D/k\rfloor$ speeds participate. At $D=2k$ two different speeds require exactly one range of dimension $k$ each, with arbitrary fixed positive probabilities. A genuinely mixed reversible encoding of a pure input already needs $D\ge2k$ by the same Kraus argument before splitting into speeds. For a pure isometric encoding, stationarity of every input forces one occupied speed. A classical label in an energy eigenbasis survives with arbitrary speed multiplicities.

## 4. Recovering only the message, even with a disposable clock

Suppose the reader must now output the original unknown message on a specified register of Hamiltonian $G=\sum_\ell\ell Q_\ell$. It need not restore the gauge state, meaning the extra degrees of freedom used by the encoder. It may discard the clock. No covariance of the encoder is assumed.

**Theorem 3.** In the calibrated quadrant such exact decoding is possible if and only if

1. $G$ is a scalar matrix.
2. The encoding with all coherences between different speeds removed is reversible. For any Kraus list $A_a$ of $\mathcal E$, this means

$$
 A_a^\dagger\Pi_v A_c=g^v_{ac}I_k
 \qquad\text{for every }v,a,c .
$$

Thus even a clock supplied and consumed at readout cannot make an inadequately sized speed sector carry a complete unknown quantum message exactly. The proof gives the precise exception for repeated port probabilities. The restriction is on continuous time covariance and deterministic exact decoding. Approximate decoders and postselection are different questions.

**Proof of necessity.** Let $D_j$ be Kraus operators of the reader after discarding every output except the logical register. Choose a normalized eigenvector $r$ of $\tau$ with eigenvalue $p_r>0$. At time $t$ consider the translated input Kraus operator from the logical space into the reader,

```math
 F_{t,b,a,r}=\sqrt{p_r}\,
 |b\rangle\otimes e^{-itH}f_b(H)A_a\otimes e^{-itK}|r\rangle .
```

Here the rightmost factor appends the reference vector. Include all populated $r$ in the full list. Exact recovery at zero and covariance imply the channel with Kraus operators $D_jF_{t,b,a,r}$ is the unitary channel of $e^{-itG}$. Consequently each is proportional to $e^{-itG}$ by the pure-vector argument above. Take cross products between times zero and $t$ at the same $b,r$ and sum over $j$. The reader is trace-preserving, and $\langle r|e^{-itK}|r\rangle$ stays nonzero near zero. Dividing by this overlap gives

$$
 A_a^\dagger |f_b(H)|^2 e^{-itH} A_c
 \quad\text{proportional to}\quad e^{-itG}.
 \tag{1}
$$

The scalar may depend on $t,b,a,c$. Summing over the flags gives the same property with $|f_b|^2$ replaced by 1. The argument needs no returned reference, only the nonzero local overlap of the translated initial one.

Multiply on the right by $e^{itG}$ and equate coefficients of the distinct exponentials on this open interval. Their independence follows by differentiating at zero and inverting a Vandermonde matrix. For each energy offset $d$, the unweighted coefficient is a scalar matrix,

$$
 \sum_\ell A_a^\dagger \Pi_{\ell+d} A_c Q_\ell
   =g^d_{ac} I_k ,
$$

where absent projectors are zero. Right multiplication by $Q_\ell$ isolates the corresponding term. Summing over logical columns then gives $`A_a^\dagger\Pi_v A_c=\sum_\ell g^{v-\ell}_{ac}Q_\ell`$. Each matrix $g^d$ is positive semidefinite by testing on a unit vector of any one logical energy. At least one is nonzero by trace preservation. For a nonzero $g^d$, every $\ell+d$ must occur, and (1) with its weight restored requires

$$
 |f_b(\ell+d)|^2\ \text{independent of }\ell
 \qquad\text{for each }b .
$$

Indeed choose $a=c$ with $g^d_{aa}>0$ and compare the weighted coefficient on all $Q_\ell$. Strict monotonicity of the first effect forces just one $\ell$. The remaining matrix condition is precisely the one in the theorem.

**Sufficiency and the general equality case.** With scalar $G$, discard the port, measure the speed, and use the inverse described in Theorem 2 for the dephased encoding. These steps are covariant. More generally for any finite set of normalized diagonal port amplitudes, the offset and constant-probability conditions above are sufficient even when effects coincide at different speeds. Define

$$
 T_{ad}=\sum_\ell\Pi_{\ell+d} A_a Q_\ell .
$$

The coefficient identities give $T_{ad}^\dagger T_{cd'}=\delta_{dd'}g^d_{ac}I_k$. For $d\ne d'$ an overlapping physical speed would require two different logical energies and its cross term vanishes. Diagonalizing each $g^d$ produces orthogonal isometries $U_{d\alpha}$ spanning these maps, satisfying $HU_{d\alpha}=U_{d\alpha}(G+dI)$. Their range projectors commute with $H$. Each $A_a$ is a sum of the $T_{ad}$. On any such range, a nonzero flag multiplies the amplitudes by a common magnitude and a known phase for each logical energy. Resolve the range, undo those phases and apply its inverse isometry. These operations are covariant since the energy offset is common within the range. Choose any stationary output on unused sectors. The resulting Kraus operators on the original message are all scalar multiples of identity and the map is trace preserving. This constructs the decoder without a clock.

For a subsystem encoder $W(\xi\otimes\gamma)W^\dagger$ with isometry $W$ and fixed gauge state $\gamma$, the scalar-$`G`$ condition reads $W^\dagger\Pi_v W=I_k\otimes B_v$ on the support of $\gamma$, as a compression. Take the Kraus columns of $W$ in an eigenbasis of $\gamma$, multiplied by the square roots of the positive weights. The same decoder then works for every gauge state on that support. This is the subsystem criterion of [Nielsen and Poulin](https://arxiv.org/abs/quant-ph/0506069) applied to resolution of the energy sectors. The time-translation argument explains why that stronger resolution is relevant even when only one port has been recorded.

### Three boundaries of the claim

- With $H=\mathrm{diag}(v,w)\otimes I_2$ encode as $\gamma\otimes\xi$. Discarding the first factor returns $\xi$ exactly for arbitrary $\gamma$. If $\gamma$ has cross-speed coherence, Theorem 1 forbids restoring the original carrier and clock in product. If it is diagonal, both tasks succeed.
- With speeds $1,2,3$ and $\kappa=\pi/8$, encode a qubit into the middle level and the equal superposition of the outer two. Both flag effects compress to $I_2/2$. An unrestricted reader can reverse either scaled isometry. No speed has multiplicity two, so no covariant reader with an independent finite clock can decode the whole qubit exactly into a stationary register.
- With speeds $1,3$ at $\kappa=\pi/4$ the first port probabilities both equal $1/2$ outside the calibrated interval. A flag-dependent phase correction restores the full evolving qubit. This illustrates why injectivity matters.

## 5. Equal marginals can conceal a change

The product requirement in Theorem 1 cannot be dropped for mixed states. The following exact example adapts the correlating catalyst of [Ding, Hu and Fan, equations (3)–(9)](https://arxiv.org/pdf/2007.06247#page=2) to a port loss. Their amplification mechanism is prior work.

Let $X,Z$ be Pauli matrices and $H=\mathrm{diag}(1,2)$. Start from $\rho=(I+33X/64)/2$ and set $\kappa=\arccos(32/33)<\pi/4$. Ignoring the recorded port gives $(I+X/2)/2$ because the off-diagonal factor is $32/33$. Let the clock contain a qubit of the same gap and an equally weighted classical label $j=0,1$ of zero energy. Its conditional qubit states are

$$
 \tau_0=(I+\sqrt3 X/4+5 Z/8)/2,\qquad \tau_1=X\tau_0X .
$$

For label zero put $|w\rangle=(-\sqrt3|01\rangle+|10\rangle)/2$. On the carrier and clock qubit use Kraus operators $I-|w\rangle\langle w|$ and $|00\rangle\langle w|$. The operators preserve norm in sum and have energy changes zero and $-1$ respectively. For label one conjugate both operators by $X\otimes X$ to give energy changes zero and $+1$. The resulting channels are covariant. The conjugation specifies the alternative operators and does not require applying a free bit flip.

Direct multiplication gives the conditional carrier outputs $\rho+(-1)^j Z/8$ and exactly the conditional clock states $\tau_j$. Both marginals are therefore restored. The correlation of carrier $Z$ with label $Z$ is $1/4$, while the target product has zero. Their trace distance is at least $1/8$ and the direct calculation gives approximately $0.187171$. Tensoring an arbitrary message in a degenerate register onto this construction preserves that message while the correlations persist. This supplies no procedure for restoring an arbitrary unknown evolving qubit, and a second use cannot assume independent starting states.

## 6. Scope and reproducibility

Covariance is a dynamical restriction. It does not follow from finite memory alone. The finite-clock restriction on exact decoding is compatible with the possibility of high-accuracy approximate codes using bounded frames, studied in [Woods and Alhambra](https://arxiv.org/abs/1902.07725) and [Yang and collaborators](https://arxiv.org/abs/2007.09154). No priority claim or physical measurement is made.

Run **python -B check.py** with assertions enabled, Python 3.12 and NumPy 2.3.5. The [script](../../../../papers/records-2026-12-25/Inside-R117/Mixed/check.py) checks repeated gaps, degeneracies, joint maximal frequencies, the weighted norm, the two-speed error, a mixed qutrit encoding on all matrix units, unrestricted and aliased examples, and the correlated output. The [transcript](../../../../papers/records-2026-12-25/Inside-R117/Mixed/check.txt) records the results. These numerical examples do not prove the general statements. The arguments above are written mathematics.
