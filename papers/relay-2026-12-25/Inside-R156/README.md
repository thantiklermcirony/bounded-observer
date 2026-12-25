# How many turns reveal a hidden energy law?

**Daniel John Murray · The Bounded Observer · R156 · Research draft · 25 December 2026**

[Try the hidden level](index.html) · [Exact calculations](check.py) · [Results](check.txt) · [Word proof](Words.lean) · [Linear steps](Turn.lean) · [Verification](Checks.md) · [R155, pinned edition](https://github.com/thantiklermcirony/bounded-observer/blob/611d6ca45a2452edc14d56600434e4c4d5c3e44b/papers/relay-2026-12-25/Inside-R155/README.md)

Two systems can agree on every measurement you make from the starting state. You vary the momentum and the duration of the experiment. They still agree. You even let the apparatus change twice before measuring. Still nothing. **In three dimensions, the third preparation step can expose a difference.** Under the assumptions below, three steps also suffice in the worst case, whatever the finite internal dimension.

This replaces one of the steepest requirements in R155, access to the complete signed spectrum with every multiplicity. Here a single initial state is enough on the part it can reach. The replacement needs controllable changes of the generator, a common preparation ensemble and exact energy moments. A step is an ideal control interval or an ideal measurement. There is no claim about three trials, three arbitrary settings or a uniform cost at finite accuracy.

## 1. The experiment

Use a finite Hermitian generator $H(p)=B+A(p)$ affine in $d\ge2$ real momentum coordinates. No inner product on the momentum space is prescribed. The internal dimension is finite and need not be known. Use the same normalized initial vector $\psi$ each run. Let $\mathcal U$ be the smallest complex subspace containing $\psi$ invariant under all these matrices. Take $A(p)$ nonscalar **on this subspace** for $p\ne0$ if a positive definite geometry is wanted. Invariance for Hermitian matrices makes it a reducing subspace.

Choose a basis $e_i$. Prepare an ensemble $\rho$ by mixing histories of **zero through $d$ steps**. Each word in the settings $0,e_1,\ldots,e_d$ of each of these lengths has positive probability. Two sufficient implementations are available.

1. During each step evolve by $\exp(-it H(p))$. For each word the joint distribution of durations has support containing a product of intervals $(0,T_j)$ with all $T_j>0$. A continuous randomized choice suffices. The argument uses the ensemble probabilities, not a finite draw of times.
2. At each step make the complete projective measurement of $H(p)$, discarding its outcome. This means the channel $\sigma\mapsto\sum_E P_E\sigma P_E$ using the distinct eigenvalues and their spectral projectors. It requires resolution of the energy eigenspaces but no labels within degenerate spaces.

Both variants assume the ability to change the setting on the same internal state with calibrated identification between settings. Adding unmeasured rotations when changing setting can invalidate the model. Switching can cost work. This is an identification experiment, with no claim to autonomous free control.

After preparation, **keep its distribution identical** for every final setting. Record raw energy moments through order four at zero, at $\pm e_i,\pm 2e_i$ and at $e_i+e_j,e_i-e_j$ for $`i<j`$. There are 19 final settings in dimension three. The final readout is separate from the $d$ preparation steps.

For a single candidate affine center $u(p)=\mu+\ell(p)$ write $K(p)=H(p)-u(p)I$. Test the two functions

$$
v(p)=\mathrm{Tr}(\rho K(p)^2),\qquad
w(p)=\mathrm{Tr}(\rho K(p)^4)-v(p)^2 .
$$

All can be evaluated from the recorded moments. A candidate center can be supplied independently or tested for existence by solving the finite polynomial equalities below. In general $u$ is **different** from the observed mean energy of the prepared state.

* Require $[w(te_i)+w(-te_i)]/2=w(0)$ for $t=1,2$.
* Require $[w(e_i+e_j)+w(e_i-e_j)]/2=w(0)$ for $`i<j`$.

**Theorem.** These comparisons hold exactly if and only if on $\mathcal U$ the proposed center gives

```math
H(p)=(\mu+\ell(p))I+C(p+z)+M,\quad
\{C(p),C(q)\}=2G(p,q)I,\quad
\{C(p),M\}=0
```

for a positive definite symmetric form $G$, linear Hermitian $C$, vector $z$ and Hermitian $M$, under the nonscalarity premise. Here $`\{X,Y\}=XY+YX`$. The result applies to one system. For several systems compare the recovered $G,\ell$ as well. The fixed particle and hole sign division and access to emission channels in R155 are additional physical inputs.

## 2. What zero variance of a difference knows

Set $D=K(0)$ and $C_i=A(e_i)-\ell(e_i)I$. In the real Hilbert space of complex matrices with inner product $`\mathrm{Re}\,\mathrm{Tr}(X^\dagger Y)`$ form the vector quadratic

$$
T(p)=(K(p)^2-v(p)I)\sqrt\rho .
$$

Its squared norm is $w(p)$, including when $\rho$ has a kernel. No commutation with $\rho$ is needed. On one axis write $T(te_i)=R+tL_i+t^2Q_i$. For the even difference $E_i(t)$ of $w$ from its value at zero,

```math
E_i(2)-4E_i(1)=12\|Q_i\|^2.
```

Hence $Q_i=0$ and then $`E_i(1)=\|L_i\|^2=0`$. Each pair now gives vectors $R\pm Q_{ij}$, so the mixed comparison gives $`\|Q_{ij}\|^2=0`$. This is [Turn.certify](Turn.lean), using the vector argument of [R155](https://github.com/thantiklermcirony/bounded-observer/blob/611d6ca45a2452edc14d56600434e4c4d5c3e44b/papers/relay-2026-12-25/Inside-R155/Finite.md).

Comparing coefficients, on the support $S$ of $\rho$ we have, as identities of vectors in the full space,

$$
C_i^2=g_{ii}I,\qquad C_iC_j+C_jC_i=2g_{ij}I,\qquad
C_iD+DC_i=2b_i I .
$$

For instance $Q_i=(C_i^2-g_{ii}I)\sqrt{\rho}$, with $g_{ii}=\mathrm{Tr}(\rho C_i^2)$. Vanishing on the range is stronger than equality of compressed matrix elements. **The support itself need not be invariant.** That is the difficulty in using a single starting state.

## 3. Why $d$ steps suffice

Let $Z$ be the span of all powers $D^n\psi$, including the initial vector. Write $W_j$ for the linear span of all words with at most $j$ spatial letters $C_i$ applied to arbitrary vectors of $Z$. Put $W=W_{d-1}$ and $U=W_d$.

**Preparation gives $W\subseteq S\subseteq\mathcal U$.** In the unitary version a vector orthogonal to the support is orthogonal to every prepared state in the supported time intervals, by nonnegativity and continuity. Differentiating at zero puts arbitrary products of powers for each such word in $S$. In the projection version the mixture has support spanning every corresponding product of spectral projections on $\psi$. Powers are linear combinations of projections. Either way one zero setting supplies all of $Z$. Each spatial letter is a linear combination of $H(e_i),H(0),I$ so one further step per letter suffices for the span. These are statements about which vectors the support contains, without a need to physically add separately prepared states coherently.

**Cover the last layer.** Fix any spatial index $i$. We claim

$$
U=W+C_iW .
$$

In a word with $d$ spatial letters, an adjacent swap contributes a minus sign and a shorter word by the anticommutator. The suffix on which the relation acts belongs to $W$. A repeated letter can therefore be brought next to its twin and the square eliminated, modulo $W$. Otherwise all $d$ letters occur, and the selected $i$ can be moved to the left. This proves the claim for every $i$ separately. [Words.leading](Words.lean) checks the sorting implication after numbering the selected letter first.

**Invariance.** Moving $D$ to the right with the mixed relation gives $DW\subseteq W$ since $DZ\subseteq Z$. For $a,b\in W$,

$$
C_i(a+C_i b)=C_i a+g_{ii} b,\qquad
D(a+C_i b)=Da+2b_i b-C_iDb .
$$

Thus $U$ is invariant under every generator. As $U$ contains $\psi$ and is contained in $\mathcal U$, we have $U=\mathcal U$.

**Extend the actual identities.** Since $C_i^2$ commutes with $C_i$, its scalar identity on $W$ extends to $W+C_iW$. For $X=D$ or $X=C_j$, the commutator of $`\{C_i,X\}`$ with $C_i$ is $XC_i^2-C_i^2X$, zero throughout $U$. It follows that the scalar identity for this anticommutator also extends from $W$ to $U$. The step avoids assuming access to the last layer. [Turn.liftInv, liftConstant, liftSq and liftMixed](Turn.lean) check the linear arguments.

**Recover the law.** The scalar relations give $C(p)^2=G(p,p)I$ with Gram coefficients $g_{ij}$. Nonscalarity and Hermiticity give positive definiteness. Choose $z$ by $G(e_i,z)=b_i$ and set $M=D-C(z)$. This proves the asserted form. Conversely that form makes $K(p)^2=G(p+z,p+z)I+M^2$, whose variance is constant for any fixed preparation. The coefficients of the measured quadratic $v$ recover $G$ and $b$ by ordinary finite differences. For $d\ge2$, every nonzero $C(p)$ anticommutes with an invertible $C(q)$ in a perpendicular direction for the recovered form. Thus each $C(p)$ is traceless on $U$, as is $M$. A passing center must equal the normalized trace of $H$ on $U$ and is unique there.

## 4. Why one fewer step can fail

Take a space with an orthonormal basis indexed by subsets of $`\{0,\ldots,d\}`$. The initial state is the empty subset. Let $\Gamma_j$ toggle membership of $j$ with sign $(-1)^r$, where $r$ counts present indices smaller than $j$. Each matrix is a Hermitian involution. Distinct ones anticommute because the smaller toggle changes the sign of the larger in one ordering. Let $P$ project onto the full subset. Use synthetic coordinates with

$$
H_0(p)=\Gamma_0+\sum_{i=1}^d p_i\Gamma_i,\qquad
H_\delta(p)=H_0(p)+\delta P,\qquad 0<\delta<1.
$$

The reference has $H_0(p)^2=(1+\sum p_i^2)I$. Both models keep the same strict sign split since the perturbation norm is smaller than the unit gap to zero. Both cyclic spaces are full. Applying distinct generators to the empty state produces each subset before any further action of the extra term on the full subset.

For any vector supported on subsets of size at most $d-1$, one application cannot reach the full set. Therefore on that vector $H_\delta=H_0$ and $H_\delta^2=H_0^2$. Its spectral measure is supported on the same two energies $\pm E$, $E=\sqrt{1+\sum p_i^2}$. The projected vectors are exactly $(v\pm H_0(p)v/E)/2$ and time evolution is $\cos(Et)v-i\sin(Et)H_0(p)v/E$. Each preparation step raises the maximum size by at most one.

Consequently **any history of up to $d-1$ such steps followed by a single energy readout agrees**, at every momentum and duration. The perturbed law still fails. Its centered constant part has a nonscalar anticommutator with a spatial toggle. On an edge from the full set the sum of the two diagonal shifts differs by $\delta$ from a disjoint edge. Subtracting a scalar center cannot remove the difference. A nonzero linear tilt cannot help since the spatial generators already have trace zero.

### A witness at the third step

Use the successive settings $e_1,\ldots,e_d$ with duration $\pi/(2\sqrt2)$ each in model units. Until the last preparation is complete, the incoming state at every step is supported through degree $d-1$. The pulse acts there as $-i(\Gamma_0+\Gamma_i)/\sqrt2$. Write $v$ for the resulting unit vector. It has no full-set component. Each of the $d+1$ subsets missing exactly one index has amplitude of magnitude $2^{-d/2}$. Exactly one product of the chosen toggles produces each.

The mean of $H_\delta(p)^2$ is still $1+\sum p_i^2$, but subtracting that scalar from the squared operator leaves $\delta PH_0(p)v$ on the prepared vector. Its norm squared is the variance. For every axis the even excess at scale one is therefore

$$
\frac{w(e_i)+w(-e_i)}2-w(0)=\frac{\delta^2}{2^d}.
$$

This single preparation is a witness. The sufficient protocol in section 1 uses a mixture. For any prepared vector at depth at most $d$ the mean is the same, and the even excess is a nonnegative square. A pulse distribution positive around the displayed times therefore gives a strictly positive excess as well. In fact any open product near zero works by analyticity. For projective histories, the pulse vector is a linear combination of the projected histories, so at least one of those histories also has nonzero amplitude in the selected direction.

With $d=3$ and $\delta=1/2$, use the single witness. The variance is $1/32$ at zero, zero at the positive unit axis and $1/8$ at the negative unit axis. Their mean exceeds the reference by **$1/32$**. The [exact check](check.txt) enumerates short words in a discrete menu and computes the witness in dimensions two through five. The proof covers arbitrary allowed momenta.

## 5. The cost of a guaranteed search

Choose the history length uniformly from zero to $d$ and each step independently and uniformly from $0,e_1,\ldots,e_d$. Use the projective implementation. While the incoming vector has degree at most $d-1$, discarding the result mixes the input and $H_0(p)/E$ applied to it with equal probabilities. This follows by summing the two projected outer products. To reach degree $d$, one needs length $d$ and the second term on every step.

At that highest degree only additions of indices contribute. The coefficient of each subset of size $d$ is the signed determinant of the selected columns on those indices, by the toggle signs. Repeating a setting gives identical columns and zero coefficient.

* For the subset missing zero one needs all spatial settings once, in any order. The squared determinant is $2^{-d}$. Including length, setting and outcome-mixture weights the population is $p_0=d!/((d+1)[4(d+1)]^d)$.
* To miss a spatial index $i$, one needs all spatial settings other than $i$ and one additional setting. Choosing zero gives squared determinant $2^{1-d}$. Choosing $e_i$ gives $2^{-d}$. Together the population is $3p_0$.

The even excess for the uniform experiment is $3\delta^2 p_0$. For the same three-dimensional example this is $9/32768$. The targeted sequence has $1024/9$ times the excess. This is a ratio of ideal moment contrasts. Turning it into a sample-size or cost comparison would require a measurement noise model.

## 6. What the observer has learned

* The sharp count concerns **depth** for this control menu and this readout. A single interval with an arbitrary time-dependent Hamiltonian could contain many such steps. Auxiliary controls or direct tomography change the question.
* The finite menu can require many distinct histories. The depth alone gives no trial count or precision guarantee. The ensemble may have very small population on essential states. Small weighted residuals need not bound worst-case errors without a lower bound on those populations. Even in the explicit counterexample $\delta$ can be arbitrarily small. To infer population moments from data one also needs uncertainty estimates and control of tails and calibration.
* Anything orthogonal to the cyclic space is invisible to this experiment. Another system or a new interaction could make it visible. Incomplete reporting, postselection or changing the preparation with the final setting can invalidate the test.
* This result neither derives the affine generator from boundedness nor proves the interaction and stability assumptions of R155. It supplies a way to distinguish two generators without starting with an inventory of their modes. The next physical question is how to implement and certify the setting changes with the same material apparatus whose laws are being inferred.

The [verification guide](Checks.md) distinguishes the written proof from the formal pieces.
