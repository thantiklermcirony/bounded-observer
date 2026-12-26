# When does the comparison of two records select a particle law?

**Daniel John Murray · The Bounded Observer · R200 · Main physics · 26 December 2026**

[Guide](README.md) · [Full formal implication](Transfer.lean) · [Three-dimensional calculus](Motion.lean) · [Try the test](index.html)

## Abstract

A spinless charge and field can record the charge's own motion, give a hyperbolic distance between velocities and still have a nonrelativistic energy law. This was the obstruction in R199. We identify an extra physical condition that removes it. Give two identical particles a common total energy and momentum. In the limit where the two nearly move together, does changing the direction of their relative motion change how well the two records can be told apart?

For a transverse soft record with positive constant angular weight, direction-independent leading distinguishability forces the positive massive square root, up to offsets. A connected open patch of momenta suffices. Neither a prescribed particle mass nor a boost action on energies is used. If the angular weight is unknown but bounded, the second-order condition allows one exceptional family. A fourth-order check removes it. Separate counterexamples show why conservation of the total energy and momentum or the ability to change frame is insufficient without additional physical content.

The result characterizes what a collision or a transfer device **would have to preserve**. We have not derived such a device or the required access to collisions from boundedness.

## 1 · What is compared

A one-body preparation at momentum $p$ has energy $E(p)$, group velocity $v=\nabla E(p)$ and an associated record. In the field model this record is the reduced state of transverse modes with frequencies between two small limits whose ratio is fixed. Take records from independent preparations in a common convention. R199 derives the following ideal comparison in one spinless Hamiltonian, on the momentum and frequency range specified there. R200 treats the form as a hypothesis for the species under test.

The squared overlap for a pair is $\exp(-T D(v,w))$ in the limit, where $T>0$ is a common log width and

$$
 D(v,w)=\int_{S^2} W(n)
 \left|\Pi_n\left(\frac{v}{1-n\cdot v}-\frac{w}{1-n\cdot w}\right)\right|^2 d\Omega ,
 \qquad \Pi_n=I-nn^T .
$$

This is a transverse current and an inverse Doppler factor in units set by a calibrated radiation cone. The dot product, solid angle and speed one enter through this radiation input. The argument is conditional on three spatial dimensions and this cone. It can be carried back by an invertible linear calibration and change of drift. A derivation for general directional radiation costs is a different problem.

For a coherent pair the **trace distance** is $d=\sqrt{1-\exp(-T D)}$. With equal priors the best probability of guessing which of two preparations was supplied is $(1+d)/2$. Indeed the positive eigenspace of the difference of the two rank-one density matrices optimizes the decision and the nonzero eigenvalues are $\pm d$. If two independent copies are available, the probability of the antisymmetric outcome of a swap measurement is $d^2/2$. These statements refer to measurements on the chosen record. They do not imply that a distant photon counter can access the charge-relative record.

For constant weight $W=w_0>0$ direct angular integration gives

$$
 D=8\pi w_0(\chi\coth\chi-1),\qquad
 \cosh\chi=\gamma_v\gamma_w(1-v\cdot w),\qquad
 \gamma_v=(1-|v|^2)^{-1/2}.
$$

For a derivation of the integral see [Soft, section 2](Soft.md). The angular function also occurs in [Korchemsky and Radyushkin's massive cusp](https://arxiv.org/pdf/hep-ph/9203222#page=6). For nearby velocities, $\chi\coth\chi-1=\chi^2/3+O(\chi^4)$ and the second-order part of $\chi^2$ is

$$
 G_v(u,u)=\gamma_v^2 |u|^2+\gamma_v^4(v\cdot u)^2 .
$$

Here $u$ is the small velocity difference. This expansion follows by differentiating the normalized four-vector $(\gamma_v,\gamma_v v)$. It does not assume a formula for the material momentum.

## 2 · A physical test, with a failure case

Fix a common center momentum $p$. Compare two preparations at $p\pm t x$ and another two at $p\pm s y$. For nonzero directions $x,y$, choose $s>0$ giving the same total energy as the first pair. The two momenta sum to $2p$ on both sides. Suppose $E$ is $C^3$ and its Hessian $H$ is positive definite on a connected open patch. For small $t>0$ this match exists uniquely locally since the other sum is strictly increasing in $s$. The common excess above $2E(p)$ obeys

$$
 \delta=t^2 H(x,x)+o(t^2)=s^2 H(y,y)+o(s^2).
$$

**The leading comparison condition** is that the difference of the two squared record distances is $o(\delta)$. Equivalently the two pairs have the same limiting $d^2/\delta$. This need only be tested within the same momentum neighborhood and with a common normalization there. A fixed angular weight is used when comparing neighborhoods for [the unknown-weight extension](Weight.md).

One way to obtain this condition is a physical restriction on allowed information. Randomly give a device **one** of the two incoming records while hiding which member of the pair was chosen. The device knows the pair and the intended outgoing pair. Require one deterministic channel for both choices, with no partner or hidden label identifying the member. Ask it to output the corresponding record, and ask for a reverse channel under the same restriction. If each trace distance error is $o(\sqrt\delta)$, the condition follows. A common channel cannot increase trace distance since every output decision can be pulled back to a decision on the input. By the triangle inequality, the output pair's distance is at most the input distance plus the sum of the two errors. Apply this both ways and use $d=O(\sqrt\delta)$.

This operational premise has an exact converse for ideal pure pairs at a given setting. Equal absolute overlaps allow phase choices giving identical two-vector Gram matrices. The linear map sending one pair to the other is then an isometry on their span, extendible as a channel. This is an existence statement for a record conversion. Whether the same physical system can implement it without a hidden label or extra cost remains open. In a finite readout the total error includes all preparation, control and readout errors.

**Why ordinary reversibility does not prove the premise.** Let a second register identify two inputs whose record states are $|0\rangle$ and $\cos a|0\rangle+\sin a|1\rangle$. A rotation controlled by the second register can hold the first state fixed and replace $a$ by another angle on the second. It is reversible on the pair of registers. The record distinguishability changes. Even a degenerate internal energy can accommodate this rotation. A collision acts on more than one system, and a controlled rotation is exactly the kind of alternative that the single-record condition must rule out.

Alternatively, compare the two contrasts directly using independently prepared records at the measured velocities. Relying on actual scattering to supply the matching tuples requires nonvanishing support in enough directions. A single forward or exchange event supplies no such information. [Soft](Soft.md) specifies conditions under which unresolved radiation permits kinematic comparisons and why a forward limit needs care.

## 3 · The local result

Assume the hypotheses above, $|v|<1$, and the leading comparison condition throughout the patch for all splitting directions. For constant $W=w_0>0$ there are a single mass $m>0$, an energy offset $b$ and a momentum offset $a$ such that

$$
 \boxed{ E(p)=b+\sqrt{m^2+|p-a|^2}. }
$$

**Proof.** The two velocities in direction $x$ differ by $2t H x+o(t)$. Thus, writing $g=\gamma_v$,

$$
 \frac{d^2}{\delta}\longrightarrow
 \frac{32\pi T w_0}{3}
 \frac{G_v(Hx,Hx)}{H(x,x)} .
$$

Dividing out the common positive factor, the hypothesis supplies a positive scalar $g l(p)$ independent of $x$ in the quotient. The function $l$ is $C^1$ since a single fixed nonzero $x$ computes it. In particular, neither the overall response strength nor the mass has to be fitted.

Put $Y(p)=g v$. Differentiate the normalization $g^2(1-|v|^2)=1$ to get

```math
 DY=g(I+g^2vv^T)H,\qquad H\,DY=\frac1g H G_v H .
```

Here $G_v$ also denotes the matrix of its form. Thus $`H\,DY`$ is symmetric, and the hypothesis says its quadratic form is $l$ times that of $H$. Polarization and invertibility of $H$ give $DY=l I$.

One could be tempted to let $l$ vary from point to point. Mixed derivatives forbid this. For distinct indices $i,j$,

$$
 \partial_j l=\partial_j\partial_i Y_i=\partial_i\partial_j Y_i=0 .
$$

This is where more than one dimension is needed. Connectedness gives $l=1/m$ constant and $Y=(p-a)/m$. Since $g^2=1+|Y|^2$, differentiation gives $`m\,dg=v\cdot dp=dE`$. Hence $E-b=mg>0$, proving the claim. A connected patch may have holes. Only globally defined functions with zero derivatives were integrated.

**Converse.** For this shell put $P=(E-b,p-a)=m(g,Y)$. Then

$$
 [P_1+P_2,P_1+P_2]=2m^2(1+\cosh\chi_{12})
$$

in the time-positive Minkowski pairing. Equal sums fix the relative rapidity, hence the entire constant-weight record comparison at every accessible separation. The same offsets on both sides cancel. This is a kinematic converse. It neither predicts a cross section nor constructs a channel inside the Hamiltonian.

**Precision and coverage.** It suffices at each center to test three basis directions and their three pairwise sums for a common limiting ratio. The six evaluations determine a symmetric quadratic form using polarization. Five independent scalar differences are needed in the unrestricted six-dimensional space of symmetric forms modulo one scale. In an orthonormal radiation basis, if $R(x,x)-c H(x,x)$ is bounded in absolute value by $\epsilon H(x,x)$ at those six directions, each diagonal residual is at most $`\epsilon\|H\|`$ and each off-diagonal at most $`2\epsilon\|H\|`$. The matrix norm is at most $`5\epsilon\|H\|`$ by the row sums. This is a local error estimate. A finite number of centers cannot by itself certify every center of an open patch.

For a changing energy cut or momentum resolution, a sufficient physical accuracy for leading comparisons is $o(t^2)$ in total energy after accounting for the center shift and $o(t)$ in the splitting itself. With recoil or unequal centers control the excitation relative to $2E$ of the actual center. For the separate fourth-order test the corresponding contrast and matched energy errors need to be $o(t^4)$, or have a justified subtraction or bound. The comparison assumes that the ideal soft record can be approached at each fixed pair **before** taking the pair separation to zero. The estimates in [Soft](Soft.md) at a fixed nonzero relative speed do not supply the required uniform rates as the two velocities meet.

## 4 · How far the input can be weakened

* **Unknown angular strength.** [Weight](Weight.md) proves that even a possibly anisotropic continuous nonnegative weight must be constant if the leading condition holds everywhere on the patch and the weight is nonzero. For bounded measurable weights the only extra option is a circular jump between two constants. A nonstandard dynamics realizes this exception. Requiring contrast equality to $o(t^4)$ eliminates it.
* **Frame agreement only.** [Anisotropy](Anisotropy.md) classifies a different question under global assumptions. Even transitive changes of observer preserving every hyperbolic record comparison and every elastic incidence can leave a preferred direction. Two particular elastic exchanges at a common speed remove this freedom in that class. The local comparison theorem here uses no transitive symmetry group.
* **Unknown response law.** Any local contrast with the same second variation up to a positive scalar gives the constant-weight conclusion. For instance a smooth increasing regraduation with positive derivative at zero changes only the calibration. Without such a relation, an arbitrary positive metric on velocity space need not lead to this result. For a quadratic nonrelativistic particle law, ordinary squared velocity differences would pass the leading test.

## 5 · A falsifiable difference

[Finite](Finite.md) compares pairs at exactly equal total energy and momentum for the R199 spinless Hamiltonian. Its axial negative log overlap is more than 1.212 times the transverse one. A common channel receiving the transverse record with the member hidden would need trace distance error above 0.0225 on at least one member to imitate the axial record at the stated width. These are inequalities within the model.

A possible diagnostic is to compare antisymmetric swap counts at that width. The limiting probability gap exceeds $(0.42910-0.35862)/2=0.03524$. With independent ideal trials, Hoeffding's inequality and a union bound give a sign error probability at most $`4\exp(-N\,0.03524^2/2)`$ for $N$ trials at **each** setting. Thus 7,058 per setting suffice for a 5% bound in this idealized example. This ignores the cost and errors of preparing a narrow energy window and of a coherent measurement on two copies. An experiment with systematic errors of size $s$ per probability must replace the gap by at most $0.03524-2s$, which must stay positive. The historical data in [Evidence](Evidence.md) constrain a different observable.

## 6 · What has been formalized

[Transfer.fromPairs](Transfer.lean) takes limiting squared distinguishability per excess in the given form and asymptotic two-way inequalities as premises. [Record.toMass](Record.lean) differentiates the normalized velocity and converts the ratio to a matrix identity. [Motion.recover](Motion.lean) uses actual Fréchet derivatives on a connected open set, symmetry of second derivatives and constancy for zero derivative. The output includes the positive mass, both offsets and the positive sheet. [Checks](Checks.md) lists the analytic steps outside Lean. These include taking the physical soft limit, the small-pair expansion and most of the unknown-weight extension.

The starting inputs include additive translation generators, an energy with positive curvature, propagation by the energy derivative, a calibrated field pattern and a comparison law. The last is substantive. The remaining task is to find which physical mechanism enforces it, or to show that a different mechanism takes its place.
