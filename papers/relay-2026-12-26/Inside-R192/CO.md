# A real spectrum that refuses the simplest assignment

**R192 · An empirical negative control**

[Guide](README.md) · [Current theorem](Current.md) · [Exact arithmetic](spectrum.py) · [Transcript](spectrum.txt)

Could any familiar ladder of equally spaced labels act as the phase coordinate of one scalar cancellation meter? Here is an immediate limit. Use the four lowest rotational transition frequencies of carbon monoxide $^{12}\mathrm C^{16}\mathrm O$ in its vibrational ground state. The numbers come from the [NIST line table](https://physics.nist.gov/cgi-bin/MolSpec/disearch.pl?molecule=CO&units=MHz&x12C16O=1). Each entry has estimated uncertainty 0.002 MHz. [NIST explains the uncertainty convention](https://physics.nist.gov/PhysRefData/MolSpec/Diatomic/instructions.html).

| Upper rotational label $J$ | Observed MHz | Two-term calculation MHz | Observed minus calculated MHz |
|---|---:|---:|---:|
| 1 | 115271.202 | 115271.202 | fitted |
| 2 | 230538.000 | 230538.000 | fitted |
| 3 | 345795.991 | 345795.990 | 0.001 |
| 4 | 461040.770 | 461040.768 | 0.002 |

## The excluded reading

Use frequency units for energies and take the scalar additive label literally as $p_J=J$. Denote the successive transition frequencies by $g_1,g_2,g_3,g_4$. Any quadratic in $J$ would give

$$
 C=g_1-2g_2+g_3=0.
$$

The tabulated value is **−8.807 MHz**. Even moving every entry anywhere within one stated uncertainty leaves a magnitude at least 8.799 MHz. This is a sensitivity calculation. Estimated uncertainties are neither absolute bounds nor a specified joint probability model.

One can put a sharp price on trying to repair the assignment with arbitrary single-mode currents. Set $e_0=0$, $e_j=\sum_{a=1}^j g_a$ and $s_{ij}=2(e_j-e_i)/(j-i)$ for $`0\le i<j\le3`$. Put $r_{ij}=v_i+v_j-s_{ij}$. Then

```math
 s_{01}+s_{23}-s_{03}-s_{12}=4C/3,\qquad
 \min_v\max_{i<j}|r_{ij}|=|C|/3 .
```

Indeed the four currents cancel in that alternating sum, giving the lower bound. Assign $r_{01}=r_{23}=-C/3$, $r_{03}=r_{12}=C/3$, $r_{02}=r_{13}=C/6$. The three complementary sums of $s+r$ agree, so these are realizable pair sums. The optimal worst discrepancy is 2.93567 MHz per label, still at least 2.933 in the uncertainty box. This is an inferred mismatch in model units. NIST did not measure these currents.

## The successful correction

Include the leading centrifugal distortion term in the rotational expansion, $e_J=BJ(J+1)-D[J(J+1)]^2$. This is the two-term, zero angular-projection case of the [rotational expansion tabulated by NIST](https://physics.nist.gov/PhysRefData/MolSpec/Triatomic/Html/equations.html). Subtraction gives $g_J=2BJ-4DJ^3$. Fitting the first two transitions gives predictions $4g_2-5g_1$ and $10g_2-16g_1$ for the next two. The small residuals in the table should be read with the fitted input uncertainties too. In the same box the two prediction uncertainties alone reach 0.018 and 0.052 MHz. This is a retrospective consistency check.

Total rotational angular momentum labels are not automatically additive translation phases. Choosing a particular angular projection, isolating a coherent scalar output and measuring a conserved tilt response would each require a separate justification. The data rule out the conjunction with the naive labels. They neither establish a failure of quantum mechanics nor test the gravitational source models.

The calculation uses exact rational numbers. To compare the four stored entries to a fresh copy, save the plain text of the [NIST ASCII table](https://physics.nist.gov/cgi-bin/MolSpec/disearch.pl?fixedpoint=1&molecule=CO&units=MHz&x12C16O=1) and use **python -B spectrum.py --check-ascii table.txt** with its path outside the checked archive.
