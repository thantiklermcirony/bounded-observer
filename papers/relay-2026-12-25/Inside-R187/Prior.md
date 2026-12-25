# Earlier model and exact scope of the comparisons

[Guide](README.md) · [Expansion](Horizon.md) · [Regions](Patches.md) · [Field](Field.md)

The five-window experiment is R186, in the earlier archive Bounded-Observer-R186.zip. The equations for its active period including additional sources appear in [Horizon §1](Horizon.md). The following specifies which earlier results are used. The three-register experiment has its own design in [Three](Three.md).

## Five operations

The homogeneous fluid carries a data qubit and a blank pointer in each constituent. Write $`x=(n_*/n)^{1/3}`$. On consecutive unit intervals starting at $x=1$ apply the same polynomial envelope $[4t(1-t)]^3$ to $\beta Y,\eta Z,-\eta Z,-\beta Y,2\beta D$ with $D=|1\rangle\langle1|\otimes Y_{\rm pointer}$, $\eta=1/256$, $\lambda=768768$, $\beta=\pi/(2\lambda B_1)$, $B_1=16/35$. Each activation contributes to the total energy. The two central windows together give the exact phase in [Network](Network.md). The quadratic approximation is $m^2/N$ for signed sum $m$.

In R186 Errors.md the full output state for 64 particles differs from the quadratic reference with ideal copying by less than 0.00057 in vector norm, or 0.010 under specified window errors. The latter requires multiplicative perturbations outside the generator bounded by $10^{-4}$ with the two middle profile-weighted errors differing by at most $10^{-6}$. The error budget does not cover arbitrary disturbances.

## Limit and sampling

R186 Limit.md gives convergence in total variation of the pointer count to the occupation distribution with generating function
$$
 [1+\nu(1-t^2)]^{-1/2},\qquad \nu=(2-4\chi+32\chi^2)^2,\quad
 \chi=\lambda\beta^2(1024/3003)/8 .
$$
In the symmetric number basis the scaled transverse spin sums tend to oscillator quadratures $Q,P$ with $[Q,P]=2i$. After removal of the ideal preparation and reversal the remaining unitary tends on the vacuum to $e^{i\chi P^2}e^{iQ^2}e^{i\chi P^2}$. The copy converges on finite-excitation sectors. [Patches §2](Patches.md) adds the uniform moment bounds needed here. The general R186 result about a mixture of Poisson rates after thinning involves a different null class from the spatial comparison. Matching moments up to order 22 in that result is no obstruction to a lower-order test of whether the sample locations themselves matter.

A spatial orbital, individually addressable sites and a collection network are **different additional assumptions**. A result in one of those models does not automatically apply to either of the others.
