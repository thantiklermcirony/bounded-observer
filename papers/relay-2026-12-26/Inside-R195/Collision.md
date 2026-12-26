# A closed exchange that tests ten frame settings

**Daniel John Murray · Bounded Observer · R195 · Finite model**

[Guide](README.md) · [Clock reconstruction](Scale.md) · [Internal readout](Readout.md) · [Calculation](collision.py) · [Results](collision.txt)

**Nine settings can agree exactly while the tenth fails for every relative clock calibration.** Here two particles exchange momentum on their mass shells. Both candidate worlds conserve laboratory energy and momentum, including the modeled readout. Under a common geometry all ten settings agree. Changing one angle leaves a measurable obstruction at the ordered pair of steps that probes it.

This is a finite interaction in momentum space, with supplied energy laws, a common laboratory momentum label and engineered couplings. It provides an existence example for the rank test. The frame changes are passive assignments to measured modes. No spatially local scattering field, moving laboratory or common spacetime has been derived.

## 1 · Two distinguishable species of mass three

Allow each species nine canonical momenta. The first group contains zero and the three signed pairs

$$
 \pm u=\pm(3,1,9),\quad \pm v=\pm(3,9,1),\quad \pm w=\pm(0,0,4).
$$

The second group contains $\pm(1/6,1,0)$. Define

$$
 E_X(p)=\sqrt{9+|p|^2},\qquad E_Y(p)=\sqrt{9+|Sp|^2}.
$$

The common model has $S=I$. In the alternative model use $S(x,y,z)=(x,(-3x+5y)/4,z)$. On the first group the respective energies at zero, $u,v,w$ are $3,10,10,5$ for both species in both models. On the second group they are $19/6$ for $X$ and $77/24$ for the alternative $Y$. Thus the alternative already has a distinct dispersion on the finite list. The new test asks whether private calibrations could still reconcile the **changes** across all frames.

On the 81 product modes $|p,q\rangle$ let $U$ exchange the two momenta within a group and fix inputs from different groups. This involutive permutation has 44 off-diagonal transitions and 37 fixed inputs. Each momentum occurs in an exchange. Within each group $E_Y-E_X$ is constant. Hence $U$ commutes with the bare total $H_0=E_X(p)+E_Y(q)$ and all components of $P=p+q$. The time-independent positive Hamiltonian $H_0+h(I-U)$, $h>0$, mixes each exchange pair with transition probability $\sin^2(ht)$ after time $t$ in units $\hbar=1$. The marker construction below uses $U$ directly as a hopping link.

## 2 · A difference visible only in a pair of steps

Use private momenta $p$ for $X$ and $Sp$ for $Y$. The three move vectors are $(3/4)e_i$ for $X$ and $(3/4)S^{-\top}e_i$ for $Y$. All have $c_i=5/4$ and pair with the incoming private momentum to give $P_i=3p_i/4$. Apply the [free-sector formula](Scale.md) to outgoing and incoming labels separately. The replay checks each private mass shell and the inverse rule after every step. The transformed labels need not themselves be allowed input modes.

The starting energy differences and the single forward and inverse changes balance. On the three transfers $|0,q\rangle\to|q,0\rangle$ with $q=u,v,w$, the determinants of the $X$ columns $[E,A_i,A_j]$ are $27,36,27$ in cyclic order. The $Y$ columns are their negatives. This verifies the required triple rank $3(N-1)=3$ for both models.

Only $g_{12}$ differs, from zero to $27/80$. Indeed the first two alternative unit directions have dot product $3/5$. The ordered settings $2\to3$ and $3\to1$ still pass. In $1\to2$ the coefficient of energy is $c_1c_2+g_{12}$ and the coefficient of $P_1$ is $c_2+g_{12}/(1+c_1)$. Two of the supported exchanges now give the following changes.

| Input and output | $X$ gain | Alternative $Y$ loss |
|---|---:|---:|
| $(u,v)\to(v,u)$ | $6$ | $6$ |
| $(0,w)\to(w,0)$ | $25/8$ | $19/5$ |

The ratios within the two columns are $25/48$ and $19/30$. They differ by $9/80$, unaffected by any positive rescaling of either column. No common relative weight fits both processes. The squared ratio of each column can also be read as the ratio of difference-to-reference odds on the two launches with that sector alone tagged, provided its gain relative to the link is fixed across the launches.

## 3 · Put the apparatus inside the calculation

For a setting let $A$ be the diagonal sum of the two assigned energies with the second weighted by $r>0$. Programming this observable assumes access to those energy labels. The [signed marker](Readout.md) at unit link strength gives contrast

$$
 \frac1{81}\sum_j (A_{Uj}-A_j)^2.
$$

The calculation evaluates the signed traces directly over all 81 two-state blocks, including fixed inputs. It uses $r=1$ for the ten-setting comparison. In the twin design take two copies of the full 81-mode system. The twin stays in $k$. Write $`H_j=(H_0)_j`$. For each junction mode $i$, take start $Ui$ and junction, reference and difference modes all $i$, on distinct marker states. This partitions the entire $4\cdot81^2$ dimensional space into four-state blocks. In each block use

```math
 H_{\rm all}=(H_i+H_k+C)I+\ell K,\qquad
 K=\begin{pmatrix}
 0&1&0&0\\
 1&0&1&A_i-A_k\\
 0&1&0&0\\
 0&A_i-A_k&0&0
 \end{pmatrix}.
```

The marker states and stationary program labels carry zero momentum and equal bare energy. Each block carries the same canonical momentum $P_i+P_k$ throughout. The program rates are $\ell=1,\sqrt2$ with $C=200$ sufficient for all unit-weight tests. For different weights choose $C\ge\sqrt{2}\sqrt{2+(\max A-\min A)^2}$ uniformly over the chosen list.

There is no bare energy difference to fund within any allowed hop. The coupling energy has zero initial mean and variance $\ell^2$ in the launch state. Its mean stays zero since it commutes with the bare total. The twin energy and the constant lift $C$ count in the complete generator. Adding an arbitrary multiple of $CI+\ell K$ to the candidate sum of both specimen tags cannot cancel its commutator with $H_{\rm all}$, because that extra term commutes with the generator. In the common model a passive total energy can include the interaction with the same energy coefficient as the bare matter and the corresponding linear total momentum term. No claim of costless preparation, stopping, lasting memory, resetting or active acceleration follows.

## 4 · What could be excluded by counts?

Prepare identical modes $j,j$, so $k=j$ and the junction mode is $i=Uj$. For a recorded output the conditional difference probability is $\delta^2/(1+\delta^2)$ with $\delta=A_i-A_j$ in link units. This is the [untimed ratio](Readout.md). The calculation evolves the four-state blocks for every such launch in both models and at both rates. Output yield can still be low.

Fix the first sector's gain to one in link units. At the two witness inputs the gaps are $6(1-r)$ and $25/8-(19/5)r$. The smallest possible larger absolute gap is $81/196$ at $r=365/392$. A different minimization, by projecting $(6,25/8)$ on $(6,19/5)$, gives

$$
 \min_{r>0}\big(\delta_1^2+\delta_2^2\big)=6561/20176 .
$$

With eleven independent accepted outputs per input, one fixed relative gain and equal detection efficiencies, the chance of no difference flags in this specific alternative is bounded by

$$
 \big[(1+\delta_1^2)(1+\delta_2^2)\big]^{-11}
 \le (1+6561/20176)^{-11}<0.04519.
$$

This synthetic exclusion assumes a calibrated first coupling relative to the link. If both couplings can shrink together, the exact mismatch of ratios remains but no uniform finite count bound follows. The model tests the proposed assignment of charges. Actual frame observations would require a separate argument connecting that assignment to independently operated clocks.
