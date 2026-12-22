[All studies](../../../ORDER.md) · [Original source](../../../collection/Rescue-Window/Commands/Filters.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# From a delayed answer to a hyperbolic triangle

**Research derivation · 21 December 2026**  
[Evidence guide](README.md) · [Storage theorem](History.md) · [Matched reversal](Undo.md) · [Laboratory comparison](Ion.md) · [Calculated values](../../../collection/Rescue-Window/Commands/geometry-results.txt)

## 1 · A small starting point with a strong requirement

Read the mean $z$ of a binary answer coded as $+1$ and $-1$. It spans the whole interval. An observer can prepare mixtures and apply either of two operations to the same underlying type of system. No state dimension or geometry is specified yet. Repeated answers can be obtained from independently prepared trials.

* The first readout after one operation is the same for either choice at every initial state. Call this second signal $u$.
* After two operations the answer depends on the initial mean $z$ and on the first choice alone. Either choice can transmit the entire range including its endpoints.
* The two choices differ on at least one preparation. The same tests and rules apply after any history.

An observable defined on the whole interval that respects mixtures must be affine. To see this, mix the two endpoint preparations to reproduce any given $z$. Sufficiency equates their two-step answer with the original answer. To reach both extremes the affine map must permute the endpoints. Two distinct maps must therefore be $z$ and $-z$. Label the commands $R$ and $P$ accordingly.

$$R:(u,z)\mapsto(z,u),\qquad P:(u,z)\mapsto(-z,u).$$

[Delayed.lean](../../../collection/Rescue-Window/Commands/Delayed.lean) proves this selection. No quadratic vector field is assumed. The cost is exact two-step sufficiency with lossless full contrast for every reachable input. It is a restrictive causal architecture. For a one-bit classical memory alone, the present mean determines the whole distribution and hence the delayed mean. It cannot support a nontrivial quarter rotation of the two coordinates. Two classical bits with swaps and sign changes do support it. Thus timing alone cannot select quantum mechanics.

## 2 · The clock chooses the forecast

Choose $R$ independently with probability $(1+f)/2$, $P$ otherwise, $|f|\le1$. The next mean pair is $(fz,u)$. Let events arrive at a common Poisson rate $M>0$. In time $dt$ the no-event and one-event weights are $1-Mdt+O(dt^2)$ and $Mdt+O(dt^2)$. Two or more events contribute $O(dt^2)$ to bounded means. Hence

$$\dot u=M(fz-u),\quad\dot z=M(u-z),\quad x=u/z,\quad\dot x=M(f-x^2).$$

These are ratios of ensemble means. Independent randomized control physically defines the knob. The projective flow does not require guessing an affine dependence on a laboratory dial. One must still verify the two operations, independence, common timing and that $z$ remains measurable. The Lean clock premise is the mean generator just derived. It gives the project's [uniform rapidity and three-rate result](../OneRecord.md) on the stated branches. When $f=1$, equal and opposite input changes along a single axis add in $`\mathrm{artanh}\,x`$. An additive line has no sectional curvature.

**A failure worth preserving.** Allow at most one event per regular tick, with probability $b$, and otherwise wait with probability $\alpha=1-b$. A pulse $f=-1$ has each step proportional to a rotation by $\theta=\arctan(b/\alpha)$ in magnitude. At $f=1$ and $\alpha>b$ the return rate in tick units is $\lambda=\log[(\alpha+b)/(\alpha-b)]$. From equal positive signals the first nonpositive signed return projection occurs at $\lceil\pi/(2\theta)\rceil$. With $\alpha=0.51$, $b=0.49$ this is tick 3. The product with the rate is 11.736, above $2\pi$. Even phase interpolation gives a product above $2\pi$. This experiment has a different clock from the continuous theorem. It is a direct test of why the clock premise matters.

## 3 · The question that selects a geometry

Now assume the project's finite complex matrix room, faithful trace and two sharp binary observables $A,B$, self-adjoint with $A^2=B^2=I$. Use the normalized trace $\tau$. A concrete realization takes $u=\mathrm{Tr}(\rho X)$ and $z=\mathrm{Tr}(\rho Z)$. The two commands are conjugations by the respective matrices

```math
\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad
\frac1{\sqrt2}\begin{pmatrix}1&1\\-1&1\end{pmatrix}.
```

[Questions.lean](../../../collection/Rescue-Window/Commands/Questions.lean) verifies the transformations in the same room as the previous [trace construction](../../../collection/Rescue-Window/SharedRecord.lean). The resulting continuous dynamics has a different common damping from the earlier swap-plus-rotation realization. Common damping cancels in the ratio.

Start from the normalized identity and record the correlation of two sharp $B$ answers with an intervening sharp $A$ measurement whose answer is ignored. A Lüders instrument gives $\mathcal D_A(B)=(B+ABA)/2$. Write $C=(AB+BA)/2$. Then

$$m=\tau[B\mathcal D_A(B)]=\tau(C^2),\qquad
m=0\ \Longleftrightarrow\ AB+BA=0.$$

Expanding the square and cycling the trace gives the identity. Faithfulness gives the equivalence. It holds in any finite complex matrix dimension. A mere classical reset could erase the answer too. The sharp Lüders implementation and the trace preparation must be independently justified. The correlation is a condition on that experiment, with no inference from arbitrary disturbance.

For $m=0$ a third question $Y=iAB$ is Hermitian, squares to one and anticommutes with both. It is available if the complex algebra permits that measurement. For real coefficients the square of $V=xA+yY+zB$ is $(x^2+y^2+z^2)I$. Each question is traceless by conjugation with one that anticommutes with it. In a binary room the project's already defined comparison therefore satisfies

$$\mathrm{both}(tI+V,tI+V)=-t^2+x^2+y^2+z^2.$$

[FilterGeometry.lean](../../../collection/Rescue-Window/Commands/FilterGeometry.lean) checks this for any such triple, independent of an axis choice. The cross terms vanish by the erasure condition. The sum of three squares now has a reason. Positivity requires $t\ge\sqrt{x^2+y^2+z^2}$ because the two eigenvalues are $t\pm\sqrt{x^2+y^2+z^2}$. Higher-dimensional rooms can contain several identical copies of this algebra or additional accessible degrees of freedom. A physical spacetime, rods, universal light speed and an Einstein equation do not follow from the algebra alone.

## 4 · Which ruler?

Consider full-rank states $\rho,\sigma$. Ask how widely the likelihood ratio $\mathrm{Tr}(E\rho)/\mathrm{Tr}(E\sigma)$ can vary across all nonzero available effects $0\le E\le I$. Use half the logarithm of maximum over minimum as the distance. This choice is operational and explicitly restricts what is being compared. Its extrema are the two generalized eigenvalues, because any effect is a weighted sum of rank-one effects and their quotients are Rayleigh quotients. This is half the conventional Hilbert projective metric. See [Reeb, Kastoryano and Wolf](https://arxiv.org/abs/1102.5170).

In a two-level room with Bloch vectors $r,s$, the determinant equation $\det(\rho-\lambda\sigma)=0$ is proportional to

$$(1-|s|^2)\lambda^2-2(1-r\cdot s)\lambda+1-|r|^2=0.$$

The ratio of its roots gives

$$\cosh d_H(r,s)=\frac{1-r\cdot s}{\sqrt{(1-|r|^2)(1-|s|^2)}}.$$

The normalized lift $(1,r)/\sqrt{1-|r|^2}$ lies on the future unit hyperboloid. This is the Klein ball with curvature $-1$ in these units. A reversible filter $\rho\mapsto K\rho K^\dagger/\mathrm{Tr}(K\rho K^\dagger)$ for invertible $K$ preserves this distance because the induced map on effect rays is bijective and both extrema acquire the same multiplier. Its inverse can require another probabilistic operation. Trace distance, fidelity, Bures distance and the actual success rate answer other questions. The same state set supports other geometries.

## 5 · A prediction fixed by a separate observation

Assume balanced $A,B$ with $\tau(AB)=0$. These conditions hold for the exact two unitary commands in section 3. More generally measure them first. Apply a positive square-root filter for the effect $(I+uA)/2$, then one for $(I+vB)/2$, retaining only the two specified outcomes. Use fresh copies to read either final observable. With $m$ measured in the sharp experiment,

$$p_{++}=\tfrac14,\quad
\langle B\rangle=v,\quad
\langle A\rangle=u\left[\sqrt{1-v^2}+(1-\sqrt{1-v^2})m\right].$$

Reverse the order and interchange the roles. For the proof write the second positive filter up to scale as $I+jB$ with $v=2j/(1+j^2)$ and $|j|\le1$. Expand both traces and use $2m=1+\tau(ABAB)$. The general numerator and denominator identities are machine checked. Matrix calculations in [geometry_check.py](../../../collection/Rescue-Window/Commands/geometry_check.py) include reducible examples with nonzero $m$.

A useful comparison cancels transmission and contrasts. In the following formula the subscript lists the order of the filters. With nonzero strengths of magnitude below one,

$$\frac{\langle A\rangle_{BA}-\langle A\rangle_{AB}}{u(1-\sqrt{1-v^2})}
=\frac{\langle B\rangle_{AB}-\langle B\rangle_{BA}}{v(1-\sqrt{1-u^2})}
=1-m.$$

This is stronger than merely seeing order dependence. The right-hand side comes from an independent sharp readout. The test fails for the specified physical implementation if either difference excludes that number after jointly accounting for calibration, background, selection and readout uncertainty. Keep all attempts in the success denominator, and test the single-filter strengths, the balanced mixed input, and both orders separately. Variable extra unitaries or a different instrument for the same effect can invalidate the calculation.

For $m=0$, $u=0.6$, $v=0.8$ the final pairs $(A,B)$ are $(0.36,0.8)$ and $(0.6,0.64)$. Both have $\cosh d_H(0,r)=25/12$ since $1-|r|^2=(1-u^2)(1-v^2)$. The hyperbolic right-triangle law is now an equality among measurable contrasts. A commuting balanced pair has $m=1$ and gives $(0.6,0.8)$ in both orders.

If the two boosts are closed by the inverse net boost, the remaining rotation has magnitude $2\arctan(\tanh(\mathrm{artanh}(u)/2)\tanh(\mathrm{artanh}(v)/2))=18.92464^\circ$ here. One way to calculate it is to multiply the two real positive filter matrices, then remove the symmetric positive part by polar decomposition. The antisymmetric coefficient divided by half the trace is the product of the two half-angle tangents. The spinor angle doubles on the Bloch plane. This is a rotation of a transported frame. The angular separation between the two final points is a different number. See [composition of polarizers](https://doi.org/10.1103/PhysRevA.78.033810).

The two-filter values and rotation are forecasts for a controlled setup. They are also ordinary quantum or polarization-optics predictions. The distinctive question the framework contributes is which earlier observations can determine them and where the inference loses validity.
