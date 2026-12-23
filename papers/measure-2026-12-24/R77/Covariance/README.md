# What survives when the observer hides a level?

**R77 · Daniel John Murray · Bounded Observer programme**  
[Guide](../README.md) · [Original signed law](../../R75/Orientation/README.md) · [Two temporary states](../../R76/Relay/README.md) · [Lean](Covariance.lean) · [Compiler](Lean-log.txt) · [Calculation](check.py) · [Results](results.txt)

An observer can first change the local scale and then hide a temporary state, or hide it first and calculate the response in the smaller model. When must the answers agree?

**Three levels already determine the form of the response.** Assume the response is real linear in a Hermitian price and diagonal prices on single levels have the assigned scale rates. Require agreement under elimination of individually labelled levels at zero energy. The response on a matrix entry with endpoint rates $a,b$ must be multiplication by

```math
f(a,b)=\frac{a+b}{2}+i\{\phi(b)-\phi(a)\}.
```

This conclusion needs no initial rule for off-diagonal entries, assumption of phase covariance, or continuity in the labels. It leaves one real phase per rate, up to an additive constant. Extra, two-way meter tests select the magnitude of the R75 phase coefficient. An arbitrary observer that mixes different labels can lose even the first conclusion.

## 1. Precise statement

A finite list of labels $a_i$ from any subset of the real line assigns scale rates to levels. Repeated labels are allowed. For each such list let $T(H)$ be a Hermitian rate of change of a Hermitian matrix $H$. The assumptions are as follows.

1. For one label $a$ the response to a positive scalar $h$ is $ah$.
2. For every positive definite $H$, hide any subset of coordinates using the zero-energy Schur complement. The derivative of this operation applied to $T(H)$ equals the smaller system's response at the reduced matrix. Retain the original labels and identify coordinates by their names, so relabelling a basis by a permutation just permutes the response.
3. On two levels $T$ is real linear in the four real coordinates of $H$. On three levels the proof only needs one midpoint identity for each ordered triple (§3). Real linearity at every size suffices. No differentiability in the labels is needed.

For an invertible hidden block $D$ write

```math
H=\begin{pmatrix}A&B\\ C&D\end{pmatrix},\qquad S(H)=A-BD^{-1}C .
```

On positive definite inputs $S(H)$ is positive definite. Its derivative is
$$
\dot A-\dot B D^{-1}C-BD^{-1}\dot C+BD^{-1}\dot D D^{-1}C .
$$
The claim is an equivalence on positive definite inputs. If the response is linear on Hermitian matrices at all sizes, the formula extends by differences to every Hermitian input, and suffices whenever $D$ is invertible. This matters for the centered, indefinite auxiliary block of the [R76 relay](../../R76/Relay/README.md). A general change of energy origin changes the elimination problem.

## 2. The two-level experiment in eight settings

Use $`H=\left(\begin{smallmatrix}x&z\\ \bar z&y\end{smallmatrix}\right)`$ with $z=u+iv$, $c=|z|^2$ and $\Delta=xy-c>0$. Write the response coordinates as $r,s,U,V$ in the same order. Differentiating the two possible reductions to a scalar gives
$$
y^2 r+c s-2y(uU+vV)=ay\Delta,\qquad
c r+x^2s-2x(uU+vV)=bx\Delta. \tag{1}
$$
At $z=0$ this fixes $r=ax$ and $s=by$. For general $z$, multiplying the first equation by $x$ and subtracting $y$ times the second gives
$$
y(r-ax)=x(s-by).
$$
By linearity both parenthesized differences depend on $z$ alone. Varying $x,y$ independently at fixed $z$ forces each to vanish. Now $2(uU+vV)=(a+b)c$. Varying $x,y$ shows $U,V$ are independent of them. Subtract the radial part $(a+b)(u,v)/2$. The remaining linear map has zero quadratic form, so is a rotation generator $(u,v)\mapsto k(a,b)(-v,u)$. Hence $f(a,b)=(a+b)/2+i k(a,b)$. Swapping the coordinates gives $k(b,a)=-k(a,b)$.

**A finite certificate.** At fixed $a,b$, it is enough to test both scalar eliminations in the following eight input settings. The last needs only the first equation.

| Setting | $x$ | $y$ | $u$ | $v$ |
|---:|---:|---:|---:|---:|
| 1 | 2 | 1 | 0 | 1 |
| 2 | 2 | 1 | 0 | −1 |
| 3 | 2 | 2 | 0 | 0 |
| 4 | 1 | 2 | 0 | −1 |
| 5 | 1 | 2 | 1 | 0 |
| 6 | 2 | 1 | 1 | 0 |
| 7 | 1 | 2 | −1 | 0 |
| 8 | 2 | 2 | 1 | −1 |

Subtract the known map $(ax,by,(a+b)u/2,(a+b)v/2)$. Flatten the remaining $4\times4$ real matrix row by row, starting at index zero. Each test row is the Kronecker product of the coefficient row in (1) with $(x,y,u,v)$. The first 15 rows after deleting column 14 have determinant $63{,}700{,}992$. The one-dimensional nullspace is the rotation above. [The Lean certificate](Covariance.lean) proves the 15 implications simultaneously. [The calculation](check.py) independently generates all rows and matches the Lean hypotheses. Seven settings could give at most 14 constraints on an unrestricted 16-parameter real linear response. This minimality applies to these two scalar readings per setting with no other prior constraints.

The certificate also has an error bound. If each **fractional rate** $\dot S/S$ differs from its assigned value by at most $\epsilon$, the right-hand residuals in (1) have bounds $y\Delta\epsilon,x\Delta\epsilon$. Fix $k$ equal to the actual coefficient in column 14. The maximum absolute row sum of the inverse minor times the diagonal matrix of those error factors is exactly 12. Every coefficient then differs from the resulting rotational form by at most $12\epsilon$. This bounds response coefficients on the pair. A nearly singular larger elimination could amplify errors.

## 3. A hidden middle level removes the remaining loop ambiguity

Put $K=H^{-1}$ and $U(K)=-K T(K^{-1})K$, the inverse matrix's rate. Since $S(H)^{-1}$ is the retained principal block of $K$, assumption 2 says $U$ commutes with simply deleting rows and columns. The pair result now determines **every** entry at every size,

```math
U(K)_{ij}=-\overline{f(a_i,a_j)}K_{ij},
\qquad
T(H)=H\big(\overline f\circ H^{-1}\big)H, \tag{2}
```

where $\circ$ is entrywise multiplication. Indeed on a pair $T(H)=E^\dagger H+HE$ with $E=\mathrm{diag}(a/2,b/2+ik(a,b))$. Its inverse rate is $-EK-KE^\dagger$. This argument has not assumed that (2) is linear at higher sizes.

Choose labels $a,h,b$ and the positive definite matrices

```math
H(t)=\begin{pmatrix}1&t&0\\t&1&t\\0&t&1\end{pmatrix},\qquad t=0,\tfrac12,-\tfrac12 .
```

The imaginary part of the outer entry of (2) is

```math
-\frac{t^2}{1-2t^2}\{k(a,b)-k(a,h)-k(h,b)\}.
```

The two nonzero settings give the same value. At zero it vanishes. Their midpoint identity therefore forces
$$
k(a,b)=k(a,h)+k(h,b).
$$
Choose any fixed label $o$. Then $\phi(a)=k(o,a)$ gives $k(a,b)=\phi(b)-\phi(a)$. Changing $o$ only adds a constant. With $E_{ii}=a_i/2+i\phi(a_i)$, (2) simplifies to $T(H)=E^\dagger H+HE$.

**Sufficiency.** The finite flow $H(s)=e^{sE^\dagger}H e^{sE}$ has exactly this derivative. Its outer factors on the hidden block cancel through the inverse, leaving $S(H(s))=e^{sE_{\rm kept}^\dagger}S(H)e^{sE_{\rm kept}}$. Differentiation proves the desired identity for any coordinate block. For a fixed label profile, the phase part is a diagonal unitary change of basis. Eigenvalues of this flow and probabilities for coordinate preparations and readouts under a matching static rephasing cannot determine $\phi$. A coherent reference that is held fixed can change that conclusion.

**Two exact failures.** Take $k(a,b)=(b-a)^3/8$. This matches the standard gain on signs $\pm1$. On the triple $(-1,0,1)$ its mismatch is $3/4$. Defining a linear response by this entrywise kernel fails the middle deletion at $t=1/2$ by $+3i/16$ in the outer off-diagonal entry, taking the reduced derivative minus the derivative assigned after reduction. Defining the response by (2) instead passes every coordinate deletion, yet its midpoint error is $-3i/8$. Thus deletion consistency alone does not imply linearity or rule out a phase around a triangle.

## 4. What a bounded meter adds

For two distinct labels $a>b$ subtract $(a+b)H/2$ from the response and divide by $(a-b)/2$. On their span the result is

```math
J_\lambda(H)=
\begin{pmatrix}x&-i\lambda z\\ i\lambda\bar z&-y\end{pmatrix},
\qquad \lambda=\frac{2(\phi(a)-\phi(b))}{a-b}.
```

This is the [R75 response](../../R75/Orientation/README.md) for a centered pair. Treat a normalized positive price as a test $0\le H\le I$. Add the requirement that every signed output expectation on these tests is within $[-1,1]$, equivalently $-I\le J_\lambda(H)\le I$. Boundary tests can be obtained by continuity of the pair's linear map.

**One-way bound.** This condition is equivalent to $|\lambda|\le1$. For a rank-one projector with populations $1-e,e$ the larger output eigenvalue is
$$
F_\lambda(e)=\frac{1-2e+\sqrt{1+4\lambda^2e(1-e)}}{2}.
$$
At $`0<e<1`$ it is at most one precisely when $\lambda^2(1-e)\le1+e$. The lower eigenvalue is $-F_\lambda(1-e)$. If $\lambda^2>1$, the choice $e=(\lambda^2-1)/(2(\lambda^2+1))$ violates the range. Conversely when $\lambda^2\le1$ all projectors pass, including zero and identity. Convexity gives the result for all effects.

On a whole interval of labels the pair tests amount to
$$
|\phi(a)-\phi(b)|\le |a-b|/2 .
$$
This is enough for all finite lists, centering the list at the middle of its extreme labels and dividing by their half-range. For a constant list the original rule is already classical. Otherwise write $A$ for the normalized diagonal labels in $[-1,1]$ and $\Phi$ for the similarly rescaled phases. Put $E=A/2+i\Phi$. For a unit vector $\psi$ the expectation of $E^\dagger H+HE$ is the trace pairing of $H$ with $|E\psi\rangle\langle\psi|+|\psi\rangle\langle E\psi|$. Its maximal value over effects is the sum of positive eigenvalues of that rank-at-most-two matrix. In the span of $\psi,E\psi$ its trace is $m=\langle A\rangle$ and the squared length of the perpendicular component of $E\psi$ is $\mathrm{Var}(A)/4+\mathrm{Var}(\Phi)$. Hence the maximum is
$$
\frac{m+\sqrt{m^2+\mathrm{Var}(A)+4\mathrm{Var}(\Phi)}}{2}\le1 .
$$
Indeed $4\mathrm{Var}(\Phi)\le\mathrm{Var}(A)$ by the pairwise expression for variance, and $m^2+\mathrm{Var}(A)\le1$. Reversing the labels and phases bounds the negative side. One-way tests still allow choices such as $\phi(a)=a^3/6$ on $[-1,1]$.

**Two-way selection.** Require a linear inverse of the centered pair operation, and require that inverse to pass its *own* positive-test calibration. The inverse is $J_{-1/\lambda}$ for nonzero $\lambda$. The two bounds force $|\lambda|=1$. If this applies to every pair, $2\phi$ preserves distances on the line. Its orientation is common to all pairs, since distances to two distinct anchors determine a point uniquely. Thus for one sign $\sigma=\pm1$,
$$
\boxed{f(a,b)=(a+b)/2+i\sigma(b-a)/2.}
$$
Equivalently $T(H)=(AH+HA)/2-i\sigma[A,H]/2$ with $A$ now the original label operator. No smoothness, translation symmetry or separate Hilbert–Schmidt calibration is required. The extra physical input is the availability of the inverse as an independently bounded meter on all positive tests. Mere algebraic inversion permits arbitrary nonzero pair gains. This differs from [the R76 two-pass assumption](../../R76/Selection/README.md), which uses the same forward map twice and tests the range of its unsigned output. Neither criterion follows from a finite memory size alone.

For a finite test, suppose the maximal eigenvalue for a specified mixing $e$ is certified below $1+\delta$ in both directions. With
$$
L^2=\frac{(e+\delta)(1+e+\delta)}{e(1-e)}
$$
the inferred absolute gain lies in $[1/L,L]$. At $e=0.01$, $\delta=0.0002$ this is approximately $[0.98020,1.02020]$. This needs a bound on the maximal read, not just one arbitrary expectation. If forward and inverse calibrations are performed on different hidden sectors or the decoder is only approximate, this inference needs new error terms.

## 5. Which observations may be hidden?

The coordinate assumption is essential. Retain a subspace with isometric embedding $V$ and let $P=VV^\dagger$. The reduced inverse is $V^\dagger K V$. For the law just proved its rate is
$$
-V^\dagger(EK+KE^\dagger)V .
$$
**This rate is a function of the reduced inverse for every positive $K$ if and only if the retained subspace reduces the label operator.**

If $P$ commutes with $A$ then it commutes with $E$ and the reduced formula follows. Otherwise set $W=(I-P)E^\dagger V$, $X=VW^\dagger+WV^\dagger$. If $W=0$, the subspace is invariant under the normal matrix $E^\dagger$. In finite dimensions its spectral projections are polynomials in $E^\dagger$, so the subspace reduces it and also its Hermitian part $A/2$, a contradiction. Thus $W\ne0$.

Choose $K_\pm=I\pm tX$ with $t>0$ small enough for positivity. Both reduced inverses are identity. But $V^\dagger(EX+XE^\dagger)V=2W^\dagger W$, so the reduced *price* derivatives differ by $4tW^\dagger W$. No response determined solely by the smaller price and a fixed reduced label can handle both. For example take labels $1,-1$ and keep the equal superposition. Prices $\mathrm{diag}(1,3)$ and $\mathrm{diag}(3,1)$ both give the reduced price $3/2$. Their derivatives are $+3/4$ and $-3/4$. This failure already occurs for diagonal prices and is independent of the phase gain.

Thus one may hide individually labelled levels, or rotate within equal-label blocks. Hiding arbitrary mixtures can erase information needed to predict the change of scale. This is a limitation of the stated zero-energy reduction. It supplies no identification of the scale with a gravitational field and no finite-frequency claim.

## Checks

[Lean](Covariance.lean) checks 20 statements including the eight-setting kernel, algebra of inverse and block elimination, triple midpoint, phase potential, range implications, common-sign rigidity, and the hidden-block witness. The identification of matrix rates, determinant and inverse norm calculation, dual variational argument, spectral reasoning and physical assumptions are described here. [Python](check.py) checks exact witnesses and numerical examples, including arbitrary retained subspaces. [Results](results.txt) give no laboratory measurements.
