# A source and receiver built from balanced pressure

[Guide](A-Signal-From-Inside.pdf) · [Local clocks](LocalSignal.md) · [Spherical machine](Charge.md) · [Bound pair](RadialMatter.md) · [Algebra](LocalSignal.lean) · [Checks](PressurePort.py) · [Output](PressurePort.txt)

A pressure in a ball pushes against its surface. A tension in the surface can balance that pressure. Change both together and the stress can vary without transporting any rest mass. Which field can read the change?

**[P] In the linear test below**, a balanced spatial stress supplies exactly the scalar charge needed at the open endpoints of a live switch. Its coupling to a transverse traceless wave is zero. The two results hold for an arbitrary local spacetime profile. There is also an exterior receiver made from the same type of stress. The stress is an independently chosen material response. Its existence does not show that a particular atom or spring supplies it.

## 1. A pressure that balances at every time

For a compact spatial profile $F(t,x)$ use
$$
 S^{00}=S^{0i}=0,\qquad S^{ij}=(\delta_{ij}\Delta-\partial_i\partial_j)F. \tag{1}
$$
Spatial derivatives commute, so $\partial_\mu S^{\mu\nu}=0$, including when $F$ has arbitrary time dependence. All the following spatial identities hold on test functions, also for operator-valued distributions. This is a signed additional stress in a medium with its own energy. Its trace charge is precisely

```math
 J=-S^\mu{}_\mu=-2\Delta F.
```

For the canonical scalar with interaction energy $\sqrt{4\pi}\int J\phi$ choose $F=Q/(2\sqrt{4\pi})$. The interaction is then $`-\int\phi\,\Delta Q`$, including at the start and end of an observation. No time integration by parts has been used. The spatial tensor at each nonzero wave vector is proportional to $|k|^2 I-kk^t$. Its pairing with a transverse traceless (TT) tensor is zero.

For the retarded linear Einstein field take a history with zero past, $L=\partial_t^2-\Delta$ and $\mathcal D=L_{\rm ret}^{-1}$. In units of $16\pi G$, the trace-reversed source gives the solution
$$
 h_{00}=\mathcal D\Delta F,\qquad h_{0i}=0,\qquad h_{ij}=-\partial_i\partial_j\mathcal D F.
$$
Subtract the symmetrized gauge derivative $\partial_\mu\xi_\nu+\partial_\nu\xi_\mu$ with $\xi_0=\partial_t\mathcal D F/2$ and $\xi_i=-\partial_i\mathcal D F/2$. The only remaining entry is $-F$ in position 00. In particular two such stresses have zero bilinear Einstein action even in overlap for this retarded law. Outside the control its curvature vanishes. A stationary prehistory needs corresponding initial constraints and no added free waves. Extra supporting density or other stresses have their own response.

The stress adjustment in [Charge, section 5](Charge.md) can change a spherical scalar prediction. Here we take the negative of its unit spatial correction as a **standalone port**. Under $h_{ij}$ the pairing $\tfrac12\int S^{ij}h_{ij}$ equals minus half the pairing of $F$ with the linearized scalar curvature $\partial_i\partial_j h_{ij}-\Delta h_{ii}$ of the spatial slice. This specifies a response in the rest frame of the medium. It is an extra material coefficient invisible in a flat compatible displacement.

**Mechanical meaning.** With $r=|x|$ let $`F=C(R^2-r^2)_+`$ at one time. The bulk stress is $pI$, $p=-4C$. The shell stress is $2CR\delta(r-R)(I-nn^t)$, $n=x/r$. This follows by differentiating twice, retaining the derivative of the step. When the bulk pressure is positive the surface has tension $pR/2$. Both forces are required. The ideal shell can be averaged over radii. For a smooth compact radial profile the coefficient per radius in the superposition of these parabolas is $(F''(R)-F'(R)/R)/(2R)$. Differentiate the superposition once and then divide by $r$ to check the inversion. A sign change can exchange tension with compression, which requires a support that resists buckling.

In linear elasticity, for a compatible strain $\varepsilon=\mathrm{sym}\nabla v$ the integral of $S:\varepsilon$ is zero by integration by parts. In an ideal solid a stored term $\tfrac12 C_0|\varepsilon|^2+S:\varepsilon$ for scalar stiffness $C_0>0$ therefore has unforced equilibrium at zero displacement with nonzero stress. The density is bounded below by $-|S|^2/(2C_0)$, so bounded smooth classical patterns can have positive total density with a suitable fixed reference. The work of the internal settings and their metric response must still be specified. A varying rest pressure is not determined by motion of the centre of mass. An operator field of unbounded amplitude also cannot be given a pointwise positivity proof by that classical bound.

## 2. A receiver with no part inside the source

For the two uniform shells of [LocalSignal](LocalSignal.md) put $f=f_1-f_2$ and $W_f=(-\Delta)^{-1}f$, with zero boundary value at infinity. Its exterior value is zero by the vanishing total integral. Inside the smaller radius it is constant by radial symmetry. The receiving stress (1) for $F_B=a h(t) W_f/(2\sqrt{4\pi})$ vanishes there too. Its charge is $a h(t) f/\sqrt{4\pi}$. The derivative port acts on the same scalar variable and with the same normalization as the emission. The receiver has no static mass perturbation. The required pressure includes the region between the shells, even where the scalar charge vanishes.

**Third shell option.** For an implementation using individually compact pressure elements, it is useful to make even the potential $W_f$ vanish in the interior hole. Add a normalized shell $f_3$ at $3.96\le R\le4.04$. Set

```math
 v_j=\int f_j(x)/|x|\,d^3x,\qquad
 w=(v_1-v_3)/(v_2-v_3),\qquad
 f=f_1-w f_2+(w-1) f_3.
```

Both $\int f$ and $`\int f(x)/|x|\,d^3x`$ are zero. The Newton formula gives the required two zero regions for $W_f$. The new shell, like shell 2, is outside the signal front at the read. The mean in (4) of LocalSignal is unchanged.

For each uniform volume shell $[a_j,b_j]$, $v_j=3(b_j^2-a_j^2)/(2(b_j^3-a_j^3))$. Thus $`1<w<2.4`$. The disjoint volumes give $`\|f\|_2^2<3.5`$. The radial enclosed integral $M(r)$ of $f$ rises from zero to one, descends to $1-w$ and returns to zero. Therefore

```math
 \langle f,(-\Delta)^{-1}f\rangle=\int_0^\infty \frac{M(r)^2}{4\pi r^2}\,dr
 \le \frac{1.4^2}{4\pi\cdot0.96}<0.17.
```

Repeating the covariance argument gives $`\mathrm{Var}\,Y<0.39`$. At $a=0.1$ the score remains greater than $0.71(1-0.0078)>0.70$. The same counting rule works. The mean energy added by the read is below 0.0175 in the same units.

## 3. Where the sign actually travels

Cover the receiving annulus by a finite collection of small patches with a smooth partition of unity. Split $W_f$ in the **three-shell** design using this partition. Each potential piece $W_j$ has compact support away from the source. Implement (1) and the scalar coupling with $-\Delta W_j$ in its patch. The sum reproduces $f$ because the derivatives on the partition cancel. Cutting up the charge directly and ignoring stresses at the patch edges would not establish this. The potentials are continuously differentiable with square-integrable second derivatives. Distributions suffice, or smooth the shell edges and retune the two moments. The strict inequalities survive sufficiently small smoothing by continuity in the spatial norms.

Give each patch a two-state tag. Prepare the equal coherent superposition of all signs positive and all signs negative in advance. No copy of the independently chosen source sign $z$ is sent to the tags. Couple each patch with its conserved local sign. On the two occupied branches the total field drive is exactly $\pm a h f$. This follows by block restriction of the Hamiltonian. It does not require the interactions to commute at unequal times. Read $Y_{\rm Pauli}$ on one tag and $X_{\rm Pauli}$ on the rest, and compare their product later. This product reads the logical sine quadrature of the branch overlap. A common time-ordering phase cancels because the drives are opposite and the field commutator is central. One tag orientation can be reversed to fix the score convention. Each local outcome alone in a multipatch array is independent of the source sign for this ideal controlled protocol. Nothing requires the sign to arrive at the outer shell before the later comparison.

Tags in this description have conserved diagonal controls. They do not constitute the pair of arbitrary unknown phase readers excluded in [SharedClock](SharedClock.md). The construction is local between cells in the effective model. It prescribes local classical timing weights, finite but extended patches, a coherent preparation resource and subsequent collection. A finite relativistic construction of every clock, pressure element and readout within a patch remains open. Finer subdivision can increase individual gradients and support costs. The net energy estimate in LocalSignal does not price those parts.

## 4. What has and has not been identified

The stress (1) makes an identically conserved contribution with a pure transverse trace. It supplies the part left undetermined by a mass conservation calculation in [RadialMatter](RadialMatter.md). We can choose this stress in a material action that responds to spatial curvature, and (1) specifies its first variation. In a pure linear Einstein vacuum this operator is insensitive to the two radiating polarizations. In the scalar comparison it has a definite nonzero coupling. This distinction depends on the stipulated metric coupling to that pressure. A material response inferred solely from a moving mass moment would not calibrate it.

The gradient energy and kinetic correction of LocalSignal are further physical inputs that make the linear scalar medium stable and causal. A complete stress tensor for the combined matter, its support, and a nonlinear metric has not been derived from this construction. The exact sign score is a prediction in this specified linear medium. Other sign-carrying channels, imperfect tags or uncalibrated support motion can change the verdict.

[PressurePort.py](PressurePort.py) checks the normalized shell weights, common mean, noise and energy budgets, and polynomial identities for stress and curvature. The [Lean statements](LocalSignal.lean) include the spatial balance, trace and TT contraction.
