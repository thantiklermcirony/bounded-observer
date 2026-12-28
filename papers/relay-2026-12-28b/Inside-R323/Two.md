# Learning both energy laws from one side of a switch

**Daniel John Murray · The Bounded Observer · R323 · Mathematical result for review**

[Overview](README.md) · [If one side is known](First.md) · [Calculation](two.py) · [Results](two.txt) · [Algebra in Lean](Switch.lean)

Imagine a switch connecting two devices. We can prepare the first device and examine the outputs. We know how the switch connects the two, but we have no energy calibration for either device. Can the devices serve as references for one another?

Yes, under a precise condition. In a finite closed quantum model, experiments lasting one tick and two ticks can determine both energy laws in units of the switch coupling. An observer can check whether the observations suffice by computing the rank of a matrix built from the readings. There is also a quantitative reason why looking sooner can give a much worse answer.

## 1. What is assumed and measured

Let the two settings share a labelled $d$-dimensional state space. The physical Hamiltonian is $gK$, with $\hbar=1$, $g>0$ and

```math
 K=\begin{pmatrix}F&I\\I&H\end{pmatrix}.
```

Both Hermitian blocks are unknown. We know the form of the transfer term, including its direction in switch space and the correspondence between the state spaces. Choose $g$ as the energy unit. The dimensionless tick is $t=gT$. Its numerical value is unnecessary for inverting the energy equations. Predicting the state at a specified duration requires a time calibration.

Start with density matrix $\rho$ in arm 0. Use $d^2$ inputs spanning the Hermitian matrices over the reals. Basis states and the normalized sums $e_j+e_k$ and $e_j+i e_k$ for each pair suffice. At times $t$ and $2t$ measure on separate repetitions

* both **unnormalized** conditional output matrices $Y_0,Y_1$, including the probabilities of arrival
* the real switch coherence $x=\langle X\otimes I\rangle$.

One implementation uses $2d^2+1$ binary projective settings per input and duration. For $d=2$ that is 72 settings before repetitions. Both output arms must be accessible. No intermediate observation or preparation of arm 1 is needed.

Conservation of total energy gives one real linear equation per preparation and duration,

$$
 \mathrm{tr}\big(F(Y_0-\rho)\big)+\mathrm{tr}(H Y_1)=-x. \tag{1}
$$

A common additive energy is invisible. Choose $\mathrm{tr}(F+H)=0$. Expand both unknowns in a real orthonormal Hermitian basis restricted to that trace condition. Stack (1) into $Lw=b$. The measured matrix $L$ has $2d^2$ rows and $2d^2-1$ columns. If it has full column rank the solution is unique among all models of the stated form producing the observations. The inversion needs no frequency cutoff, choice of logarithm or assumed eigenbasis. One duration supplies at most $d^2$ independent equations of this kind. This dimension count concerns energy equations only.

## 2. The two-duration theorem

Let $\mathcal C$ consist of Hermitian $A$ commuting with both $F$ and $H$. Before fixing the trace, the null space of the coefficient matrix of (1) is exactly

```math
 \mathcal N=\{(A,A): A\in\mathcal C\} \tag{2}
```

for every positive $t$ except possibly an isolated set. This holds for each fixed pair of finite Hermitian matrices, even with degeneracies. If the only common commuting Hermitians are scalar, the rank condition holds at almost every tick. Exceptional times depend on the matrices.

For such an irreducible pair and $d>1$ the smallest singular value on the trace-fixed space obeys

$$
 \sigma_{\min}(L)=\Theta(t^4) \qquad(t\downarrow0). \tag{3}
$$

Constants depend on the pair and fixed input frame. The statement concerns the conditioning of (1). Estimators using other features of the data may have different sensitivity.

### Proof

For a trial perturbation $D=\mathrm{diag}(A,B)$ write $R=B-A$. Brackets are commutators. Let $P$ embed arm 0. Define

$$
 J(s;D)=P^\dagger(e^{isK} D e^{-isK}-D)P .
$$

The rows of the homogeneous equations evaluated on $D$ are traces of $J(s;D)$ against the input frame at $s=t,2t$. In finite dimension this fixed change of coordinates has bounded inverse. Every pair (2) commutes with $K$, proving one inclusion at every time.

Repeated commutation with $K$ gives $J(s;D)=\sum_{j=1}^4 s^j L_j(D)+O(s^5)$, uniformly on the unit ball of perturbations. The factorials and powers of $i$ are in the coefficients. Direct multiplication gives

$$
 L_1=i[F,A],\quad L_2=R-\tfrac12[F,[F,A]].
$$

Using pair notation for the blocks, for $`[F,A_*]=0`$ and $`C_*=[H,A_*]`$ we have

```math
 L_3(0,R)=\tfrac i2[F+H,R],\quad
 L_3(A_*,A_*)=\tfrac i2 C_*,\quad
 L_4(A_*,A_*)=-\tfrac18[F+H,C_*].
```

Indeed, when $`[F,A_*]=0`$ the first commutator of $K$ with $`\mathrm{diag}(A_*,A_*)`$ is $`\mathrm{diag}(0,C_*)`$. These block identities and the final trace argument have [Lean checks](Switch.lean).

**Lower bound.** If the lower bound by a positive multiple of $t^4$ on $\mathcal N^\perp$ failed, we could take $t\downarrow0$ and unit perturbations in that complement with both samples $o(t^4)$. Take a convergent subsequence. Throughout, the trial perturbations can vary with $t$.

Subtract $J(t;D)/t$ from $J(2t;D)/(2t)$ and divide by $t$. This gives $L_2=-3tL_3+O(t^2)$. Substitution into the first sample gives $[F,A]=O(t^2)$ and hence $R=O(t)$. The limit is $(A_0,A_0)$ with $[F,A_0]=0$. For $C_0=[H,A_0]$ we have

$$
 R/t\longrightarrow -\tfrac{3i}{2}C_0.
$$

Let $`A_*`$ be $A$ with only its diagonal spectral blocks relative to $F$ retained. Since the distinct eigenvalues of this fixed finite matrix have positive separation, $`A-A_*=O(t^2)`$. If $F$ is scalar, this difference is zero identically. In particular $`A_*`$ tends to $A_0$.

Pair the difference of $J(2t;D)/(2t)^2$ and $J(t;D)/t^2$ with **the varying $`A_*`$** by trace. The first coefficient drops out by cyclicity since $`A_*`$ commutes with $F$. The second cancels. Divide by $t^2$ again,

```math
 \mathrm{tr}\big(A_*(L_3/t+3L_4)\big)=o(1).
```

The contribution from $`L_3(A_*,A_*)`$ vanishes exactly because $`\mathrm{tr}(A_*[H,A_*])=0`$. This cancellation even within repeated spectral blocks is important. Replacing $A$ by $`A_*`$ in the matching part contributes only $O(t)$ after division. What remains comes from $L_3(0,R)/t$ and $3L_4$. Taking the limit gives

$$
 0=(\tfrac34-\tfrac38)\mathrm{tr}\big(A_0[F+H,C_0]\big)
 =\tfrac38 \mathrm{tr}(C_0^\dagger C_0).
$$

Thus $[H,A_0]=0$. The limiting unit pair belongs to both $\mathcal N$ and its orthogonal complement, a contradiction. This proves the lower bound and equality of the kernel for small positive $t$. A maximal minor nonzero there is a real analytic function of time and can vanish only on an isolated set. This proves (2).

**Matching upper bound.** For an irreducible pair in dimension greater than one, $F$ cannot be scalar. Take

$$
 A=F-t^2 H,\qquad B=A-\tfrac{3i}{2}t[H,F].
$$

Subtract the common scalar to enforce the trace convention. The norm stays bounded away from zero. The leading term of $J(jt;D)$ is

```math
 it^3 [H,F]\,(j-\tfrac32 j^2+\tfrac12 j^3).
```

It vanishes for both $j=1,2$, leaving $O(t^4)$. This proves (3). Both samples matter to the cancellation.

## 3. What the records leave out

If a nontrivial common reducing projection $Q$ exists, adding $(2\pi/t)Q$ to both blocks gives exactly the same evolution at every whole tick. The extra shift commutes with the switch and turns by a full period. More generally (2) is the ambiguity of the energy equations. Extra dynamics can rule out particular additions.

There are exceptional times even for irreducible pairs. For Pauli matrices $Z,X$, set $F=aZ,H=aX$ with $a=(5\sqrt2-\sqrt{14})/6$. The squared eigenvalues of $K$ are $1+a^2\pm\sqrt2 a$ with ratio four. At $t=2\pi/\sqrt{1+a^2-\sqrt2 a}$ the entire device revives. Both readings then give empty equations. Interchanging the two blocks produces the same observations.

## 4. Test results and failure modes

[Replay](two.py) · [Results](two.txt) · [Withheld duration](Future.md)

* The exact-data simulations recovered both blocks in 72 random complex examples of sizes 2 through 7 to combined norm error below $10^{-6}$.
* In the two-state example in the script, the ratio of the least singular value to $t^4$ approaches about 0.415. Halving the small time divides the weakest signal by about 16. This is an inversion penalty in the worst direction.
* The [R322 pair](Simple.md) gives a particularly bad case. In A, $F=H$, so the controls leave common degrees of freedom. In B on the active plane a weak coupling $g=3/(4n)$ provides an excellent binary decision yet the least singular value for fitting both unknown blocks is below $5\times10^{-9}$ at all seven sizes tested. At the same original tick a physical $g=3/2$, chosen so the free switch splitting matches the bare orbital gap, gave values between 0.0037 and 0.244. Both blocks of B were recovered in these seven examples to error below $10^{-9}$ in the new coupling units. This is a demonstration of tuning with prior design information. No uniformly good strength follows.
* With $F=Z,H=1.1X-0.2Z$, independent synthetic projective measurements and 100,000 shots per setting, unweighted least squares gave median relative error 1.269 at $t=0.2$, 0.014 at $t=1$ and 0.033 at $t=2$ over 100 trials at each duration pair. The poor result at short times is retained. Treating the observed matrix as exact can bias the fit.

A rank check on noisy data needs a [noise bound](First.md). A data set can have full numerical rank from noise alone. A candidate must also predict independent records. The [next calculation](Future.md) sets up a third-duration rejection test and gives an explicit rival that fits every observation available over the first two ticks.

## 5. Relation to earlier work and proof status

Conservation-based inference has precedents, including [Li, Zou and Hsieh, Hamiltonian Tomography via Quantum Quench](https://doi.org/10.1103/PhysRevLett.124.160502). The question here is which two unknown finite blocks a common switch can identify with preparations confined to one arm. The guarantee is for that architecture and those observables. No claim of priority is made.

[Switch.lean](Switch.lean) checks the algebra of repeated block commutators, energy conservation under a commuting unitary, the trace implication, the linear uniqueness step under a rank condition and supporting scalar identities. The compactness, analytic continuation, rate proof and physical interpretation remain paper arguments. The examples were generated from explicit matrices. No laboratory data enter these results.
