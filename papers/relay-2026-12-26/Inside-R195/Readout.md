# Can an observer test energy balance without timing the event?

**Daniel John Murray · Bounded Observer · R195 · Conditional finite quantum models**

[Guide](README.md) · [Two readers](Retain.md) · [Calculations](readout.py) · [Replay](readout.txt) · [Earlier marker and order test](https://github.com/thantiklermcirony/bounded-observer/blob/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/relay-2026-12-25/Inside-R184/Main.md)

Imagine replacing one link in an instrument with the physical process under test. If the two instruments have identical first, second and third energy moments, could the process still change the energy assigned to the moving parts? **Yes. The fourth moment detects exactly that difference** in the model below. The instrument's complete energy stays conserved throughout.

For the physical background generator we can dispense with an assigned list of energy phases. For another observer's proposed energy we still need a physical coupling that senses their proposed quantity. Two independent checks use thermodynamic populations and the ratio of two internal readouts. The latter needs no selected observation time. All three tests make assumptions about apparatus design.

## 1 · The first three moments are blind

Let $H_0$ be any finite Hermitian background Hamiltonian on $n$ modes. Include the systems and any sources, records and interactions whose energy the proposed process should conserve. Write $B=H_0+cI$ with a common choice of energy zero. Let $A$ be any Hermitian quantity in energy units, $g>0$ a known hopping strength, $U$ a fixed unitary and $I$ the control link. Use a two-state marker and stationary program labels $`V\in\{I,U\}`$ and $`s\in\{-1,0,1\}`$. The full programmed blocks are

```math
 H(s,V)=\begin{pmatrix} B+sA & gV^\dagger\\ gV & B-sA\end{pmatrix}.
```

A single time-independent Hamiltonian is the direct sum of these blocks. A shift with $`\min\mathrm{spec}\,B\ge\|A\|+g`$ suffices for positivity. The physical assumption is the availability of the **same reversible amplitude** as a hopping matrix when the marker changes, with its adjoint on return. This is stronger than access to a black box which outputs a probability. No sequence of operations has to be triggered at externally assigned instants.

Let $m_k(s,V)=\mathrm{tr}(H(s,V)^k)/(2n)$, the energy moments under uniform spectral weighting, including degeneracies. This weighting is obtained by a maximally mixed input within each program. Let $D_s=m_4(s,U)-m_4(s,I)$. Then

```math
 \boxed{-D_0=\frac{g^2}{n}\|[U,H_0]\|_F^2,\qquad
 \frac{D_++D_-}{2}-D_0=\frac{g^2}{n}\|[U,A]\|_F^2.}
```

Neither identity assumes any pair of $U,H_0,A$ commutes. The first needs only the two untagged programs. The second separates the proposed tag from whatever the physical background is doing, provided swapping links and reversing the sensor leave that background unchanged.

**Proof.** Put $P=B+sA$ and $Q=B-sA$. In $H^2$ the diagonal blocks are $P^2+g^2I,Q^2+g^2I$ and the lower off-diagonal block is $g(VP+QV)$. The first two traces are independent of $V$. The third is $\mathrm{tr}(P^3+Q^3+3g^2(P+Q))$. Taking the squared Frobenius norm of $H^2$ gives

```math
 D_s=\frac{g^2}{n}\left(\|UB+BU+s(UA-AU)\|_F^2-4\|B\|_F^2\right).
```

Use the parallelogram identity first on $UB,BU$, then on opposite signs of the tag. All lower moments cancel, so the contrast tolerates a **common** additive shift. Program-dependent offsets can corrupt it.

In an eigenbasis of $A$ with eigenvalues $a_j$ the squared norm is $\sum_{ij}|U_{ij}|^2(a_i-a_j)^2$. Exact zero identifies equality on every supported transition. There is no assumption that eigenvalues are distinct. Rotations within a degenerate energy space are invisible. Finite precision constrains a weighted sum. A weak transition with a large discrepancy can escape detection.

For one matched sector with $[B,A]=[B,U]=0$ there is also a single-launch variant. Prepare the upper marker in a common eigenmode $j$ of $A,B$. Subtract the known background energy $B_j$ in the measured spectral variable. The variance of $(H(1,U)-B_j I)^2$ in this state equals $g^2\sum_i |U_{ij}|^2(a_i-a_j)^2$. Squaring the shifted generator on the invariant $B_j$ block gives upper component $(a_j^2+g^2)|j\rangle$ and lower component $g[U,A]|j\rangle$. The second component supplies exactly the variance.

### A possible internal pointer

Uniform spectral moments require preparation and energy readout. A finite design makes the readout assumption explicit. For one block $H$ choose a known bound $`W\ge\|H\|`$, $W>0$. Put $F=H^2/W^2$ and $G=\sqrt{I-F^2}$. Add a three-position pointer with initial position $0$, and use

$$
 H_{\rm all}=I_3\otimes H+kI+
 k\big(|1\rangle\langle0|\otimes F+|2\rangle\langle0|\otimes G+\text{adjoints}\big),
 \qquad k>0 .
$$

The coupling commutes with $I_3\otimes H$, has norm $k$ and has mean zero at launch. The extra $kI$ places the pointer contribution above its floor. The launch-to-output map $(F,G)^\top$ is an isometry. In units $\hbar=1$, the output probability is $\sin^2(kt)$ for every spectral value. Conditional on obtaining an output, the probability of 1 on the mixed input is $m_4/W^4$. A fresh single query at any time distribution gives the same ratio when the yield is positive and both outcomes are treated alike.

This example pays for the readout through engineered functions of the Hamiltonian. Constructing $G$ may demand its spectral calibration. The first contrast removes a phase table from the **comparison**, while this particular pointer can reintroduce spectral knowledge at the **readout**. The next two designs avoid that nonlinear pointer. None derives the initial state, signal collection, irreversible copying or a free reset.

## 2 · An equilibrium alternative with opposite signs

Suppose instead that the combined program and apparatus are prepared in a Gibbs state at inverse temperature $\beta>0$, with equal program multiplicities and no hidden differences in program energy. Program probabilities are proportional to $`Z(s,V)=\mathrm{tr}\,\exp(-\beta H(s,V))`$. Counting the program label commutes with the generator.

**Actual background.** The process program has at most the weight of the control,

```math
 Z(0,I)-Z(0,U)\ \ge\
 \sinh^2(\beta g/2)\|[e^{-\beta B/2},U]\|_F^2 .
```

Equality of the two populations holds exactly when $[U,B]=0$. To see this, write $X=-\beta\mathrm{diag}(B,B)$ and $`Y=-\beta g\left(\begin{smallmatrix}0&U^\dagger\\ U&0\end{smallmatrix}\right)`$. The established trace inequality at powers 2 and 4 gives

```math
 \mathrm{tr}\,e^{X+Y}\le\mathrm{tr}\!\left[(e^{X/2}e^{Y/2})^2\right]
 =\mathrm{tr}(e^Xe^Y)-\tfrac12\|[e^{X/2},e^{Y/2}]\|_F^2 .
```

Here the middle trace denotes the trace of the squared product. See [Jakšić and collaborators, Corollary 2.3 and Exercise 2.8](https://arxiv.org/pdf/1106.3786#page=38). The product trace is $`2\cosh(\beta g)\mathrm{tr}\,e^{-\beta B}=Z(0,I)`$. The two off-diagonal blocks of the commutator give the displayed bound. The exponential strictly separates distinct eigenvalues of $B$.

**Candidate tag.** Suppose now $[B,U]=[B,A]=0$ and take both signs with equal program multiplicities. Let $\bar Z(V)=(Z(1,V)+Z(-1,V))/2$. This time the process program has at least the control weight,

```math
 \bar Z(U)-\bar Z(I)\ \ge\
 \frac{\beta^4 g^2}{12}\mathrm{tr}\!\left(e^{-\beta B}[U,A]^\dagger[U,A]\right).
```

Equal weights are equivalent to $[U,A]=0$. Work in each degenerate block of $B$ separately, where its weight is scalar. Removing that scalar generator leaves $M=H(1,U)-\mathrm{diag}(B,B)$. The other sign gives $-M$ up to conjugation by the marker sign, so averaging gives the trace of $\cosh(\beta M)$. In the marker and $A$ eigenbasis the diagonal of $M^2$ repeats $a_j^2+g^2$ twice, exactly the control spectrum of $M^2$. For each integer $r\ge1$ the diagonal element of $(M^2)^r$ dominates the $`r`$th power of the diagonal element of $M^2$, by convexity applied to its spectral weights. Every power in the cosh series therefore contributes a nonnegative difference. The $r=2$ difference alone gives the bound by the off-diagonal norm of $M^2$.

There is a serious trap. A conserved program label cannot equilibrate its own populations under this block-diagonal evolution. A separate preparation mechanism sampling the **global** Gibbs state would have to be justified, including any bath or residual couplings. Preparing equal populations by hand, taking $\beta=0$ or compensating the difference with a program offset can all imitate agreement. Equilibrium alone does not force the two counts to match.

## 3 · An untimed ratio from a second physical specimen

A different design uses a **linear** transducer and an unchanged reference specimen. Assume $H_0\ge0$ and $A$ have a common eigenbasis and $[U,H_0]=0$. Prepare two specimens in the same chosen mode $|j,j\rangle$. Each carries its own background energy. This requires repeatable preparation of the label, with no operation copying an unknown state. Define

$$
 L=H_0\otimes I+I\otimes H_0,\quad V=U\otimes I,\quad
 T=A\otimes I-I\otimes A .
$$

The marker has a start, a junction, a reference output and a difference output. It measures the two specimens through identical linear couplings of opposite sign. Its Hamiltonian is

```math
 H_{\rm twin}= I_4\otimes L+C I+\lambda K,\qquad
 K=\begin{pmatrix}
 0&gV^\dagger&0&0\\
 gV&0&gI&T\\
 0&gI&0&0\\
 0&T&0&0
 \end{pmatrix}.
```

The free energy $L$ commutes with every link. For $W_A=\max a_i-\min a_i$ put $\Omega=\sqrt{2g^2+W_A^2}$. Grouping the junction against its three neighbors gives $`\|K\|=\Omega`$. Use either $\lambda=1$ or an equal mixture of orthogonal rate labels $\lambda=1,\sqrt2$ with $`C=\sqrt2\,\Omega`$. This common shift suffices for positivity. At launch the full mean is $`2(H_0)_j+C`$, the coupling mean is zero and its variance is $\lambda^2g^2$. The Hamiltonian includes measurement backflow and the reference energy. Any additional work stores must be included before applying the model.

Strip the common free evolution. For a resolved outgoing mode $i$ put $\delta=a_i-a_j$ and $\omega=\sqrt{2g^2+\delta^2}$. Differentiating the junction amplitude twice gives a harmonic oscillator with frequency $\lambda\omega$, initial value zero and derivative $-i\lambda g U_{ij}$. Integrating the two outgoing links gives amplitudes

$$
 r_{ij}=-\frac{g^2 U_{ij}}{\omega^2}\big(1-\cos(\lambda\omega t)\big),
 \qquad d_{ij}=\frac{\delta}{g}r_{ij}.
$$

Thus, whenever that pair appears at an output,

$$
 \Pr(\text{difference}\mid i,j,\text{output})=\frac{\delta^2}{g^2+\delta^2}.
$$

The ratio survives common timing uncertainty for each pair. It loses the sign. One rate can miss a transition at a revival. Both ideal rates cannot miss a supported transition simultaneously at any common $t>0$, since their ratio is irrational. Near returns can still make the yield arbitrarily small. No exact irrational construction is needed in a controlled window. For the slow branch alone and $\pi/(2\Omega)\le t\le\pi/\Omega$, the bound $1-\cos x\ge2x^2/\pi^2$ gives $|r_{ij}|^2\ge(g/\Omega)^4|U_{ij}|^2/4$.

A common read time, reliable mode identification, equal reporting efficiencies, known sensor gain relative to $g$ and one snapshot per fresh launch are assumptions. The marker itself supplies the two records. Its outputs can later move back, and projectors onto those outputs need not commute with the interacting Hamiltonian. An extra instrument that traps them or repeatedly monitors them changes the model. A readiness check that selects the two outcomes differently can bias the ratio.

## 4 · What would count as evidence?

Use the R193 three-mode example. The baseline has equal energies and $U$ is the unitary three-point Fourier matrix. A proposed geometry displaces the third mode by $9/32$ only in two of the thirteen tests. Use $g=1$ and subtract a common tag offset. In those two tests the signed fourth-moment contrast equals $9/256$. At $\beta=1$ the signed tag program odds are about $1.00104123$. A separate model putting the same discrepancy in the background gives odds $0.99900679$. The small changes make uncontrolled program energies important.

In the twin design a specified mismatched pair has conditional difference probability $81/1105$. With zero difference flags in $m$ independent accepted trials, a preassigned one-sided bound at error probability $\alpha$ is $|\delta|\le g\sqrt{\alpha^{-1/m}-1}$. Allocating $0.05/13$ to each of thirteen specified comparisons takes **74 accepted pairs per comparison** to exclude this particular gap if no flags occur. Starting runs can be far more numerous. Additional pairs and calibration uncertainties require their own allowance. These are synthetic design numbers.

A battery offers a failure control. Swap $|01\rangle$ and $|10\rangle$ between identical two-level systems of unit gap. The signed contrast at $g=1$ is $1/2$ for the receiver and zero for the complete energy. A partial tag would discover a real transfer and could misidentify its cause. The R194 restriction on hidden energy supplies still applies when its strict draw and finite-level assumptions hold.

**Connection to geometry.** For fixed matched modes and a fixed process, zero contrasts for every required generator can supply the balance equations of R193. The transfer rank, free frame law and identification of the **same** experiment must be established separately. Programming a linear combination of charges tests that combination. It gives no independent evidence that a moving observer has that Hamiltonian. An active boost of the specimens would require a different physical process with momentum, recoil and work accounted for. These devices address the internal readout and leave the origin of the frames open.
