# Counting the recording matter from its effect on the waves

**Daniel John Murray · The Bounded Observer · R228 · Conditional inverse and numerical test**

[Guide](README.md) · [Weak integral experiment](count.py) · [Output](count.txt) · [Lean](Record.lean) · [One-line result](OneLine.md)

A measurement medium has two roles in this system. Its particles change the mass term felt by the waves. Their interaction also fixes the relation between wave intensity and clock rate. In Einstein gravity, the directional response to the waves supplies a third measurement. These effects let us eliminate the unknown interaction strength.

## 1 · A local identity with no symmetry requirement

Use four dimensions, signature $+---$, positive constant $\lambda$, common bare scalar mass square $\mu^2$ and conserved material current $nU$. Assume the prepared fluid, pressure, canonical waves and reciprocal coupling in [Gravity §1](Gravity.md), now allowing spatial variation. Require

$$
 (\Box_g+\mu^2+\lambda n)\Phi_i=0,\quad U(t)=\lambda\Phi_0^2,\quad
 G_{ab}+\Lambda g_{ab}=\kappa T_{ab}.
$$

Suppose the smooth metric is known up to a single positive scale $`g=L_*^2\bar g`$ in comoving coordinates $(t,y)$ with fixed material labels, and the ratios $r_i=\Phi_i/\Phi_0$ are available. This is a premise about the information supplied. In the previous inverse the common field potential cancels from the ratio equations by subtraction. In the homogeneous example [Gravity §3](Gravity.md) derives this reconstruction. Work on a node-free patch. Define

```math
 \psi_i=r_i\,\bar g_{tt}^{-1/4},\qquad
 J=\frac{\sqrt{|\det\bar g|}}{\sqrt{\bar g_{tt}}},\qquad
 W=-\frac{\Box_{\bar g}\psi_0}{\psi_0}.
```

Take the positive sign of the reference field. Then $`\Phi_i=\psi_i/\sqrt{\lambda L_*}`$. Conservation gives a number per coordinate label volume $`\mathcal N(y)=n L_*^3 J`$. In particular $J$ is appropriate even when time is not orthogonal to the material slices. The reference equation gives

```math
 W=M+\frac{B(y)}J,\quad M=L_*^2\mu^2,\quad B(y)=\frac{\lambda}{L_*}\mathcal N(y).
```

Two different $J$ on one material line determine $M$ and $B$ there. Specifically $M=(W_1J_1-W_2J_2)/(J_1-J_2)$. The same $M$ must hold throughout the sample. Additional times test the model.

Now take a linear projection $\mathcal P$ of symmetric tensors killing both $\bar g$ and $\bar U^\flat\otimes\bar U^\flat$, where $`\bar U=L_*U`$ is unit for $\bar g$. For example use the difference of two orthogonal unit spatial stresses, or an off-diagonal time-space component in the material frame. Let $K=\sum_i d\psi_i\otimes d\psi_i$. Since the remaining pressure, fluid energy, scalar potentials and cosmological term drop out of this projection,

```math
 \mathcal P G(\bar g)=C\,\mathcal P K,\qquad
 C=\frac{\kappa}{\lambda L_*}.
```

A single nonzero projected denominator determines $C$. All independent projections must agree wherever defined. This gives

```math
 \boxed{\quad C(W-M)J=\frac{\kappa}{L_*^2}\mathcal N(y).\quad}
```

The left side must be constant in material time even where the fields vary. Integrate over the labels of a fixed material body. If its independent number $N$ is known, the resulting integral $I$ fixes $`L_*/\sqrt\kappa=\sqrt{N/I}`$. With the number withheld, only the gravity-weighted count is inferred. For a fitted law $f(R)=aR+b_0$, $\kappa$ here is the effective Einstein coupling $\kappa_{\rm bare}/a$. The experiment cannot separate that slope from the bare coupling. The [scaling example](Experiment.md) demonstrates why the number and scale cannot in general be separated. This is a posterior consistency test of a law already assumed. Extra anisotropic matter, creation of particles or variable coupling can defeat it.

[Lean](Record.lean) proves the two-event elimination, invariance and positive scale uniqueness after the projected equations have been supplied. It uses $\lambda/\sqrt\kappa$ and $`L_*/\sqrt\kappa`$ as the dimensionless coupling and scale. Distinct $J$ and a nonzero shear denominator are genuine conditions.

## 2 · Checking the other components

For an exact fit the rest of the tensor also matters. Write $X=W-M$ and $\bar u=\bar U^\flat$. Subtract from $G(\bar g)$ the tensor

```math
 C\left[K-\tfrac12\bar g\left(\mathrm{tr}_{\bar g}K-M|\psi|^2\right)
                   +\tfrac12 X|\psi|^2\bar u\otimes\bar u\right].
```

The remainder must be

```math
 \left(A X+\tfrac43 D X^{4/3}\right)\bar u\otimes\bar u
       -\left(\tfrac13 D X^{4/3}+Z\right)\bar g,
 \quad A=\frac{\kappa m}{\lambda},\quad
 D=\frac{\kappa b}{\lambda^{4/3}L_*^{2/3}},\quad Z=\Lambda L_*^2 .
```

Its trace is $A X-4Z$. Two distinct $X$ therefore determine $A,Z$ and the remaining energy fixes $D$. Conversely, suppose all the displayed identities hold throughout a smooth region, with positive $C,X,A,D$, nonnegative $M$, conserved $XJ$, **every** scaled wave equation $(\Box_{\bar g}+W)\psi_i=0$, and the required counter and phase data. Choose positive $`\kappa,L_*`$ consistently with any independent number. Set $`\lambda=\kappa/(CL_*)`$, $`n=X/(\lambda L_*^2)`$ and invert the definitions above. Substitution gives the full classical metric, wave, prepared mean fluid and number equations. The fluid divergence follows from the contracted Bianchi identity and wave divergence. Coherent tags at half occupation then follow their stated internal equations. This sufficiency concerns smooth local solutions, without any fabrication or stability claim.

## 3 · A lower-derivative test on the R227 run

The inverse receives the completed cosine-window means at one material line and one window at twelve neighbouring offsets. The same [coupled program](coupled.py) supplies the generating trajectory, infers the wave dyads by polarization of phase contrasts, and reconstructs the normalized lapse $\ell$ and spatial matrix $\bar h$. The offsets are labels. The pairing, absence of spatial aliasing and the permutation symmetry of the test are supplied. Normalize $\ell=1$ at counter $1/8$. In that chart $V=\sqrt{\det\bar h}=J$, $a=1/\sqrt\ell$, and $`d\eta=\ell\,dt/V`$.

Let $h_\pm$ be the two spatial eigenvalues of $\bar h$ and $S_\pm$ those of $\sum f_j^2 k_j k_j^T$ in the same directions. Put $D_s=\tfrac12\log(h_+/h_-)$. The reference equation and projected gravitational equation give

$$
 \frac{d^2a}{d\eta^2}=-(M V^2+B V)a,\qquad
 \frac{d^2D_s}{d\eta^2}=C\frac{V^2}{\ell}
            \left(\frac{S_+}{h_+}-\frac{S_-}{h_-}\right).
$$

Integrate against $z^{3+j}(1-z)^3$ with $z=\eta/\eta_{\rm end}$ and $j=0,1,2,3$. Both the weight and its first derivative vanish at the endpoints. Integrate by parts twice, so no further numerical derivative of the recovered geometry is needed. Subtracting the straight chord from $a,D_s$ before this step leaves the exact integrals unchanged. The first two mass moments determine $M,B$ when their determinant is nonzero. The first shear moment gives $C$. The remaining moments check the fit.

| Counter spacing | $CB$ from the records | Largest relative residual on unused moments |
| --- | ---: | ---: |
| 1/32 | 0.3846709 | 0.0080331 |
| 1/128 | 0.5341797 | 0.0005174 |
| 1/512 | 0.5327414 | 0.0000324 |
| Withheld value | 0.5326453 | — |

The normalization differs from the initial counter unit used in [Labels](Labels.md), where the same quantity at the initial unit and initial coordinate volume equals 0.5. The coarse result warns that a small residual need not imply accurate parameters. The calculation uses degree-seven spline integration, synthetic ensemble means and ordinary floating point. It does not certify convergence.

**Failure retained.** Adding the specified oscillatory disturbance of at most $10^{-9}$ to each mean invalidates every tested fit at steps $1/32$ through $1/256$. The first three disturbed reconstructions violate the numerical symmetry tolerance and the finest loses positive spatial signature. These rejection rules test this estimator. They are not a lower bound on every method. The [768-tag experiment](Experiment.md) asks a much smaller question and uses a different recording interaction. It does not reconstruct this count from those 768 reads.