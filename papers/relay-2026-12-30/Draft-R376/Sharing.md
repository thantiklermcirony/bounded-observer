# When two event streams have to share a rate

**R376 · Written proof for review · 29 December 2026**

A device produces events labelled 1 or 2. In one experiment keep a third of the first kind and two thirds of the second kind, by independent coins. In another experiment swap the two probabilities. At a typical kept event read a sign. Wait through three more kept events and read the sign again. There are no intervening sign reads. The event filter changes which events are counted. The physical jumps still happen.

**Claim.** Under the assumptions below, the chance of agreement in each experiment is at least $3/8$. If both chances attain $3/8$, the two physical event intensities are the same operator. The measured two-level motion advances with that common intensity. Both streams may still depend on an unobserved system. Either stream can affect that system at a jump.

The retention probabilities $1/3$ and $2/3$ are examples. Any two distinct weights strictly between zero and one work, provided the two retention probabilities within each setting sum to one. The conclusion can fail for the two endpoints. Section 6 gives examples.

## 1. What stays fixed between experiments

Use a finite quantum system in the normalized tracial state $\tau$. On Hermitian matrices use the real inner product $\langle X,Y\rangle=\tau(XY)$. All generators act on observables. The unmarked generator $D$ generates a time-homogeneous unital completely positive semigroup preserving $\tau$. For each label $i$ let

```math
 J_i X=\sum_\alpha L_{i\alpha}^\dagger X L_{i\alpha},
 \qquad J_i I=J_i^* I=k_i,\qquad
 K_i X=(k_iX+Xk_i)/2.
```

Here $`J_i^*`$ is the trace adjoint. The equalities at $I$ impose balance separately for each label. The intensity in a state $\rho$ is $\mathrm{Tr}(\rho k_i)$. The total generator is

$$
 \mathcal L=D+\sum_i (J_i-K_i).
$$

Use the same sharp sign $A=A^\dagger$, $A^2=I$, commuting with every $L_{i\alpha}$, in all settings. It is read immediately after a kept event with the Lüders update. Start each pair in the stationary ensemble sampled at a typical kept event. The sign read at the start of the pair can disturb the subsequent state. There is no feedback before the final read. The coin choices are independent of the device and of each other. The ordinary stationary state, detector and full generator stay fixed. The post-event sampling law generally changes with the retention rule.

For a vector $r$ of retention probabilities let

$$
 J_r=\sum_i r_i J_i,\quad k_r=\sum_i r_i k_i,\quad K_r=\sum_i r_i K_i,\quad
 D_r=D+\sum_i(1-r_i)(J_i-K_i).
$$

Thus $G_r=K_r-D_r=J_r-\mathcal L$ is the negative generator before the next kept event. A pure label $i$ means $r_i=1$ and all other weights zero, so $D_i=D+\sum_{j\ne i}(J_j-K_j)$. A discarded event still contributes to $D_r$. Write $P_r$ for the ordinary support projection of $k_r$, and $P_i$ for that of $k_i$.

Require $\tau(k_r)>0$ and $K_r-D_r$ invertible in each tested setting. Equivalently in this finite model there is no persistent part from which a kept event never arrives. Indeed $e^{-tG_r}I$ is positive and decreasing, and its limit belongs to the kernel of $G_r$. If the limit vanishes, positivity in finite dimension gives decay of the whole semigroup. The next-event map is

```math
 E_r=\int_0^\infty e^{-tG_r}J_r\,dt=G_r^{-1}J_r.
```

The event-sampled state has expectation $\tau(k_r X)/\tau(k_r)$ because $`J_r^* I=k_r`$. Since $A$ commutes with $k_r$, the signed correlation after $n$ more kept events is

$$
 c_n(r)=\tau(k_r A E_r^n A)/\tau(k_r).
$$

This uses the signed Lüders update $X\mapsto(AX+XA)/2$. All intervening kept events are counted without a sign measurement. The probability of agreement is $(1+c_n(r))/2$.

## 2. What one setting establishes

Here are the algebraic details needed to compare different settings, including singular intensities. Suppress $r$ temporarily, writing $J,K,k,G,P$ for the retained operators and $D_r$ for the remaining generator. Put $S=K^{1/2}$ on the real matrix space, $\mu=\tau(k)$ and

$$
 u=SA/\sqrt\mu,\quad H=SG^{-1}S,\quad U=2H-I,\quad V=S^+ J S^+ .
$$

The superscript $+$ means inversion on the range and zero on its orthogonal complement. Work on $`\mathrm{ran}\, S`$. The kernel consists of matrices supported on the underlying dark subspace $I-P$. Both $J$ and $`J^*`$ annihilate these matrices because all retained jump operators are supported on $P$ by the two balance identities. Consequently $J=SVS$.

The vector $u$ is unit and $`Vu=V^*u=u`$. Cauchy–Schwarz on the lists of matrices $L X$ and $Y L$, using retained jumps $L$ scaled by the square roots of their retention probabilities, gives

```math
 |\langle X,JY\rangle|\le \|SX\|\|SY\|.
```

This makes $V$ a contraction. With $W=G^{-1}Sz$ one has

```math
 \langle z,Hz\rangle=\langle GW,W\rangle
 =\|SW\|^2-\langle D_r W,W\rangle\ge\|Hz\|^2.
```

The last inequality follows from contractivity of the trace-preserving unital evolution. Hence $U$ is a contraction. Substituting $J=SVS$ into the event maps gives $c_n=\langle u,H(VH)^{n-1}u\rangle$.

Let $x=VHu$, $`y=V^*H^*u`$. Then $\langle u,x\rangle=\langle u,y\rangle=c_1$, $\langle u,Hx\rangle=c_2$, $\langle y,Hx\rangle=c_3$. Direct expansion gives

```math
 \begin{aligned}
 1+4c_3={}&\|x+y-u\|^2+\|y+Ux\|^2\\
 &+2(c_1-\|x\|^2)+2(c_1-\|y\|^2)+\|x\|^2-\|Ux\|^2 .
 \end{aligned}
```

Every term is nonnegative by the two contractions. At zero, projecting the first and second squares onto $u$ gives $c_1=1/2$ and $c_2=0$. With $a=Uu$ and $`b=U^*u`$ this implies

$$
 1+\langle b,Va\rangle=2+4(c_2-c_1)=0.
$$

Equality in the contraction inequalities forces $`\|a\|=\|b\|=1`$, $Va=-b$, $`V^*b=-a`$ and $Ub=u$. Now $x+y=u$ gives $a+b=0$. Thus $v=a$ is a unit vector orthogonal to $u$ with $Uu=v$, $Uv=-u$, $`Vv=V^*v=v`$.

Restore the subscript $r$ on the physical observables. Set

```math
 A_r=\sqrt\mu\,G^{-1}S(u-v),\qquad B_r=\sqrt\mu\,G^{-1}S(u+v).
```

The relations $H(u-v)=u$ and $H(u+v)=v$ give $SA_r=SA$ and $`SB_r=\sqrt\mu\,v`$. Thus $A_r P=A P$ and $P A_r=P A$. The two equations for the generator are

$$
 D_r A_r=K B_r,\qquad D_r B_r=-K A_r .
$$

Each observable commutes with every physical jump. For the retained jumps, use $J A_r=K A_r$ and $J B_r=K B_r$ from $V$. For the discarded jumps and the dissipative operators of $D$, use $\langle A_r,D_r A_r\rangle=\langle B_r,D_r B_r\rangle=0$ from $u\perp v$. In both arguments the trace identity for a balanced Lindblad generator $F$ with jump operators $M$ is

$$
 -2\langle X,FX\rangle=\sum_M\tau([M,X]^\dagger[M,X])
$$

for Hermitian $X$. It follows by expanding the commutators, using balance and the trace. Thus each summand at zero vanishes. Commutation with the adjoints follows by taking adjoints. On products of these observables the remaining action is the common Hamiltonian derivation $D X=i[H_0,X]$ for the Hamiltonian part $H_0$ of $D$. In particular

$$
 D A_r=k_r B_r,\qquad D B_r=-k_r A_r .
$$

For completeness, these lifted observables are sharp on the whole space. Let $Z=A_r^2-I$. It vanishes on both sides of $P$ since $A_r$ agrees with $A$ there and commutes with $P$. Thus $P[H_0,Z]P=0$. But $D Z=k_r(A_rB_r+B_rA_r)$ is supported on $P$. It must vanish, and $G_r Z=0$ gives $Z=0$. Likewise $T=A_rB_r+B_rA_r$ vanishes on both sides of $P$ by the preceding identity. Its derivative is $2k_r(B_r^2-A_r^2)$. The same compression and invertibility give $T=0$ and $k_r(B_r^2-I)=0$. Finally $D(B_r^2-I)=-k_r T=0$ and invertibility give $B_r^2=I$.

## 3. Two interior settings force equality of the rates

Let $r=(t,1-t)$ and $s=(q,1-q)$ with $`0<t,q<1`$ and $t\ne q$. Both settings have $P_r=P_s=P_1\vee P_2=:P$, even if one intensity is singular. Suppose $c_3(r)=c_3(s)=-1/4$. The two lifts need not initially be identified away from the observed support. Instead set $X=A_r-A_s$. Then $PX=XP=0$, and

$$
 i[H_0,X]=k_r B_r-k_s B_s .
$$

The left side vanishes when compressed to $P$. The right side is entirely supported on $P$ because each $B$ commutes with all physical jumps. Hence $k_r B_r=k_s B_s$. Taking absolute values gives $k_r=k_s$, since each $B$ is a commuting Hermitian involution. Subtracting the two mixtures gives

```math
 (t-q)(k_1-k_2)=0,\qquad k_1=k_2=:k_* .
```

The difference $X$ now lies in the kernel of $G_r$ and is zero. The difference $B_r-B_s$ is annihilated by $`k_*`$ and has zero derivative, so it too is zero. Denote the common pair by $`A_*,B_*`$. This argument allows dark states and does not assume that the two jump mechanisms are identical.

In particular both pure streams are transient. Indeed $G_i Z=0$ would imply $K_i Z=0$ by taking the inner product with $Z$ and using dissipativity. Such a $Z$ is supported on the common dark space and all $J_j Z=0$, hence $G_r Z=0$. This forces $Z=0$.

An independent random choice between the two settings **once per measured pair**, with both choices having positive probability, suffices to obtain a single mean test. Its minimum of $3/8$ forces both individual minima. Redrawing the setting independently at every event instead collapses the experiment to one effective retention vector. Each setting requires its own correctly sampled starting event.

## 4. What is universal and what can still differ

Write $`C=A_*+iB_*`$. The commutations give $`D C=-i k_* C`$, $`J_i C=k_* C`$ and $`K_i C=k_* C`$. For either single stream and every normalized mixture,

$$
 E_r C=C/(1+i).
$$

The event map fixes $I$ and $`-iA_*B_*`$. Since $`J_r A=J_r A_*`$, measurements at events read the same sign on the accessible support. The predicted conditional probability of repeating the last sign after $n$ more retained events is

$$
 \frac{1+\mathrm{Re}(1+i)^{-n}}2 .
$$

Indeed immediately after an event and a sign read the state is supported on the corresponding eigenspace of $`A_*`$, where the compression of $`B_*`$ vanishes. This argument applies after any prior event and sign history with a well-defined conditional state.

The intensity of each label is identical in every pre-event state, so either label has conditional probability one half at the next event of the union. The total event rate is twice the single-label intensity. The hidden state can still depend on the label. Neither $`k_*`$ being scalar nor a unique absolute time scale follows. Distinct jump operators with the same intensity can act differently on hidden degrees of freedom.

Conversely, if the two hazards are equal and a common pair with these sharpness, support, commutation and generator relations exists, the same event calculation gives the two minima. Equality of the hazards on its own does not force any particular target dynamics.

## 5. More than two labels

For $N$ labels take $N$ strictly positive retention vectors with entries summing to one, affinely independent in the probability simplex. Each has the same support. If every third-event comparison attains the minimum, the pairwise compression proof makes all mixtures $\sum_i r_i k_i$ equal. The row differences span the zero-sum subspace, so $k_1=\cdots=k_N$. One explicit design uses rows $(1-\eta)(1,\ldots,1)/N+\eta e_j$ with $0<\eta<1$ and $1\le j\le N$.

The number of linearly independent mixtures matters for this protocol. With fewer than $N$ rows take any nonzero real vector $d$ in their common null space. For sufficiently small nonzero $\epsilon$ set $k_i=(1+\epsilon d_i)I$ and use scalar jumps $`L_i=\sqrt{1+\epsilon d_i}\,I`$. Each tested mixture has hazard one. A qubit with Hamiltonian $-Z/2$ and sign $X$ gives the minimum for every tested mixture although the individual hazards differ. Here $X,Y,Z$ denote the usual Pauli matrices. This also shows why a single mixture cannot certify two equal rates. The argument concerns only sign probabilities under these mixtures. Extra observations of the labels can convey additional information.

## 6. Why the hypotheses matter

### Two pure streams can fool the comparison

Let $P,Q$ denote two orthogonal one-dimensional projections on a hidden two-state system, with $P+Q=I$. Add two qubits. Give the hidden states symmetric unmarked transitions at any positive rate $\gamma$ and take

```math
 L_1=\sqrt a\,P,\qquad L_2=\sqrt b\,Q,\qquad
 H_0=-(aP Z_1+bQ Z_2)/2
```

where $a,b>0$ and $X_j,Y_j,Z_j$ are the Pauli matrices on qubit $j$. Identities on other factors are suppressed. Use the single sharp detector $A=P X_1+Q X_2$. The two individual clocks are transient since the hidden chain keeps visiting both states, each with positive chance to ring before leaving. For label 1 the lifted pair $X_1,Y_1$ has the required generator action and agrees with the detector at that label. For label 2 the pair is $X_2,Y_2$. Both pure third-event tests therefore attain the minimum. Yet $k_1 k_2=0$, and the intensity operators are different. The failure is the different accessible support of the two endpoint experiments.

### Small errors can hide large intensity differences

Let a hidden symmetric two-state chain switch at rate $g>0$. Its two hazards are $k_1=I+dZ$ and $k_2=I-dZ$ with $`0<d<1`$ and $Z$ the hidden diagonal sign. Take diagonal jumps $\sqrt{k_i}$. An independent qubit rotates at unit frequency with a sharp transverse sign. For $r=(t,1-t)$ put $z=(2t-1)d$. In the constant and alternating basis of the hidden chain, the single-interval phase transform for the retained events is

```math
 F_t=
 \begin{pmatrix}1-i&z\\ z&1+2g-i\end{pmatrix}^{-1}
 \begin{pmatrix}1&z\\z&1\end{pmatrix}.
```

This follows by integrating the survival evolution with killing at the two retained rates $1\pm z$ and multiplying by the terminal rate. Event sampling gives $c_n(r)=\mathrm{Re}[(1,z)F_t^n(1,0)^T]$. As $g\to\infty$, $F_t$ tends to $`(1-i)^{-1}\begin{pmatrix}1&z\\0&0\end{pmatrix}`$. Hence both third-event probabilities approach $3/8$ while $`\|k_1-k_2\|_{\rm op}=2d`$ stays fixed. Even a fixed hidden dimension permits this effect. A finite experimental error bar cannot bound the operator mismatch uniformly over unbounded rates of hidden motion.

These conclusions concern the stated balanced quantum model, fixed apparatus and exact ensemble probabilities. They leave open how to verify those inputs in an autonomous experiment. No physical data or formal verification of this whole argument are claimed.
