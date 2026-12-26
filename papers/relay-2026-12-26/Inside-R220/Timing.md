# Two decays can clock an unknown quantum chain

**Daniel John Murray · The Bounded Observer · R220 · Analytical draft for review**

[Guide](README.md) · [Passive model](Return.md) · After R219, Clock · [Numerical replay](timing.py)

Can an observer identify a distant link if nobody supplies a calibrated clock? Give the recorder two other decaying modes. Their rates are unknown. Partition the record in order, at cuts shared by all channels. The amount written by the first reference serves as a clock. How quickly the second fills relative to the first reveals the distortion of that clock. The signal can then be read on the same scale.

For the ideal passive chain with $n$ possible links, **$n+2$ bins per output suffice**. In a sufficiently short observation, population probabilities determine all connected hopping magnitudes, detunings relative to one reference and escape rates in units of the unknown duration. Even the bin boundaries can be inferred as fractions of that duration. With finite counts and fixed target error the cost of detecting a final link of strength bounded away from zero still scales as $\Theta(h^{-(4n+1)})$ prepared excitations for durations of order $h$. With every link similarly present, distinguishing two separated ranges of the last detuning in units of the first reference rate costs two further inverse powers of $h$.

This is a result about inference inside a specified physical model. It assumes two clocks with different exponential laws, a common start and a shared order of arrivals. It does not derive those conditions from bounded observation.

## 1 · What the recorder has

Take [the passive model](Return.md) with fixed $n\ge1$, now allowing arbitrary real site frequencies $\Delta_0,\ldots,\Delta_n$ in the frame rotating with the first reference. Write $H$ for the real symmetric tridiagonal matrix with these diagonal entries and real hoppings $g_1,\ldots,g_n$. Set $P=ee^\dagger$ for the projector onto site zero. Only site zero emits. Its escape rate is $\kappa$. The two reference modes have escape rates $\kappa_1,\kappa_2$.

Split an $N$-excitation number state passively between site zero and the first reference. Prepare the other reference in an independent $N$-excitation number state. The total launch is $2N$. The first two arms have a definite relative preparation, with no phase relative to vacuum required. Their one-particle amplitudes and the independent third amplitude are

```math
 p(t)=A\sqrt{\kappa}\,[e^{(-iH-\kappa P/2)t}]_{00},\qquad
 r(t)=B\sqrt{\kappa_1}\,e^{-\kappa_1t/2},\qquad
 c(t)=C\sqrt{\kappa_2}\,e^{-(\kappa_2/2+i\omega)t}.
```

The unknown complex constants include the split and static attenuation before mixing, with $|A|^2+|B|^2\le1$ and $|C|\le1$. The offset $\omega$ drops out. Send $p,r$ through the fixed six-output isometry

$$
 \frac{p}{\sqrt3},\quad \frac{r}{\sqrt3},\quad
 \frac{p+r}{\sqrt6},\quad\frac{p-r}{\sqrt6},\quad
 \frac{p+i r}{\sqrt6},\quad\frac{p-i r}{\sqrt6}.
$$

The sum of the intensities is $|p|^2+|r|^2$. The two pairwise differences, multiplied by $3/2$, give the real and imaginary parts of $p\bar r$. Count $c$ separately. Each group of $N$ quanta is the symmetric power of one mode. Expanding that power over the disjoint port and bin subspaces gives multinomial counts, including an unobserved loss category.

Each port uses the same unknown cuts

```math
 0=t_0<t_1<\cdots<t_{n+1}<t_{n+2}=T.
```

A common monotone distortion of the coordinate on the written record is allowed. Cuts are fixed for a given launch independently of the individual detection events. Mixing compares amplitudes at the same physical instant before binning. Relative port weights and the two phase settings are supplied. Assume ideal counting with no background, dead time or saturation up to $N$ per bin per port. No absolute time stamp, separate timing of each excitation or measurement of a time derivative is used. The two reference modes and the counters have a finite excitation or count range for each finite launch. The output field is still a continuum. The cost bound counts prepared quanta, leaving the construction of synchronized channels, gates, counters, bandwidth and reset outside the budget.

For uniform estimates assume $T/h$ lies in a fixed compact positive interval as $h\downarrow0$. Every bin occupies at least a fixed positive fraction of $T$. The rates and $|A|,|B|,|C|$ lie in fixed compact positive intervals, with $|\kappa_1-\kappa_2|$ bounded below by a positive constant. Frequencies relative to reference one and hopping magnitudes are bounded above in absolute value. Couplings may vanish. A fixed lower bound on nonzero couplings is needed only for the uniform finite-count tests below. Constants in the estimates may depend strongly on these bounds and on $n$.

## 2 · Reading a clock without knowing either rate

Use cumulative population summaries

```math
 u_i=\frac{\int_0^{t_i}|r|^2dt}{\int_0^T|r|^2dt},\qquad
 V_i=\frac{\int_0^{t_i}|c|^2dt}{\int_0^T|c|^2dt},\qquad
 Z_i=\frac{\int_0^{t_i}p\bar r\,dt}{\int_0^T p\bar r\,dt}.
```

Use all $n+1$ interior cuts for $u_i,Z_i$ and only the first two for $V_i$. This gives $3n+5$ real numbers. The complex denominator is $A\bar B\sqrt{\kappa\kappa_1}T(1+O(h))$. All static factors cancel.

Introduce the unknown dimensionless quantities and effective duration

$$
 s=1-e^{-\kappa_1T},\qquad \lambda=s/\kappa_1,\qquad
 d=\lambda(\kappa_1-\kappa_2),\qquad
 L_s(u)=-\frac{\log(1-su)}{s}.
$$

The first clock reads $u=(1-e^{-\kappa_1t})/s$, so $t=\lambda L_s(u)$ and $dt=\lambda e^{\kappa_1t}du$. Define

```math
 \mathcal F[q]\,(u)=\frac{\int_0^u q(y)\,dy}{\int_0^1 q(y)\,dy}.
```

The second clock and the signal now satisfy

```math
 V_i=\mathcal F[e^{d L_s}]\,(u_i),\qquad
 Z_i=\mathcal F[(e^{G L_s})_{00}]\,(u_i),
 \qquad G=\lambda(-iH-\kappa P/2+\kappa_1 I/2).
```

For the signal write

$$
 a=G_{00}=(s-\lambda\kappa)/2-i\lambda\Delta_0,\qquad
 x_j=\lambda\Delta_j,\quad b_j=(\lambda g_j)^2,\quad
 w_0=1,\quad w_j=\prod_{k=1}^j b_k,\quad v_j=w_j x_j\quad (1\le j\le n).
$$

Thus $G_{jj}=s/2-i x_j$ away from the launch site. A pair of outward and return steps across edge $j$ contributes $-b_j$.

**Identifiability theorem.** Within the stated short-duration class for sufficiently small $h$, these summaries determine $s,d,a,w_j,v_j$ exactly at the population level. This means the underlying bin probabilities, before finite counting noise. With $L=L_s(1)$, the reconstruction is

```math
 \frac{t_i}{T}=\frac{L_s(u_i)}{L},\qquad
 (\kappa_1T,\kappa_2T,\kappa T,\Delta_0T)
 = L(s,s-d,s-2\mathrm{Re}\,a,-\mathrm{Im}\,a),
```

```math
 |g_j|T=L\sqrt{w_j/w_{j-1}}\quad(w_{j-1}>0),\qquad
 \Delta_j T=L\,v_j/w_j\quad(w_j>0).
```

One can fit the exact integral formulas jointly. The expansions below prove injectivity and bound error. Truncating the formulas during fitting could overwhelm the very signal sought.

The first missing link is identifiable. Sites beyond it are inaccessible. Hopping signs can be changed by local sign conventions. A simultaneous rescaling of all times by a positive factor and all rates and frequencies by its inverse preserves these records. The experiment supplies relative units and leaves that scale undetermined.

## 3 · Why a finite number of cuts suffices

Compare two admissible parameter sets at the same nominal scale $h$. Use $\delta$ for their difference. Let $E$ be the largest absolute difference across all retained $u_i,V_i,Z_i$. Put

$$
 D_C=|\delta d|+|\delta(ds)|,\qquad
 D_P=|\delta a|+\sum_{j=1}^n\big(|\delta w_j|+|\delta v_j|\big).
$$

We prove the uniform inverse bound $D_C+D_P\le K E$. The parameter sets can have different durations, cuts, rates, gains and interior Hamiltonians.

**Common interpolation step.** The $u_i$ stay uniformly separated from each other and the endpoints. The derivatives of both normalized cumulatives with respect to $u$ are uniformly bounded. Comparing the two functions at one common set of $u_i$ therefore costs at most $O(E)$. For $q,q'$ both $1+O(h)$ in supremum norm, subtracting the two quotients gives

```math
 \mathcal F[q]\,(u)-\mathcal F[q']\,(u)
 =\mathcal P[q-q']\,(u)+O(h\|q-q'\|_\infty),\qquad
 \mathcal P[z]\,(u)=\int_0^u z(y)dy-u\int_0^1 z(y)dy.
```

In particular $`\mathcal P[y^k]\,(u)=\phi_k(u)=(u^{k+1}-u)/(k+1)`$. For any $m$ distinct positive integer exponents, the matrix of these functions at $m$ distinct interior cuts is invertible. Otherwise, dividing a vanishing combination by $u$ gives a nonzero sum of at most $m+1$ monomials with those $m$ positive zeros and the additional zero at $1$. Such a sum has at most $m$ distinct positive zeros. To see this, divide by its lowest power and apply Rolle's theorem inductively to the derivative. Compact separation makes the inverse uniformly bounded.

**Calibrating the two decays.** Since $|d|\gtrsim h$ and $s=O(h)$, we have $h|\delta s|\lesssim D_C$. Uniformly on $[0,1]$,

$$
 e^{dL_s(u)}=1+du+(ds+d^2)u^2/2+O(h^3),
$$

$$
 \delta(e^{dL_s(u)})=(\delta d)u+\delta(ds)u^2/2+O(h D_C).
$$

For the second line, the analytic tail has first partial derivatives in $d,s$ of order $O(h^2)$ and $|\delta(d^2)|=O(hD_C)$. Thus the two cumulative differences have leading columns $\phi_1,\phi_2/2$ and an error $O(hD_C)$. Invert and absorb this error for small $h$ to obtain $D_C\lesssim E$. Equal reference rates would give $V_i=u_i$ for every $s$, losing this calibration.

**Reading the chain.** First compare signals at fixed $s$. Varying $s$ while holding $a,x_j,b_j$ fixed costs $O(h|\delta s|)$ in signal amplitude. Indeed the derivative of $L_s$ is bounded and multiplies $G=O(h)$. Changing a diagonal of $G$ away from zero affects the return only after two steps. The cost of bringing the signals to a common $s$ is thus $O(D_C)$.

At common $s$ the uniform difference expansion is

```math
 \delta (e^{G L_s(u)})_{00}
 =(\delta a)u+\sum_{j=1}^n(-1)^j
 \left(\frac{\delta w_j}{(2j)!}u^{2j}
 -i\frac{\delta v_j}{(2j+1)!}u^{2j+1}\right)+O(hD_P).
```

Here the remainder must scale with the **difference** of the two models. An absolute Taylor error would fail for nearly identical chains. The following walk argument gives the required bound.

* Every closed walk of maximum depth $j>0$ contributes a factor $(-1)^j w_j$. The unique shortest walk goes straight out and back. One extra stay at $j$ contributes $(s/2)w_j-i v_j$ times the same sign. The $s$ term has difference $O(hD_P)$. A single extra stay at any shallower site also has difference $O(hD_P)$.
* To check this even near a missing link, denote the second parameter set by primes. Factor the minimal product first and telescope the other factors. For $1\le i\le j$ there is a fixed $M$ with

```math
 w'_j|\delta b_i|\le(Mh)^{2(j-i+1)}
 (|\delta w_i|+b_i|\delta w_{i-1}|),\qquad
 w'_j|\delta x_i|\le(Mh)^{2(j-i)}
 (|\delta v_i|+|x_i|\,|\delta w_i|).
```

These follow by expanding $w_i=w_{i-1}b_i$, $v_i=w_i x_i$ and bounding the remaining primed products. They require no division by a small coupling.
* Each additional pair of hops brings a factor $-b_i$. Each extra stay brings $a$ or $s/2-i x_i$. With two or more extra stays, at least one $O(h)$ factor survives differencing a stay. A differenced hop pair already has the $O(h^2)$ weight above. Walks staying at zero alone give $a^m$ at length $m$. For $m\ge2$ their differences are $O(m(Mh)^{m-1}D_P)$. In total, for each nonleading walk at length $m$ the difference is bounded by $m K_0^m hD_P$ for a fixed $K_0$. The at most $3^m$ walks are summable with the exponential factorial. In the displayed leading terms replacing $L_s(u)$ by $u$ costs another $O(hD_P)$.

After normalization by $\mathcal F$, the real parts use the $n+1$ powers $1,2,4,\ldots,2n$ and the imaginary parts use $1,3,\ldots,2n+1$. Both interpolation matrices are invertible. Hence $D_P\lesssim E+D_C+hD_P$. Absorbing the last term finishes the proof. In particular exact equality of summaries forces equality of the reconstructible quantities in Section 2.

## 4 · What finite records cost

For each bin the probability per launched quantum is $O(h)$. Each population denominator in Section 2 has magnitude at least a constant times $h$. Form cumulative ratios of measured frequencies, declaring an arbitrary decision if a denominator vanishes. With $\widehat E$ the largest absolute error in the summaries, binomial variances, a union bound and the quotient rule give

$$
 \Pr(\widehat E>\epsilon)\le \frac{K'}{Nh\epsilon^2}\qquad (0<\epsilon\le\epsilon_0).
$$

Indeed, making every underlying frequency accurate to a small constant times $h\epsilon$ suffices to keep each denominator away from zero and each ratio accurate to $\epsilon$. Select the nearer admissible set of summaries in maximum norm. A finite net of each compact hypothesis set to a small fraction of their separation suffices for the decision.

* **Final link.** Compare $g_n=0$ with all $n$ hopping magnitudes bounded below by a fixed positive constant. The difference in $w_n$ is at least a constant times $h^{2n}$. By the inverse bound this is also a lower bound up to constants on the separation of the summaries. At fixed target error below $1/2$, $N=O(h^{-(4n+1)})$ suffices.
* **Final frequency.** With all links bounded below, compare two fixed separated ranges of the dimensionless ratio $\Delta_n/\kappa_1=x_n/s$. Now $w_n\gtrsim h^{2n}$, so $|\delta x_n|\lesssim E/h^{2n}$ and $|\delta s|\lesssim E/h$. Since $s\asymp h$ and $x_n=O(h)$, the gap requires $E\gtrsim h^{2n+1}$. Thus $N=O(h^{-(4n+3)})$ suffices.

The design needs no exact duration. The uniform budget does require a lower scale for the available exposure. Neither bound is uniform over arbitrarily short unknown runs at fixed $N$.

**Sharpness for the output-only model.** Fix the nuisance parameters to be identical in the two alternatives, choosing a pair differing only at the last link or only in the final frequency, respectively. Let $f_0,f_1$ be the two full one-particle output amplitudes of the signal alone, prior to attenuation. A return affected by the last link needs $2n$ hops. A change of the final frequency requires an additional stay at depth $n$. Hence

```math
 D^2=\|f_1-f_0\|_{L^2[0,T]}^2=O(h^{2k+1}),\qquad
 k=2n\ \text{or}\ 2n+1
```

respectively. Complex returns warrant a phase check. Put $z=\langle f_0,f_1\rangle$ and $`J=\sqrt{(1-\|f_0\|^2)(1-\|f_1\|^2)}`$. Use the same fictitious single lost mode to purify each output, with its phase chosen separately in each model. Since $J\to1$ and $`|\mathrm{Im}\,z|\le\|f_0\|D`$, the two one-particle purifications can have real overlap

```math
 q_*=\mathrm{Re}\,z+\sqrt{J^2-(\mathrm{Im}\,z)^2}\in[0,1],
 \qquad 1-q_*=O(D^2).
```

Indeed $`1-\mathrm{Re}\,z-J`$ is half the squared distance with aligned loss phases. The lost amplitudes differ in magnitude by $O(\sqrt h D)$. The extra cost of canceling the imaginary part is $O(hD^2)$.

For any purified launch $\sum_m |m\rangle|\psi_m\rangle$ at the signal input and a retained reference, the full output purifications have overlap $`\sum_m\|\psi_m\|^2 q_*^m\ge1-O(N_{\rm tot}D^2)`$ for at most $N_{\rm tot}$ prepared quanta. The inaccessible loss phases cannot change the accessible statistics. Any measurement event differs in probability by at most twice the norm distance of the purifications, hence by $O(\sqrt{N_{\rm tot}}D)$. Fixed advantage requires $\Omega(h^{-(2k+1)})$ quanta. This bound covers arbitrary retained references for a single passive launch at zero and no readout of the residual chain. It establishes both powers for the specified tests.

## 5 · A check and boundaries

For $n=2$, take $(\kappa,\kappa_1,\kappa_2)=(1.2,0.6,1.8)$, frequencies $(0.4,-0.75,0.3)$, hoppings $(1,0.8)$ and cuts at $(0.25,0.5,0.8)T$. Change only $g_2$ to zero, or only $\Delta_2$ to $0.5$. The table takes the maximum absolute change in the complex cumulative ratio over the three cuts. The maximizing cut for the link moves from $0.5T$ in the first two rows to $0.8T$ in the last two.

| Duration | Max absolute link difference divided by $T^4$ | Max absolute frequency difference divided by $T^5$ |
|---:|---:|---:|
| 0.5 | 0.00291266777 | 0.000104285487 |
| 0.125 | 0.00257824737 | 0.0000971850247 |
| 0.03125 | 0.00252646716 | 0.0000959711916 |
| 0.0009765625 | 0.00251926174 | 0.0000956294573 |
| Leading limit | 0.00251904 | 0.0000956188444 |

Run `python -B timing.py` with mpmath 1.3.0 and assertions enabled. The [script](timing.py) uses $M=-iH-\kappa P/2-\kappa_1 I/2$ and $Z_i=J_M(t_i)/J_M(T)$ with $`J_M(t)=\sum_{k=0}^{74}(M^k)_{00}t^{k+1}/(k+1)!`$ at 65 decimal digits. The limits at the maximizing cut $y=0.8$ are $0.8^2(y-y^5)/120$ and $0.8^2(0.2)(y-y^6)/720$. It also checks sign invariance, disconnection and the drift example below.

For an independent inverse check at $T=1/8$, the script integrates the seven port intensities by 20-point Gauss–Legendre quadrature per bin with nontrivial complex gains. Only the resulting four rows of probabilities enter the fit. It recovers all three cut fractions and eight duration-scaled parameters to absolute error below $10^{-40}$. This is numerical agreement on one synthetic population, with no claim of comparable precision from finite counts.

An unconstrained root finder can return inadmissible answers. In testing, a different start gave a negative squared last hopping and a large spurious detuning. The replay initializes the chain fit from a quartic interpolant of the cumulative signal, refines using the full numerical model and checks positivity. This local method has no global convergence guarantee. Section 3 supplies uniqueness within the stated parameter class. Section 4 uses a search over that class for the statistical bound.

**On resonance even the interferometer can go.** If every $\Delta_j=0$, the signal is real up to its static complex factor. Prepare three separate number states and measure only the three intensity cumulatives. The signal then gives $`\mathcal F[((e^{G L_s})_{00})^2]`$. Squaring multiplies the leading real difference by two with an $O(hD_P)$ remainder. The same real interpolation and clock proof gives the final-link exponent with $3N$ total launch. Allowing unknown detunings reintroduces ambiguities in intensity alone, including conjugation of the entire waveform.

**How much drift erases a link?** Let $a_0(t),a_1(t)$ be the two resonant real return amplitudes without their common $\sqrt\kappa$ factor. For short times both are positive. Permit an unknown time-dependent attenuator before mixing. Under law zero choose a constant amplitude transmission $\eta$ strictly between zero and one. Under law one choose $\eta a_0(t)/a_1(t)$. This is passive for sufficiently small $h$ and differs from $\eta$ by only $O(h^{2n})$. The recorded signal is identical under both laws, as are the reference arms. The inaccessible loss can absorb the difference. No increase in counts can resolve this ambiguity.

Conversely, a uniform multiplicative perturbation of size $\rho$ to the nonzero signal transmission changes every unnormalized cumulative by $O(h\rho)$ and every normalized summary by $O(\rho)$. Thus unknown drift $o(h^{2n})$ preserves the link exponent. At order $h^{2n}$ the allowed coefficient and form matter. The same argument for complex transmission, allowing phase drift, puts the corresponding final-frequency boundary at $h^{2n+1}$.

**Shared timing matters.** The location of a common cut can change by a fixed fraction of the run as long as cuts stay separated. If the channels are instead binned at mismatched cuts, errors of at most $\rho T$ in the cuts induce $O(\rho)$ errors in the summaries by bounded intensity and the denominator estimates. Therefore mismatches $o(h^{2n}T)$ are harmless for the link test. In the intensity-only variant, a mismatch of order $h^{2n}T$ can already erase the distinction. Adjust one constant gain to match the full signal probability, then choose each signal cut so that its cumulative fraction matches the other model. The fractions at equal cuts differ by $O(h^{2n})$ and their derivatives with respect to $t/T$ stay uniformly positive. The required shifts have the claimed size and preserve order. Every bin probability then agrees. This last obstruction concerns separate intensity records. It does not assume an independent timing warp can undo interference already recorded at common instants.

The useful resource here is the joint reading of three records under shared conditions. The two references recover a common duration in internal units. They cannot validate the assumed channel laws or recover a universal physical time standard.
