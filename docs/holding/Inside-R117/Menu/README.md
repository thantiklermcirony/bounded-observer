[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R117/Menu/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How many wavelengths can one clock cover?

**R117 · A sharp error bound for a choice made after the clock is prepared**

[Main paper](../README.md) · [Exact mean-energy cost](Energy.md) · [Sealed comparison, unknown phase and numerical optimization](Witness.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R117/index.html) · [Numerical tests](../../../../papers/records-2026-12-25/Inside-R117/Menu/check.py) · [Results](../../../../papers/records-2026-12-25/Inside-R117/Menu/check.txt) · [Independent optimization](../../../../papers/records-2026-12-25/Inside-R117/Menu/optimize.py) · [Solver log](../../../../papers/records-2026-12-25/Inside-R117/Menu/optimize.txt)

Two signals have speeds $v_0\le v_1$ in a fixed direction. A laboratory is asked to restore a message whose physical form uses both signals. The request will come at one of $m$ possible wave numbers, each twice the preceding one. The clock must be ready before that choice. The reader learns the setting and the detector result and may spend the entire clock in answering that one request.

**Result.** If the two speeds differ, perfect restoration at all $m$ settings requires at least $2^m$ occupied clock energies. A clock with exactly that many suffices. An error bound interpolates between no clock and perfect restoration. It is sharp at each power of two. A clock dimension of $2^\ell$ pays for $\ell$ of the $m$ comparisons in the optimal average.

This is a single-use result across possible requests. The [cost of consecutive uses](../Clock/README.md) is different.

## 1. What the laboratory is allowed to do

Work in a frozen nondispersive model. Set $\hbar=1$. At setting $h=0,\ldots,m-1$ the wave number is $p_h=2^h p_0$ with $p_0>0$. The two positive energies are $p_hv_i$. The space at each energy can contain additional distinguishable states. Write the physical input as
$$
 |\Psi\rangle=(|0\rangle+|1\rangle)|\psi\rangle/\sqrt2 .
$$
The first label denotes the energy alternative, with a matched logical space at each one. Equivalently use isometries of a common logical space into the two sectors. The message $|\psi\rangle$ can be unknown and entangled with an inert reference. The guarantee is for the physical input, including the relative phase. If the speeds agree the two labels can be degenerate. A known coherent preparation is supplied as the input. The reader has no access to the source or a second copy. Keeping the logical factor alone would make this task trivial.

The clock state and Hamiltonian are fixed in advance, independent of $h$ and the input. Write $d$ for the number of occupied **distinct total energy values** in that state. Include all resources carrying time coherence, including any drive available during repair, in this count. Independently supplied stationary auxiliaries are allowed. Recovery must have an energy-preserving isometric realization including its waste. This permits arbitrary operations within energy sectors, arbitrary degeneracy, controls chosen using the announced setting and port, and loss of the clock. At readout the Hamiltonian is the sum of the original carrier Hamiltonian and the waste Hamiltonian. No path-dependent interaction remains. A fixed shift of total energy from an auxiliary energy eigenstate is harmless. A fresh coherent source or a tunable clock spectrum supplied for free would change the task.

A balanced comparison with a real phase offset has resolved amplitudes

```math
 c_{+,i}=\cos\theta_i,\qquad c_{-,i}=\sin\theta_i,\qquad
 \theta_i=\pi/8+\kappa v_i,\qquad 0<\kappa\le\pi/(4V),\quad 0<v_i\le V .
```

Use the same $\kappa$ for all settings. The delay parameter is $\kappa/p_h$, with a common forward evolution removed. These amplitudes follow by mixing two phase paths with relative phase $2\theta_i$ and absorbing a port phase. The controlled timing and the pointer are assumptions. The phase paths commute with the signal energy. The port is recorded irreversibly, with no access to coherence between recorded alternatives. Erasing the mark coherently before recording it would be a different experiment.

Let $e_h$ be one minus the final probability of passing the projection onto the original pure state, averaged over ports and including any failed attempts. This is squared-overlap infidelity. Define

```math
 e_*=\frac{1-\sum_z c_{z,0}c_{z,1}}2
     =\sin^2\!\big(\kappa(v_1-v_0)/2\big).
```

Doing nothing after the read gives this error. It vanishes for equal speeds. For unequal speeds our bound is

```math
 \boxed{\frac1m\sum_{h=0}^{m-1}e_h\ \ge\
 e_*\max\left(0,1-\frac{\log_2 d}{m}\right).}
```

In fact $\log_2 d$ can be replaced by the Shannon entropy in bits of the clock energy **bins** specified below. These energies are not message capacity. The clock need not be separable into qubits.

## 2. One frequency measures one binary division of the clock

Let $\Delta=p_0(v_1-v_0)>0$. Choose a fixed zero of energy for the clock and form the integer bin $J=\lfloor E_{\rm clock}/\Delta\rfloor$ when sampling its energy distribution. No measurement of the actual clock is needed. At setting $h$, reduce $J$ modulo $2^{h+1}$. For each $0\le r<2^h$ let $u_r,w_r$ be the probabilities of residues $r,r+2^h$. Write
$$
 t_r=u_r+w_r,\qquad b_r=(u_r-w_r)/t_r
$$
and omit pairs of zero weight. The binning is valid for arbitrarily spaced energies. Adding the signal energy gap $2^h\Delta$ exchanges the two residues exactly.

For port $z$ put
$$
 q_z=(c_{z,0}^2+c_{z,1}^2)/2,\qquad
 a_z=(c_{z,0}^2-c_{z,1}^2)/(2q_z).
$$
Because the angles lie in $[\pi/8,3\pi/8]$, $|a_z|\le1/\sqrt2$. Conditioned on this port the probabilities of total energy in the two bins are
$$
 \frac{t_r}{2}(1+a_z b_r),\qquad \frac{t_r}{2}(1-a_z b_r).
$$
Subtract the known lower carrier energy and any fixed input auxiliary energy before binning total energy. Probabilities add because the two carrier alternatives are orthogonal even if their total energies coincide. Energy preservation fixes these probabilities through recovery.

For a pure clock and pure stationary input ancillas, keep all waste so that the conditional output is pure. The squared fidelity of the restored signal is the maximum squared overlap of this output with $|\Psi\rangle|\xi\rangle$ over normalized waste vectors. This follows by projecting the output onto $|\Psi\rangle$ and normalizing the residual vector. **Every** such product divides each bin pair equally, with probabilities $s_r/2,s_r/2$ for some distribution $s_r$. Apply Cauchy–Schwarz within each bin, then maximize over the $s_r$ by another Cauchy–Schwarz inequality. The squared overlap is at most
$$
 \sum_r \frac{t_r}2\left(1+\sqrt{1-a_z^2 b_r^2}\right).
$$
For a mixed clock, purify it into an additional zero-energy space without changing its energy distribution. Granting the reader that purification can only improve recovery. For stationary auxiliary mixtures, condition on a pure energy eigenstate decomposition and average. This procedure does not count classical thermal spread as a phase source.

Define $f_a(b)=(1-\sqrt{1-a^2 b^2})/2$. The conditional error is at least $\sum_r t_r f_{a_z}(b_r)$. Also $`\sum_z q_z f_{a_z}(1)=e_*`$.

## 3. Convert error into an energy count

For $|a|\le1/\sqrt2$ and $|b|\le1$ we claim

```math
 f_a(b)\ \ge\ f_a(1)\,[1-H_2((1+b)/2)]
```

where $H_2$ is binary entropy in bits. At $a=0$ this is immediate. Otherwise put $s=\sqrt{1-a^2}$, $y=\sqrt{1-a^2b^2}$ and $x=b^2$. Rationalizing gives
$$
 \frac{f_a(b)}{f_a(1)}=x\frac{1+s}{1+y}
 =x\left(1-\frac{(1-s^2)(1-x)}{(y+s)(1+y)}\right)
 \ge x\left(1-\frac{1-x}{4}\right).
$$
Indeed the coefficient of $1-x$ is bounded by $(1-s)/(2s)\le1/4$ for $s\ge 2/3$. On the other side, integrating the geometric series for the derivative of the log odds gives
$$
 1-H_2((1+b)/2)=\frac1{\log 2}\sum_{k\ge1}\frac{x^k}{2k(2k-1)}
 \le \tfrac34 x+\tfrac14 x^2.
$$
The coefficients are positive and sum to 1 by the endpoint limit. The first is at most $3/4$ since $\log 2=\int_1^2 du/u\ge2/3$ by the midpoint bound for a convex function. All later powers are at most $x^2$.

The weighted sum of $H_2((1+b_r)/2)$ is the conditional entropy of bit $h$ of the energy bin given its lower bits. Therefore

```math
 e_h\ge e_*\big(1-H(\text{bit } h\mid\text{lower bits})\big).
```

Sum over settings. The entropy chain rule gives the entropy of $J\bmod 2^m$, at most $\log_2 d$. This proves the bound, including for a clock whose energy spectrum has no common spacing.

## 4. A clock that reaches the bound

For $d=2^\ell$ take equal amplitudes over $j\Delta$, $0\le j<2^\ell$. This is a product of $\ell$ two-level states, each in the balanced superposition with gaps $\Delta,2\Delta,\ldots,2^{\ell-1}\Delta$. At query $h<\ell$ swap the damaged path factor with clock bit $h$. The energy gaps agree exactly. This swap conserves energy and restores the whole original carrier, independently of the logical message and the recorded port. It uses up the prepared clock bit. At $h\ge\ell$ do nothing. The resulting mean error is exactly the bound.

The clock's phases and matching energy gaps are prescribed for the attaining example. The impossibility bound applies even if the reader already knows the speeds. No algorithm is assumed for creating this optimal clock without learning them. For intermediate dimensions below $2^m$, no clock can reach the logarithmic bound. Indeed the entropy series bound is strict for $0<|b|<1$ since the coefficients beyond the second are positive. Equality requires every populated split to be deterministic or exactly balanced. Every leaf then has probability a power of $1/2$. Equality in the support entropy bound requires $d$ equiprobable leaves, hence $d$ is a power of two. Using the largest fitting power of two gives an upper bound on the optimal error.

The same proof gives a useful error constraint if each setting is repeated on independently prepared, identical copies. Let $\bar e$ be an upper confidence bound on the true mean failure probability, including errors in the final projection. If $m>\log_2 d$, a consistent speed gap must obey
$$
 v_1-v_0\le\frac{2}{\kappa}\arcsin\sqrt{\min\big(1,\bar e/(1-\log_2(d)/m)\big)} .
$$
A proof of exact equality cannot come from arbitrarily small finite errors. A measured failure rate above the lower bound does not establish a speed difference. The reader might be poorly calibrated.

## 5. When this does and does not force a common cone

At each frozen background assume a common finite upper bound $d$ for the initial clock and the ability to request **any pair** in a traveling group with equal weights at $m>\log_2 d$ scaled wave numbers. Require exact carrier return in each case. Then the two speeds in every pair coincide. Repeat for both signs and the [six specified directions](../Model.md). This supplies the common-cone premise of the R116 result without assuming high code occupancy. It replaces it with a different, testable set of premises.

For a nondispersive band extending only from $p_{\min}$ to $p_{\max}$ the number of possible settings is at most $1+\lfloor\log_2(p_{\max}/p_{\min})\rfloor$. A large clock or narrow band can erase the implication. Known dispersion, a changing background, tuning the reference to the announced wavelength, unaccounted pulse phases, a relative encoding with compensating energy, or access to a coherent copy of the port all require a different analysis. The [internal compensation example](../Relative/README.md) is especially important. The framework has no general proof that an observer must accept this particular repair contract.
