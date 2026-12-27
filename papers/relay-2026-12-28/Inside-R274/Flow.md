# Can one row detect a changing mass?

[Guide](README.md) · [Recover the past](Past.md) · [A more stable question](Window.md) · [Curvature checks](flux.txt)

## 1 · A particular strong-field model

Use $G=c=1$, signature $(-,+,+,+)$ and the ingoing Vaidya line element

```math
ds^2=-F\,dw^2+2\,dw\,dr+r^2d\Omega^2,\qquad F=1-2M(w)/r.
```

The advanced coordinate is $w$ and $r$ is the areal radius. This is an input. In the Einstein interpretation decreasing $M(w)$ corresponds to **negative ingoing energy**. It is not a global outgoing radiation solution. The surface $r=2M(w)$ is the spherical marginal surface, not necessarily an event horizon. See [Piesnack and Kassner, equations of motion](https://arxiv.org/pdf/2103.08340#page=6).

Use a radial freely falling observer with proper time $\tau$ and $p=\dot w>0$. The radial components of its unit velocity $U$ and outward unit normal $N$ are

$$
U=(p,\dot r),\qquad N=(p,Fp-\dot r),\qquad
\dot r=(Fp^2-1)/(2p),\qquad \dot p=-Mp^2/r^2.
$$

Write $J(\tau,\lambda)>0$ for orthogonal radial spacing per outward label $\lambda$ on a local synchronous geodesic sheet. Thus $U=\partial_\tau$ and $N=J^{-1}\partial_\lambda$. No caustic is permitted on the patch. Define

$$
K=M/r^3,\qquad \Phi=M'(w)p^2/r^2,\qquad h=\dot J/J,\quad g=\dot r/r.
$$

Radial Jacobi acceleration per length is $\ddot J/J=2K$. Each angular one is $\ddot r/r=-K-\Phi$. These follow by contracting the metric curvature, checked in [27 exact examples](flux.py) including both flux signs and equality at the marginal surface. For example the radial two-metric has curvature $-F_{rr}/2=2M/r^3$. Differentiating the normalization equation for $\dot r$ and inserting $\dot p$ gives the angular result directly. Their sum is $-2\Phi$. For the already expanding or shearing row the expansion $\Theta=h+2g$ satisfies $\dot\Theta=-h^2-2g^2-2\Phi$. Thus a falling observer can detect a local flux term in addition to the mass.

## 2 · Local inversion without the angular instruments

Suppose only a calibrated radial array and proper time are available, with derivatives of the spacing field. Work where $K\ne0$. Since $(U-N)w=0$ and $(U-N)r=-1/p$, the unknown mass derivative cancels in

$$
K=\frac{\ddot J}{2J},\qquad q=\frac{U K-NK}{3K}=\frac1{pr}.
$$

Differentiating gives $\dot q=K-qg$. The following are then all observable within this model,

$$
g=(K-\dot q)/q,\qquad
r=(2K+q^2+2qg)^{-1/2},\qquad
p=1/(qr),\qquad M=Kr^3,\qquad M'=q r^4(UK+3Kg).
$$

Require positive $q$ and positive inverse squared radius. The radius formula follows from velocity normalization. There is no division by $F$. This procedure requires up to four temporal derivatives and a spatial derivative of the time series. In [nine simulated tests](flux.txt) the array came from neighboring geodesics integrated separately, then measured in the induced metric. The estimator received the separations and their variations. It did not receive the mass profile.

**A converse check.** An arbitrary smooth measured radial metric $-d\tau^2+J^2d\lambda^2$ need not be an ingoing Vaidya base. Compute the candidates above and let $D=U-N$. Check

$$
U\log r=g,\qquad D\log r=-q,\qquad D\log p=-h.
$$

These are necessary and locally sufficient on a regular patch for the oriented two-dimensional form. The last condition makes $dw=p(d\tau+Jd\lambda)$ closed, hence locally integrable. The second gives $dw\wedge dr=Jd\tau\wedge d\lambda$, so the coordinates are independent. It also gives $D(Kr^3)=0$, hence $M$ depends locally on $w$ alone. Substitution of the candidate radius identity and first condition into $`-Fdw^2+2dw\,dr`$ recovers the measured metric. This checks a radial representation. An angular spherical lift still needs separate evidence.

## 3 · An anchored history in place of a spatial array

For one infinitesimal spacing history define $P=r/p$. A cancellation in the geodesic equations gives

$$
\dot P=(1-p^{-2})/2,\qquad
\ddot P=-KP,\qquad K=\ddot J/(2J).
$$

Given initial $r,p$, solve this linear equation for $P$ with $P_0=r_0/p_0$ and the displayed initial slope. Recover $p=(1-2\dot P)^{-1/2}$, $r=Pp$ and $M=Kr^3$ wherever $P>0$ and $1-2\dot P>0$. If the beginning is known to be stationary infall from rest at infinity with unit rain labels, $r_0=J_0/(2h_0)$ and $p_0=1/(1+J_0)$. This substitution uses the early model. The calculation in [rain.py](rain.py) supplies both anchors explicitly.

**Why two anchors matter.** Conversely, start with any smooth positive $J$ and take $K=\ddot J/(2J)$. Every admissible solution of the displayed second-order equation gives $p,r,M$ as above. Define $w$ by integration of $p$. Then $\dot p=-K P p^3=-M p^2/r^2$ and differentiating $r=Pp$ gives the required normalization equation. The positive time derivative makes $M(w)$ single valued. Local neighboring geodesics can have the prescribed initial Jacobi data. A single unanchored history is therefore insufficient. [An explicit pair](hidden.txt) has identical $J$ throughout and different mass histories, with endpoint masses about 3.15 and 4.23.

## 4 · Comparing with the parallel light calculation

The parallel draft *Light takes weight away* reported a late reading around 5.54 where the input mass was 4. The static one-slice formula assumes the original stationary fall. It is sensitive to the entire prior deformation of the row.

[The new simulation](rain.txt) separately integrated the same 6-to-4 cubic profile over advanced times 30 to 70, using ideal infinitesimal spacings. It uses an outward label, samples each worldline and interpolates across the sampled values of $r/(2M)$ at one for reporting only. The estimator itself receives no radius history. The static comparison uses a symmetric difference of log spacing across two labels and the geometric mean spacing. It differs from the finite-distance optical estimator in the other draft.

| Proper time | Model mass at interpolated surface | Static comparison | History estimate at step 1/32 |
|---:|---:|---:|---:|
| 20 | 6.0000 | 6.0158 | 5.999983 |
| 45 | 5.1075 | 5.8796 | 5.107499 |
| 75 | 4.0000 | 5.6310 | 3.999959 |

The profile here reproduces the earlier diagnostic setup. The parallel calculation later changed its start conditions. If a trajectory already sees varying mass at its initial date, its supplied initial separation and slope are independent Jacobi data. One must check synchronization before treating several such trajectories as a single calibrated sheet. The local array calculation in [flux.py](flux.py) starts on the early plateau and checks orthogonality.

Neither the spacing-history estimate nor the local inversion has been validated on a complete time series inferred from the other draft's shared-light observations. The [noise study](Window.md) explains the difficulty.
