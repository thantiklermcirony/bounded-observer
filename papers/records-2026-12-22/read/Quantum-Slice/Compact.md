[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Slice/Compact.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A clock comparison inside one receiver's past light cone

**Finite spatial and temporal support · 21 December 2026**  
[Guide](README.md) · [Relative frames](Relative.md) · [Noise calculation](Resolution.md) · [Independent integrals](../../collection/Quantum-Slice/resolution.py) · [Output](../../collection/Quantum-Slice/resolution.txt)

The Gaussian example uses an average extending arbitrarily far from its centre. Does the conditional limit disappear when every contributing event must be able to signal one receiver? **It survives for a ball sampled over a finite time.** The numerical coefficient changes. This calculation addresses causal support. It does not build the receiver.

## 1. Define two possible readings

Keep the free residual fields, background, common material coordinates and error convention of [the two-frame calculation](Relative.md). In comoving coordinates take a ball of radius $`R=\sqrt5\,\ell`$ centred on the same comoving worldline. Its uniform volume distribution has root mean square width $\ell$ per axis. Average uniformly over conformal times $[0,R/2]$ or $[R,3R/2]$, with zero denoting today. In this paragraph lengths and conformal times are in units $c=1$. All events can send causal signals to the centre by conformal time $5R/2$ in the background. Extra time can be allowed for a strict margin. A preparatory signal from the centre can reach the whole ball if sent before $-R$.

Write $Y$ for a relative clock field in calibrated units and $Z$ for a relative rod field. For each window let angle brackets here denote the normalized spacetime average. Take readings
$$
\mathcal T=\frac{\langle A Y\rangle}{\langle A^{-2}\rangle},
\qquad \mathcal X=\langle A Z\rangle .
$$
These have unit gain for constant physical timing and position offsets, since the instantaneous offsets are $A^3Y$ and $A Z$. When $A\ge1$ a tolerance for $\mathcal T$ implies at least as tight a tolerance for $\langle A Y\rangle$. The one-frame comparison uses the same calibration with external coordinates. The averaging prescription is linearized about the stated background. The two observables describe alternative readouts on one preparation. Treating them as an undisturbing sequence would require another argument.

## 2. A commutator from overlapping volumes

For a normalized free residual field rescaled by $A$, start with $A''=0$. The unit-velocity wave kernel at positive time separation $\tau$ is a spherical average times $\tau$. This follows by Fourier transforming the uniform spherical measure to $\sin(k\tau)/(k\tau)$. With both endpoints averaged uniformly on the ball the commutator divided by $i\hbar$ has magnitude
$$
\frac{\tau}{V}\left[1-\frac{3\tau}{4R}+\frac{\tau^3}{16R^3}\right],
\qquad V=4\pi R^3/3,\qquad 0\le\tau\le2R .
$$
The bracketed factor is the fraction of overlap of two balls with centres separated by $\tau$. Integrate the two spherical caps of height $R-\tau/2$ to obtain it. The temporal windows give $u=\tau/R=1+e$, with $e$ the difference of two independent uniform integration variables on $[0,1/2]$. Its density is $4(1/2-|e|)$ on $[-1/2,1/2]$. Therefore
$$
\mathbb E[u-3u^2/4+u^4/16]=1141/3840 .
$$
Here independence describes integration over the two windows. The quantum state is unrestricted by it.

The two-reading uncertainty bound uses half the absolute commutator. To express the resulting variance lower coefficient in units $\hbar/\ell^2$ multiply by $\ell^2=R^2/5$. With $|A''/A|\le\mu^2$ and $\mu(3R/2)\le0.01$, the same retarded iteration as in [Resolution](Resolution.md) bounds the change. The squared Fourier weight integrates to $1/V$ by Parseval, and $\tau/R\le3/2$. Thus the conservative coefficient is
$$
\nu_{\rm ball}=\frac{3}{40\pi}\left[\frac{1141}{3840}
 -\frac32\left(\frac{\sinh(0.01)}{0.01}-1\right)\right]
 \simeq 0.007092989 .
$$
The sharp windows can be approached in mean square for the free vacuum by smoothing. In general require finite second moments for the stated smeared observables. The [replay](../../collection/Quantum-Slice/resolution.py) also integrates the squared ball transform $[3(\sin y-y\cos y)/y^3]^2$ with the two time averages. It checks the flat result independently of the overlap polynomial.

## 3. Apply the same sky test

Replace $\nu$ by $\nu_{\rm ball}$ in the [distance inequality](Resolution.md) and keep the same statistical and physical qualifications. In the example with the 147 Mpc ruler and two complete systems, requiring both readings to have relative errors at most $\ell$ gives **$\ell\ge94.74$ micrometres** to the displayed precision, or a ball radius of about 212 micrometres. If $\ell=1$ mm, a common tolerance below **8.97 micrometres** would violate the bound. These numbers describe the finite ball and two time windows. The Gaussian comparison uses 16 times and a different spatial weight, so the change cannot be attributed to the spatial shape alone.

Physical collection remains open. Signals reaching the receiver do not guarantee a device capable of coherently measuring their average, storing it, correcting its errors or paying the energetic cost. A noisy detector can obscure this intrinsic field limit. A calibrated device that estimates a different observable or conditions on additional systems needs its own calculation.
