# What a moving three-particle clock forces on the interaction

**R173 · Classical mechanics · [Guide](README.md) · [Laboratory-coordinate replay](smooth.py) · [Results](smooth.txt)**

A bead vibrates between two movable neighbours. After a full cycle all three gaps and all three momenta are restored. Can the entire arrangement have moved while its total momentum was exactly zero?

**Yes, even with three identical particles.** A smooth, autonomous, time-reversal invariant Hamiltonian permits this motion. The particles interact through one finite-range pair potential. There is no external control or collision rule. The example even works with the same relativistic square-root energy for each free particle. Its instantaneous interactions omit the relativistic correction for a moving pair.

This gives three tests of the proposed absence of drift.

1. Conservation of energy and momentum alone allows an internally stable translating cycle.
2. With this one potential and an even analytic free kinetic law, zero drift of arbitrarily small cycles forces the kinetic energy to be quadratic near rest.
3. Keep the leading relativistic correction to the free kinetic energy. In a specified two-parameter family, asking that **two** internal cycles have no first-order drift then fixes both coefficients of the moving-pair interaction. They reproduce the familiar spin-independent boost terms in one dimension.

The first two results give a counterexample and a restriction. The third is a conditional derivation. None requires observing a real body drift.

## 1. A closed apparatus

Use one dimension and dimensionless units. Let $Q_i,k_i$ be canonical coordinates and momenta. The common mass at rest is $m=3/2$. Take

```math
 H=\sum_i K(k_i)+\sum_{i<j}V(|Q_i-Q_j|),\qquad
 K(k)=k^2/3+\gamma k^4/4,\quad \gamma\ge0 .
```

One smooth potential suffices. On $|s|\le2$ prescribe

```math
 V(6+s)=f_\beta(s),\qquad V(12+s)=f_{-\beta}(s),\qquad
 f_\beta(s)=s^2/4+s^4/8-\sqrt3\,\beta s^3/2 .
```

Multiply each polynomial by a nonnegative smooth cutoff equal to one for $|s|\le2$ and zero for $|s|\ge5/2$, then add the two disjoint pieces. The potential vanishes near coincident positions. It is nonnegative for $|\beta|<1/\sqrt6$ by completing the square in $f_\beta(s)/s^2$. The Hamiltonian is translation invariant, parity invariant, symmetric under permutation and even in all momenta together. Pair forces are instantaneous. The construction allows a preferred rest frame.

Choose the order left, middle, right, labelling them $1,3,2$. Let $Z=\sum_i Q_i/3$, $P=\sum_i k_i$ and

```math
 x=Q_3-(Q_1+Q_2)/2,\qquad y=\sqrt3\,(Q_2-Q_1-12)/2 .
```

The canonical one-form is $`P\,dZ+p\,dx+q\,dy`$, where $p=k_3-P/3$ and $q=(k_2-k_1)/\sqrt3$. At $P=0$ the three momenta in label order are

$$
 k_1=(-p-\sqrt3 q)/2,\qquad k_2=(-p+\sqrt3 q)/2,\qquad k_3=p .
$$

Substitution of the three gap offsets $x+y/\sqrt3,-x+y/\sqrt3,2y/\sqrt3$ gives the exact reduced Hamiltonian in the indicated windows. Put $r^2=x^2+y^2$.

$$
 H_0=\frac{p^2+q^2}{2}+\frac{9\gamma}{32}(p^2+q^2)^2
 +\frac{r^2}{2}+\frac{r^4}{4}+\beta(y^3-3x^2y).
$$

The translation follows from the **original** velocities,

$$
 \dot Z=\tfrac13\sum_i K'(k_i)=\tfrac{\gamma}{3}\sum_i k_i^3
       =\tfrac{\gamma}{4}(p^3-3p q^2).
$$

Translation is absent from the potential and there is no engineered term coupling a translation momentum to a prescribed internal current. The cubic velocity correction comes entirely from ordinary single-particle energies. Two identical particles with any even kinetic energy would have opposite velocities at zero momentum. Three are minimal in this class.

## 2. An exact orbit returning to the same internal state

Use a size parameter $0<\rho\le1$ and fix the physical energy $E=\rho^2+3\rho^4/4$. Set

$$
 \omega=\sqrt{1+\rho^2},\quad u=\omega t,\quad
 (X,Y)=(x,y)/\rho,\quad (a,b)=(p,q)/(\rho\omega),\quad
 \delta=\rho^2/(1+\rho^2),\quad
 \eta=\beta\rho/(1+\rho^2),\quad \lambda=\gamma\rho^2(1+\rho^2).
$$

With $X=R\sin\theta$, $Y=R\cos\theta$, the Hamiltonian generating the rescaled equations in $u$ is $H_0/(\rho\omega)^2$,

$$
 \mathcal H=\frac{a^2+b^2}{2}+\frac{9\lambda}{32}(a^2+b^2)^2+
 \frac{1-\delta}{2}R^2+\frac{\delta}{4}R^4+\eta R^3\cos(3\theta).
$$

At $\eta=\lambda=0$ the circle $R=1,\theta=u$ has normalized energy $1-\delta/4$. A linear radial perturbation at fixed energy has frequency $\nu=\sqrt{4+2\delta}$. Indeed the angular momentum variation vanishes at first order and the radial effective potential adds $1/(2R^2)$.

The normalized system is invariant under rotation by $2\pi/3$ in shape space, rotating the momenta with the coordinates. The potential has this symmetry and the operation permutes the three lab momentum projections. Thus it works for **any** common kinetic energy, including at nonzero perturbation away from the quartic model, provided $P=0$.

Start at $\theta=0$ with positive angular velocity. Flow to $\theta=2\pi/3$ and rotate back. This is an analytic area-preserving map on the fixed-energy section in $(R,p_R)$ near the circle. Transversality makes the hitting time analytic. Restriction of the symplectic form to the section gives the preserved area. The eigenvalues at the circular fixed point are $e^{\pm 2\pi i\nu/3}$. They stay separated from one for $0\le\delta\le1/2$. The implicit function theorem gives a unique nearby fixed point for small $\eta,\lambda$, uniformly by compactness. Three segments give a true periodic shape orbit, with each segment permuting the three momenta. The full-period return alone would become degenerate as $\rho$ tends to zero. The shorter section avoids that problem.

The largest magnitude of a gap offset on the unperturbed orbit is at most $2/\sqrt3$. Thus every continued orbit stays in the polynomial windows for sufficiently small perturbations. Each particle returns to its initial momentum, each gap returns and the common position change over the physical period $T$ is

```math
 \Delta Z=\gamma\int_0^T p^3\,dt
 =\gamma\rho^3\omega^2\int_0^{\omega T}a^3\,du .
```

The first equality uses the cyclic permutation over the three segments. Reversing all momenta retraces the orbit with the opposite displacement. No thrust or net increase in kinetic energy is produced.

## 3. A drift that survives small changes in the model

At $\lambda=0$ write $R=1+\eta h+O(\eta^2)$ and $\theta'=1+\eta j+O(\eta^2)$, with primes denoting derivatives in $u$. Energy conservation to first order gives $2h+j+\cos3u=0$. The radial equation then gives

$$
 h''+(4+2\delta)h=-5\cos3u,\quad
 h=A\cos3u,\quad j=D\cos3u,\quad
 A=\frac5{5-2\delta},\qquad D=-1-2A .
$$

The threefold return excludes homogeneous radial modes. The first variation of the period vanishes by integrating $j$. With phase fixed at $\theta=0$, differentiate $X=R\sin\theta$ to get

$$
 a=\cos u+\eta(c_2\cos2u+c_4\cos4u)+O(\eta^2),
 \quad c_2=-A+D/3,\quad c_4=2(A+D/3).
$$

Consequently the first variation of the integral of $a^3$ is $3\pi c_2/2$. For $\eta=0$ the reduced quartic kinetic energy and potential are radial and the nearby orbit is a circle for every small $\lambda$, so that integral vanishes. Analyticity of the fixed point and return time now gives

$$
 \boxed{\Delta Z=\beta\gamma\rho^4
 \left[-\frac{\pi}{2}(1+5A)+O(|\eta|+|\lambda|)\right].}
$$

This proves nonzero displacement for sufficiently small nonzero $\beta,\gamma$ throughout the indicated range of $\rho$. At $\rho=1$ the coefficient is $-29\pi/8$. It tends to $-3\pi$ at small amplitude. For fixed nonzero displacement, the full section near $\rho=1$ has no unit multiplier, so small analytic changes of the forces preserving translation also allow a nearby translating orbit. Its period and shape can change.

### What if only the kinetic law is unknown?

Keep the same pair potential with fixed $\beta\ne0$. Suppose an even kinetic law analytic near zero has the same quadratic term and first higher term $a_m k^{2m}/(2m)$ with $m\ge2$. In this paragraph $m$ denotes the order index. The rescaled kinetic perturbation is $O(\rho^{2m-2})$. The threefold continuation still works, and as $\rho\to0$,

$$
 a=\cos u-2\beta\rho\cos2u+O(\rho^2),\qquad
 \omega T=2\pi+O(\rho^2).
$$

The linear velocity terms cancel at $P=0$. Integrate the leading nonlinear velocity and use $`\int_0^{2\pi}\cos^{2m-2}u\cos2u\,du=2\pi\,4^{1-m}\binom{2m-2}{m-2}`$. This gives

$$
 \boxed{\Delta Z=-4\pi(2m-1)4^{1-m}\binom{2m-2}{m-2}
   a_m\beta\rho^{2m}+O(\rho^{2m+1}).}
$$

The leading factor cannot vanish. Requiring zero translation on a sequence of such cycles tending to zero forces an analytic kinetic law to be quadratic near rest. Conversely a purely quadratic law gives zero velocity of the mean position at zero momentum. Smooth kinetic corrections flat at zero are outside this analytic argument.

For a common square-root law $K(k)=\sqrt{m_0^2 c^4+c^2k^2}-m_0c^2$ with $m_0=3/2$, the first higher coefficient is $a_2=-1/(2m_0^3c^2)$. Every free particle speed is below $c$, yet

$$
 \Delta Z=\frac{4\pi}{9c^2}\beta\rho^4+O(\rho^5).
$$

Even identical relativistic free-particle laws leave a defect in this instantaneous interaction model. A bound on each particle speed says nothing here about the propagation time of a change in the pair force.

## 4. Internal stability

There is a neighbourhood of $\rho=1$, $\beta=\gamma=0$ in which the continued cycle is orbitally stable on its reduced energy surface. Here is the nonlinear check. At the base point $\delta=1/2$, the effective radial potential with angular momentum $\ell$ is

$$
 W(R,\ell)=\ell^2/(2R^2)+R^2/4+R^4/8 .
$$

At $R=\ell=1$ its second, third and fourth radial derivatives are $5,-9,63$. Write $I$ for the action of a radial oscillation, its enclosed area divided by $2\pi$. Near the minimum,

$$
 E(I,\ell)=E_c(\ell)+\nu(\ell) I+B(\ell) I^2+O(I^3),\quad
 B=\frac{W''''}{16\nu^2}-\frac{5(W''')^2}{48\nu^4}.
$$

For the coefficient, expand the radial displacement as $\sqrt{2I/\nu}\cos\phi$. The quartic term averages to $W''''I^2/(16\nu^2)$. For the cubic term $f=I^{3/2}(W'''/6)(2/\nu)^{3/2}\cos^3\phi$ take a generating function $S$ with $S_\phi=f/\nu$. The next average contributes $`\langle\{f,S\}\rangle/2=-\partial_I\langle f^2\rangle/(2\nu)`$ since the mean derivative of $fS_I$ vanishes. Using $\langle\cos^6\phi\rangle=5/16$ gives the second term.

At the base point $B=9/20$. Differentiating the minimizer gives $R_c'=2/5$, $E_c'=1$, $E_c''=1/5$ and $\nu'=6/(5\sqrt5)$, now with derivatives in $\ell$. At fixed energy the full-section rotation number in turns is $-\ell'(I)$, the ratio of radial and angular frequencies. Equivalently the angle $\theta$ serves as time with reduced Hamiltonian $-\ell(R,p_R;E)$ and action $I$. Implicit differentiation gives

$$
 \ell'(0)=-\sqrt5,\qquad
 -\ell''(0)=E_c''\nu^2-2\nu'\nu+2B=-1/2 .
$$

The nonzero twist and absence of resonances of orders one to four persist for nearby parameters. The analytic area-preserving stability criterion from Moser's theorem therefore applies. [Simó, *Stability of degenerate fixed points of analytic area preserving mappings*, abstract, p. 184](https://www.numdam.org/article/AST_1983__98-99__184_0.pdf#page=2). This is stability of internal motion after quotienting translation. Perturbations can change the distance accumulated after many periods. The small-amplitude coefficient in §3 needs only existence, not stability all the way down to zero amplitude.

## 5. Restoring the missing interaction at first order

Take $m=3/2$ again. Let $c$ be a large reference speed. Keep the small-momentum expansion of the free square-root kinetic energy. Write $r_{ij}=|Q_i-Q_j|$, $V_{ij}=V(r_{ij})$ and $v_i=k_i/m$. Consider the Hamiltonian

```math
 H=H_N+\frac1{c^2}\left[-\sum_i\frac{k_i^4}{8m^3}+
 \sum_{i<j}\frac{(k_i+k_j)^2}{m^2}F(r_{ij},V_{ij},V'_{ij})\right]+O(c^{-4}),
```

where $H_N$ has the ordinary Newtonian kinetic energy and the pair potential. We use smooth expansions on compact orbit neighbourhoods. The truncated fourth-degree term need never be used at high momentum. Translation and time reversal remain symmetries. First solve within $F=aV+b rV'$. The next section removes this two-coefficient assumption.

On a Newtonian internal cycle at $P=0$ define the three time integrals

```math
 A_K=\int\sum_i\frac{v_i k_i^2}{2m}\,dt,\qquad
 B_V=\int\sum_{i<j}(v_i+v_j)V_{ij}\,dt,\qquad
 C_V=\int\sum_{i<j}(v_i+v_j)r_{ij}V'_{ij}\,dt .
```

The ordinary energy dipole

```math
 D_N=\sum_i Q_i\frac{k_i^2}{2m}
     +\frac12\sum_{i<j}(Q_i+Q_j)V_{ij}
```

returns to its value because $Z$ is fixed and the internal orbit closes. Differentiate and collect the two endpoints of each pair. Terms with a force or a time derivative of $V$ combine to $`-(v_i+v_j)r_{ij}V'_{ij}/2`$. Thus

$$
 A_K+(B_V-C_V)/2=0 .
$$

Now continue a nondegenerate cycle at fixed energy and momentum. Since the Newtonian translation velocity vanishes identically at $P=0$, the first-order translation uses only the unperturbed cycle. Summing the corrected velocities gives

$$
 3m c^2\Delta Z=-A_K+4a B_V+4b C_V+O(c^{-2})
 =(-1+8b)A_K+4(a+b)B_V+O(c^{-2}).
$$

Consequently $a=-1/8, b=1/8$ suffices for zero first-order drift on every such cycle. This conclusion uses only an identity on Newtonian orbits. A separately conserved relativistic centre of energy was never postulated.

### Why two cycles force those coefficients

Use the $\gamma=0$ Newtonian orbits at $\rho=1/2,1$ and small fixed nonzero $\beta$. The full-period transverse multipliers stay different from one since $\sqrt{4+2\delta}$ is nonintegral at each selected radius. They therefore persist under the new interaction, even when it breaks the threefold symmetry.

The calculation of §3 gives $A_K=(2/3)\int p^3 dt$. For the pair quantity the three cyclically related contributions are equal. The outer pair contributes $`-(2/3)\oint f_{-\beta}(2y/\sqrt3)\,dx`$ since $v_1+v_2=-v_3=-2p/3$ and $\dot x=p$. Under the shape rotation the outer gap offset maps to the negative of a neighbouring offset and $f_{-\beta}(-s)=f_\beta(s)$. Hence

```math
 B_V=-2\oint (y^2/3+2y^4/9+4\beta y^3/3)\,dx .
```

To check the first variation use $Y=\cos u+\eta(-c_2\cos2u/2+c_4\cos4u/4)+O(\eta^2)$. The derivatives in $\eta$ of $\oint Y^2 dX$ and $\oint Y^4 dX$ at zero are $0$ and $\pi A$, respectively. At zero $\oint Y^3 dX=3\pi/4$. At fixed radius this gives

$$
 A_K=-\frac\pi3(1+5A)\beta\rho^4+O(\beta^2),\qquad
 B_V=-2\pi(1+2\delta A/9)\beta\rho^4+O(\beta^2).
$$

The limiting ratios $B_V/A_K$ as $\beta\to0$ are $217/222$ and $82/87$. They differ. Continuity gives a nonsingular test for small nonzero $\beta$. Setting the two drift coefficients to zero forces $a+b=0$ and $8b=1$.

## 6. Uniqueness for a general response depending on distance, value and slope

There is a stronger result if we admit a class of adjustable potentials. Assume a universal $C^3$ function $F(r,v,h)$ of distance, potential value and potential derivative, with $F(r,0,0)=0$. Suppose all the preceding internally periodic tests and the small circles below have zero drift to first order. Then

$$
 \boxed{ F(r,v,h)=(rh-v)/8. }
$$

The functional form in §5 has now been derived. The factor $(k_i+k_j)^2/m^2$, pairwise additivity, the coordinate convention and the available class of probes remain inputs.

**Proof.** Put $G(r,v,h)=F(r,v,h)-(rh-v)/8$ and $g(r)=G(r,V(r),V'(r))$. By §5, every tested Newtonian circuit must obey

```math
 \oint\sum_{i<j}g(r_{ij})(dQ_i+dQ_j)=0 .
```

Denote the successive gaps by $s,t$. At fixed $Z$ the outer gap is $s+t$. Substituting the three positions in terms of $Z,s,t$ gives the one-form

$$
 -\tfrac13\left[g(s)(ds+2dt)-g(t)(2ds+dt)+g(s+t)(ds-dt)\right].
$$

Its exterior derivative is $`-2[g'(s)+g'(t)-g'(s+t)]\,ds\wedge dt/3`$.

To test this derivative with actual orbits, pick any distinct positive gap centres $s_0,t_0$ and use disjoint windows around $s_0,t_0,s_0+t_0$. In each window choose

$$
 V(r_i+z)=v_i+\sigma_i h z+q_0 z^2/2+z^4/8,
 \qquad (\sigma_1,\sigma_2,\sigma_3)=(1,1,-1),\quad q_0>0 .
$$

Here $v_i$ denote independently chosen potential values, $h$ any real derivative. Take smooth cutoffs away from the windows. These potentials are bounded below. The linear terms cancel exactly because the outer offset is the sum of the others. In shape coordinates centred on the chosen gaps, the sum of the varying terms is $q_0 r^2+r^4/4$. Hence Newtonian circles of radius $u>0$ exist, at frequency $\sqrt{2q_0+u^2}$. The radial frequency ratio is $\sqrt{4+2u^2/(2q_0+u^2)}$, strictly between two and three, so each fixed positive small orbit continues at first order. Take the first-order limit **before** shrinking the radius. The circles enclose nonzero area in gap coordinates. Dividing the circulation by that area and taking the small-circle limit forces the exterior derivative to vanish at the chosen gaps.

Define $D_{q_0}G=G_r+hG_v+q_0G_h$. We have proved

$$
 D_{q_0}G(s,v_1,h)+D_{q_0}G(t,v_2,h)=D_{q_0}G(s+t,v_3,-h).
$$

Continuity extends the identity to equal positive gaps. Independence of the three values makes $D_{q_0}G$ independent of $v$. For fixed $q_0,h$ call the resulting functions $u_+(s)$ and $u_-(s)$ at the two signs of $h$. Then $u_+(s)+u_+(t)=u_-(s+t)$ and conversely. Taking $s=t$ and comparing with arbitrary decompositions of the same sum gives the midpoint equation for each function. Continuity gives affine functions. Comparing signs makes their slopes equal and both intercepts zero. Vary $q_0>0$ to separate

$$
 G_h=rB(h),\qquad G_r+hG_v=rA(h),
$$

where $A,B$ are even. Write $G=rL(h)+D(r,v)$ with $L$ odd by integrating from zero. The odd part of the second identity gives $L(h)+hD_v=0$. Hence $L(h)=kh$, $D_v=-k$ for a constant $k$. Normalization $G(r,0,0)=0$ gives $D=-kv$. The circles leave precisely $G=k(rh-v)$. One noncircular orbit of §5 has $C_V-B_V=2A_K\ne0$ and forces $k=0$. This proves the claim.

The conclusion recovers an established relativistic correction from a different conditional test. Compare the first two terms of [Forest and colleagues, equation (2)](https://arxiv.org/pdf/nucl-th/9410013#page=3) for a spinless, one-dimensional multiplication potential, and [*Relativistic nuclear Hamiltonians*](https://journals.aps.org/prc/abstract/10.1103/PhysRevC.52.568) for the usual boost analysis. There is no priority claim for those terms. More general Hamiltonian motion at conserved momentum has also been studied with [spin–velocity coupling](https://arxiv.org/abs/1512.04884). The three-body example here has no spin degree of freedom.

## 7. What can be checked

The [replay](smooth.py) integrates all three laboratory positions and momenta directly. A shooting solve adjusts the initial separation and half-period. It uses the reversal symmetry that fixes $x=q=0$ and checks the full period independently. The right-hand side always uses the actual gap forces. There are no prescribed changes of species or wall impulses.

* With $\gamma=0.005$, $\beta=0.01$ and $\rho=1$ the shift per cycle is approximately $-0.0005620$. Changing the sign of $\beta$ or reversing time reverses the shift.
* With the square-root kinetic law, $c=1$, $\beta=0.01$ and $\rho=0.05$, the shift is about $+8.73\times10^{-8}$.
* The Newtonian calculation separately integrates $A_K,B_V,C_V$ for both finite cycles, tests the dipole identity and compares ratios with the analytic limits.

[The transcript](smooth.txt) includes convergence and controls. The displayed drift ratio uses the finite-radius leading expression in §3, inserting $a_2$ for $\gamma$ in the square-root case. For that case it is the small-radius limit of the ratio that the analysis controls. The first-order interaction is tested via the integrated Newtonian coefficients. No finite-$`c`$ completion of the interaction is supplied. The example is a mathematical model with instantaneous pair forces. A decoupled reference particle initially at rest can distinguish the translation, whereas internal distances alone cannot. Neither absence of translation in nature nor the ability of actual matter to realize every calibrated potential has been established.

Relative-momentum terms annihilated by summing velocity derivatives can escape the drift test at this order. Three-body forces, dependence on higher derivatives, internal records, changes of canonical coordinates and dynamical fields can change the inference. Inferring a universal spacetime law still requires additional evidence.
