# Can unresolved events be separated without pairing their products?

[R96 overview](../README.md) · [R95 ring inverse](../../R95/Ring/README.md) · [Second-moment collision](../Collision/README.md) · [Code](check.py) · [Replay](results.txt)

**Yes at the level of a probability law, under a specific arrival model.** Let a synchronized ring record the sum of every event in a window. Nobody labels which contribution came from which event. With Poisson arrivals, the full distribution of the sums can still determine the event rate and the distribution of the two photon fractions, even with a different unknown positive gain on every event. Independent noise at each station can lack a mean or variance. An additional correlated Gaussian background can have arbitrary covariance.

The proof uses signed readings in both polarizations. It recovers a population law from repeated windows. It cannot reconstruct the actual events in a particular window. It says nothing about whether the microscopic signals are large enough to measure.

## 1. Remove the nuisance terms before taking limits

Write the nine two-channel readings as a vector in $\mathbb R^{18}$. In each window let

$$
Y=\sum_{k=1}^N X_k+G+(U_1,\ldots,U_9),\qquad N\sim{\rm Poisson}(\lambda).
$$

The marks $X_k$ are independent draws from one law, independent of $N$. Their finite intensity measure is $`\nu=\lambda\,\mathcal L(X)`$. The Gaussian vector $G$ has arbitrary mean and covariance. Noise vectors $U_s$ are mutually independent across stations, with arbitrary dependence between the two channels of one station. The event process, Gaussian vector and local noise are independent. Use repeated identically distributed windows or another justified way to estimate their law. This model assumes linear signal addition, a common count window and no saturation.

For $\Phi(t)=\mathbb E e^{it\cdot Y}$, choose the continuous log $L$ vanishing at zero in a neighborhood where $\Phi\ne0$. Such a neighborhood always exists. Summing the Poisson series gives

$$
L(t)=\int(e^{it\cdot x}-1)\nu(dx)+i\mu\cdot t-\tfrac12t^\top\Sigma t+
\sum_s\log\phi_s(t_s).
$$

Put $D_{i,h}L(t)=L(t+h e_i)+L(t-h e_i)-2L(t)$. For coordinates $i,j$ at **different** stations,

```math
D_{i,h}D_{j,k}L(t)=16\int e^{it\cdot x}\sin^2(hx_i/2)\sin^2(kx_j/2)\,\nu(dx).
```

Each local term is killed by one of the differences. The first difference sends the Gaussian polynomial to a constant, which the second removes. There is no differentiation of a noisy characteristic function. If the jump fourth moment exists, dividing by $h^2k^2$ and taking both steps to zero gives the transform of $x_i^2x_j^2\nu$. Keeping finite differences avoids that moment assumption entirely.

## 2. A positive weight and how to remove it

Choose steps $h$ and $\sqrt2 h$ with $h>0$. For each station define

```math
B_s(x)=\sum_{i\text{ at }s}\sum_{a\in\{h,\sqrt2 h\}}\sin^2(a x_i/2),
\qquad W(x)=16\sum_{(s,r)\in E} B_s(x)B_r(x).
```

The two steps have no simultaneous nonzero period. Thus $B_s$ is positive exactly when the station's vector is nonzero. Summing the corresponding mixed differences gives $F(t)=\int e^{it\cdot x} W(x)\nu(dx)$. For all station pairs $E$, the weight vanishes precisely at zero and on records supported at just one station.

There are two sufficient routes to the whole transform.

* **Compact jump support.** Choose $h$ small enough that the shifted log arguments stay within its neighborhood for all $t$ near zero. A finite compactly supported measure has an entire Fourier transform by expanding the exponential on bounded sets. Equality on a real neighborhood therefore gives equality everywhere. A finite exponential moment of the jump size also suffices via a connected strip. Only the jumps need this regularity.
* **Dense nonzero set for the measured characteristic function.** This case even allows unbounded gains without moments. Write the summed differences as a finite stencil $\sum_\ell c_\ell L(t+u_\ell)$ with integer coefficients. Wherever the shifted values are all nonzero the product $\prod_\ell\Phi(t+u_\ell)^{c_\ell}$ equals $\exp F(t)$ by direct cancellation. The domain is dense because it is a finite intersection of open dense sets. Extend by continuity. There is no branch ambiguity in the exact law. Two continuous candidate transforms with this exponential differ by a constant multiple of $2\pi i$ on the connected real domain. At zero both transforms are real, so that constant is zero.

Uniqueness of the Fourier transform now fixes $W\nu$. For example convolving with an arbitrarily narrow Gaussian gives an integrable transform that can be inverted, then shrinking its width recovers the measure weakly. On $`\{W>0\}`$ recover $\nu$ by integrating $1/W$ against this measure, first on $W\ge1/n$ and then taking the increasing limit. The recovered mass is the visible rate. If positive, divide by it for the visible event law.

**Blind spots are genuine.** Zero jumps do not change the observations. A Poisson population restricted to one station is indistinguishable from extra independent noise there. A correlated non-Gaussian background can itself contain a second Poisson population, leaving only their sum identifiable. A random gain shared by an entire window instead of by a single event generally changes the Poisson factorization. We make no unrestricted claim when gains have heavy tails and the measured characteristic function vanishes on open sets.

## 3. Why six station pairs suffice on the ring

Use R95's complex record $`Z_j=C\,Y(w_j)/w_j`$ as the two real coordinates, with $C>0$ common to one event and all stations. As in the [ring calculation](../../R95/Ring/README.md), assume a known source frame, corrected ranges, fixed viewing directions, an initially resting parent, two photons off the ring plane with independent projections, and one massive daughter. Use the leading linear memory law. These genericity conditions must hold almost surely.

The rational signal $P(w)/Q(w)$ has numerator and denominator of degree at most four, with nonzero leading numerator coefficient $-2C$ and no pole at a station. At most four of nine distinct samples vanish. **At least five stations respond.** Partition the stations into groups of sizes $3,2,2,2$ and take all pairs within groups. These six pairs contain a responding pair by the pigeonhole principle. Six is minimal using that support count alone. With five edges on nine vertices two edges must meet. Their common vertex and one endpoint from each remaining edge cover every edge with at most four vertices. The five others can respond without forming a measured pair.

Thus the shorter stencil has $W>0$ almost surely here. For each recovered jump the nine samples determine the rational function by cross-multiplication. Its leading coefficient gives the gain. The reciprocal conjugate pole pair belongs to the daughter. The other two poles and their residues recover the unordered photon directions and normalized energies. Energy and momentum conservation give the daughter mass fraction. These operations are measurable off the excluded degeneracies, so applying the inverse to the recovered law determines the physical distribution. Unknown event gain may correlate with the energy sharing. Absolute mass and distance do not follow from a free multiplicative gain.

## 4. A bounded readout

For one chosen query $t$, give each station an independent uniform random phase $A_s$ known to the receiver. Transmit one bit $`b_s=\mathrm{sign}\,\cos(t_s\cdot Y_s+A_s)`$. A one-period integral gives

$$
\mathbb E_{A_s}\left[(\pi/2)b_s e^{-iA_s}\mid Y_s\right]=e^{it_s\cdot Y_s}.
$$

Multiply these terms before averaging across windows to estimate $\Phi(t)$. This uses shared phase settings and synchronization, with one data bit per active station. It still requires local access to both signed readings. With nine stations the squared estimator modulus is $(\pi/2)^{18}$, so compression can be expensive. Resolving an entire distribution requires many queries.

## 5. Two synthetic checks with nuisance noise

Both checks use a correlated rank-two Gaussian, independent Cauchy draws shared within each station's two channels, local random offsets and a deterministic phase shift. The Cauchy terms make the raw moments undefined. The [script](check.py) evaluates the resulting population characteristic function directly and uses only its shifted values for cancellation. This is a test of the inverse on ideal inputs, without statistical estimation. The steps are $0.42$ and $0.42\sqrt2$. For the atomic test, the absolute transform is bounded by its zero-frequency value below π. The continuous check uses only zero frequency, where the transform is real.

**Three unresolved types.** Assume three atoms, distinct projected phases and a known alias-free range. Six equally spaced transform queries yield a third-order recurrence. Its roots are the projected phases. A Vandermonde solve recovers weighted masses. Three shifted queries per coordinate then recover the 18 components by phase ratios. Divide out $W$ and apply the ring inverse. The 60 transformed queries recover rates 0.16, 0.18 and 0.23 per window, gains 0.81, 0.93 and 1.15, all three pairs of photon fractions and daughter fraction 0.25. This finite query count depends on the three-atom assumption.

**Continuous laws that agree through second order.** [Collision](../Collision/README.md) exhibits an angular-power ambiguity even at fixed mass. The following example allows gain to vary and checks the full ring covariance. Start with independent reference uniforms $q,x$ on $[-1,1]$. Use photon directions $(4,0,3)/5,(0,4,-3)/5$, daughter mass fraction $1/4$, first photon fraction $E=0.23+0.03q$ and the second fraction $(15/32-E)/(1-1.36E)$ from the mass shell. The gain $1+x$ is positive almost surely. Change the joint density relative to the reference uniforms by the factors

$$
1\pm q P(x)/2,\qquad P(x)=(15x^2-6x-3)/10 .
$$

Both factors are positive and integrate to one. Under the reference law $\mathbb E P=1/5$ and $\mathbb E[(1+x)^kP]=0$ for $k=1,2$. Every jump coordinate is linear in gain. The two signal means and full second-moment matrices coincide, hence so do their compound-Poisson means and covariances at a common rate. Yet the lower photon means are **0.231 and 0.229**. At rate 0.12 per window the isolated values of $F(0)$ are **1.038997244 and 1.042249784**. The replay checks the moment identities exactly and compares 24- and 32-point quadrature per variable.

Run `python -B check.py` with NumPy. The [results](results.txt) are deterministic. Analytic continuation, division by a small weight, small characteristic values, nearly repeated projected phases and near-degenerate ring poles can all amplify errors. A real experiment would need noise validation, a rate and gain model, resolution limits and a finite-sample uncertainty analysis.
