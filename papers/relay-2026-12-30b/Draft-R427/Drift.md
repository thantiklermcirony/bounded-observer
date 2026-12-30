# Can the recovered controls explain the drift?

**Daniel John Murray · Bounded Observer R427 · 30 December 2026 · Written result for review**

[Guide](README.md) · [Control recognition](Normalizer.md) · [Calculation](drift.py) · [Output](drift.txt)

An inventory of switches gives a candidate list of interactions. The box may run on further interactions when left alone. Can the same probes falsify the candidate list?

**Yes under a specified measurement model.** Signed initial slopes determine the projection of the Hamiltonian onto the offered directions, up to a scalar. The remaining curvature measures how far the actual motion takes one-site probes outside those directions. Zero residual certifies a complete description of active motion in the proposed span. A strictly positive residual rejects that claim. Even perfect records of these probes at all times can leave the hidden interaction ambiguous.

## 1. Extra input

Assume the [recognition test](Normalizer.md) passed. Work with its merged sites of dimensions $d_i$, multiplicity $r$, normalized trace $\tau$, inner product $\langle A,B\rangle=\tau(A^\dagger B)$, and norm $`\|\cdot\|_2`$. Let $\mathcal L$ be the recovered downward closed family of exact supports. Thus $V$ is the sum of the spaces $\mathcal T_S$ for $S\in\mathcal L$, each with spectator identity. Write $P_V$ for orthogonal projection.

Assume a single finite Hermitian $H$ generates the drift in calibrated time. It may contain arbitrary couplings to the multiplicity space. In addition to the static table, require signed returns
$$
 f_{AB}(t)=\tau\big(A^\dagger e^{itH}B e^{-itH}\big)
$$
for $A$ in an orthonormal basis of $V$ and $B$ in a traceless Hermitian orthonormal basis $\mathcal B_i$ at each recovered site. Choose the basis of $V$ to contain all these $B$. The data can also be formed by sesquilinearity given the corresponding signed lag table of the original alphabet. Access to the lag table and to its time orientation is an experimental assumption. Squared magnitudes alone generally lose orientation. Sections 2 and 3 use exact derivatives at zero. Section 5 gives a finite-error alternative.

## 2. Recover the signed visible part

For each $B$ form

```math
 m_B=\sum_A i f'_{AB}(0) A=P_V[B,H]=[B,P_VH].
```

The sign follows from differentiating $e^{itH}B e^{-itH}$. The last equality holds since commutation with a Hermitian singleton is self-adjoint on the operator Hilbert space and preserves $V$, hence also $V^\perp$.

On the entire operator space put
$$
 C_i X=\frac1{2d_i^2}\sum_{B\in\mathcal B_i}[B,[B,X]].
$$
As in the recognition proof, $C_i$ is the projection onto components traceless at $i$. Indeed the identity can be added to the basis without changing the sum. In the orthonormal matrix-unit basis $`\sqrt{d_i}\,e_{ab}`$ the same basis-independent sum of $`\mathrm{ad}_B^\dagger\mathrm{ad}_B`$ is $2d_i^2$ times the difference between the identity map and the operation of replacing site $i$ by its normalized trace. Equivalently

```math
 C_i X=X-I_i\otimes\mathrm{Tr}_i(X)/d_i
```

with factors restored to their original order. These commuting projections ignore the spectator.

The data give $Y_i=\sum_{B\in\mathcal B_i}[B,m_B]/(2d_i^2)=C_iP_VH$. Write $P_S$ for the recovered orthogonal projection onto $\mathcal T_S$ with spectator identity. Each support $S$ is counted exactly $|S|$ times, giving
$$
 \boxed{\widehat H=P_VH-\tau(H)I
 =\sum_{\varnothing\ne S\in\mathcal L}
 \frac1{|S|}P_S\Big(\sum_i Y_i\Big).}
$$
This recovers coefficients in the same frame as the labelled probes. A common basis change of the entire representation is immaterial.

## 3. What curvature certifies

For each Hermitian singleton probe, self-adjointness of commutation by $H$ gives

```math
 \kappa_B=-f''_{BB}(0)=\|[B,H]\|_2^2,\qquad
 \rho_B=\kappa_B-\|m_B\|_2^2=\|(1-P_V)[B,H]\|_2^2 .
```

All residuals are nonnegative. A negative value outside the error budget contradicts the joint measurement model. Define the measured site sums and their total by

```math
 \eta_i=\frac1{2d_i^2}\sum_{B\in\mathcal B_i}\rho_B
       =\|C_i(H-P_VH)\|_2^2,\qquad G=\sum_i\eta_i .
```

Decompose $H-P_VH$ by exact *active* support. Its empty component is $I_{\rm active}\otimes K$ with $`\mathrm{Tr}\,K=0`$. Denote a nonempty component by $E_S$ and put $`e_S=\|E_S\|_2^2`$. For an allowed $S$, $E_S$ has only traceless spectator coefficients. For a missing $S$ its spectator coefficients are unrestricted. The possible nonempty supports form the family $\mathcal R$ of all nonempty sets if $r>1$, and all missing nonempty sets if $r=1$. Then

```math
 \eta_i=\sum_{S\in\mathcal R,\ i\in S}e_S,\qquad
 G=\sum_{S\in\mathcal R}|S|e_S,\qquad
 e=\sum_{S\in\mathcal R}e_S
   =\mathrm{dist}_2(H,V+I_{\rm active}\otimes M_r)^2 .
```

For nonempty $\mathcal R$ let $a,b$ be its smallest and largest support sizes. The sharp bounds are
$$
 \boxed{G/b\le e\le G/a.}
$$
Lower equality holds exactly when all nonzero $E_S$ have size $b$, upper equality when all have size $a$. Each extreme is realized by a single Hermitian product on a corresponding support, choosing a traceless spectator factor for an allowed support. If $\mathcal R$ is empty both $G$ and $e$ vanish. A scalar menu with no active sites tests no dynamics.

**The site data can do better.** For the best bounds from the $\eta_i$ alone, minimize or maximize $\sum_S e_S$ under the displayed linear constraints and $e_S\ge0$. Any feasible list is realized by adding one normalized Hermitian product per support with coefficient $\sqrt{e_S}$. These products are orthogonal and the visible slopes are unchanged. With $r>1$ and at least one active site the interval is exactly
$$
 \max_i\eta_i\le e\le\sum_i\eta_i.
$$
For the upper end use independent singleton supports. For the lower end stack the nested sets $`\{i:\eta_i\ge t\}`$ for $`0<t\le\max_i\eta_i`$, assigning each distinct set the length of the interval on which it occurs. Intermediate values follow by convex combinations of the lists. These bounds concern the sums. Individual probe data may impose further constraints.

**The zero case has an all-time conclusion.** We have $G=0$ precisely when $H=\widehat H+I_{\rm active}\otimes K'$ for some Hermitian $K'$ including an arbitrary scalar. In that case the two terms commute and the spectator evolution cancels from every active Heisenberg observable at every lag. All active word returns are predicted by $\widehat H$. Even then nested commutators of overlapping terms can take evolved probes outside the linear menu at finite times. When $G>0$, a spectator-only term can affect later observations through its commutator with hidden couplings. Its direct contribution to the initial test is still zero.

## 4. A limitation that survives every lag

Offer all singleton directions on $n\ge2$ qubits, with a spectator qubit $s$. Compare
$$
 H_{\rm joint}=\prod_{i=1}^n Z_i,\qquad
 H_{\rm side}=\sum_{i=1}^n Z_i Z_s .
$$
For every $i$, conjugation fixes $Z_i$. In the joint model $X_i$ rotates into a linear combination of $X_i$ and $Y_i\prod_{j\ne i}Z_j$. In the side model its second direction is $Y_iZ_s$. The other side terms commute with $X_i$. The coefficient of $X_i$ in both cases is $\cos(2t)$, and the second direction is orthogonal to the entire menu. The same argument applies to $Y_i$. Thus **every signed lag in the stipulated table agrees for all real times**. Both give $\eta_i=1$. The hidden squared norms are $1$ and $n$, attaining opposite bounds even with all these extra lags.

One additional product probe resolves this ambiguity. $X_1 X_2$ commutes with the joint model. Its self-return under the side model is $\cos^2(2t)$ by multiplying the two separate rotations and taking the trace. The two readings are one and zero at $t=\pi/4$. This test requires the extra product return.

Even with $r=1$ the first two derivatives alone need not determine $e$. For three qubits with singleton controls take $Z_1Z_2Z_3$ and $(Z_1Z_2+Z_1Z_3+Z_2Z_3)/\sqrt2$. All projected first commutators vanish. For the second generator each transverse probe yields two orthogonal Pauli products, each with commutator coefficient of magnitude $\sqrt2$. Distinct transverse probes give mutually orthogonal outputs. Their Gram matrix is the same as for the triple product, where each coefficient has magnitude two. The $Z_i$ probes commute in both models. The mixed second derivatives are the negatives of this Gram matrix. Here $G=3$ and the squared norms $1$ and $3/2$ again attain both extrema.

## 5. Two positive lags with a calibrated error budget

Assume an independent spectral diameter bound $W\ge\lambda_{\max}(H)-\lambda_{\min}(H)$. Assume an exact recovered basis and exact zero-lag data. At lags $t,2t$ with $t>0$, let every complex table entry have absolute error at most $\xi$ **after** converting to that basis. Write $m=\dim V$ and $F_B(t)=\sum_A f_{AB}(t)A$. Use measured values, indicated by tildes, to compute
$$
 \widetilde m_B=\frac{i}{2t}\big(4\widetilde F_B(t)-\widetilde F_B(2t)-3F_B(0)\big),
 \qquad
 \widetilde\kappa_B=\frac{2(1-\Re\widetilde f_{BB}(t))}{t^2}.
$$
Then

```math
 \|\widetilde m_B-m_B\|_2\le u=W^3t^2+\frac{5\sqrt m\,\xi}{2t},
 \qquad
 |\widetilde\kappa_B-\kappa_B|\le v=\frac{W^4t^2}{12}+\frac{2\xi}{t^2}.
```

Commutation by $H$ has norm at most $W$ in the operator Hilbert space, as seen in the energy basis. Taylor expansion of the two forward lags through second order bounds the derivative bias by $(4+8)W^3t^2/12$. The real self-return is even, with fourth derivative bounded by $W^4$, giving the curvature bound. The other terms follow from the triangle inequality. Therefore

```math
 |\widetilde\rho_B-\rho_B|\le v+u(2\|\widetilde m_B\|_2+u).
```

Sum these bounds with the same site weights to get intervals for $\eta_i$. A strictly positive lower endpoint rejects every drift in $V+I_{\rm active}\otimes M_r$ under the stipulated assumptions. Intervals containing zero do not certify absence. Without a frequency bound, a hidden Pauli product multiplied by $2\pi/t$ can give identity evolution at both lags. A probability or confidence claim needs a separate sampling model for the input errors.

**Synthetic example.** Use active dimensions $2,3,2$, maximal sets $12,23$, and multiplicity two. On the middle site write $L=\sqrt{3/2}(|0\rangle\langle1|+|1\rangle\langle0|)$ and $T=\sqrt{3/2}\mathrm{diag}(1,-1,0)$. Let

```math
 \begin{aligned}
 H={}&0.7I+0.2X_1+0.3X_1 T_2+0.4L_2 Z_3+0.6Y_s\\
    &+0.5Z_1 X_s+0.3Z_1 Z_3+0.4Z_1 T_2 Z_3 Y_s .
 \end{aligned}
```

Here $W=6$ suffices by twice the sum of term norms after removing the scalar. The first line alone gives zero residual. The second contributes $e=0.50$ and $(\eta_1,\eta_2,\eta_3)=(0.50,0.16,0.25)$. For $t=0.005$ and $\xi=10^{-7}$, the rounded synthetic table gives site estimates $0.499996,0.159768,0.249996$ with allowances below $0.0062,0.0083,0.0064$ respectively. Every site rejects a wholly visible drift. The sign and size of the residual alone cannot decide which hidden explanation is correct.

[The replay](drift.py) also checks twelve dense Hermitian generators against direct tensor decomposition, an inert spectator control and both ambiguity examples. [Numerical output](drift.txt). These checks use generated matrices only. The experiment assumes calibrated dynamics, the normalized trace and signed preparations and readouts. The result derives no physical site geometry or interaction law from the static alphabet alone.
