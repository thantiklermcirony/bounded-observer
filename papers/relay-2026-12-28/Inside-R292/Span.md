# Which questions are enough when controls are limited?

R292 · [Guide](README.md) · [Sharp binary law](Reading.md) · [Private rotations](Instruments.md) · [Linear calculation](menu.py)

This is the finite-menu form. At a specified contact a setting $s$ gives an instrument with completely positive branch maps $M_{sb}$ on the same register. The sum over answers $b$ is trace preserving. Assume only this declared action reaches the device, arbitrary private memory on the device side, free classical choice of setting, and no other action by the observer. The target is the terminal bit law when every inserted instrument is replaced by the identity channel.

## A finite test and an exact cost [P]

Use the following real linear program at each contact. All map equalities include action on arbitrary references.

```math
 \gamma=\min\left\{\sum_s c_s:\quad
 \sum_{s,b}u_{sb}M_{sb}=\mathrm{id},\quad |u_{sb}|\le c_s\right\}.
```

1. If any contact is infeasible, two finite processes can agree for every recorded experiment and disagree on the target.
2. Otherwise let $\Gamma=\prod_i\gamma_i$. For every pair of processes their difference in target probability is at most $\Gamma$ times the largest total variation distance of their complete recorded transcripts, maximized over allowed policies for one run. **The constant is exact**, even against adaptive classical choice of the settings.
3. A single randomized policy gives a sign of mean $(2p-1)/\Gamma$. This supplies a worst-case procedure. For general menus the sharp distance ratio need not give the entire statistical experiment over the full parameter interval.

For the upper bound choose setting $s$ with probability $c_s/\gamma$, skipping zero terms. On answer $b$ generate a private sign of mean $u_{sb}/c_s$. The resulting signed average map is $\mathrm{id}/\gamma$. As in [the binary case](Reading.md), multiply the signs and the terminal sign. The success probability of a classical postprocessing cannot differ by more than the total variation of its input. Signed simulation of the identity therefore gives the bound. Necessarily $\gamma\ge1$, also seen by taking the trace on a state.

## Why no adaptive policy beats the ratio

In finite dimensions the dual program maximizes $F(\mathrm{id})$ over real functionals on Hermiticity-preserving maps with

$$
 \sum_b |F(M_{sb})|\le1\quad\text{for every }s .
$$

Indeed a unit budget on one setting allows each coefficient independently in $[-1,1]$, giving exactly that support function. The convex hull over settings gives the primal unit ball. Separation in its span proves equality and an attaining functional, which can be extended to the full space. If infeasible, a functional vanishing on every allowed branch but nonzero on the identity exists.

Write each functional as $F_i(M)=\mathrm{Tr}(H_i J(M))$ on normalized-input Choi matrices with $H_i$ Hermitian. Present one half of a maximally entangled pair per contact, storing all returns. For sufficiently small $\delta>0$ the two effects

$$
 E_\pm=(I\pm\delta\bigotimes_i H_i)/2
$$

are valid candidate effects for the terminal yes event on two different devices. On a fixed branch history the **joint** probability difference for that history and yes equals $\delta\prod_i F_i(M_{s_i b_i})$. For no it is the negative. The probabilities before the terminal measurement are identical. Sum absolute values backwards through any decision tree. The dual inequalities bound transcript total variation by $\delta$, including randomized choices, while the target difference is $\delta\Gamma$. In the infeasible case use the annihilating functional at one contact and normalized trace on the others. All transcript differences vanish, and the target difference is nonzero.

This argument is related to the restricted process reconstruction of [Milz, Pollock and Modi](https://arxiv.org/abs/1610.02152) and the signed channel costs studied by [Takagi](https://arxiv.org/abs/2006.12509). The retained branch record matters here. Coefficients for one setting share a single cap. The proof does not require the different branches to be available as selectable channels.

## A check on two weak readers

For the two Lüders instruments of [the seven-reading example](Instruments.md), sum the two outputs of each instrument. In the fixed common basis they preserve the diagonal and multiply the off-diagonal by $4/5$ and $3/5$ respectively. Twice the first map minus the second is the identity. This proves cost at most three **without** private rotations. The dual functional with matrix $3\Phi-17(I-\Phi)$ has value three on the identity. A flag with overlap $t$ contributes its weight times $3t-17(1-t)$, namely plus or minus its weight. The dual is feasible even with arbitrary conjugations. Hence the exact ratio is $3^L$.

In fact on the subinterval $|2p-1|\le(3/17)^L$, the exact sign experiment is recovered. Use the terminal sign observable $(2p-1)\bigotimes_i (3\Phi_i-17(I-\Phi_i))/3^L$, where the denominator applies once to the entire tensor product. Its norm is at most one. On each transcript its conditional mean is $(2p-1)/3^L$ up to a known sign. Conversely the signed procedure achieves that mean for every process. This local interval can shrink rapidly. Exact identification with infinite data and useful precision at finite cost are distinct.

The [numerical checks](menu.txt) compare cyclic projectors, a single weak strength and two strengths. The proof uses exact witnesses. The floating point optimizer is a diagnostic.
