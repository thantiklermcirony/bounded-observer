# Two skies with the same curvature and different amounts of matter

[Joint theorem](JointLaw.md) · [History calculation](TwoSkies.py) · [Series](TwoSkies.txt) · [Stars](BoundStars.md)

The most consequential restriction in the [joint theorem](JointLaw.md) is the amount of local information given to the field law. At one event, a metric, its curvature and an electromagnetic field are supposed to determine the material stress. Can the clock and light tests alone establish this? **[F] No.** We exhibit two expanding solutions of one higher-derivative theory. Their clocks, expansion rates and entire curvature tensors agree at an event. Their matter densities differ. Their luminosity distances first differ at third order in redshift. Observing how a source's redshift changes with time separates the histories at second order, with a finite error budget below.

Follow the question into [a whole expansion history](SkyPause.md), [six radial measurements](SixRates.md) and [an observed merger](SirenData.md).

## 1. When does a curvature measurement suffice?

Use metric $f(R)$ gravity with the metric signature $(-+++)$ in this note, to match [De Felice and Tsujikawa, section 2 and equations 2.15–2.17](https://arxiv.org/pdf/1002.4928#page=7). Here $R$ is scalar curvature. Use units $c=8\pi G=1$, flat spatial sections, expanding comoving pressureless dust and minimal Maxwell coupling with zero background field. The dust carries no net charge. All clocks and probes use the same metric. Spatial flatness is a hypothesis for the example. The zeroth-order geometry of space is not inferred from bounded observations.

Write $H=\dot a/a$, $D=f'(R)$. The independent equations are

$$
 R=6(\dot H+2H^2),\qquad
 3D H^2=\rho+(DR-f)/2-3H\dot D,\qquad
 \dot\rho=-3H\rho .
$$

On a regular interval with $H>0$, $f''\ne0$ the middle equation solves for

$$
 \dot R=\frac{\rho+(DR-f)/2-3D H^2}{3H f''}.
$$

Along with the other two equations and $\dot a=Ha$ this is a smooth ordinary differential system for smooth $f$. Positive initial $a,H,\rho$ and any $R$ in this interval give a local solution. Differentiating the middle equation and cancelling $3H$ gives $-2D\dot H=\rho+\ddot D-H\dot D$, the remaining spatial equation. The construction satisfies the field equations, beyond equality of some instantaneous data.

**[P] Within this family, local sufficiency of curvature throughout an open range excludes every nonlinear $f$ on that range.** The comoving orthonormal curvature components are $R_{0i0j}=-(\dot H+H^2)\delta_{ij}$ and $R_{ijkl}=H^2(\delta_{ik}\delta_{jl}-\delta_{il}\delta_{jk})$. Hold $a,H,R$ fixed and vary the positive initial density. These geometry records stay fixed. The curvature's time derivative already differs at the comparison event, so the histories differ on either side of it. This is possible wherever $f''\ne0$ under the full local initial-data access just stated. If no such pair is possible on the range, then $f''=0$ there. Conversely for $f=\alpha R+\beta$, $\rho=3\alpha H^2+\beta/2$ is already determined. A nondegenerate gravitational kinetic term requires $\alpha\ne0$. Excluding an independent initial mode by a boundary prescription would change the accessible history class.

## 2. A worked pair

Take $f(R)=R+R^3/486$ in chosen curvature units. Choose $a=H=1$ and $R=9$. Then $D=3/2$, $f''=1/9$ and $\dot H=-1/2$. The density obeys $\rho=3+\dot R/3$. In terms of the jerk $j=a^{(3)}/(aH^3)$, here $j=3/2+\dot R/6$. The following are two allowed solutions.

| Record at the comparison time | Sky A | Sky B |
|---|---:|---:|
| Expansion rate | 1 | 1 |
| Deceleration $q=-\ddot a/(aH^2)$ | −1/2 | −1/2 |
| Scalar curvature | 9 | 9 |
| Matter density | 3 | 2 |
| Time derivative of scalar curvature | 0 | −3 |
| Jerk | 3/2 | 1 |

The same theory agrees with the Einstein vacuum at zero scalar curvature on a Ricci-flat patch. Its curvature correction also vanishes in the metric equation linearized about flat vacuum since $D-1$ starts at second order. A regular perturbative test there misses the additional freedom on the expanding patch. Regular evolution of the extra mode **at** $R=0$ is not claimed.

## 3. When a photon can reveal the difference

In this transparent homogeneous model assume photon number conservation and standard candle calibration. For redshift $1+z=1/a$ and unit present expansion rate, $d_L=(1+z)\int_0^z dz'/H(z')$. Expanding by $`d/dt=-(1+z)H\,d/dz`$ gives

$$
 d_L=z+\tfrac12(1-q)z^2-\tfrac16(1-q-3q^2+j)z^3+O(z^4).
$$

The two skies have cubic coefficients $-3/8$ and $-7/24$. Their difference is $-1/12$. [TwoSkies.py](TwoSkies.py) computes the two series to seventh order directly from the evolution equations, checking the constraint, conservation, trace and spatial equations. There is no real survey fit, numerical value of a physical curvature scale, or claim that either sky is viable. A finite comparison would need control of higher coefficients, spatial curvature, peculiar motions, source evolution and calibration.

This gives a precise reason to test whether the field law can retain more information than the instantaneous curvature record. It is a counterexample to sufficiency inferred from common clocks and light alone. It lies outside the derivative orders in the joint theorem.

## 4. What an observer could compare twice

Watch the same comoving source through a stable spectral line. Cosmic expansion stretches the wavelength by a factor $1+z$. Two successive photons that traverse the same comoving interval satisfy $dt_e/dt_0=1/(1+z)$ for emission and reception times. Differentiating $1+z=a(t_0)/a(t_e)$ gives the [standard redshift drift relation](https://arxiv.org/abs/2001.11964). Compare two sources, one in each sky, at the same initial redshift. The drift is along each source's history. Put $w=1+z$ and express $H$ in units of the common present rate $H_0$.

$$
 U(z)=\frac{1}{H_0}\frac{dz}{dt_0}=w-H(z),\qquad
 U_B-U_A=H_A-H_B=\frac{z^2}{4}+O(z^3).
$$

The calculated coefficients of $z^2$ in $H$ are $5/8$ and $3/8$. The redshift drift separates the two histories one order earlier than luminosity distance, whose integral averages over the expansion history. The role of jerk in the distance series is standard [cosmography](https://arxiv.org/abs/gr-qc/0309109). A lower power of redshift alone says nothing about which measurement is easier.

**[P] A finite interval for this pair.** The exact solutions, including all higher orders, satisfy

```math
 \frac{z^2}{8} < U_B(z)-U_A(z)<\frac{z^2}{2},
 \qquad 0<z\le 1/100 .
```

**Proof.** Use $E=H^2$, with primes here denoting redshift derivatives. The evolution in section 1 gives

$$
 E'=(4E-R/3)/w,\qquad R'=\frac{3(1+R^2/162)E-\rho_0 w^3-R^3/486}{w E R/27}.
$$

Take $W=101/100$. On $1\le w\le W$, $1\le E\le 51/50$, $89/10\le R\le91/10$, separate endpoint bounds on each positive term of the numerator and denominator give $`0<E'<2`$ and $|R'|<10$ for each sky. For the lower numerator use the smallest positive term and subtract both largest negative magnitudes. Reverse those choices for the upper numerator and divide both bounds by both denominator bounds. [The rational check](TwoSkies.py) also gives $`8/5<R'_B-R'_A<5`$. The solutions remain in the box by integration to any first exit. The denominator stays positive, so they extend over the interval.

Integrate the last inequality from their common initial $R$. With $\Delta E=E_A-E_B$ we have $(\Delta E/w^4)'=(R_B-R_A)/(3w^5)$. Integrating once more and using $2\le H_A+H_B\le 2W$ yields

$$
 \frac{8/5}{12 W^6} z^2 < H_A-H_B < \frac{5W^4}{12} z^2 ,
$$

which proves the claim.

**What precision would mean.** At $z=0.01$ the normalized rates differ by more than $0.0000125$. A total absolute error smaller than $0.00000625$ in the normalized drift would keep the two predicted reading intervals disjoint. This assumes fixed model inputs and includes calibration, uncertainties in initial redshift and present expansion, source and observer accelerations, and the error from estimating a derivative over a finite observing interval. It is a sufficient error budget for telling these two examples apart. We have no evidence that a particular instrument meets it. Drift and distance both probe the expansion history. Inferring matter density from either still requires a law relating matter to geometry or an independent matter measurement.
