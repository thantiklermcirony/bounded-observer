# Crossed directions expose the squared Pontryagin interaction

**Daniel John Murray · The Bounded Observer · R229 · Analytical draft with exact checks**

[Guide](README.md) · [Independent coordinate contraction and finite windows](curvature.py) · [Replay](curvature.txt)

The spatially flat homogeneous experiments in R228 cannot see the interaction studied here. A ripple that changes the angle between two material lines can expose it. This note derives the coefficient on an arbitrary diagonal spatially flat homogeneous background. It then constructs a **solution of the vacuum linearized field equations** whose shear history distinguishes the interaction even if the ripple wavelength is unknown. Two short intervals of weighted readings suffice in a calibrated frame. Three suffice with constant unknown gain and offset.

The observers here are freely falling test bodies and the readout assumes access to lengths between infinitesimally close trajectories. Finite payloads refer to storage after integration. This calculation does not assign a physical cost to preparation or acquisition, or solve the nonlinear metric response to the detector.

## 1 · Conventions and the first variation

Use $+---$, $`R^a{}_{bcd}=\partial_c\Gamma^a_{db}-\partial_d\Gamma^a_{cb}+\Gamma^a_{ce}\Gamma^e_{db}-\Gamma^a_{de}\Gamma^e_{cb}`$ and $\varepsilon^{0123}=+1/\sqrt{|\det g|}$. In this note define the actual coefficient $\beta$ by

$$
 S=\int \sqrt{|\det g|}\left[-\frac{R}{2\kappa}+\beta P^2\right]d^4x,\qquad
 P=\tfrac12\varepsilon^{abcd}R_{ab}{}^{ef}R_{cd ef}.
$$

Thus for a convention $-(R+\gamma P^2)/(2\kappa)$ use $\beta=-\gamma/(2\kappa)$. Reversing orientation flips $P$ and leaves the action unchanged.

Consider

```math
 ds^2=dT^2-a^2 dx^2-b^2dy^2-c^2dz^2
                -2\epsilon ac\,H(T,y)\,dx\,dz+O(\epsilon^2).
```

The positive scale factors depend only on $T$. Put $u=\dot a/a$, $v=\dot b/b$, $w=\dot c/c$, where a dot denotes proper-time differentiation. Set

```math
 \begin{aligned}
 C_x&=\dot u+u^2+vw,& C_y&=\dot v+v^2+wu,& C_z&=\dot w+w^2+uv,\\
 D&=C_x-C_z,& E&=(u-v)C_x+(w-u)C_y+(v-w)C_z .
 \end{aligned}
```

At $\epsilon=0$ only equal unordered index pairs have nonzero Riemann components in the coordinate frame. In background unit axes, $R_{0x0x}=\dot u+u^2$, $R_{yzyz}=-vw$ and cyclic permutations. Consequently $P_0=0$. A change in a single inverse metric factor cannot turn two disjoint pairs into equal ones, so variation of the raised indices does not enter $\delta P$. Contributions from the two curvature factors coincide. Counting the pair orientations gives

$$
 \delta P=-8(C_x r_x+C_y r_y+C_z r_z),\qquad
 r_x=\delta R_{0xyz},\quad r_y=\delta R_{0yzx},\quad r_z=\delta R_{0zxy}
$$

in the same unit axes, with $\delta$ denoting the coefficient of $\epsilon$. To obtain the three mixed components use the positive spatial metric $h$, $K_{ij}=\dot h_{ij}/2$ and $`R_{0ijk}=\nabla^{(h)}_j K_{ik}-\nabla^{(h)}_k K_{ij}`$. At first order $`\nabla^{(h)}_y K_{xz}`$ contributes $`ac\,\partial_y\dot H/2`$ in coordinates, and $`\nabla^{(h)}_z K_{xy}`$ contributes $`ac(v-u)\,\partial_yH/2`$. Dividing by $abc$ gives the first of

```math
 2b\begin{pmatrix}r_x\\r_y\\r_z\end{pmatrix}
 =\partial_y\begin{pmatrix}
 \dot H+(u-v)H\\(w-u)H\\-\dot H+(v-w)H
 \end{pmatrix}.
```

Their sum vanishes, as required by the algebraic Bianchi identity. Hence

```math
 \boxed{\delta P=-\frac4b\,\partial_y(D\dot H+E H).} \tag{1}
```

This is gauge invariant to first order since the background pseudoscalar vanishes identically. For a Fourier mode of wavenumber $k$ and unit mean square in space, the coefficient of $\epsilon^2$ in the extra action per coordinate volume is $`16\beta abc\,k^2(D\dot H+EH)^2/b^2`$, now with $H$ the mode amplitude. The second derivative of the action is twice this coefficient. Both $D$ and $E$ vanish in isotropic expansion.

The script independently constructs the coordinate metric, its inverse, all curvature components and the full contraction with rational Laurent polynomials modulo $\epsilon^3$. It checks (1) for arbitrary values of the scale factors, rates and local jets, including the distinct second-order completion below.

## 2 · A consistent linearized gravitational mode

Use the coframe

```math
 ds^2=dT^2-a^2dx^2-b^2dy^2-c^2(dz+\epsilon\chi(T,y)\,dx)^2 .
```

This keeps the volume $V=abc$ strictly independent of $\epsilon$ and has $H=(c/a)\chi$. From the coordinate curvature, the coefficient of $\epsilon^2$ in $-R$ is

$$
 \frac{c^2}{2a^2}\left[\dot\chi^2-\frac{(\partial_y\chi)^2}{b^2}\right].
$$

One may also evaluate the spatial curvature of the coframe and the extrinsic curvature. They respectively contribute $-c^2(\partial_y\chi)^2/(2a^2b^2)$ and $c^2\dot\chi^2/(2a^2)$ at this order. The divergence involving the volume expansion is unchanged. The coordinate calculation checks the coefficient directly.

For modes depending on $T,y$ only, the $xz$ component is odd under both $x\mapsto-x$ and $z\mapsto-z$. No other metric component has both parities. The background has both symmetries and the action respects them. The linearized metric operator preserves the Fourier sector and these parities. Thus a vacuum solution of this one linearized equation satisfies all the linearized metric equations, including the constraints. This argument requires a background solving the full vacuum equations. The second-order change in $g_{xx}$ in the coframe contributes no bulk first variation about such a background. It is not a proposed second-order solution.

Take $v=w$ throughout. Now $C_y=C_z$, $E=(u-v)D$ and $D\dot H+E H=(c/a)D\dot\chi$. For $\chi=X(T)\cos(ky)$, after dropping the common mode norm the quadratic action is

$$
 \int \frac{V(c/a)^2}{4\kappa}
 \left[\left(1+64\kappa\beta D^2\frac{k^2}{b^2}\right)\dot X^2-
                            \frac{k^2}{b^2}X^2\right]dT . \tag{2}
$$

The sign and factor here follow from the action specified above. Even though higher metric derivatives enter the full theory, this polarization on this background has a second-order time equation. This sector alone cannot establish stability or well-posedness of the full theory.

## 3 · A reading with no external clock or known wavelength

Put $`\tau=T/T_*`$ with $`T_*>0`$ and choose $`a=a_* \tau^{-1/3}`$, $`b=b_* \tau^{2/3}`$, $`c=c_* \tau^{2/3}`$. This Kasner solution has $\sum_i p_i=\sum_i p_i^2=1$ for its exponents. Direct substitution gives zero Ricci tensor. Since $P_0$ vanishes, the first variation of the extra action is zero for every metric variation. The background is an exact solution for all $\beta$. Here $D=4/(3T^2)$.

Take a nonzero $k$, a nonzero initial amplitude and $`\dot X(T_*)=0`$. Use

```math
 r=\frac{b(T)}{b_*}=\tau^{2/3},\qquad
 z=\frac{1024}{9}\frac{\kappa\beta}{T_*^4}\frac{k^2}{b_*^2},
 \qquad d=\frac94\left(\frac{k T_*}{b_*}\right)^2 .
```

The letter $z$ hereafter denotes an interaction parameter. Primes denote $d/dr$. With $`Y=X/X(T_*)`$, varying (2) gives

$$
 \boxed{((r^4+z r^{-4})Y')'+d r^3Y=0,\qquad
        Y(1)=1,\quad Y'(1)=0.} \tag{3}
$$

Work on an interval where $r^4+zr^{-4}>0$. This initial value problem has a unique smooth solution. By (1) its pseudoscalar perturbation is nonzero at generic points just after preparation because $Y''(1)=-d/(1+z)\ne0$. The comparison is between solutions of the linearized equations.

**Access.** Coordinate-stationary worldlines in this synchronous metric are geodesics. Use connecting Jacobi fields $J_x,J_y,J_z$ between them, with fixed initial labels. The ratio of the length of $J_y$ to its initial length measures $r$. At a fixed line away from a cosine node,

```math
 \frac{\|J_x+J_z\|^2-\|J_x-J_z\|^2}{4\|J_z\|^2}
     = \epsilon X(T)\cos(ky)+O(\epsilon^2)
```

for equal coordinate offsets, using positive spatial lengths. A constant relative normalization of the two offsets changes the gain. Thus a reader with access to these relative lengths can measure $Y$ by dividing the first-order signal by its initial value. This uses a prepared geodesic congruence. The lengths carry the information about the changing spatial metric. The method assumes the stated mode and background family. Changing the preparation to an arbitrary mixture of wavenumbers need not preserve (3).

The second derivative alone confounds a change in the coupling with a change in wavelength. Differentiating (3) once gives an independent reading,

$$
 \frac{Y'''(1)}{Y''(1)}=-5+\frac{16z}{1+z}.
$$

For example $(z,d)=(0,4)$ and $(1,8)$ both give $Y''(1)=-4$. Their third-to-second ratios are $-5$ and $3$. The next step avoids taking numerical derivatives.

## 4 · Extract the two parameters by integration

Choose a nonnegative smooth weight $\phi$ on a window with both $\phi$ and its first derivative zero at each end. Record three numbers

```math
 A=\int Y(r^4\phi')'\,dr,\qquad
 B=\int Y(r^{-4}\phi')'\,dr,\qquad
 C=\int Yr^3\phi\,dr .
```

Two integrations by parts give $A+zB+dC=0$. Two windows give a linear system for $z,d$. Its determinant is nonzero for any two ordered, disjoint, nontrivial windows sufficiently near preparation. To see this, put

$$
 R_1=\frac{(r^{-4}Y')'}{r^3 Y}.
$$

Then $B/C$ is a positive-weight average of $R_1$ while $Y>0$. Equations (3) and its derivative give $R_1'(1)=16d/(1+z)^2>0$. Thus $R_1$ is strictly increasing on a short interval, and ordered averages are distinct. No wavelength calibration appears in the inverse. It recovers the dimensionless combination

```math
 \frac{\kappa\beta}{T_*^6}=\frac{81}{4096}\frac{z}{d}.
```

**An unknown zero.** Suppose the readout instead supplies $L=gY+\ell$ with unknown constant gain $g\ne0$ and unknown offset $\ell$. A fixed change $J_x\mapsto gJ_x+\ell J_z$ gives this type of ambiguity at the level of the unnormalized shear. Replace $Y$ by $L$ in the three integrals. Then

```math
 A+zB+dC=d\ell F,\qquad F=\int r^3\phi\,dr .
```

The extra number $F$ is known from the weight alone. Three ordered windows suffice near preparation. Indeed the three columns $B,C,F$ are weighted averages with positive weight $r^3\phi$ up to a row factor. The corresponding functions are $J=(r^{-4}L')'/r^3$, $L$ and 1. At preparation, $J'=16gd/(1+z)^2\ne0$, $L'=0$ and $L''=-gd/(1+z)\ne0$. Thus $L$ as a function of $J$ has nonzero second derivative locally. For any three ordered points sufficiently near preparation the evaluation determinant has fixed nonzero sign by strict convexity or concavity. Integrating that determinant over the three disjoint windows with the positive weights preserves the sign. The fit can solve for $z,d,d\ell$ without access to $g$. It requires constant calibration over the run.

## 5 · Rational test with finite storage

Use consecutive equal windows on $1\le r\le6/5$. On each let $t$ increase linearly from zero to one and take $\phi=r^5[t(1-t)]^2$. The factor $r^5$ makes all three integration weights polynomial. Use width $1/10$ for $Y$ and $1/15$ for the uncalibrated $L$. For the latter demonstration take $g=7/5$ and $\ell=-3/5$, withheld from the inverse. The [script](curvature.py) evaluates all data with rational arithmetic.

| Actual $(z,d)$ | Two windows, certified $z$ | Three windows, unknown gain and zero, certified $z$ |
| --- | ---: | ---: |
| $(0,4)$ | $[-0.00078,0.00115]$ | $[-0.0022,0.0021]$ |
| $(1,8)$ | $[0.99845,1.00176]$ | $[0.9667,1.0342]$ |

These intervals are computed from the specific rounded records in the replay, using an absolute uncertainty of $10^{-6}$ in each stored integral. They separate the runs without relying on the fourth decimal place of an inferred derivative. The table bounds the parameters consistent with those readings. It is not a worst-case bound over all possible changes to the stored values.

**Enclosure proof.** Let $Q$ be the degree-42 Taylor polynomial of $Y$ about 1. To construct it clear denominators in (3),

$$
 \mathcal R(Q)=(r^9+zr)Q''+4(r^8-z)Q'+d r^8 Q.
$$

Each coefficient through order 40 vanishes by construction and is checked. With $h=1/5$, bound the residual by $`M=\sum_j|[\,(r-1)^j\,]\mathcal R(Q)|h^j`$. The error and its derivative initially vanish. For these two examples $z\ge0$ and $r^4+zr^{-4}\ge1$. Integrating the error equation in divergence form twice yields

```math
 \|Y-Q\|_\infty\le
 \frac{h^2M/2}{1-d(1+h)^3h^2/2}<10^{-9}.
```

Both denominators are checked positive. The transformed approximation uses the same error multiplied by $|g|$. To bound the integrated absolute weights put $\psi=t^2(1-t)^2$ and use $|\psi|\le1/16$, $|\partial_t\psi|\le1/2$, $|\partial_t^2\psi|\le2$. For example, $(r^4\phi')'=r^9\psi''+14 r^8\psi'+40r^7\psi$, with primes in $r$. Using $r\le6/5$ and the two widths gives integral norm less than 150 for each two-window weight and less than 200 for each three-window weight. For the second weight use $(r^{-4}\phi')'=r\psi''+6\psi'$.

The script integrates each polynomial against $Q$ exactly, rounds to signed integers in units $2^{-20}$ for the calibrated records or $2^{-21}$ for the shifted records and checks that the truncation plus rounding allowance stays below $10^{-6}$. The six calibrated integers each fit in 30 bits, the nine shifted integers in 32 bits. The [output](curvature.txt) gives the former integers in window order. For two windows, uncertainty bounds on the numerator and denominator determinants follow by expanding their two products. For three, each determinant is affine in each observed integral separately, so extrema on the uncertainty box occur at corners. The script checks that neither denominator can vanish and rounds the final endpoints outwards.

**Scope.** The 180 or 288 bits describe retained data. Acquiring integrated Jacobi readings of the stated accuracy from a perturbation small enough for linear theory is an additional physical requirement. The use of geodesic test bodies, the initial stationary shear, a single transverse mode, the vacuum Kasner background and the assumed action family are essential. The result supplies one concrete direction of sensitivity to a previously invisible interaction. It neither excludes other interactions nor proves nonlinear viability of the modified theory.
