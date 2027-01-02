# When a finite converter can be eliminated

**R579 · Closed record exchange with no reset postulate**  
[Entropy and reuse](Entropy.md) · [Calculations](carrier.py) · [Transcript](carrier.txt)

The observer may carry an auxiliary memory, keep changing it, and leave correlations in the records already delivered. Can this enlarge the set of exact changes it can make to the next record indefinitely? For equal-dimensional input and output sectors, the following finite test has a precise answer. It needs a fixed energy observable on the memory. Internal energy levels and record projectors may fail to commute.

## 1. Exact statement

A record has a finite complex space and a Hermitian energy $H$. The memory has dimension $d$, fixed energy $K$ with $b$ distinct levels, and an initial state of rank $k$. The energy at the interface is

$$
 T=H\otimes I+I\otimes K.
$$

At use $j$ the same gate $U_j$ for all possible current letters acts on the fresh record and the memory. It may depend on $j$. It is unitary and commutes with $T$. Earlier outputs are never accessed again. Every system carrying work, instructions or discarded records that participates in the gate must be included. A physical device would have to explain where these controllable gates come from.

Letter $a$ arrives independently of the current memory, with positive probability for each member of a finite alphabet. Its state has full support on projection $P_a$. Require the outgoing record for that letter to be supported in $Q_a$ with certainty, with

```math
 0<\mathrm{rank}\,P_a=\mathrm{rank}\,Q_a .
```

Different letters may have different ranks. They need not be orthogonal. Exact support for the average over prior histories suffices. No resetting, memory purity, absence of output correlations or specified probability distribution *inside* the target sector is required.

**Finite elimination theorem.** If this succeeds for $N\ge b(d-k+1)$ uses, there is a unitary $V$ on a single record with

$$
 [V,H]=0,\qquad VP_aV^\dagger=Q_a\quad\text{for every letter }a.
$$

The converse for support transfer holds by repeating $V\otimes I$. With full-rank initial memory, one use already suffices. With constant memory rank, $b$ uses suffice. In particular all uniform sector states can be exchanged by the same system operation for the prescribed mappings. This conclusion concerns the existence of a unitary. It need not coincide with the actual reduced dynamics, reproduce an arbitrary specified nonuniform marginal, or be constructible with the available laboratory gates.

## 2. Proof

Let $R_j$ be the support of the memory state averaged over the first $j$ letters. Positive joint states whose marginals have supports in two subspaces are supported on their tensor product. Indeed the squared norm of their positive square root times either forbidden projection is zero. Every conditional memory support is contained in the support of its positive mixture. Thus, for each $a$,

$$
 U_j(P_a\otimes R_{j-1})U_j^\dagger\ \le\ Q_a\otimes R_j .
$$

This uses the fresh product input, including the support of every previously visited branch. Correlations with delivered records do not affect the reduced input. Hence ranks of $R_j$ cannot decrease. Whenever consecutive ranks agree, all inclusions above are equalities.

There are at most $d-k$ strictly increasing steps. Without $b$ consecutive equal-rank steps, there are at most $(b-1)(d-k+1)+d-k=b(d-k+1)-1$ uses. Renumber a run of $b$ equal-rank steps from zero. For any word of letters $a_1,\ldots,a_m$ and real $t_1,\ldots,t_m$ set

```math
 F_P(t)=\mathrm{tr}\,\prod_{i=1}^m(e^{t_iH} P_{a_i}),\qquad
 G_j(t)=\mathrm{tr}\,\prod_{i=1}^m(e^{t_iK}R_j).
```

Define $F_Q$ by replacing each $P$ with its target. Conjugate the joint word by $U_j$. Since $e^{tT}$ factors, each step yields

$$
 F_P G_{j-1}=F_Q G_j.
$$

The functions $G_j$ share a positive value at zero, namely the common memory rank. Work in a small connected box about zero where all $G_j$ are nonzero. If $F_Q$ vanishes identically, so does $F_P$. Otherwise, by analytic continuation on this box,

$$
 F_P=zF_Q,\qquad G_j=z^j G_0,\qquad z=G_1/G_0 .
$$

If $z$ varies, fix all but one coordinate on a line where it varies. It takes infinitely many values on the interval, so $G_0,zG_0,\ldots,z^b G_0$ are linearly independent there. But the spectral expansion of just that exponential in the memory word puts every $G_j$ in the span of the same $b$ functions $e^{t_i\lambda}$, one per distinct eigenvalue of $K$. This is impossible. Thus $z$ is constant, and $z(0)=1$. Full memory rank allows the same conclusion at the first step directly, since $R_0=R_1=I$.

Differentiating the resulting $F_P=F_Q$ at zero with arbitrary orders gives equality of traces of every word in $H$ and the letter projections with the corresponding target word. Adjacent projections are allowed by choosing zero derivative orders. Cyclicity handles trailing powers of $H$ and energy-only words agree automatically. Since all generators are Hermitian these include words with adjoints. The simultaneous unitary similarity criterion gives a single conjugating unitary fixing $H$. For the criterion see [Futorny, Horn and Sergeichuk](https://arxiv.org/abs/1701.08826).

For a direct finite-dimensional justification, map a polynomial in the initial generators to the identical polynomial evaluated on the target generators. Equal traces of squared Hilbert–Schmidt norms make this a well-defined trace-preserving star isomorphism of the generated matrix algebras. On each full matrix summand the trace of a minimal projection is its representation multiplicity. Matching systems of matrix units therefore have the same multiplicities. Orthonormal bases for the images of the first diagonal unit can be transported to every other diagonal unit by the corresponding off-diagonal units. Matching these bases over the summands supplies the asserted unitary.

**Sharp obstruction on a constant-rank run.** Let a record bit have energies 0 and 1 and the memory ladder have energies $0,\ldots,b-1$. Exchange $|1,j\rangle$ with $|0,j+1\rangle$ for each $`0\le j<b-1`$, fixing the unpaired states. The gate is one energy-conserving permutation. With memory initially at zero, $b-1$ consecutive excited records are returned in their ground states and the memory rank stays one. No system unitary can make this conversion while preserving energy. This establishes the constant-rank threshold. No optimality claim is made for the general bound allowing rank increases.

## 3. Collective access

For one possibly collective unitary acting on $N$ records, suppose each input is supported fully on the same $P$ and the joint input has support $P^{\otimes N}\otimes I$ with a full-rank standard. Suppose each output is supported in $Q$ of equal rank. The initial support is mapped onto $Q^{\otimes N}\otimes I$ by dimension equality. Total energy is additive. For the trace word above with one letter, simultaneous conjugation gives

$$
 F_P(t)^N G_I(t)=F_Q(t)^N G_I(t).
$$

Both record factors equal the same positive rank at zero. Continuity fixes the root of unity on a neighbourhood of zero, hence all single-record word traces agree. The same argument works if the initial and final memory supports are identical proper subspaces, replacing $G_I$ by their common word. The mixed-word version holds for common gates required on all constant-letter inputs with the same initial and final memory support. A rank-deficient standard changing support after a collective gate is a distinct case, treated below.

## 4. Precision and coverage

**One shot.** Let the input be $\rho\otimes\tau$ of support $P\otimes I$, $`\mathrm{rank}\,P=r`$. Write $\alpha$ for the smallest positive eigenvalue of $\rho$, $\beta$ for the smallest eigenvalue of $\tau$, and $\epsilon$ for the probability of finding the outgoing record outside $Q$. Put $A=U(P\otimes I)U^\dagger$ and $D=Q\otimes I$. Then

```math
 \delta=\frac{\mathrm{tr}\,A(I-D)}{rd}\le
 \frac{\epsilon}{rd\alpha\beta},\qquad
 \frac12\|A/(rd)-D/(rd)\|_1\le\sqrt\delta .
```

The first bound uses input domination by $\alpha\beta(P\otimes I)$ from below. The second follows from rank at most $2rd$ and $\mathrm{tr}(A-D)^2=2rd\delta$. With $\bar P=P/r$, $\bar Q=Q/r$, $`\bar K=\mathrm{tr}\,K/d`$ and $T'=T-\bar K I$, conservation and the zero mean of the shifted memory energy give

$$
 |\mathrm{tr}((\bar P-\bar Q)H^2)|
 \le \mathrm{diam}((T')^2)
       \min(1,\sqrt{\epsilon/(rd\alpha\beta)}).
$$

Here $\mathrm{diam}$ is the spectral width. The exponential difficulty of learning about nearly unoccupied directions is not removed by the exact theorem. For the square-root law take a trivial memory, $H=\mathrm{diag}(0,1)$ and input and target unit vectors $(\cos\theta,\sin\theta)$ at angles $\pi/4\pm x/2$. The identity gate has leakage $\sin^2 x$, and the second moment difference has magnitude $|\sin x|$. Independent equal-energy flags and a flag swap can put these two vectors in orthogonal record sectors.

For a full-rank memory with *uniform* record and memory inputs, the bound uses just $\sqrt\epsilon$. If a transition cannot be made exactly, the one-shot bound can furnish a nonzero failure floor. In particular it is not necessary to infer the memory spectrum indirectly if the input occupation and bandwidth are bounded from independent calibration.

**Rank-deficient blocks.** Here take independent uniform record inputs and an independent standard of rank $k$ supported on $R$, with smallest occupied probability $\beta$. Allow a global unitary on the whole block and the standard. Suppose the probability that at least one record lies outside the target sector is bounded by $\epsilon_N$. A sum of individual leakage bounds also suffices. Write $T_N=\sum_i H_i+K$, and denote expectations of $T_N$ observables in $\bar P^{\otimes N}\otimes R/k$ and $\bar Q^{\otimes N}\otimes I/d$ by $\mathbb E_P,\mathbb E_Q$. For any positive function $g(T_N)$,

```math
 \sqrt{\mathbb E_P g}\le
 \sqrt{(d/k)\mathbb E_Q g}+
 \sqrt{\|g\|_{\rm op}\min(1,\epsilon_N/(k\beta))}.
```

Indeed put $A=U(P^{\otimes N}\otimes R)U^\dagger$ and $D=Q^{\otimes N}\otimes I$. Conservation gives $`\mathbb E_P g=\|\sqrt g A\|_F^2/(r^N k)`$. Insert $D+(I-D)$ before $A$ and use the triangle inequality, $`\|\sqrt g D A\|_F\le\|\sqrt g D\|_F`$ and the same leakage comparison as above. This is a finite bound on every event including tails. A lower bound on the required leakage follows by subtracting the first term and squaring the positive part.

For exact support take $g=e^{tT_N}$ for real $t$. With $m_P(t)=\mathrm{tr}(\bar P e^{tH})$ and similarly $m_Q$,

$$
 \log m_P(t)-\log m_Q(t)\le
 \frac{\log(d/k)+|t|\mathrm{diam}(K)}{N}.
$$

Arbitrarily long exact block protocols in both directions, with sublinear right-hand numerator, force equality of the entire single-record energy distributions. Without the reverse direction the inequality of limiting log moments forces equal means and $v_P\le v_Q$ by differentiation at zero, where $v$ denotes the single-record energy variance.

For a fixed finite standard and $\epsilon_N/(k\beta)\to0$, use spectral event indicators instead. Product state energy measurements have the classical law of a sum of independent outcomes. The law of large numbers forces equal means, since an event typical for $P$ and atypical for $Q$ contradicts the bound. Centre at the common mean, divide by $\sqrt N$ and take any fixed positive tail threshold $x$. Writing $Z_v$ for a centred normal of variance $v$, the central limit theorem gives

$$
 \Pr(Z_{v_P}>x)\le(d/k)\Pr(Z_{v_Q}>x).
$$

A zero variance contributes no positive tail. If $v_P>v_Q>0$, the ratio diverges for large $x$ by the Gaussian density, so again $v_P\le v_Q$. Reciprocal protocols force equality. This last limit uses control of the whole block leakage. Individual errors tending to zero arbitrarily slowly are insufficient to invoke the argument.

## 5. What connects this to motion

Apply any exact equality of single-record second moments at three distinct values of $s$ for the same pair of uniform sectors and $H(s)=M+sB(u)$. The energy labels, space and affine dependence are inputs. The resulting polynomial identity forces

$$
 \mathrm{tr}[(\bar P-\bar Q)B(u)^2]=0.
$$

The one-shot bounds at $0,\pm h$, denoted $E_0,E_+,E_-$, give the finite bound $(E_++2E_0+E_-)/(2h^2)$ on its absolute value. The same interpolation applies to the streaming estimates in [Entropy](Entropy.md). With sectors wholly contained in single squared-speed eigenspaces this identifies their squared speeds. Global scalarity needs a connected set covering the sector decomposition or a justified span test. Equal traces on two mixed sectors alone do not certify it.

The traces also test whether transition probability between energy eigenspaces is compatible with the same unitary on all letters. Equality of single-state energy distributions alone cannot generally do that. For example, take $H=\mathrm{diag}(0,1,2,3)$ and rank-two sectors spanned by normalized sums over disjoint pairs, respectively $(0,1),(2,3)$ and $(0,2),(1,3)$. Every diagonal entry of both projections equals $1/2$. All energy distributions on their normalized sectors agree. But no diagonal unitary can change the pattern of zero matrix entries, and $\mathrm{tr}(HPHP)$ is $6.5$ versus $5$. The full word test catches the difference.

The result concerns a specified isolated interface with finite support and an additive conserved quantity. A macroscopic apparatus with an unbounded reservoir, an external source of work, or access to previously delivered records can realize a different task. No physical origin of the required transfer operations or independent momenta is inferred from the algebra.
