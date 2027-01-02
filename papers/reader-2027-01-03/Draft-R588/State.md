# What remains invisible, and what can orient a clock?

**Bounded Observer R588 · Written classification and equilibrium consequence**  
[Generator reconstruction](Law.md) · [Earlier equilibrium problem](../Draft-R585/Balance.md) · [Direct observability calculation](state.py) · [Results](state.txt)

Assume a connected configuration graph on $D>1$ complete rank-one labels, the sufficient questions in [Law](Law.md), and the same instruments and drift for an additional **unknown repeatable preparation** $\rho$. Calibrate the motion on prepared labels first. If $\rho$ itself has strictly positive diagonal, complete initial measurements and conditioning can supply those labels. To learn $\rho$ retain other copies without this initial resolution.

## 1. A dichotomy

Use the skew generator $K=-iH$. Call it real in a label basis if phases of the individual labels and an imaginary scalar shift make it real, hence real skew symmetric. Section 4 of Law tests exactly this property. All diagonal differences vanish and all normalized cycle products of $K$ must be real. One spanning tree and its fundamental cycles suffice.

**Theorem.** Conditional on a chosen representative of the reconstructed law, the span of all measurable effects is exactly

* the real symmetric matrices, of real dimension $D(D+1)/2$, in a label basis making $K$ real, or
* all Hermitian matrices, of real dimension $D^2$, otherwise.

In the first case the measured data give exactly the real symmetric part of $\rho$ in that basis, subject to positivity of the full state. In the second they give the entire state. Choosing a different representative of a nonreal law only changes the joint answer by common label phases and, on the reflected branch, complex conjugation of the state. A different energy origin has no effect on $\rho$.

### Proof

Effects of complete final outcomes give all diagonal matrices by linear span. Prepending waits or signed combinations of filters preserves the real span of effects. Taking derivatives adds the adjoint commutator $-L$, which is equivalent to $L$ in a real linear span. The span is closed in finite dimension. Alternatively use positive waits and the finite-grid argument of Law to identify these derivatives.

Use an unordered pair of labels as the name for its two-real-dimensional coherence plane. Projection onto any such plane is available by the signature test. From a label $r$, one application of $L$ and projection onto $`\{r,s\}`$ gives a nonzero vector on every incident transition. Move one endpoint of a pair along any allowed transition to an unoccupied label and project to that new pair. As in Law the map is multiplication by a nonzero complex number, with possible conjugation depending on coordinate order. It is invertible between the two planes.

The graph of unordered pairs under these moves is connected. Swaps along the edges of a connected graph generate every permutation of its vertices by transporting along paths and back. Acting on a two-element set each swap either leaves it unchanged or effects exactly one allowed move. Thus the dimension available at one coherence plane propagates to every plane.

If $K$ is real, every probability effect is real. Each plane nevertheless receives a nonzero real direction by the preceding argument, giving the full symmetric space. If two diagonal entries differ, some edge has unequal diagonal values by connectivity. Holding its projected coherence for one extra generator step multiplies it by a nonzero purely imaginary number. This supplies both directions. If a cycle has nonreal product, launch from a vertex along one edge and, separately, around the other side of the cycle to the same neighbour, keeping the anchor fixed. The ratio of the resulting complex entries is nonreal because reversing the final edge conjugates its phase up to a sign. This again supplies both directions. These possibilities exhaust the cases.

The claim also has a finite constructive form. Choose both initial directions if available, move them to each desired slot by finite paths, and contract the resulting effects with the unknown state. The paths need never repeat an unordered pair. The number of settings may grow very rapidly. No phase reference, pulse or nondegenerate spectral assumption has been introduced.

## 2. Energy orientation from an extra fact

For a nonreal law the two reconstructions reverse

$$
 \Delta=\mathrm{Tr}(\rho H)-\mathrm{Tr}(H)/D .
$$

Consequently an **independently justified** promise $\Delta<0$ selects exactly one reconstruction. This is weaker than requiring a thermal state. For example a passive nonuniform population on a nonconstant spectrum has that sign. Diagonalize the commuting state and Hamiltonian in the passive order, with populations $p_i$ nonincreasing as energies $E_i$ increase. Then

```math
 D\Delta=\sum_{i<j}(p_i-p_j)(E_i-E_j)<0.
```

Every summand is nonpositive and the extreme pair is strict. This applies in particular to a positive finite inverse temperature Gibbs state. Assuming the promise does not prove it. Without it every allowed record is unchanged by $(H,\rho)\mapsto(-\overline H,\overline\rho)$. A state with $\Delta=0$ supplies no choice by this test.

Once oriented, the recovered density matrix can be checked against the entire Gibbs form, including equality within degenerate subspaces. This gives a route different from [R586](../Draft-R586/Thermal.md), which used a single spectrally rich switch. Here we need access to coarse and fine label questions. The energy orientation concerns ordering of energies. It does not reverse a laboratory clock, nor derive a thermodynamic arrow.

## 3. A genuine thermal blind spot

If $K$ is real after choosing phases and a scalar, then $\overline H=-H$. The reflected law is already the same law. For a Gibbs family at inverse temperature $\beta$ the visible part is

```math
 \mathrm{Re}\,\rho_\beta=\frac{\cosh(\beta H)}
 {\mathrm{Tr}\,\cosh(\beta H)} .
```

Indeed opposite energies pair under conjugation. If $H^2$ is scalar, every Gibbs state gives exactly the records of the completely mixed state. A single rotating two-state system with $H=Y$ already has this property. If there are two distinct absolute energies $a>b\ge0$, their visible eigenvalue ratio is $\cosh(\beta a)/\cosh(\beta b)$. Its log derivative for positive $\beta$ is $a\tanh(\beta a)-b\tanh(\beta b)>0$. Thus within the promised Gibbs family $|\beta|$ is identifiable in this case.

Even the promise of passivity alone need not certify Gibbs equilibrium. On three labels take real skew $K$ with $K_{10}=K_{21}=1/\sqrt2$, their negative transposes and all other entries zero. The energies of $H=iK$ are $-1,0,1$. Let $\rho=e^{-H}/\mathrm{Tr}(e^{-H})$. The state $\rho+0.02 H$ has the same trace and all the same records, since the perturbation is imaginary antisymmetric. Its populations remain positive and decreasing. Their outer product differs from the square of the middle population, which is impossible in any Gibbs state on these equally spaced levels. This is a passive, nonthermal alternative.

An extra oriented intervention or a genuinely different observable can change the answer. [Exchange](Exchange.md) gives such a case. A new premise is needed to tell which interventions an embedded observer can physically implement.
