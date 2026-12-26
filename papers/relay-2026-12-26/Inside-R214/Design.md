# Recovering both operators with 19 deliberately chosen records

[Guide](README.md) · [Uncontrolled sites](Kernel.md) · [Finite precision](Weak.md) · [Code](jets.py) · [Results](jets.txt)

For the interaction $V=\lambda u^2v^2/2$ we can use two different parts of the same field history. Where $u$ vanishes its acceleration tests its own operator. Away from the zeros the curvature can reveal the other operator. This gives an explicit 19-site design for **global** recovery in this family. The generic 19-site statement in [Kernel §4](Kernel.md) gives local uniqueness without deliberately using zeros.

## 1 · Nine zeros calibrate the visible field

Use the normalized matrices and units of [Kernel](Kernel.md). Pack a symmetric Hessian $S$ into a vector $d(S)$ of nine entries. Take the mixed time-space and spatial entries, doubling each off-diagonal entry. Fix the same order for the nine independent entries $a,b$ of $A,B$ besides the unit time coefficient. At a zero of $u$,

$$
 d(D^2u)\cdot a=-u_{tt}.
$$

This holds independently of the state of $v$. Any nine linearly independent rows determine $A$. They are attainable in the time-zero data by prescribing the spatial Hessian and the spatial derivatives of the initial velocity of $u$. Those derivatives do not constrain the value $u=0$. A nonzero gradient is allowed. No column uses an assumed spatial distance.

At approximate zeros the omitted magnitude is at most $`\lambda |u|\,|v|^2`$. A known upper bound on $\lambda v^2$, localization error and uncertainty in the derivatives must be included. A small visible amplitude alone is insufficient.

## 2 · Ten regular sites identify the other field

Take $uv\ne0$ and compute $H=-A:D^2u/u$ from the visible field. Demand $H>0$ in this step. From its derivatives form

$$
 K=\frac{2H D^2 H-dH\otimes dH}{4H^2}
   =\frac{D^2\sqrt H}{\sqrt H}=\frac{D^2v}{v}.
$$

The last equality is local on each sign branch. It holds for either hidden sign. Every compatible model with the same visible operator must satisfy

$$
 d(K)\cdot b+u^2\lambda=-K_{00}.
$$

Ten independent rows suffice. To see simultaneous attainability, put $u=v=1$ at those sites. Prescribe the spatial Hessian and spatial velocity gradient of $v$ so that the nine-entry parts of the rows are respectively zero and the nine basis vectors. All of these are free initial data. The time derivatives are determined by the actual equations. Thus the matrix is invertible for every choice of the physical coefficients. The observed four-jets contain all the required derivatives. No hidden values or derivatives are passed to the inversion.

This last preparation proves existence. In an uncontrolled setting one would check the observed rank. The same solution can contain these ten sites and the nine earlier zeros in disjoint initial neighborhoods. There is no need to know the two propagation laws to prescribe these initial trace derivatives, although the existence design uses control of both fields. There is no universal recovery guarantee for arbitrary initial states.

[The Lean theorem](Recover.lean) proves uniqueness for any visible records with these two ranks, provided one coupled realization exists. Its second rank condition uses the cleared rows. They differ from the rows above by multiplication by the nonzero scalar $4u^4H^2$ at each regular site. It allows the rival to use different hidden derivatives.

## 3 · Replays that separate the forward and inverse calculations

[The script](jets.py) first solves for the actual time derivatives by the two coupled field equations, in order of increasing number of time labels. The decoder receives only the visible jets. For unequal drifted matrices and for a shared matrix the 19-site solve gives maximum coefficient error below $10^{-12}$.

A separate run uses 630 Cauchy blocks with unit field values and independent small integer trace derivatives. The first 604 visible records form the full linear solve of [Kernel](Kernel.md). Columns are ordered as the 55 unordered pairs of matrix entries of $A$, each multiplied by the ten entries of $B$ and then by the coupling. The first entry is fixed to one. Full contraction multiplicities belong in the rows. The independent forward equations supply an exact integer null vector for each example. For the other columns Gaussian elimination modulo 1009 gives determinants 285 and 480, respectively. Both are nonzero, which proves full rank of those integer minors. The real-valued solve then recovers the two matrices and the coupling and predicts the 26 unused residuals to the tolerance in [the log](jets.txt).

The exact integer check certifies rank for the examples. The [kernel argument](Kernel.md) establishes the general result. Neither says that a physical instrument can measure every fourth derivative accurately.

## 4 · An exact blind spot of one-phase preparations

The [noisy test](Weak.md) uses distinct local plane profiles. It can reveal $B,\lambda$ without revealing $A$ at all. At phase label $k$ let $a=A(k,k)>0$, $b=B(k,k)>0$. Write $u=U(s),v=W(s)$ with $s=k\cdot x$. The two equations reduce to

$$
 aU''=-\lambda UW^2,\qquad bW''=-\lambda U^2W .
$$

Changing $A$ to any $A'$ with $a'=A'(k,k)>0$ and replacing $W$ by $`\sqrt{a'/a}\,W`$ gives **exactly the same visible profile**. This works independently for all finitely many disjoint plane patches, assuming their hidden amplitudes are free. At the same time $\sqrt{-U''/U}=\sqrt{\lambda/a}|W|$ retains the second wave equation on a regular branch. This explains the selective identifiability. Adding the nine independent zeros removes the freedom in $A$.

## 5 · A single point can be arbitrarily misleading

There is a stronger failure for a passive reader confined to a stationary worldline. Take any real analytic temporal signal $h(t)$ near zero. Choose either normalized pair of matrices and any analytic potential in [Interaction](Interaction.md). Set the fields independent of the second and third spatial labels. On the line $x_1=0$ prescribe $u=h(t)$ and analytic data for $u_{x_1},v,v_{x_1}$. The two equations solve for $u_{x_1x_1},v_{x_1x_1}$ because the corresponding spatial coefficients are strictly negative. The analytic Cauchy–Kovalevskaya theorem gives a local solution with exactly that observed history. Taking its ordinary time-zero data on a small ball and smoothly cutting them off farther out reproduces the same history for a sufficiently short interval by finite propagation.

This is local existence, without any assumption of numerical stability of a sideways evolution. It proves that even all temporal derivatives of a single passive point trace need not discriminate the laws. Active intervention, boundary conditions, knowledge of other initial data or measurements separated in space can change the question. In particular a record from one field across a region is a much stronger resource than one reading per time at a point.
