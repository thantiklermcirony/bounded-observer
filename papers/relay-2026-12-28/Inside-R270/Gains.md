# Calibrating two clocks without reading a launch coordinate

[Guide](README.md) · [Exact calculation](gains.py) · [Output](gains.txt)

Repeat the same ordered source separation with different incoming ray pairs. Two suitably contrasting launches can fix the relative gains of their clocks. A third launch can then test the inferred interval without refitting. Two poorly chosen launches can leave even the sign of the interval ambiguous.

## 1 · What must be measured

Use the single-ray limit. Each row supplies a total contact probability $`0<K<1`$ per launch and two positive duration readings $x,y$ obtained from independent exposure scans. A row represents repeated trials. It is not a clock reading on an individual hit. Assume no unknown loss or mixture of rays in $K$, no additive clock offsets, and constant positive gains $g_i,g_j$ for the ordered carrier labels. The durations in common units are $a=x/g_i$, $b=y/g_j$. The proposed relation for the same signed squared interval $S$ in every row is

$$
h=-\tfrac12\log(1-K)>0,\qquad S=a^2+b^2-2ab\cosh h.
$$

This is a test conditional on the contact and duration laws. The inference below needs neither positions, velocities nor a tick log. Define measured numbers

$$
X=x^2,\qquad Y=y^2,\qquad Z=xy\frac{2-K}{\sqrt{1-K}} .
$$

Multiplication by $g_i g_j$ gives the plane

$$
Z=uX+Y/u-T,\qquad u=g_j/g_i>0,\qquad T=g_i g_j S.
$$

The two slopes must be positive reciprocals. Only a common choice of units remains once both $u,T$ are determined. For example $Sg_i^2=T/u$. Scaling every gain by a common factor and dividing $S$ by its square leaves all readings unchanged.

## 2 · A minimal contrasting pair

Subtract two rows. If $A=X_2-X_1>0$, $B=Y_1-Y_2>0$ and $C=Z_2-Z_1$, then

$$
Au-B/u=C,\qquad
u=\frac{C+\sqrt{C^2+4AB}}{2A}.
$$

The left side increases strictly from $-\infty$ to $+\infty$. One row alone admits a continuum of positive gains and corresponding intervals. Thus two suffice and are necessary in this design with unknown $S$. A change in only one of $X,Y$ also fixes the ratio if a positive solution exists. Test further rays by computing $uX+Y/u-Z$ with the same $u$.

More generally solve $(\Delta X)u^2-(\Delta Z)u+\Delta Y=0$ and retain all positive candidates. If the changes in $X,Y$ have the same sign there can be two. Three rows with noncollinear $(X,Y)$ give a unique pair of slopes by two linear differences. Test positivity and product one before identifying $u$. This is already a consistency test. Further rows must lie on the same plane. No row count alone suffices. On a line $Y=mX+n$ with $m>0$, replacing $u$ by $m/u$ and adjusting $T$ by $n(u/m-1/u)$ leaves every fitted row unchanged.

**Check the source order as well.** For nonnegative $T$ the sign of $u^2X-Y$ must be the same across rows, positive for a future second source and negative for a past one. For $T<0$ no extra test is needed in unrestricted one-dimensional ray kinematics.

To verify this, let the second ray have rapidity $\eta$ and the first $\eta+h$. The source difference in the two coordinates time plus and minus displacement is

$$
D^+=e^\eta(ae^h-b),\qquad D^-=e^{-\eta}(ae^{-h}-b).
$$

Their product is $S$. For $S<0$ the signs must be $+,-$. For $S>0$ they agree and are determined by whether $a>b$. For $S=0$ one component vanishes, with the other positive for $a>b$ and negative for $`a<b`$. Given consistent signs and the common product, choose $\eta$ separately in each row to match a fixed nonzero component. The other component then matches automatically. This proves existence at the level of these rays. Prescribed speed bands or a restricted launch apparatus can impose further tests. The rapidities here prove feasibility and need not be measured.

## 3 · An exact ambiguity and its removal

The table uses squared readings. The last column follows from the first three.

| Row | $X$ | $Y$ | $K$ | $Z$ |
|---|---:|---:|---:|---:|
| A | 12 | 27 | $8/9$ | 60 |
| B | $80/3$ | 192 | $4/5$ | 192 |
| C | 20 | 81 | $4/5$ | 108 |
| D | 36 | 45 | $4/5$ | 108 |
| E | 48 | 144 | $2/3$ | 192 |

All five fit $u=3/2$, $T=-24$. Yet A and B alone also fit $u=15/2$, $T=168/5$, a timelike separation. A and C also fit $u=9/2$, $T=0$. A and E even admit a second spacelike fit $u=13/6$, $T=-280/13$. Each alternative passes the source order test. Conversely C and D form a contrasting pair. Their equal $Z$ makes the unique answer $\sqrt{(81-45)/(36-20)}=3/2$. The [replay](gains.py) uses rational arithmetic for these fits.

## 4 · More than two species

If each tested pair has a unique fit, take ratios along any connected graph of labels. Products around cycles must equal one, inverting ratios on reversed edges. For relative gains $r_i=g_i/g_{\rm ref}$ recovered this way, all edges must give the same $T_{ij}/(r_i r_j)=Sg_{\rm ref}^2$. For a nonzero common interval, even disconnected calibrated edges can be tied together. Each supplies both $g_i^2S=T_{ij}/u_{ij}$ and $g_j^2S=T_{ij}u_{ij}$. Their signs must agree and repeated labels must give equal values. Ratios follow by positive square roots. At zero interval disconnected scales stay free.

**A shorter design if copies are available.** Put independently addressable, distinguishable copies of species $i$ at the two sources, so both readings have the same gain and the contact law still applies. One row per species gives

$$
T_{ii}=X+Y-Z=g_i^2 S .
$$

For $S\ne0$ these numbers determine all relative gains directly. Reserve a mixed row for an independent check. For $S=0$ the same-gain row instead fixes the source order $\sigma=\mathrm{sgn}(X-Y)$. Every mixed row then gives $g_j/g_i=e^{\sigma h}\sqrt{Y/X}$ since $a/b=e^{\sigma h}$. A tree of mixed rows suffices. These designs require reproducibility of the same source separation across species.

## 5 · Error boxes

For positive measurement intervals with $K$ bounded away from one, form intervals for $X,Y,Z$ by monotonicity in $x,y,K$. For the contrasting pair require strictly positive lower bounds on $A,B$. The root increases with $C,B$ and decreases with $A$. Evaluate it at opposite corners for rigorous bounds $u_-,u_+$. The differential

```math
d\log u=\frac{dC-u\,dA+dB/u}{Au+B/u}
```

shows why tiny contrasts can be costly. Near $K=1$ the factor $(2-K)/\sqrt{1-K}$ is also ill-conditioned. For every row a conservative interval for $T$ is

$$
[u_- X_-+Y_-/u_+-Z_+,\quad u_+ X_++Y_+/u_--Z_-].
$$

Disjoint intervals reject a common fit. Overlap alone need not establish feasibility because the same unknowns enter several bounds.

With relative error $10^{-4}$ in $X,Y$ and absolute error $10^{-4}$ in $K$, C and D give $`1.4976<u<1.5024`$. Row C puts $T$ inside $[-24.168,-23.832]$. Changing only A's $K$ to $9/10$ puts its inferred $T$ inside $[-26.705,-26.521]$, disjoint even after rounding outwards. The input errors are stipulated joint tolerances. Estimating them from finite counts, controlling phase aliases and validating the narrow-ray approximation require separate evidence.
