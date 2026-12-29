# How much algebra survives a wrong sign?

**Daniel John Murray · R396 · Quantitative addendum · Written proofs**

[Checks](robust.py) · [Output](robust.txt)

The two calibrated pair tests give sharp bounds on squared errors in the algebra of the tested signs. Combining all the pair errors gives a lower bound on the size of a single physical carrier. For example, 100 proposed qubits giving at most $10^{-6}$ wrong-sign probability on every tested relation require more than $0.935\times2^{100}$ dimensions under the tracial assumptions below. This is a statement about true probabilities. Establishing that precision from observed frequencies is a separate task.

## 1. Exact error profiles

Take Hermitian involutions $A,B,Q$ on one finite space with $QAQ=-A$, $QBQ=B$. Compare the outcomes of a projective $Q$ read before and after $U=\exp[-it(A+B)]$. Sum over both initial outcomes. Let $e_R$ be the probability of failing to **return** at $t=\pi/\sqrt2$ and $e_F$ the probability of failing to **flip** at $t=\pi/2$. They test anticommutation and commutation respectively. Let $\rho$ be the state before the first read. Define

$$
 C=(AB+BA)/2,\qquad
 X_R=C^2,\qquad X_F=I-C^2=\tfrac14[A,B]^\dagger[A,B].
$$

Write $h_t(u)=\cos(2t\sqrt u)$ and
$$
 L_t(w)=\tfrac12[h_t(1+w)+h_t(1-w)],\qquad
 R(x)=\tfrac12[1-L_{\pi/\sqrt2}(\sqrt{1-x})],\quad
 F(x)=\tfrac12[1+L_{\pi/2}(\sqrt{x})].
$$
Then exactly

```math
 \boxed{e_R=\mathrm{Tr}\,\rho R(X_R),\qquad e_F=\mathrm{Tr}\,\rho F(X_F).} \tag{1}
```

Indeed the mean product of the two outcomes is the expectation of $\mathrm{Re}(U^\dagger Q U Q)$, where $`\mathrm{Re}\,D=(D+D^\dagger)/2`$. The generators $A+B$ and $Q(A+B)Q=B-A$ anticommute and square to $2(I+C)$ and $2(I-C)$. Since $C$ commutes with both, all sine terms in the product of the two exponentials have vanishing Hermitian part, including the cross term. At zero frequency use the continuous sine quotient. The remaining cosine product at eigenvalue $c$ of $C$ is $L_t(\sqrt{1-c^2})$ by the sum formula. This yields (1).

In the tracial case $\rho=I/d$, preparing just the positive sector uniformly gives the same errors because $A$ exchanges the two $Q$ sectors and commutes with $C^2$. Equivalently for input $(I+rQ)/d$, $`0<r\le1`$, read $Q$ only at the end. The raw wrong-sign probability relative to initial sign plus is $(1-r)/2+r e$ for either target. The offset follows by linearity and $`\mathrm{Tr}\, Q=0`$.

## 2. Sharp stability for any spectrum

Put $`x_R=\mathrm{Tr}\,\rho X_R`$, $`x_F=\mathrm{Tr}\,\rho X_F`$. For the two separate tests,

```math
 \boxed{\begin{aligned}
 \sin^2(\pi/\sqrt2)\,x_R &\le e_R\le R(x_R)\le(\pi^2/8)x_R,\\
 (\pi^2/16)x_F &\le F(x_F)\le e_F
 \le \tfrac12[1+\cos^2(\pi/\sqrt2)]x_F .
 \end{aligned}} \tag{2}
```

Thus the defect in the norm $`\|D\|_\rho^2=\mathrm{Tr}\,\rho D^\dagger D`$ is of order $\sqrt e$, with both exponents sharp. The exact upper limits on squared half-defects given an observed error are $e_R/\sin^2(\pi/\sqrt2)$ and $F^{-1}(e_F)$. The second is at most $16e_F/\pi^2$.

**Curvature proof.** $R$ is strictly concave increasing and $F$ strictly convex increasing on $[0,1]$. To see this, write $D_0(z)=\cos z$ and $D_{m+1}(z)=-D_m'(z)/z$ with continuous limits. From $`D_1(z)=\int_0^1\cos(sz)\,ds`$, differentiating gives

```math
 D_{m+1}(z)=\int_0^1 s^{2m}D_m(sz)\,ds .
```

Here $D_2(z)=(\sin z-z\cos z)/z^3$ is positive up to and including $z=\pi\sqrt2$. Its numerator increases to $\pi$ and then decreases on this interval by its derivative $z\sin z$. At $z=\pi\sqrt2$ write $\alpha=3\pi/2-z$. Then $z\tan\alpha>z\alpha=\pi^2(3\sqrt2/2-2)>1$, giving positivity. The recurrence gives $D_m>0$ there for all $m\ge2$. Now $h_t^{(m)}(1)=(-2t^2)^m D_m(2t)$. The entire cosine power series in $u$ therefore gives $L_t(w)$ as a constant plus strictly positive coefficients of every $w^{2j}$, $j\ge1$, at both times. Substitution proves the curvature claims.

Both functions vanish at zero. The small-defect slopes $R'(0)=\pi^2/8$ and $F'(0)=\pi^2/16$ follow by expanding the cosine product. The chord bounds, tangent bounds and Jensen's inequality prove (2). The constants and the nonlinear envelopes are attainable or limiting. In a four-dimensional block take Pauli matrices $X,Z$ and
$$
 A=X\otimes I,\quad Q=Z\otimes I,\quad
 B=c I\otimes Z+\sqrt{1-c^2}Z\otimes X .
$$
Then $C^2=c^2 I$. Vary $c$ for the nonlinear envelopes and slopes. Mix endpoint blocks for the chords, using rational proportions and limits for tracial inputs.

If $\rho\ge\kappa I/d$ then the tracial squared half-defects are at most $x_R/\kappa$ and $x_F/\kappa$ respectively. Faithfulness alone without a known floor gives no uniform numerical conversion. A fixed bad direct summand can carry arbitrarily small positive weight.

## 3. Dimension from imperfect sign relations

Suppose $m=2n$ signs $S_1,\ldots,S_m$ on the same $d$-dimensional carrier are grouped into $n$ pairs. Require anticommutation within each pair and commutation elsewhere. Let $\epsilon_{jk}$ be $-1$ within a pair and $+1$ otherwise, including $j=k$. Define

```math
 r_{jk}=\tfrac14\|S_jS_k-\epsilon_{jk} S_kS_j\|_2^2,\qquad
 E=\sum_{j<k}r_{jk},\qquad
 \|D\|_2^2=\mathrm{Tr}\,D^\dagger D/d .
```

Use (2) for each relation, with its own calibrated $Q$ as necessary. For instance $`E\le(16/\pi^2)\sum_{j<k}e_{jk}`$ for tracial tests, since $1/\sin^2(\pi/\sqrt2)<16/\pi^2$. Divide by the relevant floor per test for weighted preparations. The following statements depend only on the relations themselves:

```math
 \boxed{\begin{aligned}
 d&\ge 2^n(1-2E),\\
 \mathrm{dist}(d,2^n\mathbb N_0)&\le 4d E,\\
 \log_2 d&\ge n[1-h_2(\min\{E/n,1/2\})],
 \end{aligned}} \tag{3}
```

where $h_2$ is binary entropy in bits. Any upper bound for $E$ can replace it on the right. The last inequality still gives an exponential dimension requirement when $E$ grows linearly with $n$ at rate below $1/2$. None of these statements prescribes a preferred placement of qubits on a spatial lattice.

For background on why pairwise errors require care see [Chao, Reichardt, Sutherland and Vidick, Overlapping qubits](https://arxiv.org/abs/1701.01062). The following elementary projection estimate uses the same telescoping idea as [quantum union bounds](https://arxiv.org/abs/2103.07827).

**Averaging many sign tests.** For orthogonal projections $P_i$ in any Hilbert space and unit vector $x$, set $x_0=x$, $x_i=P_i x_{i-1}$. Then

```math
 1-\mathrm{Re}\,\langle x,x_l\rangle
 \le 2\sum_i\|(I-P_i)x\|^2 .
 \tag{4}
```

Indeed telescope the left side and put $I-P_i$ on both factors of each inner product. Cauchy–Schwarz bounds its square by the indicated sum without the factor 2 times $`\sum_i\|(I-P_i)x_{i-1}\|^2=1-\|x_l\|^2`$. This last term is at most twice the left side. The projections need not commute.

In normalized Hilbert–Schmidt space let $`P_{jk}=(I+\epsilon_{jk}\mathrm{Ad}_{S_k})/2`$, with $`\mathrm{Ad}_{S_k}(D)=S_k D S_k`$. These are orthogonal projections and $`\|(I-P_{jk})S_j\|_2^2=r_{jk}`$. An ordered product of them averages the corresponding signed conjugations over independent fair inclusion bits.

**Rounding the dimension.** For a uniform bit string $`z\in\{0,1\}^m`$ put $W_z=S_1^{z_1}\cdots S_m^{z_m}$. Embed a state vector $\psi$ isometrically via $`(V\psi)_z=2^{-m/2}W_z\psi`$. On the larger space use the exact involutions

```math
 (T_j\xi)_z=\eta_j(z)\xi_{z\oplus e_j},\qquad
 \eta_j(z)=\prod_{k>j}\epsilon_{jk}^{z_k}.
```

They obey $T_jT_k=\epsilon_{jk}T_kT_j$ by direct substitution. Write $`\|\cdot\|_{\rm HS}`$ for the **unnormalized** matrix norm. Then

```math
 \frac{\|T_j V-V S_j\|_{\rm HS}^2}{d}
 =\mathbb E_z\|\eta_j(z) W_{z\oplus e_j}-W_z S_j\|_2^2
 \le4\sum_{k>j}r_{jk}.
 \tag{5}
```

Indeed cancel the common prefix through the $`j`$th factor, leaving the signed conjugation of $S_j$ by the suffix versus $S_j$ itself. Expanding the square gives twice the left side of (4) with the suffix projections, in the order giving the suffix conjugation.

Put $P=VV^\dagger$ and average it by all the commuting orthogonal projections $`(I+\mathrm{Ad}_{T_j})/2`$ to get $D$. The conjugations commute since overall signs cancel. Thus $0\le D\le I$, $`\mathrm{Tr}\,D=d`$ and

```math
 \begin{aligned}
 d-\mathrm{Tr}\,D^2
 &=\|P-D\|_{\rm HS}^2\\
 &\le\tfrac14\sum_j\|P-T_j P T_j\|_{\rm HS}^2\\
 &=\tfrac12\sum_j\|(I-P)T_j V\|_{\rm HS}^2\le 2d E.
 \end{aligned}
```

The first inequality is the union bound on simultaneous projection eigenspaces. The last uses $(I-P)V=0$ and (5). Every eigenspace of $D$ is invariant under the $T_j$. Within that space one generator from each pair gives $n$ commuting signs. Their partners biject the joint sign sectors by flipping exactly one sign. Each nonzero eigenspace therefore has dimension a multiple of $2^n$. Hence $`\|D\|_\infty\le d/2^n`$, giving the first bound in (3) from $`\mathrm{Tr}\,D^2\le d^2/2^n`$. Rounding each eigenvalue to zero or one costs at most $2x(1-x)$ at eigenvalue $x$. The rounded trace is a multiple of $2^n$, proving the second.

**Many imperfect bits.** As a separate argument encode the $m$ fair bits of $z$ into the unit vector $W_z$ in normalized matrix space of dimension $d^2$. Measure the sign $`\mathrm{Ad}_{S_j}`$ to predict the bit paired with $j$, since $\prod_k\epsilon_{jk}^{z_k}$ is its target sign. Its average error is
$$
 p_j=\tfrac12\left(1-\mathrm{Re}\left\langle S_j,
 P_{j1}\cdots P_{jm} S_j\right\rangle\right)
 \le\sum_k r_{jk}.
$$
This follows by cycling the trace in $\langle W_z,S_jW_zS_j\rangle$ and applying (4). Each bit has its own possible measurement. By the entropy argument for [Nayak's random access code bound](https://arxiv.org/abs/quant-ph/9904093), $2\log_2 d\ge m-\sum_j h_2(p_j)$. Indeed the register carries at most its log dimension in mutual information, independence and the chain rule lower-bound this by the sum of the individual bit informations, and the binary read for each bit gives at least $1-h_2(p_j)$. The mean error is at most $2E/m$. Concavity of $h_2$ proves the last bound in (3).

The enlarged spaces in these two arguments are mathematical devices. Neither is supplied as an experimental resource. These pair bounds assume one fixed carrier, involutions and the specified calibration of every sign comparison. They provide no guarantee against a device that changes representation with the chosen test.

## 4. A stronger consequence of the single tests alone

The full calibration protocol has an additional resource. **The same question** $Q_j$ tests every single kick $k$. In this case even the single tests already lower-bound the dimension, and exact singles force divisibility. The pair tests identify the algebra of the named generators.

Allow arbitrary single-run unitaries $U_k$ on the same carrier, including any drift and any phase wrapping. Let $Q_j$ be Hermitian contractions with effects $(I\pm Q_j)/2$ and Lüders instruments, with $m=2n$ labels of each kind. The desired product of the two recorded signs is $\nu_{jk}=(-1)^{[j=k]}$. From the tracial input the failure probability is
$$
 a_{jk}=\tfrac12[1-\nu_{jk}\tau(Q_j U_k Q_j U_k^\dagger)],
 \qquad \tau=\mathrm{Tr}/d.
$$
Indeed the difference of the two unnormalized post-read states is $Q_j/d$. For a known input floor $\rho\ge\kappa I/d$ one can upper-bound $a_{jk}$ by the corresponding observed failure probability divided by $\kappa$, by positivity of the failure effect. Put $`A_*=\sum_{j,k}a_{jk}`$. Then

```math
 \boxed{\log_2 d\ge n[1-h_2(\min\{A_* /(2n),1/2\})],
 \qquad d\ge 2^n(1-2A_*).} \tag{6}
```

No exact kick or question calibration is needed for this inequality.

**Proof.** Encode $m$ independent bits into normalized matrix space as before, multiplying $U_k$ for each selected bit in fixed order. For each selected factor independently substitute its inverse with probability $1/2$. This is a mathematical ensemble, requiring no inverse operation on the apparatus. For bit $j$ read the Hermitian contraction $Y\mapsto Q_jYQ_j$ with a binary effect on this space. The signed correlation after averaging is

```math
 \mathrm{Re}\,\langle Q_j,P_{j1}\cdots P_{jm}Q_j\rangle,\qquad
 P_{jk}=\tfrac12\left(I+\nu_{jk}
 \frac{\mathrm{Ad}_{U_k}+\mathrm{Ad}_{U_k^\dagger}}2\right).
```

Each $P_{jk}$ is a positive contraction. For such factors the proof of (4) still gives

```math
 \|x\|^2-\mathrm{Re}\,\langle x,P_1\cdots P_m x\rangle
 \le 2\sum_k\langle x,(I-P_k)x\rangle .
```

In the telescope split $I-P_k$ into two positive square roots, then use $I-P_k\le I-P_k^2$ in the second squared sum. Write $t_j=\tau(Q_j^2)$. The bit error is therefore at most
$$
 (1-t_j)/2+\sum_k\langle Q_j,(I-P_{jk})Q_j\rangle
 =\sum_k a_{jk}-(m-1)(1-t_j)/2\le\sum_k a_{jk}.
$$
The entropy argument of section 3 proves the first inequality of (6).

For the second, decode all bits successively on this mathematical register. Implement each binary effect $E$ as the upper-left compression of the projection with diagonal blocks $E,I-E$ and both off-diagonal blocks $\sqrt{E(I-E)}$, using a fresh two-dimensional factor initialized at zero. For each encoded unit vector let $u$ sum the individual wrong-bit probabilities on the initial vector. By (4) the probability of the whole correct sequence, the squared norm after all the correct projections, is at least $`(1-2u)_+^2`$. Its mean is at least $`(1-2A_*)_+^2`$ by convexity. Compressing this decoder to the initial register gives a measurement $`\{E_z\}`$ there. For uniform messages its average success is at most $`2^{-m}\sum_z\mathrm{Tr}\, E_z=d^2/2^m`$ since each code state has largest eigenvalue at most one. Taking square roots proves the bound.

**Exact singles.** At zero error the trace formula and Cauchy–Schwarz force $Q_j^2=I$ and $Q_j U_k Q_j=\nu_{jk}U_k$. This also follows from zero observed error on any faithful input. The conjugations by $Q_j$ act on the finite-dimensional unital star algebra generated by the $U_k$ as commuting involutive automorphisms, whether or not the $Q_j$ themselves commute. Thus $G=(\mathbb Z/2)^m$ acts on that algebra.

Use its finite matrix block decomposition. Pick a simple summand $M_D$ with stabilizer $H\le G$ of order $2^s$. Restricted to this summand, a nonidentity $g\in H$ flips some generator $U_j$. Left multiplication by its unitary block is invertible and anticommutes with the linear action of $g$ on $M_D$. Hence that action has trace zero. Averaging over $H$ projects onto its invariant subspace, of dimension $D^2/2^s$. Integrality forces $2^{\lceil s/2\rceil}$ to divide $D$. The orbit contains $2^{m-s}$ summands with equal physical multiplicities, since the conjugations are unitarily implemented. Its total contribution to $d$ is divisible by $2^{m-s+\lceil s/2\rceil}$, hence by $2^n$. Sum over the orbits to conclude
$$
 \boxed{2^n\text{ divides }d.}
$$

**A gap at minimum dimension.** Suppose the controls themselves are involutions $S_k$ with the exact single-test dual relations $Q_j S_k Q_j=\nu_{jk}S_k$. If $d=2^n$, all $2^m$ ordered words $W_z$ form a basis of matrix space. They are orthogonal since they have distinct sign patterns under conjugation by the $Q_j$. The products $S_jS_k$ and $S_kS_j$ have the same pattern and therefore are proportional. The phase squares to one by $S_j^2=I$. Every pair either commutes or anticommutes exactly. In this calibrated case a strictly intermediate error $`0<e_R<\sin^2(\pi/\sqrt2)`$ or $`0<e_F<(1+\cos^2(\pi/\sqrt2))/2`$ on even one pair forces $d\ge2^{n+1}$ by divisibility. This last inference requires exact singles and the pair dynamics of section 1.
