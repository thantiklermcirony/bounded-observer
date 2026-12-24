[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R124/Axis/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# An energy-conserving reader for a phase that neither spin reveals

**Daniel John Murray · Bounded Observer R124 · 25 December 2026 · Research draft**

[Research map](../README.md) · [Unpaired registers](Comparison.md) · [Calculation](../../../../papers/records-2026-12-25/Inside-R124/Axis/check.py) · [Transcript](../../../../papers/records-2026-12-25/Inside-R124/Axis/check.txt) · [Lean](../../../../papers/records-2026-12-25/Inside-R124/Axis/Axis.lean) · [Dependencies](../../../../papers/records-2026-12-25/Inside-R124/Axis/Axis-log.txt)

Writing the R123 sign takes an energy difference. Preserving it appears to demand a second axis that conflicts with the first. Give the witness a companion instead. Make their responses different during writing and identical during storage. The sign then resides inside one energy level.

**Result in this model.** Either spin alone gives exactly a coin flip. A local exchange of their excitation with a calibrated phase identifies the sign. A finite clock carries the answer to 64 other registers. The probability of any blank or wrong answer in the specified window is below $3.16\times10^{-13}$. Later almost certainly all are blank again. The answer is still in the pair.

Two versions use the same gates. A spatial chain with constant local couplings gives an autonomous laboratory Hamiltonian. The second version puts the clock and gates inside the homogeneous gravitational constraint. Its chain is an internal graph. The gravitational field of separated laboratories remains outside this solution.

## 1. Change the writer's preparation

Use Pauli $Z|0\rangle=|0\rangle$, $Z|1\rangle=-|1\rangle$. The pair has logical states $|0_L\rangle=|01\rangle$, $|1_L\rangle=|10\rangle$ and starts in their equal positive superposition. This requires one shared excitation with a fixed relative phase. It requires no coherence between different total excitation numbers.

Assume the expanding reduced branch, with scale $a$ as time, material number density $\nu=a^{-3}$, density $P_0\nu^{4/3}M(a)$, radiation momentum $P$ and gravitational coupling $\kappa=3/P_0$. The generator per unit $a$ is
$$
 H(a)=2P_0\sqrt{P/P_0+M(a)},\qquad P_0=2^{40},\qquad
 |P-P_0|\le 2^{20},\qquad r=1+P/P_0 .
$$
The same load distribution is used for the two signs. The estimates hold for every spectral line. A finite three-level load with $P=P_0,P_0\pm2^{20}$ and arbitrary amplitudes works in the reduced equations. This does not give a canonical time operator on a finite space. The finite readout clock is constructed below.

For $1\le a\le2$ take
$$
 M=I+q(a)(4Z_0+s Z_A),\quad q=(a-1)^3(2-a)^3(2a-3),\qquad
 s=182012220447/10^{18}.
$$
$Z_0$ labels the source with eigenvalue $j=\pm1$. Only spin $A$ responds. The companion $B$ has zero incremental splitting in this interval. On the code this is the original spin writer. Define

```math
 \phi(k,r)=2P_0\int_1^2\sqrt{r+kq}\,da,\qquad
 D=\phi(4-s,r)-\phi(4+s,r).
```

Reflection makes $\phi$ even. Dropping a common phase gives
$$
 |\psi_j(P)\rangle=(|01\rangle+e^{-ijD}|10\rangle)/\sqrt2 .
$$
Each individual spin marginal is $I/2$. The difference of the logical states in order plus then minus is $`-\sin D\,Y_L`$, where
$$
 Y_L=(Y_A X_B-X_A Y_B)/2 .
$$
It acts as Pauli $Y$ on the code and vanishes elsewhere. It commutes with $Z_A+Z_B$. For $\sin D>0$ and equal priors the unique optimal plus effect on the code is the negative eigenspace of $Y_L$. Saturation requires diagonal entries one and zero in that basis, forcing the off-diagonal to vanish by positivity. Extensions off the code are unconstrained.

The selected observable is a relative exchange current. A real symmetric effect in the displayed basis has zero contrast. The sign convention and imaginary exchange phase require calibration. If the later splitting is $uZ_A+vZ_B$, the code energies are $u-v,v-u$. An effect commuting with this splitting is blind unless $u=v$. Even an arbitrarily small unmatched gap matters under this restriction.

The projection error is $(1-\sin D)/2$. The [script](../../../../papers/records-2026-12-25/Inside-R124/Axis/check.py) bounds $|D-\pi/2|<1.124\times10^{-6}$. Expand the roots through degree 20 in $kq/r$. Odd integrals vanish. Even terms in $D$ are positive multiples of $r^{1/2-2n}$, as both the binomial coefficient and the difference of powers are negative. The endpoints therefore bound the band. For $x=a-1$ integrate $x^{3n}(1-x)^{3n}(2x-1)^n$ by integer beta integrals. Since $|kq/r|<1/25$, an absolute remainder bound is $8P_0(1/25)^{21}(25/24)$. Integer root enclosures and the alternating series in $\pi=16\arctan(1/5)-4\arctan(1/239)$ complete the certificate.

## 2. The clock that carries the bit

A token starts at site zero of a chain of $L+1$ sites. It carries a binary digit initialized to zero for plus. Each reporter starts in a ternary blank, with two further states for plus and minus. All these labels are degenerate. Use the following gates $U_m$ on forward steps from $m-1$ to $m$.

* On link one, put $R=(Y_L^2+Y_L)/2$. Apply $(I-R)\otimes I+R\otimes X$ to the locally adjacent pair and token. This copies the minus decision while preserving the code and its charge.
* On each reporting link transpose blank with the digit's indicated sign in one local reporter. Other links do nothing. Backward travel applies the inverse. The copies record one observable and are not independent trials.

Use the constant operator
$$
 W=\frac L2 I+\frac12\sum_{m=1}^L\sqrt{m(L+1-m)}
 \left(|m\rangle\langle m-1|\otimes U_m+\mathrm{h.c.}\right).
$$
In the frame with block $V_m=U_m\cdots U_1$ at site $m$, every hopping gate cancels since $V_m^\dagger U_m V_{m-1}=I$. The bare walk is $L/2+\sum_{i=1}^L X_i/2$ restricted to the symmetric sector of $L$ auxiliary qubits. Counting one-flip transitions between normalized weight vectors gives exactly those square roots. Its spectrum is $0,1,\ldots,L$.

Under $\exp(-i\theta W)$ the position probabilities are
$$
 p_m=\binom Lm\sin^{2m}(\theta/2)\cos^{2(L-m)}(\theta/2).
$$
Conditioned on position $m$ the internal action is $V_m$. This remains true for any unitary spectral function of $W$, with altered position probabilities. Thus all positions past the last reporter carry the same copies even if the wave partly returned. This is a joint query at one chosen instant. Invasive observations can change a later return.

For a spatial chain choose $\omega(n_A+n_B)+\Omega W$, where $n=(I-Z)/2$, $\omega,\Omega>0$. The two terms commute, the bare spin energy is conserved and total energy is nonnegative. The localized clock starts with mean energy $\Omega L/2$ and standard deviation $\Omega\sqrt L/2$. Peak hopping is at most $\Omega(L+1)/4$. A fixed cap can be met by choosing $\Omega$ proportional to $1/(L+1)$ at linear travel time. There is no pulse schedule. The preparation and query window are supplied. The chain has small early tails and no strict relativistic front. It returns exactly at $\Omega t=2\pi$.

Use $L=512$ and reporters on links $66,\ldots,129$, leaving 64 intervening links. Whenever $\theta\in[2\pi/3,4\pi/3]$ the missed arrival probability is at most
$$
 \tau=4^{-512}\sum_{m=0}^{128}\binom{512}m 3^m<10^{-70}.
$$
The binomial variable increases stochastically in its probability parameter by coupling identical uniform draws.

## 3. Count the clock in the gravitational energy

Use the original material law above through scale 2. Then set
$$
 M=I+h(a)\left[(Z_A+Z_B)/256+\alpha W\right],\qquad \alpha=2^{-46}.
$$
For $2\le a\le4$ let $h=10z^3-15z^4+6z^5$, $z=(a-2)/2$, and then $h=1$. The profile and first two derivatives join smoothly. The onset of the clock is an assumed density response. The clock and blank labels have zero incremental load during writing. The terms in $M$ are local on the internal graph. Their square root need not be spatially local.

The splitting bracket has norm below $1/120$, including the positive clock offset. On each joint eigenvalue the pressure is $p=P_0(M-aM')/(3a^4)$ and $dp/d\rho=B/(3J)$ with $J=4M-aM'$ and $B=4M-4aM'+a^2M''$. Differentiating gives $|ah'|\le4$, $|a^2h''|\le24$. Hence $|J-4|\le8/120$, $|B-4|\le44/120$ and $|M-aM'-1|\le5/120$. This preserves positive density, $`0<p<\rho`$ and $`0<dp/d\rho<1`$ during readout. Constant load eigenlabels do not imply a conserved global energy in an expanding universe.

On the code the common spin splitting vanishes. All later generators commute. For a walk eigenvalue $w$ the excess phase by scale $A\ge4$ is

```math
 2P_0\int_2^A\big(\sqrt{r+\alpha hw}-\sqrt r\big)\,da
 =\theta w+\epsilon_w,\quad \theta=c/\sqrt r,\quad c=P_0\alpha(A-3).
```

Indeed $`\int_2^A h\,da=A-3`$. Since $r>1$, $0\le h\le1$, Taylor's theorem gives $|\epsilon_w|\le c\alpha L^2/4$. The same bound holds for the operator norm difference of the unitaries.

For $259\le A\le323$, $4\le c\le5$ and $2\pi/3<\theta<4\pi/3$ across the band. The probability of any wrong or blank reporter satisfies
$$
 \boxed{\ p_{\rm fail}\le\frac{(1.124\times10^{-6})^2}{4}
       +\left(\sqrt\tau+\frac{5\alpha L^2}{4}\right)^2
       <3.16\times10^{-13}.\ }
$$
The norm correction applies to projection on early positions. Later positions implement the gates exactly. Their wrong sign adds only the writer error. Orthogonality makes this valid for superposed spectral lines after ignoring $P$.

At $A=3+128\pi\sqrt2$, $\theta=2\pi\sqrt{2/r}$. Its distance to $2\pi$ is at most $\pi 2^{-20}$ since $|\sqrt{2/r}-1|\le|2-r|/2$. In the linear walk the chance of leaving position zero is bounded by $L(\theta-2\pi)^2/4$. Adding the phase residual in amplitude gives

```math
 \Pr(m\ne0)\le\left(\sqrt{L/4}\,\pi 2^{-20}+9\alpha L^2/4\right)^2
 <1.2\times10^{-9}.
```

The unobserved reporters are almost certainly blank again. The pair's sign projection commutes with the entire post-writing evolution. For finite load spectra the plateau also recurs arbitrarily close to its plateau-start state by simultaneous phase approximation.

## 4. Limits and verification

The paired preparation does not rescue an already dephased single spin. [The original witnesses](Comparison.md) require a different analysis. The present construction assumes a calibrated exchange, identical later gaps, prepared resources and a terminal measurement. No permanent classical outcome is derived.

For context see [perfect state transfer](https://arxiv.org/abs/quant-ph/0309131) and [quantum reference frames](https://arxiv.org/abs/quant-ph/0610030). No claim of priority is made. Run **python -B check.py** with NumPy and **lean -j4 -DwarningAsError=true Axis.lean** with mathlib. Verification includes exact rational bounds, independent small Hamiltonian tests and 20 Lean statements for selected algebraic implications including a finite-sector bound. The operator, material and representation arguments are written proofs.
