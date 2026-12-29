# Why knowing every visit count is still insufficient

**Daniel John Murray · Bounded Observer R404 · 30 December 2026 · Working theorem**

[Previous inverse](../Draft-R403/Mode.md) · [Ten comparisons at four visits](Four.md) · [Checks](filter.py) · [Log](filter.txt)

The R403 filter example can be distinguished by keeping the probability of reaching each round. Here we grant the entire visit record and take away the unreported failure branch. The question is whether the observed rotation must now act on a physical two-dimensional subspace with a common probability of continuation. **With a two-dimensional boundary memory the answer is yes. A third level is sufficient to defeat this inference.**

## 1. Record

Use the fixed completely positive continuation operation $\mathcal T$ and initial state $\rho$ of R403. Every round continues or terminates with a recorded sign. For $`0<a<1`$, $z=e^{i\theta}$ of infinite order, assume for every $n\ge0$ that
$$
 \Pr(\text{reach }n)=a^n,\qquad
 \Pr(\text{stop at }n,\pm)=\frac{(1-a)a^n}2(1\pm\cos(n\theta)).
$$
This ideal law uses unit contrast. The same dimension obstruction survives lower nonzero contrast by independent sign randomization. The first sequence is already determined by the sum of the other two and the absence of any additional exit. This is the **whole classical record of visits and final signs** under the stated protocol. Extra measurements within rounds are not part of this law.

## 2. Boundary dimension at most two

By [Mode](../Draft-R403/Mode.md) the normalized continuing channel contains rotating matrix units. Dimension one is impossible. In dimension two no support reduction in that proof can discard any direction. The matrix units span the entire operator algebra. Hence there is a positive definite $F$ and unitary $U$ with eigenvalue ratio $z$ up to conjugation such that
$$
 \mathcal T(X)=a F U F^{-1}X F^{-1}U^\dagger F.
$$
In the eigenbasis of $U$ put $G=F^2$, $R=F^{-1}\rho F^{-1}$. The visit sequence requires $`\mathrm{Tr}\, G U^n R U^{-n}=1`$. Since $1,z,\bar z$ are distinct, the coefficient $G_{10} R_{01}$ vanishes. The terminal oscillation requires $R_{01}\ne0$. Therefore $G$ is diagonal in this basis, $F$ commutes with $U$ and $\mathcal T(X)=a U X U^\dagger$. This last step needs only nonzero terminal contrast.

At unit contrast the normalized terminal observable has norm at most one. The phase orbit of the launch reaches mean $+1$ and approaches mean $-1$. By continuity the launch and its rotation through relative phase $\pi$ are supported on orthogonal eigenspaces. In two dimensions the launch is pure and has equal populations in the two eigenvectors of $U$. The normalized final measurement is sharp.

## 3. A three-level rival with every exit accounted for

Let $U=\mathrm{diag}(1,z,z^2)$, $v=(1,\sqrt2,1)^{\mathsf T}/2$ and choose $0<\lambda<1$. Put

```math
 t=\frac{(1-a)\lambda}{\sqrt2(1-az)},\qquad
 G=\begin{pmatrix}1&t&0\\\bar t&1&-t\\0&-\bar t&1\end{pmatrix},\qquad
 F=G^{1/2}.
```

The eigenvalues of $G$ are $1,1\pm\sqrt2|t|$, all positive. Use the pure launch $Fv$, continuation Kraus matrix $`K=\sqrt a\,F U F^{-1}`$ and effects $E_\pm=F^{-1}D_\pm F^{-1}$, with
$$
 u_{0\pm}=(1,\pm1/\sqrt2,0)^{\mathsf T},\qquad
 u_{1\pm}=(0,1/\sqrt2,\pm1)^{\mathsf T},
$$
$$
 D_\pm=\frac{1-a}2\left[(1\pm\lambda)u_{0\pm}u_{0\pm}^\dagger+
 (1\mp\lambda)u_{1\pm}u_{1\pm}^\dagger\right].
$$
The effects are positive. The two adjacent off-diagonal entries of $D_++D_-$ have opposite signs and magnitude $(1-a)\lambda/\sqrt2$, giving
$$
 D_++D_-=G-aU^\dagger G U,\qquad E_++E_-=I-K^\dagger K .
$$
Every exit is recorded. For $v_n=U^n v$ the two adjacent contributions to $v_n^\dagger G v_n$ cancel, so it is one at every $n$. Thus the normalized state vector at visit $n$ is $Fv_n$, with visit probability $a^n$. For either adjacent pair $j=0,1$,
$$
 |u_{j\pm}^\dagger v_n|^2=(1\pm\cos(n\theta))/2.
$$
The terminal probabilities are exactly the displayed law. The signs of the two deformations cancel in the classical record.

Nevertheless $K^\dagger K\ne aI$. The three right eigenvectors of $K$ are the columns of $F$. They have nonzero adjacent overlaps $t,-t$. Any invariant two-dimensional subspace is spanned by a pair of eigenvectors since the eigenvalues are distinct, as seen by polynomial spectral projections. The only pair with orthogonal columns consists of the first and last, with ratio $z^2$ up to inversion. Neither adjacent pair can carry a unitary rotation in the physical inner product since its eigenvectors would have to be orthogonal. Thus there is no physical two-dimensional subspace carrying **the observed frequency** by a scalar times a unitary. Also $v,Uv,U^2v$ span three dimensions by Vandermonde inversion, so the launch trajectory requires three.

## 4. One additional comparison separates the two constructions

Take a fresh launch and an independent device that has just completed its first round. Compare the complete internal states with a swap. Write $Q=(1+\cos\theta)/2$ for the ideal two-level overlap. The three-level overlap amplitude is
$$
 v^\dagger G U v=\frac{(1+z)^2}{4}+
 \frac{(1-z^2)\lambda(1-a)^2}{4|1-az|^2}.
$$
The terms are in quadrature, so the expected swap is

```math
 Q^2+Q(1-Q)\frac{\lambda^2(1-a)^4}{|1-az|^4}<Q .
```

For $\cos\theta=-1/3$, $a=1/2$ and $\lambda=4/5$ the two means are $0.333333$ and $0.114657$. At threshold $0.224$, 800 independent successful comparisons give error at most $\exp(-800\cdot 0.109^2/2)<0.009$ under either specified alternative, by the bounded-sample inequality in [R403](../Draft-R403/Tests.md). This count is for swap trials after heralded preparation. Count the failed preparations too. At $a=1/2$ the expected number of attempts for 800 first completions is 1,600. Late postselection based on the swap result is excluded.

The probability comparison is conditional on a fixed launch. The same continuation and effects can use launches $F(1,\pm\sqrt2,1)^{\mathsf T}/2$ for opposite recorded initial signs. They need not form a repeatable initial measurement on this three-level system. The [four-visit test](Four.md) replaces the two known alternatives by an unknown persistent system with the same operation each round. It requires access to its whole state in independent copies.
