# Three pair comparisons per index certify readable records

**Bounded Observer R532 · Mathematical draft for review**  
[Deterministic matrix checks](triangle.py)

Three isolated readers answer one port each. A checker reports one index and a sign. Can each reader instead name a whole word, agree with the other two, and correctly predict the sign at the index the checker actually reports?

**Yes, with a quantitative error bound independent of every system dimension.** The checker can use any finite-dimensional quantum measurement, including one that always selects the same index. There is no assumed external word, calibrated state, apparatus geometry or lower bound on the probability of a particular index. The error guarantee grows linearly in the number of indices for fixed test error rates. A classical example shows that this order is necessary.

## 1. Experiment and theorem

Let $n\ge1$. Three readers and a checker have any fixed joint finite-dimensional quantum state, possibly mixed and entangled. They occupy separate tensor factors. Each reader returns one sign from its own fixed binary POVM for the port it receives. Ports are $0,1,\dots,n$. Port 0 is the local anchor. The readers receive no other information or communication. Every trial counts. Independently of the preparation, choose one of the following tests.

* **Anchor.** Ask all readers for port 0. Require product plus. Write $p$ for the conditional loss.
* **Pairs.** For each index $i>0$ and unordered pair $j,k$, ask $i$ at $j,k$ and 0 at the third reader. Require product plus. Write $q_{jk,i}$ for the conditional loss.
* **Active.** The checker produces an outcome $(J,I,Y)$ with $I>0$ and $Y=\pm1$. Ask $I$ at $J$ and 0 at the other two. Require product $Y$. Write $\ell$ for the conditional loss.

A separate fresh uniform choice of $J$ is allowed. The theorem even permits the checker to choose $J$ jointly with its index and sign. The routing must follow the reported outcome. Each bypass test, including the anchor, must probe the same preparation law as the active test. An anchor selected by the checker need not sample that law. Section 6 gives an alternative when no independent anchor is available.

In the alternative readout, each reader locally writes a sign word $X_j$ **before** receiving any port. The checker performs the same active measurement. These operations act on separate factors. Define

```math
F=\Pr\{\text{the three words differ somewhere, or their common word has }X_I\ne Y\}.
```

Put

```math
Q=\sum_{i,j<k}q_{jk,i},\qquad
E=\frac{np+Q}{2-\sqrt2},\qquad
d(E)=
\begin{cases}
4E/(1+E)^2 & 0\le E\le1,\\
1 & E>1 .
\end{cases}
```

**Theorem.** There exist fixed local word readouts with

```math
\boxed{\displaystyle
F\le\min\left\{1,\ \frac52 d(E)+
2(\sqrt\ell+\sqrt{Q/2})^2\right\}.}
```

For a fresh uniform role independent of the checker, $Q/2$ inside the last square root may be replaced by $Q/3$. The probability of word disagreement alone is at most $3d(E)/2$. With mean pair error $\bar q=Q/(3n)$ the result is $O(n(p+\bar q)+\ell)$, uniformly in the dimensions. Section 7 shows that the dependence on $n\bar q$ cannot in general improve in order. The constants are upper bounds.

These readouts are mathematical alternatives to the tested operations and can require coherent access to the local systems. The theorem concerns the actual reported sign. An unasked index may carry no information about the world. A constant word, or a checker choosing an index already stored in the readers, is allowed.

## 2. Local reflections from four comparisons

Purify with an untouched spectator. For each reader replace every sign contraction $A$ on its space by the reflection

```math
\begin{pmatrix}A&\sqrt{I-A^2}\\ \sqrt{I-A^2}&-A\end{pmatrix}
```

on a common doubled local space, embedding into the first copy. This preserves all single-question statistics. Composing any extraction with the embedding gives a local readout on the original system. Write $\Psi$ for the embedded unit vector and $A_{ji}$ for the dilated port reflections. With $m$ the remaining reader, define

$$
S=\prod_j A_{j0},\quad M_{ji}=A_{ji}A_{k0}A_{m0},\quad
T_{jk,i}=A_{ji}A_{ki}A_{m0},\quad R_{ji}=A_{ji}A_{j0}.
$$

Here $S,M,T$ are reflections and $R$ is a local unitary. The anchor and pair losses are $`\|(I-S)\Psi\|^2/4`$ and $`\|(I-T_{jk,i})\Psi\|^2/4`$. Define the local reflection

$$
B_{ji}=\mathrm{sgn}\big((R_{ji}+R_{ji}^\dagger)/2\big),
\qquad \mathrm{sgn}(0)=+1 .
$$

It commutes with the local anchor, since conjugating $R_{ji}$ by the anchor takes its adjoint. Let $D_i$ be the projection onto unanimity of the three $B_{ji}$ at index $i$. These three operators commute by separation. Different indices may be incompatible.

**One-index estimate.** Put $`L_i=p+\sum_{j<k}q_{jk,i}`$. Then

```math
e_i:=\|(I-D_i)\Psi\|^2\le L_i/(2-\sqrt2),
\qquad \|(R_{ji}-B_{ji})\Psi\|^2\le4L_i .
```

To prove this, fix $i$ and suppress it. Since $T_{jk}=R_jR_k S$,

```math
H=S+\sum_{j<k}T_{jk}=(I+R_1R_2+R_1R_3+R_2R_3)S,
\qquad L_i=\langle 2I-H/2\rangle .
```

In the simultaneous spectrum of the three local unitaries write $z_j$ for their phases and $`c_j=\mathrm{Re}\,z_j`$. From $HH^\dagger$, the eigenvalue of $|H|$ in that sector is

$$
|1+z_1z_2+z_1z_3+z_2z_3|
=2\sqrt{1+c_1c_2+c_1c_3+c_2c_3}.
$$

Use $H\le|H|$. On a disagreement sector the sum of the three products is at most one, since at most one product can be strictly positive. Hence $2I-|H|/2$ there is at least $2-\sqrt2$. Everywhere it is nonnegative. For any fixed $j$, the product sum is at most $1+2|c_j|$. Consequently

```math
|z_j-\mathrm{sgn}\,c_j|^2
=2(1-|c_j|)\le4(2-\sqrt{2+2|c_j|}),
```

proving the second estimate. In particular $\sum_i e_i\le E$.

## 3. Transfer a complete sequence in one step

For a reflection $B$, append its sign coherently by the isometry with blocks $P_b(B)=(I+bB)/2$, $b=\pm1$. Write $W_j$ for the sequence appending the $n$ signs of reader $j$ in increasing order. The same order is used by all three sites.

The key observation is that two sites' sequences can be **interleaved** without changing them. Transfer that entire interleaved list to the remaining site in reverse order. Consecutive repetitions of the same reflection there must give identical signs. This avoids charging the cost of a prefix again at each later index.

Here are the details. Let $U$ be a sequence of sign appends on two sites, and $V$ a comparison sequence on the remaining site, using the corresponding local reflections in reverse order, identifying registers by their labels. At list position $a$, write the two reflections as $B_a$ and $C_a$. Expanding the sign blocks gives

```math
U^\dagger V=D'_1\cdots D'_r,\qquad D'_a=(I+B_aC_a)/2.
```

Indeed the adjoint reverses the block product of $U$. Every $B_a$ commutes with every $C_b$ by separation. Pair the factors in list order and sum each matching sign to get $`D'_a`$. Each $`D'_a`$ is an orthogonal projection. No commutation at a single site is needed.

For the full comparison of two words, interleave the two sites at each index. In $V$ the third site repeats that index twice consecutively. The two corresponding $`D'_a`$ commute and their product is exactly $D_i$, so $U^\dagger V=D_1\cdots D_n$. The comparison output has equal words because $P_+(B)P_-(B)=0$.

We also need a whole word at one site compared with **one sign** at the second site. Insert that sign immediately next to the same index of the first sequence. At the repeated index the product is again $D_i$. At every other index it is the pair-agreement projection, which dominates $D_i$. The comparison output again agrees at the repeated index.

**Projection estimate.** Suppose $U^\dagger V=P_1\cdots P_n$ for projections, possibly noncommuting, and $V\Psi$ belongs to a desired subspace. Put $u_{n+1}=\Psi$, $u_i=P_i u_{i+1}$ descending, and $`a=1-\mathrm{Re}\,\langle\Psi,u_1\rangle`$. Then

```math
a^2\le
\left(\sum_i\|(I-P_i)\Psi\|^2\right)
(1-\|u_1\|^2)
\le E(2a-a^2).
```

For the first inequality telescope $\Psi-u_1$ and use Cauchy–Schwarz on $(I-P_i)\Psi$ and $(I-P_i)u_{i+1}$. The squared norms of the second list telescope by orthogonality. The last inequality uses $`\|u_1\|^2\ge(1-a)^2`$ and $P_i\ge D_i$. Thus $a\le2E/(1+E)$ including $a=0$. For $E\le1$ the overlap of $U\Psi$ with the unit vector $V\Psi$ has modulus at least $(1-E)/(1+E)$. Squaring gives failure at most $d(E)$. Larger $E$ uses the trivial bound.

Each pair of extracted words therefore differs with probability at most $d(E)$. Whenever three words fail to agree, at least two pairs differ. All three readouts commute across sites, so summing the three bounds proves the disagreement guarantee.

## 4. Predict the checker's actual sign

Represent the arbitrary active measurement by an isometry recording its outcome $\omega=(j,i,y)$ in an orthogonal register. Keep any residual checker system. Write $\eta_\omega$ for the unnormalized conditional vectors. For every reader operator $C$,

```math
\sum_\omega\|C\eta_\omega\|^2=\|C\Psi\|^2,\qquad
\sum_\omega\|(M_{ji}-y)\eta_\omega\|^2=4\ell .
```

The first identity holds for a fixed $C$. In the second sum $j,i,y$ follow the outcome.

For analysis only, choose $k$ uniformly from the two readers other than $j$ and let $m$ be the remaining reader. Include this choice as another orthogonal outcome with amplitudes divided by $\sqrt2$. Write

```math
\Gamma=\frac14\sum_{\omega,k}\|(T_{jk,i}-I)\eta_{\omega,k}\|^2 .
```

For each fixed pair and index the selected outcomes are a subset of the full outcomes, with extra weight $1/2$. Thus $\Gamma\le Q/2$. For a fresh uniform role, the probability of selecting a specified unordered pair independently of the checker outcome is $1/3$, giving $\Gamma\le Q/3$.

The identity $T_{jk,i}M_{ji}=R_{ki}$ gives

```math
\|(R_{ki}-y)\eta_{\omega,k}\|
\le\|(M_{ji}-y)\eta_{\omega,k}\|+\|(T_{jk,i}-I)\eta_{\omega,k}\| .
```

On the spectral subspace where $B_{ki}$ has the opposite sign to $y$, $|z_k-y|^2\ge2$. Taking the array norm shows that measuring $B_{ki}$ on that branch disagrees with $y$ with total probability at most $2(\sqrt\ell+\sqrt\Gamma)^2$.

Compare $W_m$ with this single sign at $k$ using Section 3, transferring to $j$. The choice of sites and repeated index varies with the outcome only in this proof. Apply the projection estimate on the orthogonal direct sum of the branches. At every index the blockwise comparison projection dominates the fixed $D_i$ on each branch, so the sum of initial squared projection errors is still at most $E$ by completeness. Hence $X_{m,I}$ and the remote sign disagree with probability at most $d(E)$. The remote sign and $W_m$ live at different sites and can be measured jointly. The marginal law of $X_m$ and the checker is unchanged when the remote sign is replaced by the other two word readouts.

Consequently the probability that this selected word misses $Y$ is at most $d(E)+2(\sqrt\ell+\sqrt\Gamma)^2$ by the union bound. If all three extracted words agree, the selected word is their common word. Adding the disagreement bound proves the theorem.

## 5. How the readout relates to tested local responses

Every $B_{ji}$ commutes with its site's anchor. Thus the anchor sign $\lambda_j$ can be read alongside $X_j$, and their product across sites is plus with probability $1-p$. At zero anchor and pair losses the **original** port signs can be read jointly on the occupied support. Their values are $\lambda_j$ at port 0 and $\lambda_j X_{j,i}$ at port $i$.

To see this, the perfect products $S$ and $T_{jk,i}$ let any one port reflection on $\Psi$ be replaced by a unitary on remote sites. Hence it preserves its local reduced state and its support by partial trace. Section 2 gives $R_{ji}\Psi=B_{ji}\Psi$ and identical actions of all three copies of $B_i$. At one site any two $B$'s commute on the support. Move the rightmost one on $\Psi$ to a second site, the other to the third site, commute the remote factors and reverse the substitutions. This kills the commutator on $\Psi$, hence on the local Schmidt support. The same support argument gives $R_{ji}=B_{ji}$ there. Thus $A_{ji}=A_{j0}B_{ji}$ there. The support lies in the embedded original space, and its invariance intertwines each dilated port with the original compressed operator there. All products restrict correctly.

There is also a quantitative state-dependent comparison. Let $V_j$ denote the original embedding and let $\widehat W_j=W_jV_j$. Let $Z_{ji}$ multiply the extracted sign at $i$ and $`A^{\rm orig}_{ji}`$ denote the original sign contraction. In the next display all other embeddings are implicit, and $\psi$ denotes the original purification. For either other site $k$,

```math
\|\widehat W_j A^{\rm orig}_{ji}\psi
 -A_{j0}Z_{ji}\widehat W_j\psi\|
\le 2\sqrt{q_{jk,i}}+2\sqrt{L_i}+2\sqrt{e_i}+2\sqrt{d(E)} .
```

First the component of $A_{ji}\Psi$ outside the original embedded space at $j$ has norm at most $2\sqrt{q_{jk,i}}$, by comparison with $A_{ki}A_{m0}\Psi$. Next $A_{ji}=A_{j0}R_{ji}^\dagger$, and replacing the adjoint ratio by $B_{ji}$ costs at most $2\sqrt{L_i}$ by Section 2. Replacing $B_{ji}$ by $B_{ki}$ costs at most $2\sqrt{e_i}$. The remote reflection commutes with $W_j$ and its measured sign disagrees with $Z_{ji}$ with probability at most $d(E)$ by the single-sign comparison. This proves the estimate. For port 0 the analogous error against the extracted anchor alone is at most $2\sqrt p$. These are vector estimates on the tested preparation. They give no operator-norm bound on unused subspaces or on the post-measurement updates of a device.

## 6. If the anchor is not independently tested

When all active outcomes have $I>0$, one can replace $p$ throughout by the upper bound

```math
p\le\min\{1,(2\sqrt\ell+\sqrt{3Q})^2\}.
```

Indeed for each branch $R_{ji}^\dagger M_{ji}=S$. Replace $M_{ji}$ by $y$, then $R_{ji}^\dagger$ by $R_{ki}^\dagger$ using $T_{jm,i}T_{km,i}=R_{ji}R_{ki}^\dagger$, then use $T_{jk,i}M_{ji}=R_{ki}$ to replace the latter by $y$. The cost is twice the active residual norm plus the sum of three pair residual norms. Taking the array norm over branches and using Cauchy–Schwarz gives $`\|(S-I)\Psi\|\le4\sqrt\ell+2\sqrt{3Q}`$. This fallback can be much weaker. It does not treat a checker-selected anchor subset as a fresh bypass sample.

## 7. A linear dependence on the number of indices is necessary

For $n\ge2$ choose a uniform sign word $X$, a uniform hidden index $K$ and a uniform hidden reader $`J_*`$ independently. Give $X$ to two readers and flip its bit $K$ in the copy given to $`J_*`$. Call the local words $L_j$. The checker chooses $I$ uniformly from the indices different from $K$ and reports $Y=X_I$. Use any independent fresh role. Each reader answers plus at 0 and otherwise its own bit. The active and anchor losses are zero. Every pair check at every index has loss $2/(3n)$.

Consider arbitrary local word outputs $\widehat X_j$ from these classical preparations, even allowing extra shared randomness independent of the source. Let $f$ be the joint failure probability and $d_j$ the expected normalized Hamming distance between $\widehat X_j$ and $L_j$. Conditional on which reader got the flipped bit, the pair $(K,I)$ is independent of each individual uniform $L_j$, with each index marginal uniform. Thus $d_j=\Pr[\widehat X_{j,I}\ne Y]\le f$. The same $d_j$ is the probability of changing the bit at $K$, even conditional on which reader received the flip.

Select the flipped reader and a uniform unflipped reader. Their two local words differ at $K$. Whenever all three output words agree, at least one selected reader changed its own bit there. Averaging gives $1-f\le2\sum_j d_j/3\le2f$, so $f\ge1/3$. Mix this example at weight $\theta$ with a perfect source at weight $1-\theta$. The bad component still incurs conditional failure at least $1/3$, even if the component label is given locally. Thus for every $0\le\theta\le1$ the resulting test losses satisfy

$$
p=\ell=0,\qquad\bar q=2\theta/(3n),\qquad
F\ge\theta/3=n\bar q/2
$$

for **every** local extraction. This obstruction uses only finite classical systems. It concerns the joint task of agreement and prediction, since agreement alone is always possible by reporting a constant word.

## 8. A consequence for the earlier calibrated star experiment

The interleaved transfer also improves the R531 star result from a quadratic to a **linear** dependence on $n$, with no extra pair tests in that experiment. This section alone assumes the specific, trusted star effects. Its success projection asks for the **calibrated verifier ray** as well as matching words. This is stronger than predicting the next reported sign.

Use the R531 independent anchor of weight $\tau$ with conditional loss $p$ and uniform active roles with conditional loss $l$. Put $L=\tau p+(1-\tau)l$. On the $n+1$ dimensional verifier the active effects, conditional on activity, are outer products of $|0\rangle/\sqrt{2n}+y|i\rangle/\sqrt2$. The target ray at word $x$ is $|\psi_x\rangle=|0\rangle/\sqrt2+\sum_i x_i|i\rangle/\sqrt{2n}$. Define

$$
C_n=\frac94+\left(\frac32+\frac1{\sqrt{2n}}\right)^2+
\left(\sqrt6+\frac1{\sqrt{3n}}\right)^2 .
$$

The probability of failing the joint projection onto three equal words and their target ray is at most

```math
\boxed{\displaystyle
\min\left\{1,\ C_n\,\frac{6nL}{\tau(1-\tau)}\right\}.}
```

At $n=16$ and $\tau=1/2$ the coefficient of $L$ is about 4,527. This improves the earlier fixed-order coefficient of 76,522. It remains a sufficient bound.

**Reduction to reflections.** Write the purified vector as $|0\rangle v+\sum_i |i\rangle w_i/\sqrt n$. Retain the original dilated $R_{ji}$ and embed each site into two copies with equal positive amplitudes. For this section use the reflection

```math
B_{ji}=\begin{pmatrix}0&R_{ji}\\R_{ji}^\dagger&0\end{pmatrix}
```

in place of the rounded reflection. The embedded vectors keep the same symbols. As in R531, put $`a_{ji}=\|B_{ji}v-w_i\|`$ and $A=\sum_{ji}a_{ji}^2$. Then

$$
A\le6n(\sqrt l+\sqrt p)^2\le 6nL/[\tau(1-\tau)] .
$$

For clarity, before the last embedding let $`r_{ji}=\|M_{ji}v-w_i\|`$. Summing the two sign loss probabilities at each port gives $\sum r_{ji}^2=6nl$. The anchor gives $`\|(S-I)v\|^2+\sum_i\|(S-I)w_i\|^2/n=4p`$. The squared error $a_{ji}^2$ is the mean of $`\|R_{ji}v-w_i\|^2`$ and $`\|R_{ji}w_i-v\|^2`$. Their unsquared norms are bounded by $`r_{ji}+\|(S-I)v\|`$ and $`r_{ji}+\|(S-I)w_i\|`$, respectively, since $M_{ji}$ is an involution. The triangle inequality on the two arrays and weighted Cauchy–Schwarz give the claim.

**Agreement on the reference vector.** Let $D_i$ be unanimity of the new reflections and $`D=\sum_i\|(I-D_i)v\|^2`$. On a nonunanimous triple exactly two pairs differ. Therefore

```math
D=\tfrac18\sum_{i,j<k}\|(B_{ji}-B_{ki})v\|^2\le3A/8.
```

The inequality uses the identity that three squared pair distances sum to three times the sum of squared distances from their mean, which is minimal among possible centers. At index $i$ use $w_i$ as the comparison center.

Let $W=W_1W_2W_3$ append all the local words and let $P$ project onto equal outputs. By Section 3, for the unnormalized vector $v$ any pair of whole words disagrees with squared norm at most $4D$, using $d(u)\le4u$ after normalization. The same applies to a whole word versus one remote sign at its corresponding index. The zero vector is immediate. Thus $`\|(I-P)Wv\|^2\le6D`$.

**Agreement on the other components.** For each pair $j,k$, discard the isometry at the third site $m$ when computing its disagreement norm. Replace $w_i$ by $B_{mi}v$ at cost $a_{mi}$. The substituted reflection commutes with both readouts, so the pair disagreement norm on $w_i$ is at most $2\sqrt D+a_{mi}$. Summing over pairs, dividing by two and averaging over indices gives

```math
\left(\frac1n\sum_i\|(I-P)Ww_i\|^2\right)^{1/2}
\le\sqrt{6D}+\sqrt{A/(2n)} .
```

**The ray.** Choose $k$ with $\sum_i a_{ki}^2\le A/3$ and any $j\ne k$. Write $Z_{ji}$ for the sign of bit $i$ in output register $j$. Section 3's single-sign comparison gives

```math
\|Ww_i-Z_{ji}Wv\|\le a_{ki}+4\sqrt D .
```

Indeed substitute $B_{ki}v$, discard $W_k$ and the unused site's isometry from the norm, and compare reader $j$'s extracted bit against the remote reflection. Opposite signs have distance two. The choice of $j,k$ is only for bounding errors and does not change any readout.

The vector $|0\rangle PWv+\sum_i|i\rangle Z_{ji}PWv/\sqrt n$ belongs to the target subspace. Bound the squared distance to it by splitting each active component into its orthogonal $P$ and $I-P$ parts. The three preceding estimates give at most

$$
6D+\left(\sqrt{6D}+\sqrt{A/(2n)}\right)^2+
\left(4\sqrt D+\sqrt{A/(3n)}\right)^2\le C_n A .
$$

This proves the bound.

**Necessity of the order.** Use the hidden flipped-reader construction of Section 7, now giving the verifier the calibrated pure state $\psi_X$ for the unflipped word. Its active index is uniform including $K$, so $p=0$ and $l=1/(3n)$. For any extracted common label $z$, the conditional probability of passing the ray projection is $`(1-\mathrm{dist}_H(X,z)/n)^2`$. Failure at least covers normalized Hamming distance to $X$, also on disagreement trials where failure is one. Thus each local distance $d_j$ to the reader's supplied word is at most $f+1/(3n)$ for joint failure $f$. As in Section 7, $1-f\le2\sum_jd_j/3$, so $f\ge1/3-2/(9n)$. Mixing this example with a perfect source scales the lower bound and the test loss by the same weight. Hence a bound of smaller order than $nL$ at fixed $\tau$ is impossible in general.
