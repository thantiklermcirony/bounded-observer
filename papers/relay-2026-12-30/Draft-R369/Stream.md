# Which averages survive a detector that keeps turning?

**R369 · One-stream argument · Written proof**

An unknown detector can continue evolving during every wait and retain information indefinitely. In the model below one long record still gives the source's tracial correlations up to a separate common multiplier for each pair of wait counts. The multiplier can be random, even in the infinite record. It need not agree with the empty reference.

## 1. What the observer can recover

The source $S=R\otimes H$ has finite dimension $d$, with one exposed root qubit $R$. The detector has a finite memory $M$. Source gates $X,Z$ act on the root alone. The two wait gates on the joint system are $U\otimes M_U$ and $V\otimes M_V$. The memory conjugations commute, so a word with $u$ occurrences of $U$ and $v$ of $V$ acts on the memory by $\mathcal R_{uv}$, regardless of their order. All gates and instruments are fixed. Memory can start entangled with the source. There is no reset.

At every block choose independently from the same finite or countable menu. Include singleton $I,X,Z,U,V$ with positive probabilities and the desired two-read probes, each with positive probability. Use the independent uniform root Paulis and signed Z-character score of [R368](../Draft-R368/Memory.md). On each probe the fixed first and second instruments can couple $R$ to $M$. No side information about the word or private settings goes to the instrument. The only extra evolution of memory is the stated wait action. Randomness and readable signs are supplied operational resources.

The score is the product of both outcome signs and the Z characters of the first outgoing and second incoming Pauli. The character equals $+1$ on $I,Z$ and $-1$ on $X,Y$.

The **balanced subgroup** on the source consists of the values of formal group words in $X,Z,U,V$ whose net signed exponents of $U$ and $V$ both vanish. It suffices that its commutant on $S$ consist of scalars. This hypothesis is stronger than irreducibility of the unrestricted source group. Positive words below are executed without formal inverses.

For the probe word $W$ with counts $(u,v)$, let

```math
C_W=\tfrac12\mathrm{Tr}_R[(Z\otimes I_H)W^\dagger(Z\otimes I_H)W],
\qquad a_W=\mathrm{Tr}(C_W)/\dim H.
```

Use the transfer blocks of the signed read maps from R368 and put

```math
D_{uv}=(J_1)_{z0}^*\mathcal R_{uv}^*((J_2)_{0z}^*(I_M)).
```

The first and second $J$ are the differences of their respective outcome maps. Explicitly $`(J_\ell)_{ij}(A)=\mathrm{Tr}_R[(P_i\otimes I)J_\ell(P_j\otimes A)]/2`$, where $P_0=I$, $P_z=Z$. The star means trace dual. The R368 Pauli averages give the pre-block score effect $I_R\otimes C_W\otimes D_{uv}$, with the extra memory channel inserted between reads. This is valid on correlated inputs.

**Conclusion.** With probability one there is a single, possibly path-dependent, memory state $\omega_\infty$ such that simultaneously for every listed probe,

```math
\widehat s_W(n)=\frac1n\sum_{t=1}^n
  \frac{\mathbf1_{\{\text{choice at }t=W\}}\,S_t}{p_W}
\ \longrightarrow\ a_W\,b_{uv},\qquad
b_{uv}=\mathrm{Tr}(\omega_\infty D_{uv}).
```

Here $S_t$ is the signed probe score and $p_W$ the probability of that probe setting. Equivalent limits hold on dividing raw totals by the actual probe counts. Thus **ratios within a fixed count pair** converge to the corresponding source ratios whenever the observed limiting denominator is nonzero. A known nonzero linear normalization on that class works as well if its observed value stays nonzero. The stream calculation itself gives no rule for dividing out different $b_{uv}$ across classes.

## 2. Empirical conditional states

Let $\rho_t$ be the conditional joint state after block $t$, and $T$ the unsigned channel averaged over the whole menu. Then $\mathbb E[\rho_t\mid\mathcal F_{t-1}]=T\rho_{t-1}$, where $\mathcal F$ records the choices and outcomes. Every matrix coordinate of $\rho_t-T\rho_{t-1}$ is a bounded martingale difference. Its average tends to zero almost surely, by the bounded-increment inequality and summability at every fixed positive tolerance. Telescoping gives

$$
(I-T)\bar\rho_n\to0,\qquad
\bar\rho_n=\frac1n\sum_{t=1}^n\rho_{t-1}.
$$

Every cluster point is stationary. In fact the whole average converges almost surely. The Cesàro averages of the powers of $T$ converge to a projection $\Pi$ onto its fixed space. In finite dimension the powers are bounded by trace-norm contraction on Hermitian matrices, so eigenvalues on the unit circle have no growing Jordan blocks and only eigenvalue one survives averaging. For any Hermitian $A$, $`\mathrm{Tr}[(\Pi^*A)\rho_t]`$ is a bounded martingale and has an almost-sure limit. Use a finite basis of such tests. Their Cesàro limits determine every cluster point $\xi$ because $\Pi\xi=\xi$. Compactness then gives convergence to one stationary state along that record. The individual $\rho_t$ may continue moving.

For each probe, subtracting the conditional mean from its probability-weighted score gives another bounded martingale difference. These averages also vanish, simultaneously by a countable intersection. It remains to show every stationary joint state is a product with tracial source.

## 3. Factorization without a unique or faithful memory state

Write $\tau=I_S/d$. The channel $T$ is a mixture of product channels $\mathcal A_j\otimes\mathcal B_j$ with each source channel unital and trace preserving. This holds for each singleton. For a probe, the independent unsigned incoming and outgoing Pauli averages at each read give root depolarization tensored with the memory 00 channel. The two intervening wait actions also factor. A shared classical choice of word can still correlate source and memory.

For a joint density matrix $\xi$ let $`\omega=\mathrm{Tr}_S\xi`$ and $\sigma=\tau\otimes\omega$. Use the functional

```math
F(\xi)=\min_L\left\{\mathrm{Tr}\,L:
   \begin{pmatrix}\sigma&\xi\\ \xi&L\end{pmatrix}\succeq0\right\}
=\mathrm{Tr}(\xi\sigma^+\xi).
```

Here the inverse is taken on the support. Positivity gives $`\mathrm{supp}\,\xi\subseteq\mathrm{supp}\,\sigma`$, so completing the square on that support proves the equality. Three properties suffice.

1. $F$ is convex because both upper blocks are linear in $\xi$ and feasible block matrices can be mixed.
2. At fixed $\omega$ it is strictly convex, being a positive definite squared norm on the supported Hermitian matrices.
3. It cannot increase under any of the product channels above. Applying the channel entrywise preserves positivity by complete positivity. The upper left becomes $\tau\otimes\mathcal B_j(\omega)$ and the lower trace is preserved.

Now fix a stationary $\xi$ and any positive words $W_1,W_2$ with the same wait counts. Pad with singleton identities to equal length $L$. In the mixture for $T^L$ the two singleton paths have positive weight, with unitary joint action and **identical memory marginal** after evolution. Their joint outputs must agree. Otherwise mixing these two terms first would strictly lower $F$, and averaging the remaining terms could never recover $F(\xi)$. For an infinite mixture, put all other terms into their normalized remainder channel. That channel also transports $\sigma$ to the correct product reference and obeys property 3.

Removing the common memory conjugation shows that $\xi$ commutes with $(W_2^\dagger W_1)\otimes I_M$. The closed group generated by these positive-word relatives contains the balanced subgroup. To see this, prefix both chronological paths by the same generator $G$. This puts $G^\dagger(W_2^\dagger W_1)G$ among the relatives. In finite dimension $G^{-1}$ is a limit of nonnegative powers of $G$ by compactness of the unitary group, so both conjugation directions preserve the closed group. It is therefore normal in the generated group, in the sense needed for products of generators and their inverses. It contains $X,Z$ by comparison with identity, and the commutator of $U,V$ by comparing $UV$ with $VU$. Modulo it the root generators vanish and the two waits commute, so every balanced word belongs to it.

By the scalar commutant hypothesis each matrix entry of $\xi$ in a memory basis is scalar on $S$. Hence $\xi=\tau\otimes\omega$. This establishes the claimed stream limit. The state $\omega$ need only be stationary for the averaged memory channel. No individual wait invariance, uniqueness of the memory state, or numerical mixing rate was used.

## 4. Two ways the conclusion can lose information

**A reference can vanish on an entire count class.** Use a parity detector measuring $Z_R\otimes Z_M$ projectively at both reads. Its two selected transfer blocks act by $`A\mapsto\{Z_M,A\}/2`$. Let the memory rotate around X through an angle $\theta$ per U wait and remain idle under V. Then $D_{uv}=\cos(u\theta)I_M$. At $\theta=\pi/2$ all odd-U classes have zero limiting scores regardless of the source. The empty reference is one. This defeats that ratio method even for a source consisting of the root alone, which meets balanced irreducibility. Other statistics might still help.

**Irreducibility of all the switches together is insufficient.** Here is a finite example with nonzero references. Take hidden and memory bits $H,M$. Let a U wait flip both bits. Before the hidden flip, apply to the root $R_h$ selected by its hidden bit $h$. With $R_a(\phi)=\exp(-i\phi\sigma_a/2)$ set

$$R_0=R_y(\pi/4),\qquad R_1=R_y(\pi/4)R_z(\pi/2),\qquad V=U^2,\quad M_U=X,\quad M_V=I.$$

The full source commutant is scalar. Commutation with $X,Z$ on the root leaves only $I_R\otimes B_H$. Commutation with the controlled flip forces the diagonal entries of $B_H$ equal and the off-diagonals zero because $R_0,R_1$ are linearly independent. Every balanced word, however, preserves the hidden bit.

At each read measure root Z. If $M=1$, rotate the resulting eigenstate about Y through $\pi/2$. Otherwise leave it unchanged. The memory bit itself is untouched at a read. In the classical bit sectors the second-read input coefficient is always one. The first-read output coefficient is one at $M=0$ and zero at $M=1$.

Start with $H=M=0$. Use the five singleton controls and the two probes $U^2$ and $UZU$ with positive probabilities. The bits remain synchronized. Only singleton U flips their common value at a block boundary, so each value has limiting frequency one half. The two source responses on hidden input bits zero and one are respectively $(1/2,0)$ for $U^2$ and $(1/2,1)$ for $UZU$. Indeed the Z-to-Z coefficient is obtained from $R_{1-h}P R_h$ with $P=I,Z$. The first root Pauli average makes this calculation independent of the incoming root state.

Thus the two tracial responses are $1/4$ and $3/4$, but both empirical scores converge to $1/4$ because the detector discards the contribution from the second sector. The observed ratio is one where the tracial ratio is one third. The memory has learned no switch labels. It simply turns in step with a hidden degree of freedom.

**Scope.** This is an asymptotic statement about a fixed finite model and its supplied random controls. It does not itself identify hidden dynamics, guarantee a usable reference, or bound the number of blocks needed for a specified accuracy.
