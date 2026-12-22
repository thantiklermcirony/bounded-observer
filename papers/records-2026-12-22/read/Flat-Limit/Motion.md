[All studies](../../ORDER.md) · [Original source](../../collection/Flat-Limit/Motion.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When a collision outgrows a flat map

[Guide](README.md) · [Four-object theorem](Four.md) · [Data analysis](../../collection/Flat-Limit/lhcb.py) · [Full output](../../collection/Flat-Limit/lhcb.txt)

The test is whether all relative rapidities of three massive tracks and their centre of momentum can simultaneously equal ordinary Euclidean distances. A [Lorentz-equivariant transformer](https://github.com/heidelberg-hepml/lgatr/blob/86d3fb8ab6cbd591c9447a55dc01e553a8b1848d/lgatr/primitives/invariants.py) can work directly with the indefinite inner product. A conventional network with a nonlinear decoder can do so too. The lower bound concerns models that directly identify these relative rapidities with Euclidean distances between one embedding per object.

## The obstruction is forced by momentum conservation

Use units with $c=1$ and the $(+---)$ product. For measured three-momenta $p_i$ and assigned positive masses $m_i$, form future unit four-velocities $U_i=(\sqrt{m_i^2+|p_i|^2},p_i)/m_i$. Let $U_0$ be the future unit vector proportional to the total four-momentum. The distance is $d_{ij}=\mathrm{arcosh}(U_i\cdot U_j)$, the [hyperbolic velocity distance](https://arxiv.org/abs/0805.2240). In the rest frame of $U_0$ write $`U_i=(\cosh r_i,\sinh r_i\,n_i)`$ for unit directions $n_i$.

The flat tangent vectors $v_i=r_i n_i$ obey $\sum w_i v_i=0$ when weights are proportional to $m_i\sinh(r_i)/r_i$ and normalized to sum to one. At zero radius take the limiting value $m_i$. This is exactly conservation of spatial momentum. Their squared separations therefore satisfy

```math
\sum_{i<j}w_iw_j|v_i-v_j|^2=\sum_i w_i r_i^2.
```

Hyperbolic polar length has angular factor $\sinh r$ in place of $r$. Mapping the shortest path to the tangent space with the same polar coordinates shortens it strictly for noncollinear endpoints away from the origin and never lengthens it. Consequently the true left side using $d_{ij}^2$ is strictly larger for a noncollinear event. The contrast $(-1,w_1,w_2,w_3)$ violates the Euclidean condition in [Four](Four.md). The collinear case fits a line with signed rapidities.

**The transition is at noncollinearity**, with no need to await a faster processor or decide what neural architecture to train. The size of the expected failure at a stated tolerance is a second question. The same proof applies to more massive particles as a lower bound. It excludes no models that merely store coordinates as arrays of real numbers.

## Public data calculation

The [LHCb collaboration's teaching sample](https://doi.org/10.7483/OPENDATA.LHCB.AOF7.JH09) contains reconstructed candidates from the 2011 run. The [sample documentation](https://opendata.cern.ch/record/lhcb-4900) distinguishes recorded collisions from phase-space simulation. We used the first 3,000 entries of the MagnetUp data tree in file order, three reconstructed Cartesian track momenta per entry. There was no selection by the outcome. The parent is a calculated centre using the same momenta. We did not require a mass peak, calibrate particle identities, unfold backgrounds or estimate detector uncertainty. The two assignments use [standard charged meson masses](https://pdg.lbl.gov/2025/tables/rpp2025-sum-mesons.pdf).

| Common track hypothesis | Median minimum error | 5th to 95th percentile | Events forcing over 1% | Over 5% |
|---|---:|---:|---:|---:|
| Kaon | 1.247% | 0.073–3.382% | 1,708 / 3,000 | 0 |
| Pion | 2.606% | 0.230–4.734% | 2,457 / 3,000 | 0 |

Every entry exceeded the numerical nonflat threshold with both assignments. The momentum contrast alone detected all cases, with lower median bounds of 1.028% and 1.864%. The optimal distortion did not change beyond $10^{-6}$ after a common boost at speed 0.6. Ordinary distances of the corresponding three-velocity coordinates fit exactly in all control calculations within tolerance.

For the first kaon-assigned event the six rapidities are 2.41611, 0.68337, 2.43587, 2.58296, 4.84783 and 2.77600 in order 01, 02, 03, 12, 13, 23. The optimal contrast is approximately $(-1,0.29477,0.39720,0.30804)$. A flat map can get within 0.8164% and cannot do better to the given precision.

**Interpretation.** The actual recorded inputs make the size of the mismatch concrete. The sign is guaranteed because the reconstruction assumes Lorentz kinematics. This does not independently measure spatial curvature, select the Bounded Observer programme over relativity or prove that the candidate particles all have their assigned masses.
