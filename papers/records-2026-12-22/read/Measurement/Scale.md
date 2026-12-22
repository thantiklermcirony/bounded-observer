[All studies](../../ORDER.md) · [Original source](../../collection/Measurement/Scale.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can one change of scale explain the disputed gap?

[Guide](README.md) · [Original comparison](../Charge/Evidence.md) · [Calculation](../../collection/Measurement/scale.py) · [Output](../../collection/Measurement/scale.txt)

**The printed disagreement survives two checks.** The lattice paper used 4.132 in a second calculation. Recomputing the continuum gap gives 4.061116 at the same nominal circumference. A scale change chosen to match the larger number pushes two neighboring predictions outside their quoted lattice errors. The origin of the discrepancy remains open.

## Read the columns first

Let $\ell=m_\infty L$ and $u(\ell)=L[E_1(L)-E_0(L)]$, where $m_\infty$ is the infinite-line mass and $L$ the physical circumference. [Hasenbusch and Horgan, equations (1.2)–(1.8)](https://arxiv.org/pdf/hep-lat/9511004#page=3) halve the box size at each step. In [Table 8, first row](https://arxiv.org/pdf/hep-lat/9511004#page=19) the row label is $\ell=2$ and the two entries are **$u(4)=4.132(10)$ and $u(2)=2.309(10)$**. The [journal version, Table VIII, p. 5085](https://doi.org/10.1103/PhysRevD.53.5075) gives the same pair. This is the $O(4)$ spin model in section 5. The separate $SO(4)$ matrix model uses a different normalization.

The one-loop half step $[1/u+2\log(2)/(3\pi)]^{-1}$ gives the table's 2.5700 from 4.132. Inserting 4.061116 gives 2.5424. This confirms which input the authors used. The half step itself is a perturbative comparison, so it supplies no independent evidence that the input is accurate.

[Tables 6 and 7](https://arxiv.org/pdf/hep-lat/9511004#page=18) show how the measured correlation length sets the scale at $\ell=1$ and give lattice steps to smaller boxes. They do not show the corresponding raw sequence at $\ell=4$. [Shin, Table 4](https://arxiv.org/pdf/hep-lat/9611006#page=21) and [Balog and Hegedűs, Table 4](https://arxiv.org/pdf/hep-th/0309009#page=26) repeat the large-box entry. Counting those reprints as additional measurements would overstate the evidence.

## Recompute the continuum side

Run `python -B scale.py` with NumPy. The script solves the [ground-state equations (26)–(29)](https://arxiv.org/pdf/hep-th/0309009#page=7) and [one-particle equations (103)–(107)](https://arxiv.org/pdf/hep-th/0309009#page=18) of the thermodynamic Bethe ansatz. For level $H=0,1$ the dimensionless energy is

```math
 E_H/m_\infty=H-\tfrac14\int_{\mathbb R}\cosh(\pi\xi/2)\log(1+Y_1^{(H)}(\xi))\,d\xi .
```

The auxiliary chains coincide, so node 1 receives twice the node 2 contribution. For the excited state the source contains $\tanh^2(\pi\xi/4)$. We subtract the known large-volume auxiliary logarithms before iteration, freeze higher nodes at those limits and use even midpoint quadrature. The two runs use 20 and 32 nodes, 120 and 256 cells on $0<\xi<24$ and $0<\xi<40$, and 240 and 560 iterations respectively. All nine gap estimates change by less than $10^{-5}$. The fine unshifted values agree with the published continuum entries to within $2\times10^{-6}$. These are numerical checks of the same equations, with no rigorous truncation bound.

## Shift all three sizes together

The scale test changes the horizontal coordinate to $a\ell$. It leaves the measured product $L[E_1(L)-E_0(L)]$ unchanged.

| Common multiplier $a$ | $u(a)$ | $u(2a)$ | $u(4a)$ |
|---|---:|---:|---:|
| Lattice estimates at nominal sizes | 1.584 ± 0.004 | 2.309 ± 0.010 | 4.132 ± 0.010 |
| 1 | 1.582170 | 2.308726 | 4.061116 |
| 1.016 | 1.593240 | 2.333702 | 4.121793 |
| 1.01868685, chosen to match the last entry | 1.595099 | 2.337908 | 4.132000 |

At $a=1.016$ the largest predicted gap is still below 4.122 while the middle one already exceeds 2.319. On the locally increasing branch a common scale adjustment cannot put both inside those intervals. The fitted multiplier misses the first two central values by 2.77 and 2.89 quoted errors. This diagnostic assumes local monotonicity and omits correlations and unreported systematic errors. It is not a significance test.

[Hegedűs, Tables 1 and 3](https://arxiv.org/pdf/hep-th/0412125#page=16) gives a second integral-equation calculation reaching $\ell=2$. [Balog, Niedermayer and Weisz, Tables 4 and 5](https://arxiv.org/pdf/0905.1730#page=32) measured a doubling step starting at **$u=1$**, a different condition from $\ell=1$. Neither supplies a replacement measurement at $\ell=4$. A direct resolution would require the large-box data and scale setting, or a new lattice calculation controlling both at that size.
