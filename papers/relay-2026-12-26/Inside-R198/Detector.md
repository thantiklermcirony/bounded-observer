# What must the detector record to see a direction?

**Daniel John Murray · The Bounded Observer · R198 · Finite measurement model**

[Guide](README.md) · [Calculation](detector.py) · [Results](detector.txt) · [Ratio algebra](Recover.lean)

A single return history cannot generally tell which way a charge is moving. A fixed array that separates opposite directions can. In the model below a single coherent timing filter serves **all** detectors at once. A ratio of two counted probabilities cancels even the unknown amplitude of the original clock. The apparatus needs coherent alternatives of different durations, access to the selected joint modes and calibrated gains. We give finite error bounds and a case where these resources are expensive.

## 1 · A complete scalar history still loses the direction

Let $b$ be a normalized scalar port in a time-independent Hamiltonian

```math
 H=\begin{pmatrix}e&V^\dagger\\ V&K\end{pmatrix},\qquad
 G(z)=\langle b,(z-H)^{-1}b\rangle,\qquad z=E+i\eta,\quad \eta>0 .
```

In the resolved channel take $K$ to be multiplication by the outgoing energy in a known set of joint recoil and radiation modes. The angular projection $P_B$ selects a measured region $B$ of these modes and sums the two transverse polarizations.

Conjugate $H$ by any unitary that fixes $b$ and exchanges opposite outgoing directions. Every scalar return $\langle b,\exp(-itH)b\rangle$ and every $G(z)$ stays identical. In an inversion-related family with even angular gain this can exchange $v$ and $-v$. Therefore even exact scalar information over all times cannot in general supply the sign in a fixed laboratory frame. Merely dividing the spectrum into more energy bins cannot fix this.

Use instead the filtered state and joint probabilities

```math
 \Phi=i\eta(z-H)^{-1}b,\qquad
 p_b=|\langle b,\Phi\rangle|^2,\qquad p_B=\|P_B\Phi\|^2 .
```

Block elimination gives

```math
 \frac{p_B}{p_b}=\|P_B(z-K)^{-1}V\|^2=:X_B,\qquad p_b=\eta^2|G(z)|^2 .
```

Summing over a complete complement partition gives $\sum_B X_B=\mathrm{Im}(1/G)/\eta-1$. A further check is $`\|\Phi\|^2=-\eta\,\mathrm{Im}\,G`$. A scalar response thus checks an inclusive sum without identifying its angular division. If other channels exist, record them separately or include their uncertainty in the missing probability.

## 2 · A finite coherent timing filter

Use the identity

```math
 \Phi=\int_0^\infty \eta e^{-\eta t}e^{-i(H-E)t} b\,dt .
```

Choose $N$ cells of length $\Delta$ and $T=N\Delta$. Cell $n=0,\ldots,N-1$ gets weight $w_n=e^{-\eta n\Delta}(1-e^{-\eta\Delta})$ and its exponential mean time

$$
 t_n=n\Delta+1/\eta-\Delta/(e^{\eta\Delta}-1),\qquad
 W=\sum_n w_n=1-e^{-\eta T}.
$$

A sufficient interferometer has a finite path label with state $|a\rangle=\sum_n\sqrt{w_n/W}|n\rangle$. On path $n$ launch the same normalized input so that its age at the common output is $t_n$. Coherently add the phase $Et_n$ on that arm. Project the label back onto $|a\rangle$ before any timing information escapes. In this output count the port, the simultaneous angular bins and any other channels. Count all other label outcomes as well. The unnormalized system component in the selected output is

$$
 \Phi_N/W,\qquad
 \Phi_N=\sum_n w_n e^{-i(H-E)t_n}b .
$$

Multiply the joint outcome frequencies by $W^2$ to estimate the squared components of $\Phi_N$. All ratios below cancel that factor. Each path uses the same $H$. Neither the clock energy nor the detector directions are scanned. A finite version can use controlled powers of the same fixed step $e^{-i(H-E)\Delta}$, with the common fractional offset applied once. A coherent input delay, phase standard, path recombination and final mode sorter are extra resources. A classical schedule of independently launched packets would instead average intensities, losing the cross terms in the integral.

The energy error of a reference, timing uncertainty and imperfect overlap of recoil states between paths matter. In particular an inaccessible clock or battery retaining path information can destroy the interference. This construction assumes access to the mode projectors at the end of propagation or an isometric map taking them to the detectors while preserving the path coherence. With a free outgoing recoil mode one may sum over its unread labels **after** interference. In general the projection is onto the joint component of the filtered state. Raw far-field photon counts or a detector inside the interaction region do not automatically implement it. A coupled detector must be included in the dynamics or separately calibrated.

### A dimension-independent error budget

If $b$ lies in the domain of $(H-E)^2$, put $`M_2=\|(H-E)^2 b\|`$. Then

```math
 \|\Phi-\Phi_N\|\le e^{-\eta T}+\Delta^2 M_2/8 .
```

The omitted tail has norm at most its weight. In each cell the first-order Taylor term about $t_n$ averages to zero. The second-order remainder is bounded by $M_2/2$ times a variance no greater than $\Delta^2/4$. With only a finite first norm one can use $`\Delta\|(H-E)b\|`$ for the discretization term. An additional error $\epsilon_t$ in each age and $\epsilon_\phi$ in each phase contributes at most $`\epsilon_t\|(H-E)b\|+\epsilon_\phi`$ if phases are referenced to actual ages. Use a separate allowance for all other imperfections. A common frequency offset can instead be charged to the energy tolerance below.

Suppose $m$ recorded outcomes have simultaneous probability intervals $[l_i,u_i]$ in the selected path and the total vector norm error is at most $\epsilon$. Then the corresponding ideal amplitude norms lie in

$$
 L_i=\max(0,W\sqrt{l_i}-\epsilon),\qquad
 U_i=\min(1,W\sqrt{u_i}+\epsilon).
$$

For $n$ independent full launches, an allowance $\sqrt{\log(2m/\alpha)/(2n)}$ on each observed frequency, clipped to $[0,1]$, gives simultaneous coverage at least $1-\alpha$ by the bounded Bernoulli tail inequality and a union bound. Indeed the centered Bernoulli log moment generator has second derivative at most $1/4$ under exponential tilting. Integrating twice gives an upper bound $\lambda^2/8$, and optimizing the exponential tail yields $e^{-2n s^2}$ for one side at error $s$. Calibration and systematic uncertainties need separate bounds. A zero lower bound on a needed denominator blocks a finite upper estimate.

## 3 · From a finite annulus to the logarithmic coefficient

Use radiation coordinates $k=ru$ with volume $`r^2dr\,d\Omega`$ and calibrated unit radiation speed. Define

$$
 S(r,u)=r\sum_\lambda |V_\lambda(ru)|^2,\qquad D(r,u)=[K(ru)-E]/r .
$$

In the subcritical soft model $D\to d(u)=1-u\cdot v>0$ and $S\to S_0(u)=|g_0(u)|^2 Q^2|\Pi_u v|^2$, where $\Pi_u=I-uu^T$. On a finite annulus $r_0\le r\le r_1$ of a detector aperture $B$,

$$
 X_B=\int_B d\Omega\int_{r_0}^{r_1}\frac{dr}{r}
       \frac{S(r,u)}{D(r,u)^2+(\eta/r)^2}.
$$

Thus $X_B/(|B|\log(r_1/r_0))$ estimates the aperture average of $\Gamma=S_0/d^2$. Replace $X_B$ by the interval $[(L_B/U_b)^2,(U_B/L_b)^2]$ when the denominators are resolved. No fit to a divergence is needed.

For example assume $D,d\ge a>0$, $S_0\le C$, $|S-S_0|\le s$ and $|D-d|\le f$ throughout the bin. The absolute bias in this average is bounded by

$$
 s/a^2+2C(f+\eta/r_0)/a^3 .
$$

This follows by replacing the positive denominator length $\sqrt{D^2+(\eta/r)^2}$ by $d$ and bounding the derivative of the inverse square. To quote a point value add the known angular variation of $\Gamma$ across the aperture. If $K=E_{\rm matter}(p-ru)+r$ and the matter Hessian norm is bounded by $B_2$ nearby, one may use $f=B_2 r_1/2+\epsilon_E/r_0$ with probe-energy offset at most $\epsilon_E$. These bounds deteriorate near a tangency. Recovery in the limit requires controlling $\eta/r_0$, the soft approximation, angular resolution and counting errors separately.

A finite box replaces the integral by a sum. A continuum estimate needs calibrated mode weights, angular coverage and an independent discretization bound. No fixed finite set of modes can demonstrate an asymptotic divergence.

## 4 · Opposite bins can dispense with the port estimate

Match every accepted $(r,u)$ in a forward bin about $n$ with $(r,-u)$ in the opposite bin, using the same radial and angular weights. Put $x=n\cdot v$ and

$$
 h=|v|\sup_{u\in B}|u-n|+f+\eta/r_0 .
$$

An upper speed bound may replace $|v|$. Require $|x|+h<1$. The forward and backward denominator lengths are respectively within $h$ of $1-x$ and $1+x$. Assume the amplitude gain ratio $\sqrt{S(r,u)/S(r,-u)}$ lies in a known interval $[\gamma_-,\gamma_+]$ with positive endpoints. Matched zero contributions may be omitted. Include any unequal detection efficiencies in this ratio if the probabilities have not already been corrected. The limiting transverse numerator cancels between paired directions when the gains are even. That symmetry alone is insufficient to bound finite-radius corrections near a transverse zero.

For $R=\sqrt{p_+/p_-}$, pointwise comparison of the integrands and then integration give

$$
 \gamma_-\frac{1+x-h}{1-x+h}\le R\le
 \gamma_+\frac{1+x+h}{1-x-h}.
$$

Write $\chi(t)=(t-1)/(t+1)$. The direct finite interval is

```math
 \chi\!\left(\frac{L_+}{U_-\,\gamma_+}\right)-h
 \ \le\ x\ \le\
 \chi\!\left(\frac{U_+}{L_-\,\gamma_-}\right)+h .
```

There is no $p_b$ in this result. Low selected counts can still make it uninformative. With exact equal gains and vanishing errors the formula reduces to [Recover.pair](Recover.lean). The same inequalities hold for discrete paired modes with no continuum extrapolation.

## 5 · Reproducible finite example

The [replay](detector.py) uses one port and 48 resolved modes. There are six oriented directions and eight radial cells per direction, with one effective transverse amplitude per cell. The chosen discrete weights sample a log span from 0.02 to 0.2. Each direction represents solid-angle weight 0.025. The model sets $S=|\Pi_u v|^2$, $D=1-u\cdot v+0.024 r$ and $v=(0.45,-0.30,0.24)$. Choose the bare energy once so that zero is an eigenvalue of the finite block. This improves counts and is not an assumption of the ratio identity. Use $\eta=0.0002$, $\Delta=0.10$ and $T=90000$ in model units. The 900,000 ages are evaluated by a geometric sum after a check against explicit coherent addition. This is a calculation of a proposed measurement, with no hardware run.

| Input component | Paired estimate | Illustrative simultaneous interval |
|---:|---:|---:|
| 0.45 | 0.449151 | [0.422735, 0.475928] |
| −0.30 | −0.299435 | [−0.321209, −0.277744] |
| 0.24 | 0.239548 | [0.218577, 0.260572] |

The intervals use integer counts rounded from the predicted frequencies for $10^8$ hypothetical launches at a nominal simultaneous 95% level. The discrete directions are exact, so the angular term is zero. The other allowance is $h=0.0148$. The script also checks the amplitude bound and an inverted model with identical scalar return and exchanged angular bins. It demonstrates finite observability given the specified resources. It supplies no evidence that a particular physical clock provides these resources or exhibits the assumed soft law.
