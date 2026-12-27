# Many interiors, one exterior

**R260 · Local distinguishability and causal access in a collapsing dust layer**

[Guide](README.md) · [Held loads](Support.md) · [Mass constraint](Packets.md) · [Calculation](hidden.py) · [Log](hidden.txt)

We give arbitrarily large finite families of time-symmetric initial profiles with common exterior mass and distinct local geometrical readings. The differences cannot reach the chosen exterior infinity from the slice onward. All spheres grow in areal radius as one moves out through the dust. The price is an increasingly long, strongly redshifted layer already present on the starting slice.

The possibility of large proper volumes and masses at small exterior mass is established prior work. See [Hsu and Reeb, equation 16 and the shell examples](https://arxiv.org/pdf/0706.3239#page=3) and [their follow-up on gravitational entropy](https://arxiv.org/abs/0908.1265). Our aim is to exhibit sign choices keeping the same end data, proper masses and centroids, with an explicit resolution and signal-time check.

## 1 · A binary choice per cell

Use $G=c=1$. Fix $n\ge8$, cell length $L=8$, $\delta=1/4$ and take the unique solution in $(0,1/60)$ of

$$
nL\epsilon(1-\epsilon^2)=1.
$$

Existence and uniqueness follow from the endpoint values and monotonicity there. Use cells $i=0,\ldots,n-1$ with proper radial coordinate $s=L(i+x)$ and $0\le x\le1$. Choose each $b_i=\pm1$ independently except that $b_{n-1}=+1$. Define

$$
f=\cos(2\pi x)-\cos(4\pi x),\qquad
F=\frac{\sin(2\pi x)}{2\pi}-\frac{\sin(4\pi x)}{4\pi},
$$

$$
r=\frac{10}{1-\epsilon^2}+\epsilon L(i+x+b_i\delta F),\qquad
a=\frac{dr}{ds}=\epsilon(1+b_i\delta f).
$$

The functions $F,f,df/dx$ vanish at both ends. The endpoint masses $M=r(1-a^2)/2$ are $M_i=5+i/(2n)$. Match the inner boundary to Schwarzschild vacuum of mass 5 and the outer boundary to vacuum of mass $11/2$ with radius $r_e=11/(1-\epsilon^2)$. At either boundary match the areal radius, mass, velocity (initially zero) and outward radial derivative in a local normal frame. During free fall the boundary geodesic energy per rest mass is $\epsilon$ on the vacuum side, agreeing with the normal radial derivative on the dust side. This matches the angular extrinsic curvature, and the timelike component vanishes by geodesic motion. A jump in density is allowed. We need no surface layer. Take the same vacuum continuation in each comparison. The spacetime outside $r=12$ is common even across sizes.

The initial density per unit proper length follows from the constraint

```math
\lambda=4\pi r^2\rho=\frac{1-a^2}{2}-r\,\frac{da}{ds}.
```

We have $\epsilon/2\le a\le3\epsilon/2<1/40$, $r<11.01$, and $`|r\,da/ds|\le 11.01\epsilon\delta\,6\pi/L<1/8`$. Hence $\lambda>0.37$. The slope stays strictly positive throughout the matter, even as the layer grows.

## 2 · What a local observer could tell

Use local distance $t=Lx$ in one cell. The zero mean, unit mean square and reflection symmetry of $f$ imply $\int a^2dt=L\epsilon^2(1+\delta^2)$ and $\int(t-L/2)a^2dt=0$. Integration by parts gives the same proper mass and centroid for either sign

```math
\int\lambda\,dt=L/2+\tfrac12\int a^2dt-[ra]
 =\tfrac L2\left(1-(1-\delta^2)\epsilon^2\right),
```

```math
\int(t-L/2)\lambda\,dt=\tfrac12\int(t-L/2)a^2dt-[(t-L/2)ra]+\tfrac12[r^2]=0.
```

Brackets denote final minus initial values. The quarter-cell radii differ by $\epsilon L\delta/\pi$. At the midpoint the two radii are equal, $f=-2$ and $df/dx=0$. The spacetime Ricci scalar for dust satisfies

$$
r^2\mathcal R=8\pi r^2\rho=1-a^2
$$

there. The two values differ by $2\epsilon^2$. A reading above $1-5\epsilon^2/4$ selects the plus sign. This second test uses an invariant at a common areal radius. It rules out an explanation by relabelling the radial coordinate with the same mass boundaries.

At fixed $n$ this gives $2^{n-1}$ distinct classical profiles. [The program](hidden.py) enumerates all 128 and 2,048 words at $n=8,12$ and decodes them both ways. At $n=12$ the quarter-cell gap is about 0.00663218. At $n=4096$ it is about 0.00001943. Fixed precision eventually fails. The number of words does not establish a quantum state count, the availability of detectors at these points, or that anyone can collect the full word. Adding physical detectors could change the solution.

## 3 · The signal cannot cross the last cell

Assume spherical pressureless collapse from rest and an undisturbed asymptotically flat vacuum exterior. Use comoving dust time $\tau$ and evolved areal radius $R$. The [Tolman–Bondi dust equations](https://arxiv.org/pdf/gr-qc/9303037#page=7) give radial metric coefficient $R_s^2/a^2$ and $R_\tau^2=2M(1/R-1/r)$. On the collapsing branch one can verify directly that

$$
R=r\cos^2(\eta/2),\qquad
\tau=\frac{r(\eta+\sin\eta)}{2\sqrt{1-a^2}},\qquad 0\le\eta<\pi .
$$

The focusing time $\pi r/(2\sqrt{1-a^2})$ increases strictly outwards because $a>0$ and $`1-a^2+r\,da/ds>0`$. At fixed positive time this gives $\eta_s<0$, hence $R_s\ge a\cos^2(\eta/2)>0$ before focusing. Adjacent shells do not cross on this branch.

The outer surface reaches the exterior Schwarzschild horizon $R=11$ at

$$
\tau_h=r_e\left(\frac{\arcsin\epsilon}{\sqrt{1-\epsilon^2}}+\epsilon\right)<1/2,
$$

using $\arcsin\epsilon\le\epsilon/\sqrt{1-\epsilon^2}$. Until then $\eta\le2\tau/r\le0.1$. Every causal path in the dust satisfies

$$
\left|\frac{ds}{d\tau}\right|\le\frac{a}{R_s}\le\sec^2(0.05)<1.003 .
$$

It can traverse less than 0.502 in initial proper distance before the surface crosses. The common last cell has length 8. No signal from a differing cell on or after the slice can escape to the chosen future infinity. At the crossing even the outward generator remains on the horizon. The [numerical check](hidden.txt) traces that generator backwards into the common last cell. At $n=12$ the initial depth is about 0.22921647. The causal estimate stands independently of that integration.

## 4 · What this rules out

The mass functional $4\pi(M_f^2-M_0^2)$ is always $21\pi$. The event horizon already cuts the outer cell at the starting time. The inner radius 10 is therefore the wrong reference for the actual event-horizon area increase from this slice. No entropy violation follows from substituting the two mass parameters.

The [support theorem](Support.md) would require an increase of squared radius of at least $9(nL)^2/40$ even if the layer began at height zero. Here the increase is $21/(1-\epsilon^2)^2$. Thus these long regions cannot be static stacks of the specified type. The construction assumes the initial state and the future continuation. It leaves open the past preparation, any earlier signals in the hands of observers, quantum distinguishability, and the effect of an evaporating or disturbed exterior.
