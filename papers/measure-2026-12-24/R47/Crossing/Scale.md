# A large jump can be exchanged for a large change of physical scales

**R47 · What the readout fails to identify**  
[Three crossings](README.md) · [Angular momentum cost](Flux.md) · [Checks](flux.py) · [Results](flux.txt) · [Lean algebra](Passage.lean)

The [flux bound](Flux.md) demands a very large angular momentum transfer for the first specified apparatus. Does a detector with the same near-inversion and the same half-momentum response always require such a jump? The answer is no if the spatial volume and field normalization can change together. The following construction also preserves the expansion estimates on the entire tested interval. It changes the microscopic dynamics.

## 1. A family with identical effective readings within the proved errors

Start with the constants in [the model](../Sky/Model.md), the [three-level design](README.md) and $N=17393\cdot10^{42}$. Choose a positive integer $d$ dividing $N/2$ and set $a=d^2$. Use a new physical torus volume, kinetic coefficient and excitation momentum
$$
 \widetilde V_0=a V_0,\qquad
 \widetilde\kappa=\kappa/a^2,\qquad
 \widetilde N=N/d .
$$
Hold $`K,\Lambda,U_*,s,r_d`$ fixed. Use the same initial common-phase wavefunction at today's volume in the two models. In particular the integer $P$ in that wavefunction stays fixed. The relation $12 K \widetilde V_0\sqrt C=aP$ replaces the old relation with $P$ alone. The notation $\alpha=\log(a_{\rm cosmic}/a_{\rm cosmic,0})$ still refers to relative cosmological scale. The integer multiplier $a$ in this note is a constant.

Since $V\sqrt\kappa$ stays fixed, $\mu$ stays fixed at each $y$. In the squared constraint both the kinetic coefficient and the volume-squared terms are multiplied by $a^2$. For the baseline rotor of momentum one,
$$
 \widetilde R_b=a R_b,\qquad
 \widetilde H_b=\widetilde R_b/(12 K \widetilde V)=H_b
$$
as instantaneous operators. The states generally evolve differently. Simply cancelling the scale in the last equation is insufficient to justify the same observations.

**Evolution check.** In [the moment proof](../Sky/Bound.md) the state now obeys $i\psi'=aR_b\psi$. The derivative estimates on $`\|A\psi\|`$ and $`\|A^2\psi\|`$ are unchanged since $A$ commutes with $aR_b$ at the slice. Replace the correction $L$ in the two moments by $L/a$. Then $i[aR_b,L/a]=i[R_b,L]$. All explicit $L$ and $L'$ errors decrease by $1/a$, the $W$ terms stay unchanged, and the original bounds hold. In particular the same expected inverse and rms bounds apply to the differently evolved packet. This uniform estimate makes no claim of pointwise phase agreement between microscopic states.

## 2. The crossing instrument survives

Each additional rotor of momentum $\widetilde N$ contributes $a^2\widetilde N^2/s$ in the squared constraint. Divide by $24 K \widetilde V$ to obtain precisely the old proper energy $k y^3$ since $a\widetilde N^2=N^2$. For the [electric levels](Flux.md) keep flux integer $m$ fixed and choose $\widetilde g^2=a^{1/3}g^2$ as $\widetilde\ell_0=a^{1/3}\ell_0$. This preserves $k y$. In each theory the same two settings can then be run without retuning.

Use the same proper-energy pulse matrices on the relabelled states at the same relative volumes. For any eigenvalue $m_{\rm drive}$ of the added operator the small ratio controlling the linearization is
$$
 24K\widetilde V m_{\rm drive}/\widetilde R_b^2
 = (24K V m_{\rm drive}/R_b^2)/a .
$$
Thus the [window proof](Windows.md) still applies. Both tag probabilities have the same bounds. This is an indistinguishability result at the stated tolerances. A more accurate or different experiment might distinguish the models.

## 3. What changed physically

For $d=N/2$ the new excitation momentum is **two**, and the second experiment uses one. With $m=2$ the three electric labels occupy at most six units per angle. The third rotor needs to move only two steps. The original lower bound concerned a target $N$ steps away. Here the target itself has changed.

| Quantity | Original | Last member of the family |
|---|---:|---:|
| First probe momentum | $1.7393\cdot10^{46}$ | 2 |
| Torus volume relative to original | 1 | $7.563\cdot10^{91}$ approximately |
| Kinetic coefficient relative to original | 1 | about $1.75\cdot10^{-184}$ |
| Proper small-oscillation frequency relative to original | 1 | about $7.563\cdot10^{91}$ |
| First setting, probability of tag one | above $1-1.13\cdot10^{-10}$ | same lower bound |
| Second setting, probability of tag one | $0.1464466$ within $10^{-5}$ | same interval |

These changes are not a relabelling of units. The ruler and $K$ were held fixed. The construction may move the example well outside any domain where the effective theory is trustworthy. It keeps the global switches and their calibration. A low angular harmonic does not imply local implementation. The [hidden-bit limit](../Meter/README.md) used the original normalization. Its numeric bound cannot be transferred unchanged, since a single relative quantum now carries a different proper energy.

**A way to separate the models.** At the same $y$, compare the proper energy difference of momenta zero and one, using a calibrated physical reference independent of the crossing design. The result in ruler units is multiplied by $a$. The small-oscillation frequency is also multiplied by $a$. An independent measurement of either would remove this particular scale freedom. The weighted expansion measurements and two tag probabilities alone do not select it.
