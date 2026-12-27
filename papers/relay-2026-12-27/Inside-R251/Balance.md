# Where must the missing response be?

**Daniel John Murray · Bounded Observer · R251 · 27 December 2026 UTC · Local analytical draft**

[Guide](README.md) · [Counterexample](Clocks.md) · [Charge and current](Matter.md) · [Check the calculations](Checks.md)

## Question

A probe couples more strongly to one direction than the other at the frequencies we can see. If the full response must balance, can the entire compensating part sit at microscopic energies?

For commuting densities in a local passive system, two known sum rules give a quantitative answer. Even with interactions, a fixed high-energy band can carry only a vanishing imbalance at long wavelength. A second, inverse-frequency moment is needed to exclude the opposite hiding place at very low energies. Neither result assumes free particles. Neither identifies a particle from an absorption line.

## 1 · An exact finite accounting

Take a finite Hamiltonian $H$ and a stationary passive state. Use a common eigenbasis with $E_i$ increasing and populations $p_i$ decreasing, also sorting the populations within ties. Let the local Hermitian counts $q_x$ commute with one another. Form $A=\sum_x z_x q_x$ for complex test coefficients of our choosing. Then $A$ commutes with $A^\dagger$.

For each $`i<j`$ take $\omega=E_j-E_i\ge0$. Record two nonnegative weights

$$
 a_+=(p_i-p_j)|A_{ji}|^2,\qquad a_-=(p_i-p_j)|A_{ij}|^2,\quad
 a=a_++a_-,\qquad b=a_+-a_- .
$$

They compare the absorption responses of $A$ and $A^\dagger$. At positive temperature these are net transition weights. Raw fluctuation counts need the population difference or a justified detailed-balance conversion. At zero frequency keep a separate signed term $Z=\sum_{\omega=0}b$. It vanishes for equal populations at a given energy. Passivity alone permits it.

Pairing matrix elements in the two traces gives

$$
 \sum b = \langle [A^\dagger,A]\rangle=0,\qquad
 F=\sum \omega a=\langle[A^\dagger,[H,A]]\rangle\ge0 .
$$

The first trace accounts for both orientations of each pair, including zero energy. In the second, interchanging the two energies changes the sign of their difference, leaving the sum of the two squared matrix elements. These are familiar commutator sum rules. See [Zambelli and Stringari, Eqs. 5–7](https://arxiv.org/pdf/cond-mat/9805068#page=2) for the ground-state version with opposite probes.

**A useful general form.** For any real filter $h$ with $h(0)=1$,

```math
 \left|\sum h(\omega)b\right|\le\sum |1-h(\omega)|\,a .
```

Subtract the first identity and use $|b|\le a$. The signed cancellation and the positive cost of the discarded part are separate inputs.

## 2 · Locality sets an energy budget

Assume $H=\sum_X H_X$ with each term supported on a finite set $X$, commuting with the total charge on that set. The counts are on-site. For any reference value $z_X$ subtract that constant inside each commutator. This is legal twice because the counts commute and $[H_X,\sum_{x\in X}q_x]=0$. The estimate $`\|[B,C]\|\le2\|B\|\|C\|`$ gives

```math
 F\le4\sum_X\|H_X\|
       \left(\sum_{x\in X}|z_x-z_X|\,\|q_x\|\right)^2.
```

No embedding, ruler, eigenmode hypothesis or translational symmetry is needed here. The bound uses the variation of the experimental pattern over the supports of the actual interactions. This is the local subtraction in [Kapustin and Spodyneiko, Eqs. 18–19](https://arxiv.org/pdf/2208.09056#page=9). We do not assume their additional dipole conservation.

**Specialise to a ring.** Now supply a ring of $L$ sites, at most $\rho L$ terms, each touching at most $s$ sites within graph distance $R_0$ of a chosen reference site, norms bounded by $J$ and counts by $Q$. Take $z_x=e^{ikx}$ with $k=2\pi m/L$, $`0<m<L/2`$. The pattern changes by at most $k R_0$ within a term from its reference. Consequently

$$
 F\le C L k^2,\qquad C=4\rho J(sQ R_0)^2 .
$$

The assumptions hold uniformly along the sequence of rings considered. Long-range terms, unbounded local charges and a subset exchanging charge with its environment require separate estimates. A diverging rescaling of the charge can defeat a uniform bound. Multiplication of the entire probe by $g_L$ multiplies the response and energy budgets by $|g_L|^2$.

## 3 · The missing partner has an energy ceiling

For a positive cutoff $\Lambda$,

$$
 \boxed{\left|Z+\sum_{0<\omega\le\Lambda}b\right|
 \le \frac{F_{\rm above}}{\Lambda}\le\frac{F}{\Lambda}.}
$$

The left side equals the absolute imbalance above the cutoff. Each unit of that weight costs at least $\Lambda$ from the first moment. This proves the claim also when only a bound on $F$ is available.

More specifically, suppose a selected subset of measured transitions including the zero correction has signed total $B>0$. The remaining minus weight is at least $B$. Its weighted mean energy is at most $(F-F_{\rm seen})/B$. There must be some compensating weight at or below this energy. At least $B-(F-F_{\rm seen})/\Lambda$ of it is at or below $\Lambda$.

If $B\ge\kappa m$ and $\kappa>0$, this forces a mean energy at most $4\pi^2 C m/(\kappa L)$. High-energy compensation alone is impossible when $L\Lambda/m$ grows without bound. No assumption on a chemical-potential derivative was required.

**What an actual finite-time average sees.** For $`\bar A=T^{-1}\int_0^T e^{itH}A e^{-itH}\,dt`$ the filter in the first commutator is $\mathrm{sinc}^2(\omega T/2)$ with $\mathrm{sinc}(x)=\sin x/x$. The inequality $1-\mathrm{sinc}^2 x\le\min(1,x^2/3)\le |x|/\sqrt3$ follows by averaging $1-\cos(x(u-v))$ over independent uniforms on $[-1,1]$. Thus

$$
 \left|\langle[\bar A^\dagger,\bar A]\rangle\right|\le TF/(2\sqrt3).
$$

An apparent imbalance of size $\kappa m$ in this particular time-averaged commutator needs a time of order at least $L/m$ under the ring assumptions. A different filter need not have this constant.

## 4 · Closing the low-frequency loophole conditionally

For positive gaps write $v=\omega/k$ and set

$$
 S=\sum_{\omega>0}a,\qquad M=\sum_{\omega>0}av=F/k,\qquad
 X=\sum_{\omega>0} a/v .
$$

$X$ is a scaled inverse moment. It can be formed from resolved line weights or bounded by a separately justified static response calculation with consistent normalisation. An unresolved elastic line cannot be put into $X$.

For any $`0<l<h`$, split off the two tails. The low tail costs at most $lX$ in weight and the high tail at most $M/h$. Hence

$$
 \boxed{\left|\sum_{l\le v\le h} b\right|\le |Z|+lX+M/h.}
$$

In the ring $M\le 2\pi C m$. If $X/m$ is also uniformly bounded and $Z/m$ goes to zero, an order-$`m`$ imbalance cannot be compensated entirely by modes with vanishing or divergent scaled frequency. First take the large-ring limit on fixed windows and then widen the window. The [counterexample](Clocks.md) shows exactly why the inverse bound is an independent condition.

An integer test follows. Suppose the signed content in this band is modelled by $mK$ for an integer $K$, with **all** unmodelled in-band contributions and measurement errors bounded in magnitude by $e$. Then

$$
 |K|m\le e+|Z|+lX+M/h.
$$

If the right side is strictly less than $m$, $K=0$. With arbitrary real levels we obtain an interval only. The estimate does not determine whether a list of particles exhausts the band. [Implications for charges](Matter.md).

## 5 · Does compensation force a common speed?

For $S>0$, $X>0$ use $c=S/X$. Completing the square gives

$$
 \sum_{\omega>0}\frac{a}{v}(v-c)^2=M-\frac{S^2}{X}\ge0.
$$

Equality means every positive-weight line has the same scaled frequency. For $r>1$ the weight fraction outside $[c/r,rc]$ is at most

$$
 \frac{r}{(r-1)^2}\left(\frac{MX}{S^2}-1\right).
$$

Indeed $(v-c)^2/v\ge c(r-1)^2/r$ there. This converts three measured moments into a stability check that does not require a particle interpretation.

Take two probes at the same $k$ and combine their measures by a tagged positive mixture. Exact equality for the mixture forces the same value on both visible supports. Separate equalities would allow different values. For two equal-weight sharp lines the spread is

$$
 1-\frac{S^2}{MX}=\left(\frac{v_1-v_2}{v_1+v_2}\right)^2.
$$

These ratios concern energy per wave number in specified probes. For a universal propagation cone one would still need controlled limits, all physical directions, coverage of matter invisible to the probes, and an argument selecting saturation. A broad spectrum may coexist with a universal causal speed. The equality tests for a sharp line scale. Relativity does not require it.

[Interacting calculation](absorb.txt) · [Formal scope](Checks.md)
