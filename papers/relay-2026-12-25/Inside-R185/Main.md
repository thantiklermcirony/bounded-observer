# When the clock is part of the energy constraint

**Daniel John Murray · Bounded Observer · R185 · Working paper**

[Guide](README.md) · [Two crossings](Return.md) · [Readout](Readout.md) · [Clock choice](Clock.md) · [Ordering](Order.md) · [Energy tails](Tail.md) · [Checks](Checks.md)

Consider two systems whose energies add. Does it follow that they evolve separately when the observer asks for their state at a given volume of the world?

If a *single classical expansion history* supplies both rates and the two systems evolve separately on it, no initially separable pair becomes entangled. If we first solve a gravitational energy constraint for the momentum conjugate to expansion and use the resulting function of the energy **operator**, the conditional evolution need not factorize. We construct a pair whose two alternatives have exactly equal local energies at preparation and readout. The measurable difference accumulates in between.

The construction uses a single homogeneous scale with positive matter energy and a fixed expanding branch. The systems are modes in one cell. The gravitational action is an input. We ask what the different dynamical prescriptions imply on the same classical constraint surface.

## 1. One constraint and two prescriptions

Use the flat homogeneous action of R184, with normalized scale $a$, physical volume $V a^3$, positive lapse $N$, $\alpha=8\pi G_{\rm N}/(3V)$ and a positive matter Hamiltonian $M(a)$. The gravitational kinetic term is $-a(a')^2/(\alpha N)$. The momentum and constraint are
$$
 p_a=-\frac{2aa'}{\alpha N},\qquad
 {\cal C}=-\frac{\alpha p_a^2}{4a}+M(a)=0.
$$
Use proper time $`dt=N\,d\lambda_{\rm par}`$ and the expanding branch $p_a<0$. Classically, with instantaneous matter energy $m>0$,
$$
 \frac{dt}{da}=\sqrt{\frac{a}{\alpha m}},\qquad
 -p_a=f_a(m)=2\sqrt{\frac{a m}{\alpha}},\qquad
 \frac{\partial f_a}{\partial m}=\frac{dt}{da}.                    \tag{1}
$$
For this comparison assume a fixed matter Hilbert space. Energies, phases and the choice of tensor factors are calibrated identically.

**Common rate.** In the mean-source prescription one evolves matter in proper time with $M(a)$ and uses the mean $\bar m=\langle M(a)\rangle$ in the expansion equation. At fixed scale its generator is $`f'_a(\bar m)M(a)`$. Up to an overall scalar this is the tangent line to $f_a$ at $\bar m$, applied to $M$. For an initially pure product and additive $M=M_A+M_B$ the conditional equations preserve products. Along the actual solution the common rate is just a real function of scale. Its evolution operator factorizes even if the rate has been computed self-consistently. The same argument works for each branch of a classical mixture. Other semiclassical prescriptions can have different implications.

**Reduce first.** Solve for the negative momentum before quantizing the remaining system. In the action $`p_a\,da`$ supplies the negative of the new Hamiltonian times $da$. Choose the positive matrix square root as the quantization of $-p_a$. Thus

```math
 i\hbar\,\partial_a\psi=f_a(M(a))\psi .                              \tag{2}
```

A different ordering in a second-order constraint need not give (2). [Order](Order.md) treats that issue. For the free part of this experiment all matter operators have a common eigenbasis. During the proposed readout one local projector is active at a time.

Equation (2) is linear on states. Its dependence on the **energy eigenvalue** is nonlinear. Replacing the energy by its expectation before applying the square root is a different physical rule. On a fixed classical energy trajectory (1) supplies the same infinitesimal rates in both descriptions.

## 2. How much follows from a clock calibration?

Impose three assumptions at fixed $a$. The scale generator acts by the same real scalar function $h_a$ of the total matter energy on every allowed spectrum, is indifferent to degeneracies, and a weak clock gap $\delta$ probes
$$
 \lim_{\delta\to0}\frac{h_a(m+\delta)-h_a(m)}{\delta}
   =\sqrt{\frac{a}{\alpha m}}
$$
at every energy in a connected open interval. The generator is then forced to be $f_a$ up to a scalar by the mean value theorem. If the derivative of the difference is bounded by $\epsilon(a)$, relative generator gaps have errors at most $\epsilon(a)|m_2-m_1|$. Integrating in $a$ and dividing by $\hbar$ gives a phase error bound for commuting families.

The use of **a single linear generator on all superpositions** is an assumption. The mean-source rule can reproduce the same limiting clock calibration around each sharp background while using a different slope on each preparation. A finite list of calibrated energies does not suffice either. A function can agree in value and derivative at all those points yet differ between them.

## 3. The obstruction to independent rates

For a continuous family of differentiable spectral functions $h_a$ acting on sums of independently variable energies, define the mixed difference for two binary gaps $x,y$ at background $z$,
$$
 D_a(z;x,y)=h_a(z+x+y)-h_a(z+x)-h_a(z+y)+h_a(z).
$$
Changing the relative phase convention separately in each subsystem adds a row and a column to the phase table, which cancel from the mixed difference. For evolution over an interval of scale, the four phases on the free branches factor into local phases exactly when

```math
 \Delta=-\hbar^{-1}\int D_a\,da\ \in 2\pi\mathbb Z .                \tag{3}
```

To prove sufficiency, fix the phase of the first row and first column by local operations. Equation (3) fixes the remaining entry. Necessity follows by multiplying the diagonal entries of the table and dividing by the product of the other two.

If all arbitrarily short intervals and all energy rectangles must factorize, continuity makes the mixed difference vanish pointwise. Dividing by $y$ and taking $y\to0$ gives $`h'_a(z+x)=h'_a(z)`$. Thus the spectral law is affine on every connected probed interval. Conversely an affine law always factorizes. A smooth monotone relabelling of the same scale surfaces leaves (3) unchanged. A clock selecting different physical events is a separate question.

The square-root rule is strictly concave. For two identical gaps $x$ with all energies positive,

```math
 -D_a(z;x,x)
 = 2\sqrt{a/\alpha}\,
 \frac{2 x^2}
 {(\sqrt{z+x}+\sqrt z)(\sqrt{z+2x}+\sqrt{z+x})(\sqrt{z+2x}+\sqrt z)} .
```

This follows by rationalizing the two successive slopes. It is positive for either sign of the gap, so reversing which alternative costs more cannot by itself undo the accumulated phase. Only its value modulo $2\pi$ matters for the final correlation.

Consequently exact independence at fixed volume, a universal linear spectral dynamics and the energy-dependent calibration (1) **cannot all hold** over a continuum of admissible gaps. The constraint makes the common volume a shared dynamical variable. A demand for full independence on that particular slice is an extra physical postulate.

## 4. What could an observer record?

There are two operational ways into the calculation.

* **Change the preparation, keep the same density matrix.** [Forget](Forget.md) derives the diagonal phase law on free intervals from reversible population preservation, ordinary quantum states and the equivalence of discarding an inert label before or after the experiment. Universal comparisons of equal total energies and weak-gap calibration then select (2). A calculation that applies the mean rate separately to each pure member of an ensemble can give two different answers for the same reduced state. It must either give up this operational equivalence or specify additional source data. The mean-source pressure already suggests one such record.
* **Keep the preparation, change the rule for time.** [Return](Return.md) constructs the pair explicitly from positive-energy modes with equal conserved charges. Equality at preparation and readout requires three distinct redshift powers in that family. [Readout](Readout.md) incorporates the preparation and recording pulses into the constraint. The [four-bit calculation](readout.txt) predicts about 98.03% sign agreement under (2) and 50.00% to displayed precision under the common rate. The 75% ideal ceiling on all separable inputs requires trusted complementary measurements and an independent choice of the joint setting. [Order](Order.md) and [Ports](Ports.md) bound both specified second-order readings through all four pulses. The separation survives there. A different marker in Order shows why that agreement cannot be assumed in general.

The stronger [pressure test](Plateau.md) puts the entire difference inside the free interval. Even the full homogeneous stress history in both endpoint windows can be identical for the two free alternatives. A specially chosen local density function realizes the gap. This trades three simple powers for a smooth nonanalytic constitutive law. It proves a possibility under precise assumptions.

Two checks probe what is being compared. [Clock](Clock.md) gives a material clock its own energy and translates the same record between descriptions. Ignoring geometry at a material time and selecting a definite geometry generally give different conditional states. [Tail](Tail.md) asks whether a program arrives at all. A rare high-energy component that hardly appears in the measured distribution can still dominate the calibration of a common rate.

## 5. What the comparison can settle

Two well-known proposals use entanglement as evidence about a gravitational mediator between separated systems. See [Bose and collaborators](https://arxiv.org/abs/1707.06050), [Marletto and Vedral](https://arxiv.org/abs/1707.06036) and the [role of locality in this inference](https://arxiv.org/abs/2411.01285). Here the modes live in one homogeneous cell. Locality of a gate means that it acts on a prescribed tensor factor. There is no spatial separation argument. The square root of the total energy already acts jointly. An engineered diagonal interaction can duplicate its phase table. These predictions therefore cannot identify a nonclassical gravitational mediator.

The choice of physical clock and of how to quantize the constraint matters in quantum cosmology. For background see [Time in quantum cosmology](https://arxiv.org/abs/1612.00353). Our inference applies to the admitted spectra, specified clocks and stated operations. It makes no assertion of covariance under arbitrary choices of time. The gravitational action, quantum state space and measurement rules remain inputs. Homogeneity and flat spatial geometry are restrictions on the model. Nothing in the proof establishes those restrictions from the finite capacity of an observer.

The next test is concrete. Can the device fire its gates by sensing only local fields, with those fields' energy, uncertainty and disturbance included? An answer must preserve the comparison without a separately supplied volume signal. The present calculation specifies what such a device would have to reproduce.
