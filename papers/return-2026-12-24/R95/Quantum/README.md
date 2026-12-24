# Could a detector read the memory of one microscopic decay?

[R95 overview](../README.md) · [Classical signal](../Signal/README.md) · [Numerical replay](check.py) · [Results](results.txt)

**A nonzero classical step does not guarantee one readable quantum record.** For the smaller R94 infrared example below, even granting access to every outgoing gravitational radiation mode in a generous frequency band, the mean occupation is about $6.87\times10^{-61}$ per decay. The leading difference between the two source laws survives in the angular modes. An ideal observer who only counts the total quanta loses that difference.

This calculation compares specified states of weak radiation. It assumes quantum mechanics, weak-field gravity, isolation and a detector model. It excludes the hard photons, the massive particles, any other record of their directions, and the near gravitational field. No such microscopic signal has been measured.

## 1. From strain to soft radiation

Use parent mass $M$ in kg and daughter fraction $r_m=m/M$. Divide all final energies by $Mc^2$ and momenta by $Mc$. For an initially stationary parent put

```math
H(\mathbf n)=\left[\sum_i\frac{\mathbf p_i\otimes\mathbf p_i}{E_i-\mathbf n\cdot\mathbf p_i}\right]^{TT},
\qquad \Delta h^{TT}=\frac{4GM}{Rc^2}H,\qquad
P=\int H:H\,\frac{d\Omega}{4\pi}.
```

Here $R$ is distance. Contract both tensor indices, including both off-diagonal entries. Use a prescribed finite band $`0<f_-<f_+`$ in the soft regime and replace the transform of the strain rate throughout it by its zero-frequency limit, up to a common phase. The wave-zone energy per solid angle is $R^2c^3/(32\pi G)$ times the integrated squared strain rate. Parseval with positive angular frequencies $\omega=2\pi f$ contributes $1/\pi$. Consequently

```math
\frac{dE_{\rm GW}}{d\omega\,d\Omega}
=\frac{GM^2}{2\pi^2c}\,H:H,\qquad
\nu=\int\frac{dE_{\rm GW}}{\hbar\omega}=\beta P,\qquad
\beta=\frac{2}{\pi}\frac{M^2}{m_{\rm P}^2}\log\frac{f_+}{f_-},
\qquad m_{\rm P}=\sqrt{\hbar c/G}.
```

The distance cancels because this grants access to the **whole sphere**. For two back-to-back massless products alone, $P=1/2$, giving $dE_{\rm GW}/d\omega=GM^2/(\pi c)$. Compare the [soft theorem](https://doi.org/10.1103/PhysRev.140.B516) and [a direct two-body calculation, equations 4–6](https://arxiv.org/pdf/2608.24994#page=3). The latter also illustrates why subsequent scattering can change the infrared behaviour.

For one outgoing leg put $u_i=\mathbf n\cdot\mathbf p_i$. Its TT norm is
$(E_i+u_i-m_i^2/(E_i-u_i))/\sqrt2$ in the dimensionless units. This follows by subtracting half the transverse trace. Summing by the triangle inequality gives

```math
\|H\|\le\frac{1-r_m^2/(E_d-u_d)}{\sqrt2}\le
\frac{\min(1-r_m^2,\,2S)}{\sqrt2},\qquad S=E_1+E_2 .
```

Indeed $E_d+|\mathbf p_d|\le1$ and $r_m^2/(E_d-u_d)\ge E_d-|\mathbf p_d|\ge1-2S$. Photon-axis singularities can be omitted in the angular integral. Thus $\nu\le v=\beta(1-r_m^2)^2/2$. A detector restricted to an angular subset sees at most this upper bound times its solid-angle fraction under simple mode restriction.

### What is quantized here

Use a **conditional coherent state** $|\alpha\rangle$ of the radiative modes given a particular classical hard history, with $`\|\alpha\|^2=\nu`$. Then average the density matrices over unobserved histories. This is the linear driven-field model of the leading soft radiation. See [Gonzo and Pokraka on coherent soft radiation](https://arxiv.org/abs/2012.01406). Exact energy eigenstates of a closed source, recoil correlations and uncontrolled launch times can remove phase coherence. The model with a known launch phase allows an especially sensitive ideal measurement.

The logarithm is a band integral. Taking $f_-=1/T$ is a resolution convention for a measurement lasting $T$. A window in time has no exact frequency boundary. Sending $f_-$ to zero would extrapolate beyond this experiment. Asymptotic memory sectors and infrared dressing require their own state spaces, as discussed by [Prabhu, Satishchandran and Wald](https://arxiv.org/abs/2203.14334). The formulas do not count a static dressing as a stream of independently available quanta.

## 2. What information can one observation carry?

For equal priors let $`D=\frac12\|\rho_A-\rho_B\|_1`$. Projecting on the positive part of the difference attains success $(1+D)/2$. Restricting modes or adding a detector channel can only reduce it, since any resulting measurement pulls back to a measurement on the input. A detector reporting an answer on fraction $s$ with conditional error $e$ satisfies $s(1-2e)\le D$ by guessing randomly on failures. Even the classical mutual information about the bit is at most $D$ bits for any measurement, by $1-h_2(p)\le |2p-1|$ for binary entropy applied to each posterior.

* **Known templates.** Two pure coherent states have $`D=\sqrt{1-\exp(-\|\alpha_A-\alpha_B\|^2)}\le2\sqrt v`$. This follows by summing their exponential series. The same upper bound applies to mixtures. For arbitrary states of mean occupation at most $v$ it also follows by comparing each state with vacuum. The nonvacuum probability is at most $v$ and purification bounds distance from vacuum by its square root.
* **No vacuum coherence.** If the measurement cannot mix vacuum and excited modes, $D_{\rm accessible}\le\max_X \Pr_X(N>0)\le v$. Both alternatives have at least $1-v$ weight on the identical vacuum. This applies in particular to energy-invariant measurements on the band alone.
* **Unobserved isotropic orientations.** Even a phase-sensitive detector has $D\le(1+\sqrt2)v$ for the coherent mixtures. Rotational averaging kills vacuum–one-quantum coherence because a TT radiation field has no invariant single mode. For each coherent state the probability of at least two quanta is at most $\nu^2/2$ by the Poisson factorial moment. The trace-distance cost of restoring the vacuum off-diagonal block after averaging is therefore at most $\mathbb E\nu/\sqrt2$ per alternative. Add the preceding vacuum-incoherent bound.

That last improvement needs a radiation-state hypothesis. A superposition of vacuum and a rotationally invariant two-quantum state with amplitudes $\sqrt{1-v/2},\ \pm\sqrt{v/2}$ has mean $v$ but distance $2\sqrt{(1-v/2)v/2}$ between signs. Rotational symmetry alone cannot give the linear bound.

## 3. A detector for the two R94 alternatives

One trial draws one of three pairs uniformly and rotates the event uniformly in space. In units of $1/25$ the pairs are $(6,8),(7,8),(7,9)$ for A and $(7,7),(6,9),(8,8)$ for B, with $r_m=1/4$. No ordering information or retention of a particular three-event batch is supplied. The R95 angular calculation gives **equal** mean $P$ for the laws, $\bar P=0.146079082138\ldots$. Write $p_{\ell X}$ for the mean contribution of electric tensor harmonics at degree $\ell$ to $P$ in law $X$, $\delta_\ell=p_{\ell A}-p_{\ell B}$ and $d_\ell=2\ell+1$. Then $\sum\delta_\ell=0$.

**Total number alone.** Mixing Poisson laws of equal mean cancels the first-order term. In fact

$$
D_{\rm number}=\beta^2|\mathbb E_A P^2-\mathbb E_B P^2|+\epsilon,\qquad
|\epsilon|\le4v^3/3 .
$$

The count vector at mean $\nu$ is $\exp[\nu(S_+-1)]e_0$, where $S_+$ shifts a probability list by one. Its second derivative at zero is $(1,-2,1,0,\ldots)$ and its third derivative has absolute sum at most eight. Taylor expansion gives the bound. This very small residual depends on using the exact leading profile. Unmodelled finite-frequency corrections could readily exceed it.

**Resolve the angular modes.** Record vacuum, a single quantum with its $\ell$, or two or more quanta. A single quantum in degree $\ell$ has probability $\mathbb E[e^{-\nu}\beta P_\ell]$. Its angular components are equiprobable by isotropy. The resulting distance is $\beta t$ to within $2v^2$ for $v\le1$, where $t=\sum|\delta_\ell|/2$. Indeed replacing each Poisson trial by zero or one with probabilities $1-\nu,\nu$ costs at most $\nu(1-e^{-\nu})$ in total variation. This detector needs coherent access across directions to sort angular modes. A single point detector measuring an intensity does not implement it.

**Allow a phase reference as well.** In the common-time coherent model the optimal one-event distance obeys

$$
\boxed{\left|D-\beta\left(t+
 \sqrt{\frac12\sum_{\ell\ge2}\frac{\delta_\ell^2}{d_\ell}}\right)\right|
\le6v^{3/2},\qquad v\le1 .}
$$

To see why, the trace-free angular Hessian of $d\log d$, with $d=E-\mathbf n\cdot\mathbf p$, produces the TT term because the angular Hessian of $d$ has zero trace-free part. Thus only electric harmonics occur. In a real basis with the same normalized frequency profile and phase for every event, the one-quantum amplitudes can be chosen real. Rotation averaging makes their second moment $\beta p_{\ell X}I/d_\ell$ in each irreducible representation, with no cross terms. The one-quantum block therefore contributes $\beta t$. The remaining leading difference connects vacuum to the normalized pair singlets

$$
|\Omega_\ell\rangle=d_\ell^{-1/2}\sum_a|\ell a\rangle^{\otimes2}
$$

with matrix elements $\beta\delta_\ell/\sqrt{2d_\ell}$ from the coherent-state expansion. Vacuum diagonal terms cancel to this order. The two nonzero eigenvalues of this block are opposite, with magnitude the Euclidean norm of the listed matrix elements. This explains the additional square root.

For the error bound, discarding sectors above two changes the density matrix in trace norm by at most $2\nu^{3/2}/\sqrt6$ from the Poisson tail. Removing one–two cross terms costs at most $\sqrt2\nu^{3/2}$. The two-quantum diagonal, vacuum Taylor remainder and replacing $e^{-\nu}$ by one in the retained terms together cost at most $(2+\sqrt2)\nu^2$. Averaging and taking half the norm of the difference proves the claim. Unknown phases can destroy the extra term.

### Numerical sizes

The [replay](results.txt) finds $`D_{\rm number}\simeq0.00008796\,\beta^2`$, $`D_{\rm angular}\simeq0.00050416\,\beta`$ and $`D_{\rm coherent}\simeq0.00057924\,\beta`$ at small $\beta$. These are distances. The excess success over guessing is half as large.

Take $f_-=1/(365.25\ {\rm days})$, $f_+=10^6$ Hz. This band is a generous choice for assessing the leading term, with no fitted detector efficiency. The R94 infrared examples put $Mc^2/(hc)$ at 48 or 144 inverse centimetres for the larger-gap transition of each calibration. Here $h$ denotes Planck's constant. Use [CODATA constants](https://physics.nist.gov/cuu/pdf/wall_2022.pdf).

| Quantity | 48 inverse cm | 144 inverse cm |
|---|---:|---:|
| Parent rest energy | 5.95 meV | 17.85 meV |
| Maximum strain norm bound at 1 kpc | $6.77\times10^{-85}$ | $2.03\times10^{-84}$ |
| Mean occupation in the full band | $6.87\times10^{-61}$ | $6.18\times10^{-60}$ |
| Ideal angular distance | $2.37\times10^{-63}$ | $2.13\times10^{-62}$ |
| Ideal phase-sensitive distance | $2.72\times10^{-63}$ | $2.45\times10^{-62}$ |

## 4. Many events and a fixed mass budget

Suppose the same law generates $n$ independent trials in separately accessible, labelled radiation registers. The receiver may measure all registers jointly. Denote the optimal distance by $D_n$ and the distance from the angular readout on every register by $D_n^{\rm ang}$. Then

```math
0\le D_n-D_n^{\rm ang}\le \sqrt{2n}\,v .
```

Project each register onto vacuum plus one quantum. The probability that any projection fails is at most $nv^2/2$. Projecting an unnormalized density matrix as $\rho\mapsto Q\rho Q$ changes its trace norm distance from the original by at most $2\sqrt{\Pr(\text{failure})}$, by purifying and expanding the two outer products. Within the retained subspace both laws are diagonal in the same angular blocks. Distinguishing the subnormalized states requires only the stated angular outcomes. Their absolute differences form a subset of the classical distance sum. The triangle inequality proves the result. Thus the small single-event coherence benefit can become negligible at useful aggregate success.

For an explicit threshold define

$$
B=\tfrac12\sum_\ell(\sqrt{p_{\ell A}}-\sqrt{p_{\ell B}})^2 .
$$

The one-event root fidelity $`F=\|\sqrt{\rho_A}\sqrt{\rho_B}\|_1`$ and the angular outcome affinity $F_c=\sum_j\sqrt{P_A(j)P_B(j)}$ satisfy

$$
F\ge1-\beta B-3v^2/2,\qquad F_c\le1-\beta B+v^2.
$$

For the first bound, insert the vacuum-plus-one projector between the square roots. Its complement costs at most $v^2/2$ by Hilbert–Schmidt Cauchy–Schwarz. The projected product has the same singular values apart from zeros as the product of the projected states' square roots, by polar decomposition. The vacuum contributes at least $1-\beta\bar P$, and the one-quantum affinity at least $e^{-v}\beta(\bar P-B)$. For the upper bound, vacuum contributes at most $1-\beta\bar P+v^2/2$, the one-quantum outcomes at most $\beta(\bar P-B)$ and the remaining outcome at most $v^2/2$.

Affinities multiply. The classical minimum of two probabilities is at most their geometric mean. Purifying two quantum states with maximal overlap $F$ gives the upper bound from pure-state distance. Such purifications follow by vectorizing their square roots and using the polar unitary. Hence

$$
1-F_c^n\le D_n^{\rm ang}\le D_n\le\sqrt{1-F^{2n}} .
$$

For 75% success $D_n$ must reach $1/2$. With $B\simeq5.97\times10^{-6}$ the two bounds bracket the threshold as follows. Values are rounded scale estimates within this model.

| Parent rest energy | Necessary events | Sufficient events with ideal angular sorting | Parent mass processed |
|---|---:|---:|---:|
| 5.95 meV | $5.12\times10^{63}$ | $2.47\times10^{64}$ | roughly $5.43\times10^{25}$ to $2.62\times10^{26}$ kg |
| 17.85 meV | $5.68\times10^{62}$ | $2.74\times10^{63}$ | roughly $1.81\times10^{25}$ to $8.73\times10^{25}$ kg |

These budgets assume independent draws, known event registers and access to the whole outgoing field. No practical source or receiver is supplied. If an opportunity emits with probability $q$ independent of the law and otherwise gives the same vacuum, the single-opportunity distance becomes exactly $qD$. Discarding all silent trials without charging for them would bias a feasibility estimate.

Finally write $\mu_i=M_i S_i$ for the mass equivalent of the **hard photon energy** of decay $i$. For independent modes or incoherent addition in expectation, the angular inequality in section 1 gives

$$
\sum_i\nu_i\le\frac{4\log(f_+/f_-)}{\pi m_{\rm P}^2}\sum_i\mu_i^2
\le\frac{4\log(f_+/f_-)}{\pi m_{\rm P}^2}\mu_{\max}\sum_i\mu_i .
$$

At fixed total photon energy, splitting it into ever smaller independent events can erase the radiation record from this band. Even a kilogram of photon mass equivalents from the 48 inverse cm example gives a mean band count below $5.7\times10^{-22}$ under this bound. Aligned coherent amplitudes in the same modes instead admit a bound proportional to $(\sum_i\mu_i)^2$ by the triangle inequality. Coherence across sources, cosmological transport, nonlinear gravity and the distinction between a finite-band readout and a permanent displacement require separate treatment.

Holding the **gravitational wave energy in the observed band** fixed asks a different question. For a flat energy spectrum the mean count is then $E_{\rm GW}\log(f_+/f_-)/[h(f_+-f_-)]$, independent of how the events are partitioned. For an arbitrary spectrum it lies between $E_{\rm GW}/(h f_+)$ and $E_{\rm GW}/(h f_-)$. Neither energy nor mean count alone identifies the angular state.

## Replay and limitations

Run **python -B check.py** with the standard library. It recomputes the R95 angular powers through $\ell=16{,}384$. For the daughter of energy $z$ and momentum magnitude $k$, the integral of $P_\ell(t)/(z-kt)^3$ uses the positive series of the denominator and
$`\int_{-1}^1t^nP_\ell(t)\,dt=2n!/[(n-\ell)!!(n+\ell+1)!!]`$ for $n\ge\ell$ with even difference, zero otherwise, by Rodrigues' formula. Here $k/z<0.824$. The omitted denominator series after degree 480 is bounded by the geometric tail beginning with $\binom{483}{2}0.824^{481}$ and ratio below $0.828$ before multiplication by $z^{-3}$. Each angular power is at most $2(2\ell+1)/[(\ell-1)\ell(\ell+1)(\ell+2)]$ since the Legendre factors have absolute value at most one and the three absolute weights sum to at most one. The telescoping tail is below $7.46\times10^{-9}$ per law and also bounds the omitted part of $B$. The code uses floating point, with no certified roundoff enclosure.

The error estimates above control the stated coherent-state model and its numerical truncations. They give no bound on corrections to the assumed flat soft profile, the radiation state, or the source physics. A discrepancy in the hard photons remains an entirely different way to tell the laws apart.
