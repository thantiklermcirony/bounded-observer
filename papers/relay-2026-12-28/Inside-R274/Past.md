# The two masses in one falling row

**Daniel John Murray · R274 · Analytical draft for review**

[Guide](README.md) · [Local inverse](Flow.md) · [Late slopes](past.txt) · [Two-mass test](slope.txt)

## Why the old estimate stays wrong

An observer measures a row of falling clocks. A mass change takes place while the row is already falling. Much later, after the mass has stopped changing, the old weighing formula still reads too high. Is this a transient, or has the spacing kept a measurable record of the earlier world?

The parallel draft *Light takes weight away* found this failure and proposed a sudden-change limit of about 1.078 ticks between arrivals for a row originally labelled one tick apart, as a mass fell from 6 to 4. Here we derive the limit for a fixed finite transition, find its first correction, distinguish three estimators and invert the memory. The physical assumptions are those of an ingoing Vaidya spacetime. The result does not give the cause of the mass change.

## 1 · Observations and result

Take an interval of advanced time of fixed finite duration during which a positive spherical mass changes from $A>0$ to $B>0$. It is constant before and after. Assume a bounded piecewise smooth profile. Use the metric and sign convention of [the flow calculation](Flow.md). The initial congruence falls radially from rest at infinity. Its outward-increasing label $\lambda$ is calibrated in the early static solution so that the proper radial spacing per unit label is $\sqrt{2A/r}$. Proper time $\tau$ and the label are synchronous. The row has no crossing in the patch under study.

Compare increasingly late arrivals at a **fixed positive radius** in the final static region. Equivalently let $R$, the radius at the start of the transition, grow without bound. This is a family of different falling clocks. A single clock cannot wait indefinitely at the chosen radius. Set $z=1/\sqrt R$, $c=\sqrt{2A}$, $\mu=A/B$, and

```math
s(\mu)=\frac32\int_0^1\sqrt{\frac{\mu x}{1-x+\mu x}}\,dx .
```

For arrival proper time at the chosen radius, the derivative with respect to the original label is

$$
S=s+2c(s-1)z+O(z^2).
$$

Both displayed coefficients depend only on the two plateau masses. The duration must stay fixed in this limit. A change whose duration grows with $R$ lies outside this result.

Let $J$ be the local radial spacing per unit label. Set $H=\partial_\tau\log J$ and $G=-\partial_\lambda\log J$ on a common proper-time slice. At late arrival, with $v=\sqrt{2B/r}$ and $h=B/(r^2v)$,

$$
(J,H,G)\longrightarrow (sv,h,sh).
$$

Thus the late row gives two independent pieces of information,

```math
s=\lim G/H,\qquad B=\lim \frac{(J/(G/H))^3}{4H},\qquad A=B\,s^{-1}(\lim G/H).
```

Here the inverse in the last expression means the unique positive $\mu$ solving the integral equation. For $`0<x<1`$ the squared integrand increases strictly with $\mu$. Dominated convergence gives limits zero and $3/2$ for $s$ as $\mu$ tends to zero and infinity. Also $s(1)=1$. A larger earlier mass stretches the arrival labels. A smaller one compresses them.

Rescale the initial label by $k>0$. Both $J$ and $G$ divide by $k$ while $H$ stays fixed. The estimated current mass is invariant. The inferred earlier mass changes or the ratio leaves the admissible interval. **The past requires an early calibration.** The late limit cannot recover the detailed intermediate profile.

## 2 · Derivative of arrival time

Let $w$ denote advanced time and $p=dw/d\tau$. In the early region $p=(1+cz)^{-1}$ and $J=cz$ at the crossing. The outward normal in [the flow calculation](Flow.md) has $Nw=p$ and $Nr=F p-\dot r$. Differentiation along a fixed $w$ crossing yields

$$
\tau_{{\rm start},\lambda}=-J=-cz,\qquad
R_\lambda=J(Nr-\dot r)=cz(1+cz),\qquad
z_\lambda=-\tfrac12 c z^4(1+cz).
$$

Through the transition put $y=r/R$. The geodesic equations in advanced time give

$$
\frac{dy}{dw}=\tfrac12 z^2(1-2M(w)z^2/y-p^{-2}),\qquad
\frac{dp}{dw}=-M(w)p z^4/y^2 .
$$

Starting from $y=1$, $p=(1+cz)^{-1}$, bounded duration gives $y=1+O(z^3)$ and $p=(1+cz)^{-1}+O(z^4)$. These estimates follow by first keeping $y,p$ in a fixed neighborhood of one, then substituting into the equations. Parameter dependence is smooth at zero since the right sides are smooth in the state and parameter there with bounded coefficients on a fixed interval. The elapsed proper time is the integral of $1/p$, with bounded derivative in $z$. Its label derivative is $O(z^4)$.

At the end of the transition the conserved energy per unit rest mass in the final static region is $E=(F p+1/p)/2$. In the initial region the analogous energy is one. Therefore, writing $D=A-B$,

$$
E=1+D z^2-cD z^3+O(z^4).
$$

The abrupt case has continuous $p,r$ and the same expansion. The remaining proper time to fixed $r_f>0$ is

```math
\int_{r_f}^{R y}\frac{dr}{\sqrt{E^2-1+2B/r}}
=z^{-3}\int_{r_f z^2}^{y}
 \frac{\sqrt x\,dx}{\sqrt{2B+x(E^2-1)/z^2}}
=z^{-3}(F_0+F_1 z+O(z^2)).
```

The denominator inside the scaled integral stays positive since $B+Dx$ is bounded away from zero on the unit interval. The substitution $x=t^2$ gives smooth one-sided dependence including the lower endpoint. In particular the expansion can be differentiated with the expected remainder. Moving either integration limit contributes only at order $z^3$ inside the bracket. The coefficients are

```math
F_0=\frac1{\sqrt2}\int_0^1\frac{\sqrt x}{\sqrt{B+Dx}}\,dx,\qquad
F_1=\frac{cD}{2\sqrt2}\int_0^1\frac{x^{3/2}}{(B+Dx)^{3/2}}\,dx .
```

Integrating the derivative of $x^{3/2}/\sqrt{B+Dx}$ gives $3cF_0/2=s$ and $F_1=s-1$. Apply $z_\lambda\partial_z$ to the proper time and include the initial slope $-cz$. The constant term is $s$ and the linear term is $-c+3c^2 F_0/2+c F_1=2c(s-1)$, as claimed.

## 3 · How the row reads both ends

Let $V=\sqrt{E^2-1+2B/r}$ in the final region. A fixed-radius crossing satisfies $0=-VS+JE$ because $Nr=E$. Hence $J=VS/E$. For arrival time as a function of $r,\lambda$, its radial derivative is $-1/V$, so $S_r=EE_\lambda/V^3$. Since $E_\lambda=O(z^5)$ and $S_\lambda$ at fixed radius is $O(z^4)$, one obtains

```math
H=\frac{B}{r^2V}-\frac{E E_\lambda}{V^2 S},\qquad
G=SH-\left(\frac{E}{V^2}-\frac1E\right)E_\lambda-
\frac{(\partial_\lambda S)_r}{S}.
```

This proves the three limits in section 1 and explains why replacing one slope with the other changes the result. The old one-slice estimate $J^3/(4G)$ tends to $B s^2$. The temporal version $J^3/(4H)$ tends to $B s^3$. Neither gives the present mass for an already-falling row when $A\ne B$.

At the final spherical surface $r=2B$, a finite label step $\Delta$ retains a small extra bias. For fixed $\Delta$ with $t=3s\Delta/(4B)<1$, the limiting inward and outward distances on the synchronous slice are

$$
d_-=2B[1-(1-t)^{2/3}],\qquad d_+=2B[(1+t)^{2/3}-1].
$$

Indeed $dr/d\lambda=JE$ tends locally to $s\sqrt{2B/r}$ uniformly on the bounded label interval away from the singularity. Integrate this equation. The finite estimate is $(d_-d_+)^{3/2}/(4\Delta^2\log(d_-/d_+))$. It tends to the local spatial expression as $\Delta$ decreases.

## 4 · Numerical checks and remaining qualifications

| Old 6, final 4 | Limit |
|---|---:|
| Arrival slope | 1.07844302 |
| Spatial estimate with infinitesimal labels | 4.65215736 |
| Spatial estimate with labels one tick apart | 4.64946421 |
| Temporal estimate | 5.01708662 |
| Combined estimate of the present | 4 |

[Direct time-of-flight integration](past.py) compares an abrupt jump with a cubic transition of duration 40 and a quintic transition of duration 120, for four mass pairs. The largest mass-drop run at $R=100$ was excluded because the long transition outlasted the usable infall. [The two-mass calculation](slope.py) uses the two slopes and spacing for each sample, then eliminates the term proportional to $1/\sqrt R$ using a known crossing-radius ratio of four. For $6\to4$ the cubic run returned **5.9997075 and 3.9999616**. These are synthetic continuous-flow data. Large radii, ideal derivatives and the radius ratio are substantial inputs. The earlier pair for $12\to4$ missed a 0.2% target and is [retained](slope.txt).

The original shared-light experiment cannot supply these derivatives at this accuracy from its three snapshots. The present model keeps the mass profile prescribed. Negative ingoing energy is not a calculation of a self-consistent evaporating object. Priority for this inverse calculation has not been established.
