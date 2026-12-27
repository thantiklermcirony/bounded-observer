# Three readings that expose the hidden time scale

**R251 · Ground-state protocol**

[Guide](README.md) · [The spectral theorem](Balance.md) · [Numerical calculation](static.py) · [Results](static.txt)

The [two rings](Clocks.md) agree under every test on their common ground state and every mean charge-twist cost. There is a different experiment. Hold a small patterned field in place, let the ground state change and compare the new ground energy. This measures exactly the quantity needed to constrain an exceptionally slow mode.

Take a finite system with a unique ground state in the sector being tested. All probes stay in that sector. Set $A=B+iC$ with commuting Hermitian quadratures $B,C$ and wave number $k>0$. Use the same normalisation in all three measurements. In the notation of [the spectral paper](Balance.md),

1. **Fluctuation.** Measure $`S=2(\mathrm{Var}\, B+\mathrm{Var}\, C)`$ on the original ground state.
2. **Instantaneous kick.** For $R=B,C$ take the curvature at zero of the expectation of $H$ in $e^{itR}|0\rangle$. Add the two curvatures to get $F$. For the first mode in the unit-charge hopping example one can use the sum of two whole kick costs instead.
3. **Held field.** For the same $R$ measure the curvature of the ground energy of $H+tR$. Add the two curvatures and reverse the sign. Call the result $Y$.

**Identity.** Let $E_0(t)$ be the ground eigenvalue of $H+tR$ near zero. In finite dimension its simple eigenvector can be chosen differentiably with zero parallel derivative at zero. Differentiating the eigenvalue equation and projecting on any excited vector $j$ gives $\langle j|0'\rangle=-R_{j0}/(E_j-E_0)$. Differentiating $E_0'(t)=\langle 0(t)|R|0(t)\rangle$ yields

$$
 -E_0''(0)=2\sum_{j>0}|R_{j0}|^2/(E_j-E_0).
$$

The kick curvature is $2\sum_{j>0}(E_j-E_0)|R_{j0}|^2$ by the double commutator. At each transition $2(|B_{j0}|^2+|C_{j0}|^2)=|A_{j0}|^2+|A_{0j}|^2$. Thus the three measured quantities give precisely the zeroth, first and inverse moments. In particular $M=F/k$, $X=kY$.

**What can be inferred.** Assume $S>0$. The dimensionless spread and the fitted energy scale are

$$
 \boxed{D=1-S^2/(FY),\qquad \omega_{\rm fit}=S/Y.}
$$

$D=0$ holds exactly when all transitions of positive weight have one energy. For two lines of equal weight the fractional splitting is $\sqrt D$. For general spectra a nonzero value need not be a split between two sharp lines. For any band with $`0<l<h`$ the same readings give the bound

$$
 \left|\sum_{l\le \omega/k\le h}b\right|\le lkY+\frac{F}{kh}.
$$

A finite, uniform bound $Y\le C_Y L$ therefore supplies the low-end condition $X/m\le2\pi C_Y$ independently of a quasiparticle description. The scaling is a physical hypothesis to check. The slow family violates it.

For the 64-site example the three values of $X$ inferred by finite differences were 2.00080, 2.66560 and 831.02299 at $\lambda=0,1/2,1$ respectively. The exact last value is 831.02382 to the displayed precision. The second hop is absent in the first device. The other two devices have the same undisturbed ground state as the first.

**Cost and error.** The simulation uses two central differences and cancels the leading quadratic step error. It chooses the field step from the known smaller excitation energy. That prior knowledge helps the simulation. An unknown device would need a convergence study and independent energy-error bounds. As a gap closes, the usable field interval and the energy differences shrink. Ground preparation may become slow. Degenerate ground states and thermal ensembles require a separate analysis. No free experimental speedup follows from this reformulation.
