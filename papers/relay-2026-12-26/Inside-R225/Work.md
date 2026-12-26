# Can finite available work supply the sign rule?

[Guide](README.md) · [The four signs](Signs.md) · [Failures](Tests.md) · [Interaction calculation](SelfTest.md)

This is an operational route to the mathematical theorem. It separates three questions. Can a weak disturbance release a directed quantity? Can many copies repeat the release inside the same physical budget? Which directions are allowed as clocks for that budget?

## 1 · Keep the displacement and transfer ledgers together

Take translations $U(x)=e^{iP(x)}$ of a stationary system with invariant unit vector $\Omega$. The commuting generators are linear in displacement, $P(x)=P_\alpha x^\alpha$. There is no imposed sign for them. In an invariant mixed state the corresponding generators in the stationary representation can measure **changes** of conserved quantities, with the initial reference subtracted. An identification with physical work requires the generator of the actual displacement protocol.

Use one centered Hermitian observable $A$ with translates $`A(y)=U(y)AU(y)^*`$, allowing fields smeared by real smooth compact tests $f$ on translation space. Assume a positive tempered measure $\mu$ with

```math
 \langle A(f)\Omega,\,P(x) A(f)\Omega\rangle
       =\int p(x)|\widehat f(p)|^2\,d\mu(p).
```

This is the spectral theorem for the translated excitation vectors, using the same convention as the two-point function $W(y)=\int e^{ip(y)}d\mu(p)$. We use $`F=W-W(-\,\cdot\,)`$, the expectation of the commutator up to the choice of ordering. Write $\nu=\mu-\mu^-$ where the superscript reflects frequencies. Thus $\widehat F=\nu$ is a real odd signed measure. The response is **not** the full unperturbed correlation. Frequencies present equally in both orders cancel.

The system admits small cyclic drives of both signs. In norm and in the form norm for $|P(x)|$ their final vectors have the expansion

$$
 \Psi_\lambda=\Omega+i\lambda A(f)\Omega+o(\lambda).
$$

The term linear in $\lambda$ is also the first Dyson term of a switched source with the indicated smearing, whenever that expansion is valid. We assume this controllability and regularity. The simple unitary $\exp(i\lambda A(f))$ suffices on domains where its form expansion holds. An extended drive need not be realizable by a single bounded laboratory. Include external controls consistently when interpreting the work.

Since $P(x)\Omega=0$ and $f$ is real, the change divided by $\lambda^2$ tends to

```math
 Q_x(f)=\int p(x)|\widehat f(p)|^2\,d\mu(p)
       =\tfrac12\int p(x)|\widehat f(p)|^2\,d\nu(p).
 \tag{1}
```

This is an exact weak-drive coefficient. No transition rate approximation, sharp frequency or infinite-duration detector has been used.

## 2 · Which finite budget suffices?

Let $`X=\mathrm{supp}\,F`$. For each tested displacement direction $x$, allow one choice of sign $\sigma_x=\pm1$ independent of the drive. Require a lower bound $-C_x$ on the total change in $\sigma_x P(x)$ for every allowed protocol starting in the reference state. The constant can depend on the direction. Assume one of the following.

* The state is passive for that oriented reading for single drives, in which case take $C_x=0$.
* Any given allowed drive can be repeated on arbitrarily many separated regions of this **same budget**, with total expectation change equal to $N$ times the single change plus $o(N)$ for that fixed drive.

Only in the second case is the repetition premise needed. A finite negative single change would, upon repetition, violate the bound. It follows in either case that $\sigma_x Q_x(f)\ge0$ for every allowed $f$. There is no need to exchange the weak-drive and large-copy limits. Choose a small fixed amplitude first.

One sufficient condition for exact addition is to have separated implementing unitaries $V_i$ for which each $`V_i^*[P(x),V_i]`$ commutes with the other $V_j$ and all products are defined on the relevant domain. Expand the commutator of the product by the Leibniz rule. After conjugation by the product, the terms reduce to $`V_i^*[P(x),V_i]`$. Translation invariance gives identical expectations for translated copies. An approximately commuting construction works if the total remainder is sublinear. This is a concrete resource assumption. A finite battery supplied anew with every copy instead allows the lower bound to grow linearly and gives no conclusion.

## 3 · Reading the sign from actual drives

First allow all compact smooth real $f$. The even distribution $\sigma_x p(x)\nu$ is nonnegative on $|\widehat f|^2$. Thus it is a positive measure. Indeed approximate a real Schwartz test in position by compact real tests. In frequency choose a pair of smooth conjugate-reflected bumps about any nonzero point and its negative, with disjoint supports. The two contributions to (1) agree by evenness. Squared bumps detect every negative part of a signed measure by regularity and smooth approximation. Equivalently the same argument with a local positive square root regularized by a small constant gives positivity on every nonnegative compact test off zero. At zero the factor $p(x)$ vanishes.

Write $`s(p)=d\nu/d|\nu|\in\{-1,1\}`$ almost everywhere. For every fixed tested $x$ we have $\sigma_x s(p)p(x)\ge0$ almost everywhere. For any **two** such $x,z$ multiply to eliminate $s(p)$ and extend by continuity to the whole closed support $`Y=\mathrm{supp}\,\nu`$. This gives

$$
 \sigma_x\sigma_z p(x)p(z)\ge0\quad (p\in Y).
$$

Repeating for $q\in Y$ eliminates the two unknown orientations and yields the rectangle condition. No choice on an uncountable family of null sets is needed.

## 4 · A single pulse shape suffices

The space of controls can be reduced. Take a single real smooth compact pulse $h$ with $\widehat h$ nowhere zero and allow **finite real superpositions of translations** of it, with dense translation labels. Such an $h$ exists inside any chosen neighbourhood of the origin. Start with a real smooth bump $\rho$ of integral one supported in a sufficiently small ball, and write $\rho_j(y)=2^{nj}\rho(2^j y)$. Sum the convolutions $`\rho_j*\rho_j^-`$ with weights $2^{-j^2}$ for $j\ge1$. All derivatives converge uniformly, all supports fit in the neighbourhood and the transform is a positive sum of $|\widehat\rho(2^{-j}p)|^2$ with the indicated weights. At each finite $p$ those squared factors approach one.

For a fixed direction test the finite even signed measure

```math
 d\eta_x=\tfrac12 \sigma_x p(x)|\widehat h(p)|^2\,d\nu(p).
```

The drives require nonnegativity against squared moduli of all finite real sums of the characters $e^{ip(y)}$. The quadratic matrices are real symmetric by evenness. Thus real coefficient tests imply the complex ones. Dense labels suffice by continuity. The complex span of the characters is dense in $L^2(|\eta_x|)$ since an orthogonal element would define a finite measure with identically zero Fourier transform. Approximation of the indicator of the negative part proves $\eta_x\ge0$. The strictly positive multiplier can be removed locally, giving section 3 again.

**Finite falsifier.** If one orientation fails, a finite list of translated pulses and a real negative eigenvector of its work matrix witness failure at quadratic order. If both orientations fail, two finite lists can be combined into a single matrix with a positive and a negative eigenvalue. Singular or extremely weak spectral contributions can require large lists or high precision. There is no universal bound here. A compact pulse can strongly attenuate high frequencies, even when it has no spectral zeros.

## 5 · Where the physics enters

Require that every direction in $X$ be approximable up to nonzero scaling by the tested reference directions. The rectangle inequality is homogeneous in each row and column by a square and closed under limits. With both supports spanning, [Signs](Signs.md) therefore forces the Lorentz cone. A more general sufficient condition is that one oriented closed convex cone generated by the tested motions contain an orientation of every response displacement, with a common sign convention on the work measures throughout that cone.

The price can now be stated in plain language. A device must be able to use, or approach, the directions along which the system can actually respond as references for an energy balance. It must also be able to combine a sufficient set of weak pulses. **A stationary system, a finite memory and a lower bound on ordinary laboratory energy do not imply these conditions.** Maintaining motion can itself be a source of energy. Assigning the kinetic cost to an unobserved driver would invalidate a closed work ledger. A medium can support fronts far faster than its material laboratories. A vacuum with the stipulated passivity is one application. A warm device operating in a preferred frame is another question.

This route goes from a work restriction to signs. Signs alone cannot prove that a real generator is bounded below on arbitrary states or that the controls exist. Even a completely silent commutator passes every pulse sign test, which is why spanning and nontrivial response remain necessary.

## 6 · One pulse can orient an entire record

With the same $h$, define the real linear functional $b(x)=Q_x(h)$. A pair of copies of $h$ at separation $y$ has work matrix

```math
 \begin{pmatrix} b(x)&c_y(x)\\c_y(x)&b(x)\end{pmatrix},
 \qquad c_y(x)=\tfrac12\int \cos(p(y))p(x)|\widehat h(p)|^2\,d\nu(p).
```

If $Y$ spans, then at any nonzero $x$ with $b(x)=0$ the matrix is **indefinite for some separation $y$**. Indeed if every $c_y(x)$ vanished the finite even signed measure in this formula would have zero Fourier transform. Its strictly positive pulse multiplier and spanning support would force $x=0$. Hence two copies with coefficients $(1,1)$ and $(1,-1)$ give opposite signs for a suitable $y$. This uses only two-pulse control. By continuity it holds in a whole neighbourhood of $x$ for a fixed successful $y$.

It follows that even two-pulse semidefiniteness, at all attainable directions approaching the response, supplies a time orientation. The single pulse reading $b$ has a strict sign on every nonzero response displacement. On the closed set of unit directions in the closure of their positive scalings, $|b|$ has a positive minimum by compactness and the same two-pulse test. Thus in the time convention selected by $b$ the response has a finite propagation bound. **The cone shape** still uses the full sign argument or other inputs. Two pulses alone need not test all spectral signs.

For a phase-order violation there is a related finite check whenever $b(x)$ happens to vanish. It is worked out for the alternative product geometry in [Tests](Tests.md).

## 7 · A data test that needs no independent energy meter

Let $F_h(y)$ be the commutator response between two copies of the translated pulse, using the sign convention of section 1. It has spectrum $|\widehat h|^2\nu$. Differentiating the ordinary smooth function gives

$$
 c_y(x)=\frac{1}{2i}\partial_x F_h(y).
$$

Indeed the frequency measure $p(x)|\widehat h|^2\nu$ is even. For real drive coefficients $a_j$ at source positions $y_j$, the measured quadratic value is $\sum_{j,k}a_j a_k c_{y_j-y_k}(x)$. Thus the sign test of section 4 can be run using derivatives of the **same response**, in translation coordinates, without independently reading the final momentum. The equivalence to physical work still uses the drive assumptions. Tests of where the original response has support must account for the pulse extent.

For a finite check approximate each derivative entry by

$$
 \frac{F_h(y+\Delta x)-F_h(y-\Delta x)}{4i\Delta}.
$$

If each complex response error has magnitude at most $\eta$ and the third directional derivative on the segment is bounded by $B$, the entry error is at most $`e_*=\eta/(2\Delta)+B\Delta^2/12`$ by the centered Taylor estimate. The third absolute frequency moment $\int|p(x)|^3|\widehat h|^2 d|\nu|$ is a sufficient $B$. Use the real symmetric part of the estimated matrix. Then any computed quadratic value differs from the true value by at most $`e_*(\sum|a_j|)^2`$. Two certified values of opposite signs on the same direction rule out semidefiniteness regardless of the clock orientation. For the ideal example of [Tests](Tests.md) the two eigenvalues have magnitudes above 0.0579. With exact predicted central values, entry error below 0.0289 would preserve the opposite signs. This is a tolerance on a model, not an assertion of attainable accuracy.

The [numerical replay](signs.py) uses $\Delta=0.05$, $\eta=0.001$ and $B=2(6a)^3\exp(27s^2/8)$ in the example. The bound follows by applying convexity of the cube to a weighted average of the four positive frequencies with absolute weights summing to $6a$, and including both reflected measures. The two simulated response values give 0.0740296 for the off-diagonal entry with a calculated error allowance of 0.01327. The annular spectral selection argument is not required for this two-pulse falsifier.
