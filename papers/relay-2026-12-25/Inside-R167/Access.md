# Can an observer count the additive conservation laws?

**R167 · Identifying the parts, testing equilibrium and measuring the gap**

[Overview](README.md) · [Checks](Checks.md) · [Replay](access.py) · [Results](access.txt)

An observer sees the same local populations before and after a collision. Could several different conserved quantities account for the equilibrium? The answer depends on which changes of the parts the instrument can actually test.

**Two exchange comparisons measure one signed entry of the motion of a local observable.** Repeating this on a complete set of local directions gives a positive matrix. Its nullity counts all independent additive conserved quantities, with the scalar removed. Its second eigenvalue measures how much the best competing direction must move if there is one conserved line.

We give tests of completeness that use no supplied site names, matrix axes or local dimensions. They need a family of suitable reversible probes and an independent count of the reachable dimension, both specified below. The procedure can return an inconclusive answer. The two worked examples identify a pair of two-level factors and a two-level factor paired with a three-level factor.

## 1. The experiment and what it costs

Use a finite quantum realization. Each trial starts with independent copies of the same unknown density matrix $\omega$. The observer has repeatable unitary **probes** $B_a$, a separate list of repeatable unitary **collisions** $U_e$, the ability to compose the stated words on either of two registers, and the whole-register swap with Lüders update. A collision may act on the entire register. Its inverse need never be physically implemented. The probes are used for measurement and preparation. They need not conserve the quantity sought.

As in the accompanying R166 studies *Source* and *Bright*, assume the same frame for comparisons. The arms can be held or matched so that the specified relative words are realized. In particular, inserting a probe before a collision on one arm and after it on the other must implement the stated products. Unknown relative motion or a probe that resets the system changes the problem.

Here are the R166 operations used in this paper.

* **Count the reachable space.** For a state $\sigma$, a signed swap of two inputs $A,B$ followed by discarding the second gives the virtual input $(AB+BA)/2$ on the first. This follows by expanding the two Lüders projectors $(I\pm S)/2$ of swap $S$ and subtracting the two unnormalized branches. The expectation of the product of signs in a chain of $k-1$ such readings on identical inputs is $`\mathrm{Tr}\,\sigma^k`$. Newton's identities give the elementary symmetric functions of the eigenvalues. Their first zero occurs at order rank plus one. Starting with $\omega$, repeatedly mix the current input uniformly with its images under each probe and collision. The support grows by adjoining those images. The first unchanged rank gives the smallest common invariant space containing the source. Work on that space of dimension $D$. An entirely unreachable summand is undetectable.
* **Make a uniform comparison.** On the plateau state $\sigma$ the nonzero spectrum is known from the power sums. The polynomial $1-\prod_{\lambda>0}(1-x/\lambda)$ vanishes at zero and equals one at every occupied eigenvalue. Evaluated on $\sigma$ and divided by $D$ it gives $I/D$ on the reachable space. Its powers are implemented by signed combinations of the chains. Such a virtual input is a calculation on outcomes. The individual trials remain ordinary physical states.
* **Compare paths.** Given inputs $A,B$ of trace one, read swap, perform $V,W$ on the two arms and read swap again. The mean product of signs is

$$
f_{A,B}(R)=\mathrm{Re}\left[\mathrm{Tr}(AR)\overline{\mathrm{Tr}(BR)}\right],
\qquad R=V^\dagger W.
$$

This follows by applying the signed Lüders map $(SM+MS)/2$ before the two paths and using $S(V\otimes W)S=W\otimes V$. With virtual uniform inputs on both arms the reading is $p(R)=|\tau(R)|^2$, where $\tau=\mathrm{Tr}/D$. These are the only uniform readings needed. Keep the original source for Section 5.

Rank, faithfulness and exact identities in the first part are ideal statements. The finite-error gap test in Section 7 has separate assumptions.

## 2. Recovering a signed correlation from two phase-free returns

For each candidate probe require

$$
p(B_a^4)=1,\qquad p(B_a^2)<1,\qquad 2p(B_a)=1+p(B_a^2).
$$

Then $B_a$ equals $(I+iX_a)/\sqrt2$ up to a phase, with $X_a$ a nonscalar Hermitian involution. Indeed the first test makes the fourth power scalar. Eigenvalue phases therefore differ by multiples of $\pi/2$. On these differences $1+\cos(2\delta)-2\cos\delta$ is four for antipodes and zero otherwise. The last test excludes every antipodal pair because the squared normalized trace weights every ordered pair positively. The strict inequality leaves exactly two adjacent phases. Their midpoint fixes the common phase in this representation. The two eigenspaces can have unequal dimensions. Also $B_a^3$ implements $B_a^\dagger$ up to a phase.

Write $\mu_a=\tau(X_a)$, $A_a=X_a-\mu_a I$. For a collision $U$, compare the path $B_a U$ first with $U B_b$ and then with $U B_b^3$. Form the difference of uniform readings

$$
\boxed{
T_{ab}(U)=p(U^\dagger B_a^\dagger U B_b)
         -p(U^\dagger B_a^\dagger U B_b^3)
         =\tau(A_a U A_b U^\dagger).
}
\tag{1}
$$

To see the sign, put $c=\tau(X_a U X_b U^\dagger)$, which is real. The two squared magnitudes are

$$
\frac{(1+c)^2+(\mu_b-\mu_a)^2}{4},\qquad
\frac{(1-c)^2+(\mu_b+\mu_a)^2}{4}.
$$

Subtracting gives $c-\mu_a\mu_b$. The unknown offsets cancel exactly as required for the centred correlation. Interchanging the inverse probe for its cube affects only a phase. Taking $U=I$ reads the Gram matrix $G$ of the $A_a$. Neither $\mu_a$ nor a choice of matrix basis needs to be measured separately.

## 3. Which parts and which local directions?

An additive observable is a sum of Hermitian terms each acting on just one factor, modulo its global scalar. We first need a tensor division and a test that the measured directions span **all** its additive observables. If the division and a complete set are supplied, go directly to Section 4. Otherwise use the following sufficient certificate.

### Separate the probe algebras

Join labels $a,b$ when comparing $B_a B_b$ with $B_b B_a$ gives a return below one. A return of one means that these products agree up to phase. Conjugating one midpoint by the other then rotates its two adjacent eigenvalues into the same set. Their only rotational stabilizer is one. Thus the probes in different graph components commute exactly.

Next test that the joint commutant of all the probes consists only of scalars. One way uses a random walk on **probes alone**. For $l$ probes write $\mathcal C_V(H)=VHV^\dagger$ and set

$$
\mathcal Q=\tfrac12\mathrm{id}+
\frac1{4l}\sum_a(\mathcal C_{B_a}+\mathcal C_{B_a^\dagger}).
$$

This is a positive self-adjoint contraction on the matrix space. Its fixed space is the commutant, since the quadratic form of $\mathrm{id}-\mathcal Q$ is a positive sum of squared displacements. For a random word $W_k$ of $k$ independent steps with these probabilities,

```math
\mathrm{Tr}_{\rm op}\mathcal Q^k=D^2\mathbb E\,p(W_k)
```

because conjugation by a unitary has operator-space trace $`|\mathrm{Tr}\,W_k|^2`$. A value strictly below two certifies the scalar commutant. If the commutant is scalar this test eventually passes by convergence of the other eigenvalues to zero under powers. An exact alternative uses the first $D^2$ power sums and Newton's identities to count the multiplicity of one.

For each graph component take the unital matrix algebra generated by its probes and adjoints. These algebras commute across components. The centre of any one commutes with all probes, hence is scalar. A finite-dimensional unital matrix star algebra with scalar centre acts as one full matrix algebra with multiplicity. To see this, split the identity into minimal projections in the algebra. Each diagonal corner is scalar by spectral decomposition. A nonzero off-diagonal corner provides a partial isometry between its two projections by scaling a nonzero element. The equivalence classes of connected projections give central sums, so there is only one class. Choosing isometries from one projection to all others gives matrix units. Each corner is their scalar span by the diagonal statement. Split off the first full matrix factor. All other components act on its multiplicity space. Repeat. A leftover common multiplicity would commute with all probes, so it has dimension one. The resulting factors have sizes $d_c$ with $\prod_c d_c=D$. The argument uses the tensor structure selected by the available operations. See [Zanardi, Lidar and Lloyd](https://arxiv.org/abs/quant-ph/0308043) for the algebraic background.

### Test the span rather than assume it

In component $c$ let $r_c$ be the Gram rank of its centred probes. We have $r_c\le d_c^2-1$. Therefore

$$
\boxed{\prod_c(1+r_c)=D^2}
\tag{2}
$$

forces equality on every component. This determines every local dimension and certifies the required completeness.

If the ranks are too small, conjugate probes by other probes of the same component. Each resulting word is another midpoint. Retain a linearly independent list by the measured Gram matrix and apply each original conjugation to every retained direction. If nothing new is added, the span is invariant under these conjugations and their inverses. Further words of this form cannot help. If (2) still fails, completeness has not been established. Two perpendicular midpoint axes of a qubit need one such conjugation to supply the third.

The test identifies factors relative to the chosen probes. Grouping several factors into a larger part changes the space of additive observables and can change the number of conserved directions.

## 4. Counting and separating the conserved directions

Choose an independent list of $r=\sum_c r_c$ centred probes certified above. Let $w_e>0$ sum to one. For each collision measure (1), then form

$$
M=\sum_e w_e(2G-T(U_e)-T(U_e)^{\mathsf T}).
$$

For $A(x)=\sum_a x_a A_a$ and real coefficients $x$, expansion gives

```math
x^{\mathsf T}Gx=\|A(x)\|_2^2,\qquad
x^{\mathsf T}Mx=\sum_e w_e\|U_e A(x)U_e^\dagger-A(x)\|_2^2,\qquad
\|H\|_2^2=\tau(H^\dagger H).
\tag{3}
```

The second formula includes any motion **out of** the additive subspace, since unitarity fixes the norm of the full output. It is unnecessary to observe each many-body output coefficient.

Order the generalized eigenvalues of $(M,G)$ increasingly, equivalently diagonalize $G^{-1/2}MG^{-1/2}$. They lie in $[0,4]$. Their zero count equals the dimension of the space of traceless additive observables commuting with every collision. If $r\ge2$ there is precisely one conserved line when $\lambda_1=0<\lambda_2$. Given an independent proof of one nonzero conserved quantity, it suffices to bound $\lambda_2$ away from zero. Every unit observable orthogonal to the line then has root mean squared displacement at least $\sqrt{\lambda_2}$. The minimizing coefficient vector gives the line in the probe coordinates.

The question here concerns specified finite operations. If the operations are samples of a flow $e^{-itK}$, a single time may alias energy gaps. For example $e^{-i\pi Z}=-I$ fixes every axis although $Z$ does not. Two nonzero times of irrational ratio for each generator give the continuous commutant in the exact model, since integer combinations are dense and commutation extends by continuity.

Conservation-law discovery by singular values and related tests of near conservation are established methods. [Zhan et al.](https://arxiv.org/abs/2309.00774) use local observable data and classical shadows. [Cedillo Vayson de Pradenne, Cotler and Huang](https://arxiv.org/abs/2606.05690) study gaps for Hamiltonian learning at long times. The question here is how to obtain the required inner products and certify the local space using the exchange experiment itself.

## 5. Can the equilibrium premises be checked internally?

All statements here refer to the same reachable space and the same division identified in Section 3. The original, unbalanced source now matters.

### Unchanged individual states

For two density matrices $\rho,\sigma$ and $x_\rho=\mathrm{Tr}(\rho X_a)$, the signed reading of one midpoint is $f_{\rho,\sigma}(B_a)=(1+x_\rho x_\sigma)/2$. Hence

$$
2\big(f_{\rho,\rho}(B_a)+f_{\sigma,\sigma}(B_a)-2f_{\rho,\sigma}(B_a)\big)
=\big[\mathrm{Tr}((\rho-\sigma)X_a)\big]^2.
$$

Use $\rho=\omega$ and $\sigma=U_e\omega U_e^\dagger$, preparing the latter before the two exchange readings. All these numbers vanish exactly when each individual density matrix is unchanged, because the measured directions span the local traceless Hermitian spaces. This tests coherences as well as diagonal populations.

### Is the original source a product?

For each factor $c$, randomize with probe words on the **other** components. The target map is the orthogonal projection $\mathcal E_c$ onto operators acting on $c$ alone, so

$$
\mathcal E_c(\omega)=\omega_c\otimes I_{\ne c}/(D/d_c).
$$

A proposed finite mixture $\mathcal T=\sum_i v_i\mathcal C_{W_i}$, with probabilities summing to one, fixes every operator on $c$. It is exactly the target if and only if

$$
D^2\sum_{i,j} v_i v_j p(W_i^\dagger W_j)=d_c^2 .
\tag{4}
$$

The left side is $`\mathrm{Tr}_{\rm op}(\mathcal T^\dagger\mathcal T)`$. Its contribution from an orthonormal basis of the fixed local space is already $d_c^2$. Equality forces every remaining column to vanish. With all components randomized, the analogous target is one and the output is $I/D$. This gives a way to replace virtual balancing with ordinary sampling after calibration.

There is also an exact signed construction if a convenient mixture is unavailable. Use the lazy walk of Section 3 restricted to the other components. Its fixed space is precisely the local space of $c$. From its measured power sums recover its distinct eigenvalues. The polynomial $\prod_{\lambda\ne1}(x-\lambda)/(1-\lambda)$ in that walk projects onto the fixed space. Each power is an ordinary random preparation. Mixing their expectations with the polynomial coefficients supplies $\mathcal E_c$ virtually. With no other component use the identity map.

If there are $k$ factors, the $k$ projected density matrices commute and

$$
\omega_\Pi=\bigotimes_c\omega_c
=D^{k-1}\prod_c\mathcal E_c(\omega).
$$

A retained chain of signed swaps on independent projected inputs forms the product because the Jordan product of commuting matrices is their ordinary product. An additional swap of any two virtual outputs measures their trace overlap. Thus the observer can form

$$
\mathrm{Tr}(\omega^2)+\mathrm{Tr}(\omega_\Pi^2)
-2\mathrm{Tr}(\omega\omega_\Pi)
=\mathrm{Tr}((\omega-\omega_\Pi)^2).
$$

Its vanishing certifies a product source. Multilinearity permits independent signed expansions on each input. The factor $D^{k-1}$ and the polynomial coefficients can amplify errors considerably.

### From equilibrium to a conserved line

Use the original source moments to test full rank on the reachable space and $\mathrm{Tr}(\omega^2)>1/D$ to exclude the uniform source. If the product and unchanged-marginal tests pass for each collision, the [equilibrium argument](README.md) gives $U_e\omega U_e^\dagger=\omega$. Indeed unitary motion preserves joint entropy, and the initial product already attains the maximum entropy at the stated marginals. The entropy deficit at fixed marginals is the relative entropy to their product, zero only at that product.

It follows that $Q=(-\log\omega)^\circ$ is nonzero, traceless and additive, where the circle removes the normalized trace. It commutes with every collision. A positive $\lambda_2$ now identifies its line using (3). The eigenvalues of $\omega$ also give $`\|Q\|_2`$ as the standard deviation of their negative logarithms with **uniform** weight over levels. Interpreting this direction as an energy generator still needs an energy scale and an orientation convention. For example simultaneous complex conjugation of source, probes and collisions preserves real exchange records. It sends the midpoint axes to $-\overline{X_a}$ but the logarithm to $\overline Q$. The coefficient vector of $Q$ can therefore change overall sign.

## 6. Two examples and two ways to be fooled

**Two qubits.** Start with the four midpoints of $X,Z$ on each site. Graph separation gives two components. Each has initial rank two and reaches rank three by conjugation. For equal weights choose

$$
U_1=\frac{I+iZ}{\sqrt2}\otimes\frac{I+iZ}{\sqrt2},
\qquad U_2=(I-iS)/\sqrt2 ,
$$

where $S$ here exchanges the two sites **inside a register**. Take $\omega=\mathrm{diag}(3/4,1/4)^{\otimes2}$. Both operations preserve it. The first motion alone conserves the two $Z$ axes. The second alone conserves the three sums of corresponding axes.

For $U_2$, expanding the conjugation of a one-site traceless operator gives its average with the exchanged operator, plus a commutator with $S$ orthogonal to all one-site terms. The latter assertion follows by expanding $2S=I+X\otimes X+Y\otimes Y+Z\otimes Z$. Thus $U_2$ contributes zero on symmetric combinations and squared motion two on antisymmetric combinations. The first motion contributes two to $X,Y$ and zero to $Z$. With the equal weights, the ordered spectrum is

$$
0,\quad 1,\quad 1,\quad 1,\quad 2,\quad 2.
$$

The sole conserved line is $Z_1+Z_2$. Replacing $U_2$ by $`\cos\theta\, I-i\sin\theta\, S`$ makes the second eigenvalue $2\sin^2\theta$ for $0\le\theta\le\pi/4$. A line can be unique and still have a very close competitor.

**Two unequal parts.** The second example uses the same two qubit probes and nine qutrit probes built from rank-one projectors $P$ with $X_a=2P-I$. Their two eigenspaces have unequal sizes. The graph gives ranks three and eight after conjugation. The first collision has six distinct diagonal phases. The second mixes $|0,1\rangle$ with $|1,0\rangle$ and $|0,2\rangle$ with $|1,1\rangle$. A conserved additive observable must first be diagonal. The mixing then sets the qubit gap equal to both adjacent qutrit gaps. Only the total level index survives up to scale and scalar. The product source has marginal weights proportional to $(2,1)$ and $(4,2,1)$.

**Missing directions.** On two qubits take instead the single collision consisting of a midpoint about $Z$ on the first site and one about $Y$ on the second. Measuring only the initially supplied $X,Z$ axes suggests a single conserved direction. Completing the span reveals the second one, $Y$ on site two. Equation (2) would have rejected the original list.

**Missing correlations.** The state $\mathrm{diag}(0.4,0.1,0.1,0.4)$ has two uniform marginals. The same local collision changes the joint state but leaves both marginals unchanged. Its squared unnormalized Hilbert–Schmidt distance from the product of its marginals is $0.09$. This is why the product check is separate.

## 7. How accurately must the gap be measured?

Condition on a fixed certified list and division. Suppose all return probabilities used in (1) are known simultaneously within $\eta$. Each entry of $T$ then has error at most $2\eta$. A real $r$-by-$`r`$ matrix with entries bounded by $a$ has operator norm at most $ra$ by Cauchy–Schwarz.

For a known orthonormal list $G=I$, the error in $M$ is at most $4r\eta$. Thus $\lambda_2\ge\widehat\lambda_2-4r\eta$ by the variational principle. In the two-qubit example, if $\widehat\lambda_2=1$ and $\eta=0.01$, this gives **$\lambda_2\ge0.76$**. With fresh, genuinely uniform inputs from the verified randomization, each reading averages independent signs in $[-1,1]$. For $2\cdot2\cdot6^2=144$ fixed settings and $`180\,000`$ trials per setting, the union of the two-sided Hoeffding bounds is $288e^{-9}<0.05$. This budget concerns the gap alone. It does not cover the preliminary exact architecture tests, signed virtual inputs or systematic errors.

If the Gram entries also come from (1), symmetrize $\widehat G$. The Gram error is at most $2r\eta$ and the motion error is at most $8r\eta$. Put $g=\lambda_{\min}(\widehat G)>2r\eta$. When the numerator is positive,

$$
\lambda_2\ \ge\
\frac{\widehat\lambda_2-8r\eta/g}{1+2r\eta/g}.
$$

On the $\widehat G$-orthogonal complement of a first measured eigenvector, the measured Rayleigh quotient is at least $\widehat\lambda_2$. Subtract the motion error and increase the denominator by the Gram error using $`g\|x\|^2\le x^{\mathsf T}\widehat G x`$. Taking the max-min gives the claim. A positive lower bound excludes a second exact direction. Noisy data alone need not establish even one exact direction.

For an approximate product an additional check is available. Let $Q_\Pi=(-\log\omega_\Pi)^\circ$ be nonzero, with $\omega_\Pi\ge a I$ for a supplied or certified $a>0$. Put $`b=\|\omega-\omega_\Pi\|_2`$ and $`c_e=\|U_e\omega U_e^\dagger-\omega\|_2`$, all accessible by trace overlaps with the normalization $1/D$. Then

```math
\sum_e w_e\|U_eQ_\Pi U_e^\dagger-Q_\Pi\|_2^2
\le a^{-2}\sum_e w_e(c_e+2b)^2.
```

The triangle inequality gives $c_e+2b$ for the product state. For positive matrices bounded below by $aI$, the logarithm is $1/a$-Lipschitz in this norm. Expand the two squared norms in the two eigenbases with weights given by squared overlaps and apply the scalar bound to each eigenvalue pair. By (3), dividing the displayed upper bound by $`\lambda_2\|Q_\Pi\|_2^2`$ bounds the squared sine of the angle to a first generalized eigenvector in the trace metric. The estimate can become vacuous near a zero population or a small gap.

## 8. Replay and scope

Run **python -B access.py** with NumPy and assertions enabled. The [replay](access.py) hides the frame, probe order and individual phases before computing the readings. It uses matrix formulas for the signed expectations, explicitly checks the four joint swap outcomes in the marginal tests and checks the two-step random walk against an enumeration of the words. It compares the inferred motion matrix and conserved line with the actual generators only for validation. The [results](access.txt) include 32 perturbed Gram and motion estimates. These are synthetic checks of a written proof.

The result concerns additive quantities on the certified factors. Other conserved operators, unobserved sectors and different physical divisions can coexist. The argument supplies an experimental meaning for a one-dimensional conservation space under the stated operations. It does not derive those operations or a universal choice of dynamics.
