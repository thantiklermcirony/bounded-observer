# The same three lists, paired differently

**R179 · A finite test of the association between a coupling and a mode**  
[Guide](README.md) · [Resonance theorem](Resonance.md) · [Spectrum §4](Spectrum.md#4-unique-inversion-including-repetitions-and-harmonics) · [Rational checks](pairing.py) · [Recorded output](pairing.txt)

Suppose an observer already knows every wave number, every coupling and even every product of coupling and wave number. Can the observer tell which coupling goes with which wave? In this finite model the three unordered lists can all agree for two distinct laws. A single autonomous resonance comparison separates them.

Use three independent real modes, one per coupling, and $k_0=3\sqrt2/4$. These labels A and B refer to the following new example.

| $k_i/k_0$ | $b_i$ in A | $b_i$ in B | $b_i k_i/k_0$ in A | $b_i k_i/k_0$ in B |
|---:|---:|---:|---:|---:|
| $1/2$ | $1/16$ | $1/8$ | $1/32$ | $1/16$ |
| $1$ | $1/8$ | $1/32$ | $1/8$ | $1/32$ |
| $2$ | $1/32$ | $1/16$ | $1/16$ | $1/8$ |

**Result.** Use the common rest preparation, launch and position gate below. Conditional on acceptance the visible ground-state probability is **above 0.929 in A and below 0.007 in B**. With exact tuning the A lower bound rises above 0.946. Acceptance exceeds 10% in both laws. These are bounds for the entire oscillator ladders in either Hamiltonian of [Resonance §1](Resonance.md).

## 1. What cannot tell these laws apart

The free rest Hamiltonian and its hidden vacuum are identical. So are all symmetric functions of the $b_i$ alone. In particular $\sum_i b_i^2=21/1024$ and every higher coupling trace agrees. This includes every scattering trace of R178 when each coupling is matched to one species of that flat translation-invariant theory. Its wave numbers are scattering momenta, distinct from the assigned standing-mode frequencies here. A finite cavity with three different assigned frequencies does not itself realize that continuum experiment.

In the common rest vacuum $`P_i=\sqrt{k_i/2}\,Z_i`$ in distribution with independent standard real Gaussian $Z_i$. Hence
$$
 S=\sum_i b_i P_i^2\ \stackrel{\rm law}{=}\ 
 \frac12\sum_i b_i k_i Z_i^2
$$
has exactly the same law. In particular the vacuum inverse mass $\langle (M+S)^{-1}\rangle$ from the regular kinetic transform agrees for **every** $M>0$. This is the rest clock comparison without the relative potential participating in a mass readout. The simpler momentum-substitution model instead has rest curvature $1/M-\langle S\rangle/M^2$, also equal. The classical constant hidden sector likewise agrees.

What differs is the joint list $(k_i,b_i)$. In fact three is minimal for this ambiguity with strictly positive entries. With two distinct $k$ values and two distinct couplings, swapping them changes the sum of the products by $(k_1-k_2)(b_1-b_2)$ up to sign. A repeated entry makes the swap immaterial. The full ideal return curve of [Spectrum §4](Spectrum.md) also encodes the joint list. The present comparison needs only a finite, tuned test of this particular pair.

## 2. One launch and two commuting visible readings

Use $\hbar=1$, $M=10^8$, $\lambda=M^{-1/2}=10^{-4}$, $p_0=1$, $|\Omega-2|\le10^{-6}$. In the coordinates of [Resonance §1](Resonance.md) take the center momentum wave function $\cos(\pi P_C/2)$ on $[-1,1]$ and zero outside, the relative ground state of frequency $\Omega$, and the free product ground state of the three hidden modes with frequencies $k_i$. Boost the visible center by $2M$ and swap relative levels zero and one. The center and relative coordinates then evolve with the same fixed Hamiltonian throughout the run. The initial energy expectation after launch is below $M+7$ by (1) of Resonance.

Read the center $C$ and relative occupation at one independently uniform time in $`[0,2t_*]`$, $`t_*=9\pi/\lambda`$. Accept if $`|C-t_*|\le t_*/8`$. A hit means the relative occupation is zero. The test uses both visible coordinates and presupposes the specified free rest vacuum, with no manipulation of hidden labels.

The hidden frequencies about the moving background obey
$$
 \omega_i^2=\frac{9(k_i/k_0)^2}{8(1+b_i)} .
$$
In A mode two has $\omega_2=1$. Use the two reference columns $a=(1,0,0,0)$ and $c=(0,0,2,0)$, listing the relative occupation first. Equation (3) of Resonance gives $G=\sqrt{\Omega/2}/18$. In B no pair is resonant. Select only $a$.

**A genuine degeneracy outside the selected columns.** In B the lowest frequency is exactly $1/2$. At $\Omega=2$ four excitations in this mode have the initial excitation energy. The first-order interaction $pP_i^2$ cannot reach them from $a$. The residual estimate below controls the effect of this state for the whole stated window. A claim of a gap to every other state, or an exclusion at arbitrarily late times, would fail here.

## 3. Bounds for unequal frequencies

Use the maps $E,S,V,W,R_\lambda$ of [Resonance §§2–4](Resonance.md), with $S$ here denoting the finite column correction. For the three modes the following upper bounds replace the equal-wave-number table. The gap column is a lower bound only on directly coupled external gaps.

| Law | Gap | $\Vert S\Vert $ | $\Vert VS\Vert $ | $\Vert R_\lambda E\Vert $ | $\Vert R_\lambda S\Vert $ | Evolution error through $`2t_*`$ |
|---|---:|---:|---:|---:|---:|---:|
| A | 0.97097 | 0.184 | 0.112 | 1.359 | 0.294 | $<0.00842$ |
| B | 0.08891 | 0.195 | 0.043 | 0.407 | 0.131 | $<0.00265$ |

For reproducibility put $m_i=1+b_i$, $h_i=k_i\sqrt{m_i}/2$. In the phased factorial basis let $L_i$ be the square of the raising-plus-lowering matrix without its scale. The absolute majorant of $V$ is the relative momentum majorant times

```math
 \sum_i \sqrt{\frac{k_i^2 b_i^2}{8m_i^3}}\,L_i .
```

For (2) of Resonance use

```math
 \frac{p^2}{4}\sum_i b_i h_i L_i + \frac{Z}{4}+\frac{Z^2}{8},
 \qquad Z=\sum_i\sqrt{b_i}\,h_i L_i .
```

Use the relative momentum scale $1.001$ as an upper bound. Round each hidden scale and frequency upward to a multiple of $10^{-5}$. Bound each directly coupled gap below by the absolute excitation-energy difference using those frequencies and central $\Omega=2$, minus $10^{-5}$ times the sum of absolute changes in all occupation numbers. This covers rounding and detuning. The [script](pairing.py) enumerates the finite columns, sums squared norms and rounds each square root upward. It imports the basis arithmetic from [resonance.py](resonance.py). Equation (5) of Resonance with $`\|W\|\le1/17`$ gives the final column.

The squared overlap of the common free hidden vacuum with the moving one is $w=\prod_i 2\sqrt{r_i}/(1+r_i)$ with $r_i=\sqrt{m_i}$. The factors decrease for $r_i\ge1$. Rounding the $r_i$ upward as above gives $w^2>(1-0.0241^2/2)^4$. Thus the preparation vector difference is below $0.0241$. Including evolution gives total norm errors $d_A<0.033$ and $d_B<0.027$. This explicitly charges the excitation introduced by the launch.

## 4. From norms to the finite read

The center estimate of [Resonance §6](Resonance.md) gives reference gate discrepancy less than $1/20000$. The exact acceptance probabilities exceed $(0.353-d)^2$, hence $0.1024$ and $0.106276$ respectively. In B the conditional hit probability is at most $0.027^2/0.106276<0.007$.

In A put $u=1/8$. The reference joint probability of accepting and missing is bounded by
$$
 L=\frac{1}{20000}+0.0082u+
 \frac{\pi^2}{4}\left[0.005^2u+1.005^2 u^3/3\right]
$$
by the same two-level detuning estimate as in Resonance. At exact tuning use zero in place of $0.0082,0.005$ and one in place of $1.005$. The conditional hit probability is at least $1-(\sqrt L+0.033)^2/0.1024$, giving the stated bounds.

The measurement distinguishes these assignments in a finite model. Its assumptions include the common preparation, the deliberate association of one mode to each coupling, a long coherent evolution and ideal joint readout. A model giving every species every spatial frequency would make this permutation physically redundant. The assignment freedom must exist for this example to apply.
