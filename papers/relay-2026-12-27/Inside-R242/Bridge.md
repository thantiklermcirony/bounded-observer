# The same coefficient in a clock, a wavefront and a collision

**Daniel John Murray · The Bounded Observer · R242 · A conditional comparison across three scales**

[Guide](README.md) · [Mixture](Mixture.md) · [Einstein clock](Clock.md) · [Independent six-leg calculation](bridge.py)

The mixture law, and the wider class identified in §5, give a test that does not require knowing its mixture fraction. Measure how a squared wave speed changes as a grid expands. Independently combine two wave potentials with curvature on a blank background. Calculate one particular four-particle output of a two-particle collision. With the normalizations below these give the same dimensionless number,

$$
 \boxed{\mathcal B=\frac{d\beta}{d\log A}
 =-\frac{U_s+\beta^2 U_r/3}{C_X}
 =\lim_{s\downarrow0}\frac{24\pi\sqrt{P_{\rm pair}(s)}}{[s/(4H)]^2}
 =\beta(1-\beta).}
$$

**There are two physical settings in this equation.** The first two expressions use an expanding classical geometry and a clock. The last limit is in an autonomous flat, massless quantum sector at the same instantaneous area. They are predictions of a common action under the matching assumptions in §2. A low-energy limit inside an expanding gravitational apparatus has not been taken. An independent realization of that comparison would be valuable. In particular the clock can obstruct a massless interpretation of the rod. The first two tests remain available without the scattering hypothesis.

## 1 · Geometry and the directly measured fraction

Let $A$ be the physical area per unit transverse material cell, in reference units. Set $H=a+T$, $m=1-\lambda$, $B=m+\lambda A$ and $\beta=\lambda A/B$. A weak signal on a signal-free background has longitudinal kinetic weight $B$ and transverse squared speed $\beta$ in light units. Expansion gives $d\beta/d\log A=\beta(1-\beta)$.

Write $R=\sqrt A$ and $C_X=\kappa H/A$ for the transverse Ricci component in a local unit frame. On the blank solutions in [Clock §2](Clock.md) the canonically normalized signal and physical twist of the measuring material have wave potentials

$$
 U_s=-\lambda\kappa H/B+\lambda^2 A(\nabla R)^2/B^2,\qquad
 U_r=3[\kappa H-(\nabla R)^2]/A .
$$

In the conventions of [Rods §5](Rods.md) the canonical twist variable is $\pi/(R\sqrt H)$, a constant rescaling of $\pi/R$ on this blank. The unobserved expansion term cancels in the proposed combination. Normalization of both waves matters. A potential in a variable-coefficient wave equation is not necessarily a constant mass.

## 2 · A different laboratory with the same material coefficients

Take a constant-area square torus with a fixed flat longitudinal metric. Use one material cell. Write the material labels as $x_i+\chi_i(t,z)$ in unit-period coordinates with transverse metric $-A I$. Here $M=I/A-d\chi\cdot d\chi^{\mathsf T}$ and the transverse volume factor is $A$. The quadratic material term is $`AH\,{\rm tr}(d\chi\cdot d\chi^{\mathsf T})/2`$. Normalize the fields by $`r=\sqrt{AH}\,\chi`$ and $`\varphi=\sqrt B\,\psi`$. Use the matched leading first-gradient action for these four axial modes. Assume ordinary free asymptotic normalization, no additional light exchange changing the leading amplitudes, and a regular massless scattering prescription as below. These are independent physical assumptions.

Let $X$ and $Y$ be the matrices of longitudinal derivative contractions of $r$ and $\varphi$ in **spacetime indices**, with one index raised. For example $`X^a{}_b=\sum_i\partial^a r_i\partial_b r_i`$. After integrating over the physical cell, dropping constants and retaining the canonical material contribution $`a\,{\rm tr} X/(2H)`$, the remaining determinant terms are

$$
 -T\left[
 \lambda\sqrt{\det(I-X/H)}
 +m\sqrt{\det(I-X/H-Y/(BT))}
 +\lambda A\sqrt{\det(I-Y/(BT))}
 \right].
$$

This follows from the three positive blocks of [Mixture §2](Mixture.md) and $\det(I-UV)=\det(I-VU)$. The mixed block factors the diagonal vacuum entries $1/A,1/A,T,T$ before the reduction. The combined quadratic coefficients are $1/2$ for each field. The weight of $Y$ in the joint block is $m/B=1-\beta$ after including its tension.

## 3 · A conversion which has no leading two-body swap

Use $u=t-z$, $v=t+z$ and write $R_i=\partial_u f_i$, $D_i=\partial_v f_i$ for any of the four canonical fields. For a determinant with weight $\tau$ and component coefficients $c_i$ define $r_2=\sum c_i R_i^2$, $d_2=\sum c_i D_i^2$, $z=\sum c_i R_iD_i$. Its square root is $\sqrt{(1-2z)^2-4r_2d_2}$. The fourth- and sixth-order terms of minus the weighted root are $2\tau r_2d_2$ and $4\tau z r_2d_2$. Sum over the three blocks using

$$
 d_{ij}=\sum\tau c_i c_j,\qquad e_{ijk}=\sum\tau c_i c_j c_k .
$$

Each four-field interaction now has two equal right species and two equal left species. For a signal $i$ and materials $j,k$,

$$
 d_{ij}=d_{ik}=(1-\beta)/H,\qquad e_{ijk}=(1-\beta)/H^2 .
$$

The old leading exchange into swapped labels vanishes. The test uses a different output.

| Incoming | Outgoing |
|---|---|
| One right signal $i$ of energy $p$ | Two right material waves $j$ with fractions $x,1-x$ |
| One left signal of the same species $i$ of energy $q$ | Two left material waves $k$ with fractions $y,1-y$ |

Use fixed material labels, allowing $j=k$. Take $`0<x,y<1`$ and $s=4pq$. The six-field vertex contributes a coefficient of magnitude $16 e_{ijk}$ multiplying the product of the six signed light-cone momenta. The only regular exchange with a nonzero numerator groups the two right $j$ legs with the left $i$ leg, and the two left $k$ legs with the right $i$. This follows directly from the equal-label rule at each quartic vertex. The internal line carries signal $i$. Its opposite derivative components divided by its virtuality give the factor $1/4$ since $k^2=4k_uk_v$. With two vertices of size $8d$ and the relative propagator sign the exchange subtracts $16d_{ij}d_{ik}$. Thus

```math
 |\mathcal M|= \frac{s^3}{4H^2}\,\beta(1-\beta)\,x(1-x)y(1-y)
```

at leading regular order. The common overall amplitude sign depends on the convention for six derivatives. The relative sign is essential.

The partition with all three right and all three left legs has a collinear propagator. Each vertex vanishes on the chiral configuration. With a common small mass at fixed interior fractions each such derivative vertex is $O(m_{\rm reg}^4)$, because each dot product of like-moving momenta is $O(m_{\rm reg}^2)$. The three-leg virtuality minus mass squared is of order $m_{\rm reg}^2$ in this kinematics. The product divided by the propagator denominator therefore vanishes. For other partitions, each chirality present has a nonzero partial sum at interior fractions. [The script](bridge.py) checks all ten partitions and the contact using covariant contractions. It includes the common mass prescription with exact energy and momentum conservation.

## 4 · How to count the events

Use one-particle normalization $2p(2\pi)\delta(p-p')$. For these four outgoing modes the phase measure is $`dx\,dy/[32\pi^2s x(1-x)y(1-y)]`$. Divide by the flux $2s$ and by $2!2!$ for the two identical outgoing pairs. Integrating the leading regular massless coefficient, with $\int_0^1 x(1-x)dx=1/6$, gives

```math
 P_{\rm pair}(s)=
 \frac{[s/(4H)]^4}{576\pi^2}\,[\beta(1-\beta)]^2+o(s^4).
```

Here the observable can be defined by first extracting the regular low-energy coefficient on compact interior bins, then extending the bins. No uniform massive limit through soft endpoints is assumed. On $x,y\in[\epsilon,1-\epsilon]$ multiply the displayed leading probability by $(1-6\epsilon^2+4\epsilon^3)^2$. Alternatively divide the count by this known acceptance factor. Inclusive unresolved events and detector efficiencies would need a separate analysis.

The energy normalization can be tested independently. A transverse material shear around the flat blank has squared speed $a/H$, from its quadratic density $(H\dot\chi^2-a|\nabla_\perp\chi|^2)/2$ in reference units. This ratio is unchanged by an isotropic background stretch. The axial material–material forward phase slope is $\xi_r=T/(4H^2)$ from the quartic tensor in §3. Hence $`s/(4H)=s\,\xi_r/(1-a/H)`$. No numerical $\lambda$ need be supplied to compare the three expressions.

At unit area and $\lambda=1/2$, the dimensionless coefficient $\mathcal B$ is $1/4$. This is its largest possible value as area varies. Even so, the leading selected yield at $s/(4H)=0.1$ is only about $1.10\times10^{-9}$ before cuts. This illustrates why testing the classical relation first is more promising. It is neither an accuracy guarantee at that energy nor a forecast of available events.

## 5 · Beyond the determinant model

**Claim.** Under the weak assumptions of [Compression §2](Compression.md), exact contact in [Return §1](Return.md) fixes the same comparison for every sufficiently smooth action in that class, subject to the reduction and amplitude hypotheses of §2. The statement concerns fields expanded at a blank, the leading first-gradient theory and connected tree diagrams. Nonlinear signal self-interactions can change.

To see this, take $h,g$ from the weak calibration. Every term with exactly two signal factors on **any** admissible material background is contained in

```math
 \mathcal L_2=\tfrac12 g(b)\,{\rm tr}C+\tfrac12[h(b)-g(b)]\,{\rm tr}C_\parallel .
```

This follows from $P=C_\parallel-C$ and the assumed dependence on $b,C,P$. The tensors $C$ and $P$ are already quadratic in signal derivatives. The material factors inside $P$ must still be varied. Exact contact anywhere gives $g=\alpha$ everywhere and $h-g=(1-\alpha)b$. This is precisely the two-signal part of [Mixture](Mixture.md) with $\lambda=\alpha$. The zero-signal material action is fixed by the vacuum law. Thus all vertices containing zero or two signal legs agree, to every order in the material perturbation for which the expansion exists. There is no rod–signal propagator on this blank.

Why are the other vertices irrelevant here? In a connected tree with two external signal legs, keep only the vertices incident to signals and the internal signal lines. The remaining graph has $n\ge1$ vertices and $e\le n-1$ edges since it is a forest. Each vertex carries at least two signal ends by the form of the action. Counting ends gives

$$
 2n\le\sum_i d_i=2e+2\le2n .
$$

Every such vertex has exactly two signal ends. In particular no four-signal vertex can contribute. This reasoning works for **any number of external material legs**. It fixes the connected tree comparison, including the six-leg calculation above, at matched area and fixed material constants. For the six-leg result assume the required mixed Taylor coefficients exist, for example a smooth $f$ near the tested blanks. The same vacuum, $h$ and $g$ also give the two classical readings. No nonlinear determinant postulate for the signals is needed for this implication.

[The calculation](bridge.py) changes the four-signal interaction by a multiple of the square of a signal contraction and also adds its product with a material contraction. These deformations in the reduced theory shift an elastic four-signal control while leaving the selected process unchanged. They test the counting argument. Their extension to a globally stable covariant model is not assumed. [Selection](Selection.md) gives explicit alternatives in a stable family.

The argument stops at signal loops, additional light modes, mixing on nonblank preparations or operators beyond the retained derivative order. It also uses the restriction to $f(b,C,P)$. Arbitrary shear-dependent couplings are outside that class. The slope of the blank speed curve alone does not establish contact. [Return §3](Return.md) gives models with the same functional form for that curve and a different kinetic weight.

[Record.lean](Record.lean) proves the finite counting implication as **signal_count** from the degree sum and forest bound. **calibrated_prediction** combines the normalized tangent tests and two matching blank comparisons with the reduced potential formulas and an explicit assumption on the scaled collision limit. It proves the full speed curve, its derivative at the target area, the equality of the normalized limits and the upper bound. The physical reduction and amplitude calculation remain analytical steps.

## 6 · What this can establish

The equality connects three consequences of the specified law. Each conditional inference can fail. Extra six-field terms outside the two-signal law, unmatched quantum corrections, the loss of an autonomous matter particle in a dynamical geometry, or an inaccessible transverse speed can invalidate the comparison. A choice of $\lambda$ fitted to the same collision count is not an independent test. Use a speed, a clock or a different area to make a prediction before opening that count.

[Check output](bridge.txt) · [Original calibration with a different output](Production.md)
