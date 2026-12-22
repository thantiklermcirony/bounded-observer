[All studies](../../ORDER.md) · [Original source](../../collection/Selection/Shell.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can one observer distinguish a pattern that grows from one that changes?

[Overview](README.md) · [Finite error bounds](Gap.md) · [Calculation](../../collection/Selection/shell.py) · [Examples](../../collection/Selection/shell.txt) · [Survey](Multipoles.md)

**Conditional result.** With a statistically homogeneous and isotropic scalar field on a known expanding background, one past light cone can in principle test whether every spatial component evolves as a fixed initial excess plus one common growing pattern. The observer never watches the same object twice. Instead they compare correlations at the **same comoving separation** across three different distances from themselves.

Even complete statistics of density and its first time derivative at every epoch separately can miss a change of pattern. We exhibit two such histories. Cross-epoch correlations distinguish them. This paper treats ensemble moments of calibrated scalar fields. One sky, uncertain distances and observed galaxy redshifts do not directly supply those quantities.

## 1. What the single-epoch test loses

Write $N=\log(a/a_0)$ and take a density contrast $G(N,x)$ on comoving space. For the cold growing solution and conserved tracers moving with the matter, the more general version of [Chapter 31's preparation](../Lightcone/Flow.md) is

$$
 G=I+D(N)F,\qquad G'=v F,\qquad v=D'>0.
$$

The initial excess $I$ can be unrelated to the growing field $F$. In the local linear redshift approximation, the angular power at a wavenumber is $X+2\mu^2Y+\mu^4 Z$, where $X,Y,Z$ are the spectra of $G,G'$ and their cross term in the order density, cross, rate. The three even Legendre multipoles at that epoch, after subtracting independent noise, give

$$
 X=P_0-P_2/2+3P_4/8,\quad Y=3P_2/4-15P_4/8,\quad Z=35P_4/8.
$$

Let $a,c,e$ denote the power of $F$, its cross-power with $I$, and the power of $I$. One obtains

$$
 X=aD^2+2cD+e,\quad Y=v(aD+c),\quad Z=v^2 a,\qquad
 X-Y^2/Z=e-c^2/a\quad(a>0).
$$

The last expression is the stationary part orthogonal to growth. At a given scale a nonzero value violates the strictly proportional loading of Chapter 31. The three multipoles need noise and geometry treatment, as in [the survey calculation](Multipoles.md). If only orders zero and two are available, measurements at different epochs can sometimes supply the missing power. Specifically $3P_2/(4v)=c+(D+3v/7)a$. Two different values of $D+3v/7$ fix $a,c$ and a monopole then fixes $e$, within this model. The division becomes unstable if the epochs are too similar.

### A counterexample that survives every single-epoch comparison

Take three independent, unit-variance, Gaussian isotropic harmonics of the same spatial degree. A vector below gives the three coefficients of a scalar field. Set $p=D+B$, $R=\sqrt{p^2+\sigma^2}$ with $\sigma>0$, and $\phi=\arctan(p/\sigma)/b$ where $`0<b\le1`$. Choose

$$
 U=(b\cos\phi,b\sin\phi,\sqrt{1-b^2}),\quad V=(-\sin\phi,\cos\phi,0),\qquad G=R U.
$$

The sphere used to display these three coefficients is only a space of amplitudes. It has no role in the spatial geometry. For $b=1$ this is $(\sigma,p,0)$, exactly a fixed excess plus growth. Direct differentiation gives

$$
 G_D=(pU+\sigma V)/R,\qquad
 |G|^2=R^2,\quad G\cdot G_D=p,\quad |G_D|^2=1,
$$
$$
 G_{DD}=\frac{\sigma^2}{R^3}\left(U-\frac1b(\cos\phi,\sin\phi,0)\right),\qquad
 |G_{DD}|^2=\frac{\sigma^4}{R^6}(b^{-2}-1).
$$

Every value of $b$ gives exactly the same joint Gaussian law of the density and its rate **as spatial fields at each single epoch**, since their common spatial covariance factors out. For $b<1$ the evolution bends and cannot equal $I+DF$. Linear continuity permits a scalar velocity field with this divergence at nonzero degree. The changed history generally requires different forcing. It is a kinematic comparison, not another demonstrated solution of the same gravitational equations.

## 2. Six correlations an observer could compare

Let $x_i$ be the radial coordinates of three shells at epochs $N_i$ on the past light cone. In the round example the unit-curvature separation $d$ and the angle $\theta_{ij}$ between directions obey

$$
 \sin^2(\theta_{ij}/2)=
 \frac{\sin^2(d/2)-\sin^2((x_i-x_j)/2)}{\sin x_i\sin x_j}.
$$

Choose $d$ accessible to all six unordered pairs. For $`0<x_i<\pi/2`$ this means $\max x_i-\min x_i\le d\le2\min x_i$. Each same-shell pair uses two directions on that shell. Let $C_{ij}(d)$ be the angular covariance at its prescribed angle. Spatial symmetry means it equals the cross-time covariance of $G_i,G_j$ at spatial separation $d$ anywhere. The six pairs need not be arranged in one triangle.

Let $\alpha=(D_2-D_1)/(D_3-D_1)$ and $w=(1-\alpha,-1,\alpha)$. Then

$$
 R(d)=w^t C(d)w=\mathrm{Cov}(L(x),L(y)),\qquad
 L=\sum_i w_i G_i,\quad {\rm dist}(x,y)=d .
$$

The law $G=I+DF$ forces $L=0$, so **every** such $R(d)$ must vanish without any knowledge of $I,F$ or their correlations. A nonzero value of either sign is a failure. A single zero at positive $d$ does not imply success. On the unit three-sphere each degree multiplies its coincident variance by $Z_n(d)=\sin((n+1)d)/[(n+1)\sin d]$, which may be negative. See [Gap](Gap.md) for a counterexample and a robust finite test.

The calculation also works on a flat or hyperbolic constant-curvature background when the angle is chosen by its own distance law. In flat space replace the numerator and denominator of the half-angle formula by $[d^2-(x_i-x_j)^2]/4$ and $x_i x_j$. For curvature $-1$, replace the spatial sine functions on the right by hyperbolic sines. Assuming a wrong distance law can itself produce a failure. The argument needs common comoving positions and symmetry, not an assumption about which curvature nature chooses.

## 3. A converse that can infer the growth curve too

Suppose $G$ is twice continuously differentiable in mean square in $N$, with spatially mean-square continuous derivatives and joint homogeneity. For a central epoch take $N-h,N,N+h$ and choose $d_h=x(N-h)-x(N+h)>0$, small enough to be accessible. From the same six covariances form the two-by-two matrix

```math
 M_h=\begin{pmatrix}b^t\\c^t\end{pmatrix}
 C(d_h)\begin{pmatrix}b&c\end{pmatrix},\qquad
 b=(-1,0,1)^t/(2h),\quad c=(1,-2,1)^t/h^2 .
```

First take the corresponding linear combinations of the fields at each of two spatial points. They converge in mean square to $G',G''$, uniformly in position by homogeneity. Only then bring the points together as $d_h\to0$. Cauchy–Schwarz and spatial continuity yield

```math
 M_h\longrightarrow
 \begin{pmatrix}\|G'\|^2&\langle G',G''\rangle\\
 \langle G',G''\rangle&\|G''\|^2\end{pmatrix}
 =\begin{pmatrix}A&B_*\\B_*&C_*\end{pmatrix}.
```

The norm is pointwise ensemble rms, equivalently spatial and ensemble rms. Holding the separation **identical across all six terms** prevents spatial derivatives from being mistaken for evolution. No angular coincidence across different shells was assumed. The finite $M_h$ need not be positive semidefinite.

On an interval with $A>0$ define $`q=B_*/A`$ and $`E=C_*-B_*^2/A`$. For any trial $r$,

```math
 \|G''-rG'\|^2=E+A(q-r)^2 .
```

Thus $E$ vanishes throughout the interval **if and only if** $G=I+DF$ for a common increasing $D$. Necessity is direct. For sufficiency, integrate $q$ to obtain $`D'(N)=\exp\int_{N_*}^N q(u)du`$ and integrate once more for $D$. Then $(G'/D')'=0$ as a Hilbert-space identity. The additive and multiplicative constants of $D$ can be absorbed into $I,F$. If $D$ is prescribed, use $r=D''/D'$ and test the full square. If $A=0$ the clock cannot be recovered there. An interval with no motion cannot fix the normalization or join two different moving histories uniquely.

For the earlier dust equation $D''+aD'=mD$, $a=2+H'/H$, $m=3\Omega_m/2>0$, an additional check is possible. Put $U=(q+a)/m$. Where differentiable, $U'+qU=1$ is necessary and sufficient for a choice of additive constant making the recovered law solve that equation. Indeed $U=D/D'$ is required, and $(U D')'=D'$ supplies it. Selecting the regular early branch requires further boundary information.

## 4. What the test would cost

At central redshift 0.51 in the smooth background, using $h=0.06$ gives redshifts 0.60337, 0.51000 and 0.42206. Five nonzero pair angles range from 14.20° to 20.88°, with the two extreme shells compared in the same direction. These are synthetic thin shells. They are not the three BOSS samples. With $\sigma=0.35,B=0.96429,b=0.1,n=16$, the six correlations are near 3 and $R(d)$ is only $1.744\times10^{-8}$. A per-entry absolute error below $|R|/4$ would suffice to resolve a departure if the measured central value equalled the prediction. At fixed noise reducing the shell spacing eventually hurts, since the signal scales as $h^4$.

The [example](../../collection/Selection/shell.txt) gives $E=0.005404$ in the limiting test, zero for $b=1$, although $q$ is identical in both histories. No claim of observational feasibility follows. Shell selection, intrinsic time calibration, redshift distortions, noise and cosmic variance must be included. For context on the importance of unequal-time correlations see [Kitching and Heavens](https://arxiv.org/abs/1612.00770). We make no claim of priority.
