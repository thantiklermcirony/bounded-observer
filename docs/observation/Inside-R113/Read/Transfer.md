[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R113/Read/Transfer.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# From phase to an internally written label

[R113](../README.md) · [Phase readout](README.md) · [Small examples](../../../../papers/observation-2026-12-24/Inside-R113/Read/transfer.py) · [Results](../../../../papers/observation-2026-12-24/Inside-R113/Read/transfer.txt)

**What assumption makes a record readable?** The density-controlled clocks stop accumulating phase. A further operation is needed to put the result into the basis of a memory another reader can inspect. Here is an exact optional interaction in the continuum action. The choice of that interaction carries physical information.

## A finite target operation

On the joint registers write $P_k$ for the product Fourier projectors, where $k$ is a tuple of finite labels. Choose a fixed function $d(k)$, either the tuple itself or a finite encoding of the rounded [twelve-step estimate](../Decode/README.md). Complete the decoding rule on every possible input, for example by unwrapping each label to the signed unit interval then clipping to $[0,0.31]$. Choose a blank memory with distinct orthogonal codewords for all outputs. Let $S$ add one cyclically on that memory. Then
$$
 U=\sum_k P_k\otimes S^{d(k)}
$$
is unitary. For a blank input the probability of memory label $a$ equals the sum of the probabilities of $P_k$ over $d(k)=a$. Keeping more copies just replaces the shift by a product of shifts on more blanks. These outputs are correlated. This does not provide independent copies of an arbitrary quantum state. For the three estimates with grid $10^{-7}$, $27+30+24=81$ output bits suffice even with separate fixed-width fields. This is a count of logical degrees of freedom, excluding the apparatus implementing the function.

## A local transport law

Equip the element with the enlarged register and memory state $\psi$ in the [material action](../Material/README.md). Assume the blank degrees of freedom are degenerate and their rest energy is already budgeted. Take a Hermitian spectral logarithm $G$ with $e^{-iG}=U$ and $`\|G\|\le\pi`$. Let $\alpha(s)$ be a smooth step from zero to one supported in its variation between $s=0.12$ and $s=0.14$. Both thresholds are later than $w_2$. Couple the internal basis to the changing scalar density by replacing $\partial_\mu\psi$ in the kinetic term with
$$
 D_\mu\psi=\partial_\mu\psi+iG(\partial_\mu\alpha)\psi .
$$
Use its adjoint in the conjugate term. This adds $-J^\mu(\partial_\mu\alpha)\langle G\rangle$ to the action density with the conserved number current density $J^\mu$. It is a **postulated** local derivative coupling. In proper time the state obeys
$$
 i\dot\psi=(H(s)+\dot\alpha G)\psi .
$$
The duration of the step need not be calibrated. After the clocks stop $H=m_0 I$ and the transport is $\exp[-i(\alpha_{\rm end}-\alpha_{\rm start})G]$, up to a common phase. A complete forward traversal writes the label. A reverse traversal can undo it. On the expanding solutions the thresholds are reached because $V H_i$ are nondecreasing and initially positive, so $V'=V\theta$ in proper time stays at least $6\theta_0$. In particular $s=0.14$ occurs by time $0.32$. Above it the memory and clocks undergo only a common phase under the isolation assumption.

## Stress, physical significance and the choice of basis

There is a stringent check on the proposed coupling. Put $\varphi=e^{i\alpha G}\psi$. Then $D_\mu\psi=e^{-i\alpha G}\partial_\mu\varphi$. Conjugation leaves $H$ unchanged because $\alpha=0$ before the clocks stop and $H$ is scalar afterwards. Thus the transported action in $\psi$ equals the original enlarged action in $\varphi$. Varying the density or metric at fixed $\psi$ adds only the internal Euler–Lagrange variation and a boundary term, which vanish on shell for compactly supported variations. There is no extra mean gravitational source from this ideal transport. This is a field redefinition argument, including the metric dependence of $s$. Simply adding a time-dependent energy to the stress would give an inconsistent result.

The connection on this one-dimensional density path is pure gauge. **The measurable content is the relative orientation of the preparation, transport and the terminal memory observable.** For a terminal effect $R_a=I\otimes|a\rangle\langle a|$ in the material basis the same experiment in the transformed variables uses $U^\dagger R_a U$. If all apparatus observables are instead transported with the state, the effect cancels and a blank stays operationally blank. The model must independently specify which material labels a subsequent reader actually couples to. The construction is an existence result for relative records, with the transfer rule supplied. It does not explain the engineering of that rule, manufacture of an 81-bit pointer at fixed mass, selection of a unique measurement basis, or an absolute collapse.

There is a related conservation distinction. A permanently enforced nondegenerate number charge would forbid a number-coherent Fourier read without further resources. In this model we postulate no such additional charge. The energy levels are degenerate when the register is read, so commutation with the frozen internal energy imposes no restriction on the terminal unitary. The changing medium and phase-coherent initial preparation are still resources. Degeneracy alone does not specify which read is made.

Run **python -B transfer.py** for eight small readers with both full labels and coarse outputs. The script checks the spectral generators, probabilities, endpoint dependence and reversibility. It does not synthesize the large decoder.
