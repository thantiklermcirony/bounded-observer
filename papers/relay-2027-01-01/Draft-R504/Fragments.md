# Which copies of a record matter?

[R504 guide](README.md) · [Central argument](Keeper.md)

[Synthetic checks](fragments.py) · [Transcript](fragments.txt)

**Eight observers can each guess one local bit 90% of the time.** If their guesses are independent conditional on that bit, two laboratories left without those records can identify a separate unit target sign at most 50.84% of the time. If all eight inherit the same error, the laboratories can reach 80%. Both examples have a fair local bit and perfect agreement between the laboratories about that bit.

## An exact rule for access by messages

Use real two-level systems, $X$ the bit flip, $Z=\mathrm{diag}(1,-1)$, $R=XZ$ and $W=R\otimes R$. Supply one target $(I+HsW)/4$, with $H=\pm1$ equally likely and $0\le s\le1$ known. Independently supply an arbitrary known real density $\Omega$ on reference halves $A,B$, helper systems $C$ and inaccessible systems $F$. Each laboratory gets its own target and reference halves. Helpers have a specified partition of $C$ into sites. All sites have local real operations, local ancillas, shared randomness and classical messages, with no other shared state or transmission of quantum systems. Take suprema over finite protocols. Write $`\|\cdot\|_1`$ for trace norm.

Put

```math
T=\mathrm{Tr}_{ABF}[(W\otimes I)\Omega],\qquad
V=\sup_{\{M_y\}}\sum_y|\mathrm{Tr}(T M_y)|,
\qquad P_{\rm best}=\frac{1+sV}{2}.
```

The last equality is the claim. **Only the helpers** participate in the measurement $`\{M_y\}`$ defining $V$. At one joint helper site $`V=\|T\|_1`$ by measuring the spectral sign of the real symmetric $T$. Without helpers $V=|\langle W\rangle|$. With separate helpers $V>0$ exactly when $T$ pairs nontrivially with some tensor product of local symmetric matrices. Such a product can be tested by local spectral measurements. Conversely every fully refined measurement effect is such a product.

**Proof.** On each complete protocol branch the effect factors as $E_A\otimes E_B\otimes E_C$ by grouping local histories. Every factor is symmetric and positive. Average the difference of input states over identity and transpose on the entire first laboratory, then independently on the second. Branch probabilities see no change. The target difference $sW/2$ is odd on each side, so the reference must be odd on each too. Its surviving part after tracing out $F$ is $W\otimes T/4$, since the skew space on each reference half is spanned by $R$. In laboratory order the visible difference is
$$
(s/8)J_A\otimes J_B\otimes T,\qquad J=R\otimes R
$$
with each $J$ now acting locally. Averaging on just one laboratory can leave extra terms involving a skew on $C$.

The helpers can simulate the entire transcript by replacing the laboratories with two independent maximally mixed local four-dimensional systems. The resulting measurement on $C$ has effects $`M_y=(\mathrm{Tr}\,E_A/4)(\mathrm{Tr}\,E_B/4)E_C`$. Since $`|\mathrm{Tr}(JE)|\le\mathrm{Tr}\,E`$, the absolute branch probability difference is at most $2s|\mathrm{Tr}(T M_y)|$. Half the sum bounds success bias $2P-1$. Conversely let helpers measure first and announce the sign of $\mathrm{Tr}(T M_y)$. Multiply this by both local $J$ results to guess $H$. The bias is exactly $s\sum_y|\mathrm{Tr}(T M_y)|$.

**Calibration from repeated trials.** For any fixed helper rule with signed output $D=\sum_y r_y M_y$, $r_y=\pm1$, test $x_D=\langle (X\otimes X)D\rangle$ and $z=\langle Z\otimes Z\rangle$ on separate fresh source draws. The comparison strength with this rule is $t_D=\langle WD\rangle$. As $W=(X\otimes X)(Z\otimes Z)$ and the factors commute, $|t_D-x_D|\le1-z$. Thus $z=1$ gives exact calibration from ordinary correlations. For imperfect agreement, $|x_D|>1-z$ certifies a usable sign, allowing for uncertainty in both measurements. A rule fitted to data needs independent validation. These statements concern ideal source statistics with trusted axes.

## What inaccessible records cost

Let $p_b$ be the probability of $Z_A$ bit $b$, $\Delta=p_0-p_1$ and $\lambda=2\sqrt{p_0p_1}$. In a separate experiment read the inaccessible systems in any chosen way. Write $P_b(y)$ for the conditional outcome law. Then
$$
V\le\lambda\sum_y\sqrt{P_0(y)P_1(y)}.
$$
Indeed, after outcome $y$ purify the unnormalized remaining state and split its vector by bit $b$. The two parts have squared norms $p_bP_b(y)$. The operator $WD$ exchanges bit sectors and has norm at most one, so Cauchy–Schwarz bounds the contribution by twice the product of those norms. Sum over $y$ and optimize $D$. This is sharp for any specified classical laws. Use the pure source $`\sum_{b,y}\sqrt{p_bP_b(y)}\,|bb\rangle|y\rangle`$ and read $y$ in its displayed basis.

Suppose each of $n$ inaccessible fragments makes its own best guess. Write $d_i=2P_{\mathrm{guess},i}-1$, including prior bias. Choose one such measurement on each. For $\lambda>0$ the sharp bounds given these numbers are

| Hypothesis about the selected readings | Largest possible $V$ |
|---|---|
| Independent conditional on the bit | $\displaystyle\lambda\prod_{i=1}^n\frac{\sqrt{1-d_i^2}}{\lambda}$ |
| Arbitrary dependence, $n\ge1$ | $\displaystyle\sqrt{1-\max_i d_i^2}$ |

For $\lambda=0$ the reference is useless. An empty product gives $\lambda$. A single inaccessible perfect prediction forces zero in either model.

To prove the table, set $a_y=p_0P_0(y)$ and $b_y=p_1P_1(y)$ for a single optimal reading. Then $d_i=\sum_y|a_y-b_y|$ by optimal decoding. The vectors $(|a_y-b_y|,2\sqrt{a_yb_y})$ have lengths $a_y+b_y$ summing to one. Hence the overlap bound for that fragment is at most $\sqrt{1-d_i^2}$. Use the strongest fragment alone, or factor the overlap of the full conditional laws if independent. Even independence of the quantum states is unnecessary. If the full conditional laws are within total variations $\epsilon_b$ of the products of their marginals, add at most $\lambda(\sqrt{2\epsilon_0}+\sqrt{2\epsilon_1})$ to the product bound. This follows by telescoping the inner product of square roots and using $(\sqrt u-\sqrt v)^2\le|u-v|$.

**Attainment and local erasure.** Take
$$
\sqrt{p_0}|00\rangle\bigotimes_i|u_i\rangle+
\sqrt{p_1}|11\rangle\bigotimes_i|v_i\rangle,\qquad
c_i=\langle u_i|v_i\rangle=\frac{\sqrt{1-d_i^2}}{\lambda}.
$$
The optimal bias on one fragment equals the trace norm of $p_0u_i u_i^\mathsf T-p_1v_i v_i^\mathsf T$, which is $\sqrt{1-\lambda^2c_i^2}$ by its two eigenvalues. For **every** division of these fragments into helpers and inaccessible records the exact value is
$$
V=\lambda\prod_{i\in F} c_i.
$$
Each helper measures a symmetric orthogonal reflection exchanging $u_i,v_i$ and sends the outcome sign. Use the identity for identical vectors. The product of the signs supplies $D$, giving the displayed strength and matching the upper bound. Each helper's sign has the same conditional law under both branches. Erasure needs coherent control of the record. Deleting a classical message leaves any surviving copies intact.

If all fragments are accessible, the same value $\lambda$ holds for arbitrary pure unit branch vectors on $C$, even entangled ones. At each site choose a basis in which the difference of the two normalized branch marginals has zero diagonal. Every traceless real symmetric matrix admits one by finding a zero quadratic form between its extreme eigenvectors, compressing to the orthogonal complement and repeating. The local outcome laws agree, so the next site can repeat conditionally. At the last site the remaining real amplitudes have equal magnitudes. Send their relative sign for each transcript.

**Shared errors.** In the opening example, eight independent records give $V\le 0.6^8$. For a shared error, take the two normalized branches $\sqrt{0.9}|0^8\rangle+\sqrt{0.1}|1^8\rangle$ and the same vector with the weights swapped. Every observer sees the same guess. The overlap is $0.6$.

In general put $m=\max_i d_i$. When $m=|\Delta|$ use identical normalized branch vectors. Otherwise take product vectors $\chi_\pm=\bigotimes_i\chi_{i,\pm}$ whose squared local overlaps are $(m^2-d_i^2)/(m^2-\Delta^2)$. At least one overlap vanishes. For $\ell=\pm1$ put $w_\ell=(1+\ell\Delta/m)/2$. Use $\sum_b|bb\rangle|\phi_b\rangle$ with

```math
\phi_b=\sum_{\ell=\pm1}\sqrt{w_\ell(1+(-1)^b\ell m)/2}\,\chi_\ell.
```

The squared norms are $p_b$ and $2\langle\phi_0|\phi_1\rangle=\sqrt{1-m^2}$. Cross terms cancel in $\phi_0\phi_0^\mathsf T-\phi_1\phi_1^\mathsf T$. Its reduction to fragment $i$ is $m$ times the difference of the two local projections weighted by $w_+,w_-$. Its trace norm squared is $m^2-(m^2-\Delta^2)|\langle\chi_{i,+}|\chi_{i,-}\rangle|^2=d_i^2$. This proves simultaneous sharpness for unequal observer accuracies.

## Does the location of a helper matter?

For $z=1$ the reduced state on $ABC$ is supported on $00,11$ and has blocks $`\left(\begin{smallmatrix}P&K\\K^\mathsf T&Q\end{smallmatrix}\right)`$ there. A single detached helper gives $`V=\|K+K^\mathsf T\|_1`$. Now place all of $C$ inside laboratory A, allowing that laboratory coherent operations across $C$ and its own halves. Then $`V_A=2\|K\|_1`$.

Indeed put $`L_K=\left(\begin{smallmatrix}0&-K\\K^\mathsf T&0\end{smallmatrix}\right)`$. Averaging the input difference over transpose on laboratory B gives $`(s/4)(R\otimes L_K)_A\otimes J_B`$, of trace norm $`4s\|K\|_1`$. Half that norm bounds success bias. Choose orthogonal $U$ maximizing $`\mathrm{Tr}(U^\mathsf T K)=\|K\|_1`$ by singular value decomposition. Measure $R\otimes L_U$ and $J_B$ locally. Their product has mean $`Hs\,2\|K\|_1`$. The strength can be calibrated with the symmetric readings $L_U(Z_A\otimes I_C)$ and $X_B$ since $z=1$.

Take $C$ to be two bits and $F$ four-dimensional. Let $e_0=\sum_{j=1}^4|j\rangle_C|j\rangle_F/2$, $U=(3R\otimes R+4R\otimes I)/5$ and $e_1=(U^\mathsf T\otimes I)e_0$. The two terms of $U$ commute, one symmetric and one skew, giving $U^\mathsf T U=I$. For the source $(|00\rangle e_0+|11\rangle e_1)/\sqrt2$, $K=U/8$. Both $C$ and $F$ separately have identical marginals under either bit. Yet the unit-target success chances are

| Access to the same $C$ | Success | Reason |
|---|---:|---|
| Two separate helpers exchanging messages | 50% | $T=3(R\otimes R)/20$ is invisible to every product of symmetric effects. |
| One joint helper exchanging messages | 80% | $`\|T\|_1=3/5`$. |
| Coherent control at laboratory A | 100% | $`2\|K\|_1=1`$. |

Thus even complete absence of bit information in the outside marginal does not certify that a given coalition can use the source.

## Context

For two real bits $|\langle W\rangle|$ is the concurrence of [Caves, Fuchs and Rungta, Eq. 2.22](https://arxiv.org/pdf/quant-ph/0009063#page=8). The helper optimization is a version of [localizable entanglement](https://arxiv.org/abs/quant-ph/0411123) using this concurrence and the specified real measurement class. Compare [restricted distinguishability measures](https://arxiv.org/abs/0810.2327), [Englert's complementarity bound](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.77.2154), [Miatto et al. on access to part of an environment, Eqs. 3–6](https://arxiv.org/pdf/1502.07030#page=2) and [Zwolak, Riedel and Zurek on separately recorded conditional states, Eq. 7](https://arxiv.org/pdf/1603.01916#page=2). The distinctions here concern the real sign decision with the laboratories kept separate. No priority claim or physical demonstration is intended.
