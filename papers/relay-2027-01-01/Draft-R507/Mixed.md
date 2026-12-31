# What can a bounded observer establish by comparing imperfect records?

**Daniel John Murray · Bounded Observer R507 · Research draft, 31 December 2026**

[Reading order](README.md) · [Trace representation and apparatus](Access.md) · [Exact replay](Mixed.py) · [Results](Mixed.txt)

A memory can survive a test because it was left alone, or because the test is blind to what changed. This paper characterizes the distinction even when every available preparation is mixed. It concerns equality of returned states, a stronger observation than a high return probability on a single label.

## 1. Exact identification from arbitrary states

Write $\mathcal H_m$ for the real vector space of complex Hermitian $m\times m$ matrices, $m\ge2$. A finite family $S$ of memory densities is available. An operation $F$ is real linear, positive and trace preserving on **all** joint Hermitian matrices of an active system of dimension $d$ and this memory. This includes entangled inputs. A fixed, full-rank active density $\tau$ defines the memory return

```math
T(Y)=\mathrm{Tr}_A F(\tau\otimes Y).
```

The tests are $T(\rho)=\rho$ for $\rho\in S$. The observer can check equality using [independent pair comparisons](Access.md). We allow the competing operations to have different active outputs. Additional active data could eliminate some competitors.

Form the smallest real space $J$ containing $I,S$ and closed under
$$
X\circ Y=(XY+YX)/2.
$$
This is the unital Jordan algebra of the tested records.

**Theorem.** The tests force every passing joint operation to act as $`F=E\otimes\mathrm{id}_m`$ if and only if
$$
\boxed{\dim_{\mathbb R}J=m^2.}
$$
Here $`E(X)=\mathrm{Tr}_M F(X\otimes I_m/m)`$. If $m\ge d$, $E$ must be a quantum channel. We assume neither complete positivity of $F$ nor unitality of $T$. The identity in the definition of $J$ is a mathematical constant. The observer need not prepare or return a maximally mixed state to apply the theorem.

This reduces a question about **all** possible positive joint laws to a rank calculation on the specified records. The test is invariant under simultaneous change of basis. Nothing in the argument identifies matrix dimension with the dimension of physical space.

## 2. Proof

Use the trace pairing $\langle X,Y\rangle=\mathrm{Tr}(XY)$. All orthogonal projections in this section refer to that pairing unless they are support projections on the memory itself.

**Fixed records are closed under positive parts.** Put $`L=\{X:T(X)=X\}`$. For $X\in L$ write $X=X_+-X_-$ in its spectral decomposition. If $X=A-B$ with $A,B\ge0$, the positive spectral projection $R$ of $X$ gives

```math
\mathrm{Tr}\,X_+=\mathrm{Tr}\,R(A-B)\le\mathrm{Tr}\,A.
```

Equality forces $A$ supported in $R$ and $B$ supported outside it. Thus $A=X_+, B=X_-$. Taking $A=T(X_+)$ and $B=T(X_-)$ attains equality by trace preservation. Both parts are fixed.

**Projection is positive.** For any real subspace closed under positive parts, its orthogonal projection $P$ is positive. Indeed for $Y\ge0$ and $Z=P(Y)$,

```math
0\le\langle Y,Z_-\rangle=\langle Z,Z_-\rangle=-\|Z_-\|_2^2.
```

Apply this fact to $L$. Write $D=P(I)$. Under full generation the records have full joint support, since otherwise a proper block decomposition contains every generator. Their sum $H$ is positive definite and $H\le c I$ for some $c$. Thus $`0<H=P(H)\le cD`$.

**Recover the identity without testing it.** If $G\ge0$ lies in $L$ with support projection $R$, then $R\le c_G G$ for some finite $c_G$. Hence $P(R)$ is supported in $R$. And $P(I-R)$ is positive with zero pairing against $G$, so is supported outside $R$. It follows that $D=P(R)+P(I-R)$ commutes with $R$.

For each $X\in L$ and real $\lambda$, both parts of $\lambda D-X$ are fixed. Their support projections commute with $D$, hence so does the projection onto the kernel of $\lambda D-X$. Put $Y=D^{-1/2}XD^{-1/2}$. Its $\lambda$-eigenspace is $D^{1/2}\ker(\lambda D-X)$, equal to that kernel because it reduces the invertible $D$. Thus $D$ commutes with $Y$, and with $X$.

Consequently $D$ commutes with all of $J$. Under full generation $D$ is a positive scalar, so $I\in L$. Every $`(X-tI)_+`$ for $X\in L$ belongs to $L$. On the finite spectrum of $X$, interpolate $x^2$ by a piecewise linear function, a linear combination of $`1,x,(x-t)_+`$. Thus $X^2\in L$. Polarizing the square gives $X\circ Y\in L$ for $X,Y\in L$. Hence $J\subseteq L$, proving $T=\mathrm{id}$.

**Return to the joint system.** For each pure memory projector $Q$, positivity and $T(Q)=Q$ force $F(\tau\otimes Q)$ to be supported in $I\otimes Q$. Domination by a multiple of $\tau$ gives the same conclusion for every active density. Expanding $I_m$ in any memory basis forces equal active blocks, as detailed in [the pure-state proof](Complex.md#3-why-the-three-conditions-suffice). This gives the claimed product law on all Hermitian inputs and the complete positivity conclusion at sufficient memory dimension.

**A rival whenever the rank is short.** A unital Jordan algebra is closed under ordinary powers of each of its elements and hence under positive parts by polynomial interpolation on a finite spectrum. Its trace-orthogonal projection $P_J$ is positive by the argument above and trace preserving because $P_J(I)=I$. If $J$ is proper, $P_J$ changes some density since densities span the Hermitian space. For any active density $\sigma$, compare

```math
F_0(W)=\sigma\otimes\mathrm{Tr}_A W,\qquad
F_1(W)=\sigma\otimes P_J(\mathrm{Tr}_A W).
```

Both pass, even with identical active outputs. Only the first leaves every memory intact. The second can fail complete positivity. This matters because our question is what forces the channel structure before imposing that condition.

## 3. Two full-rank records can suffice

For $m\ge3$ choose
$$
\rho=\frac{\mathrm{diag}(1,\ldots,m)}{m(m+1)/2},\qquad
\sigma_\theta=\frac{4I+A_\theta}{4m}.
$$
Here $A_\theta$ has unit real edges along the path $1,2,\ldots,m$, with $`(A_\theta)_{m1}=e^{i\theta}`$ and conjugate reverse edge. All other entries vanish. The absolute row sum is two, so $\sigma_\theta$ is strictly positive. Both states have trace one.

Polynomials in $\rho$ give all coordinate projectors $D_j$. For $i\ne j$ the product $4D_i\circ(D_j\circ A_\theta)$ isolates the edge $H_{ij}(z)=zE_{ij}+\bar z E_{ji}$ with $`z=(A_\theta)_{ij}`$. For distinct indices,
$$
2H_{ij}(z)\circ H_{jk}(w)=H_{ik}(zw).
$$
The real path thus gives all real symmetric entries. If $\sin\theta\ne0$, subtracting the real part of the closing edge gives an imaginary edge. Propagating it along the real edges gives every imaginary direction. The rank is $m^2$. At $\sin\theta=0$ the rank is $m(m+1)/2$, and transposition passes. If both states are dephased the rank is $m$.

One density generates only functions of itself. For $m=2$ any two densities can be made real by diagonalizing one and choosing a relative phase for the other. Three suffice, for example three full-rank states polarized slightly along the three Pauli axes. Thus the minimum is **two** for $m\ge3$ and **three** for $m=2$. The number counts distinct memory inputs, excluding calibration copies, repetitions and the fixed active preparation. Multiple-state experiments with entangled probes or more active-output information are different questions.

## 4. A quantitative check on what the test can see

A competitor that transposes the returned memory gives

```math
\|\sigma_\theta-\sigma_\theta^T\|_2^2=\frac{\sin^2\theta}{2m^2}.
```

For $m=3$ and $\theta=\pi/2$, the squared discrepancy is $1/18$. Both states have strictly positive eigenvalues. The identity and transposition agree on every real record. On a suitable untested pure memory the two outputs are orthogonal. Making $\theta$ small and nonzero preserves the exact rank yet hides this order-one discrepancy from finite-precision comparisons.

The [exact calculation](Mixed.py) checks the ranks and two negative controls in dimensions 2 through 8 with Gaussian integers and fraction-free elimination. [Errors](Errors.md) gives an explicit guarantee on **all joint states** using a larger calibrated pure test set. It would be incorrect to transfer that guarantee to the two mixed inputs. For a *fixed* generating pair, compactness and the exact theorem give qualitative convergence as both state-return errors go to zero. There is no dimension-only vanishing bound uniform over all generating pairs.

## 5. Relation to earlier mathematics

Fixed points, sufficient statistics and Jordan algebras have an extensive literature. [Van Luijk and Wilming](https://arxiv.org/abs/2604.08380) treat positive recovery and give two-generator constructions in Appendix B. Our phase on a cycle is related to [Wang and Guo’s pure-state construction](https://arxiv.org/pdf/2612.22054#page=15). [Mayer and Knill](https://arxiv.org/pdf/1805.04491#page=3) characterize pure probes when the candidate dynamics are channels. We use a larger competitor class here. The purpose of the proof above is to make the implications for the programme and the observer's actual test explicit. No priority claim is made.
