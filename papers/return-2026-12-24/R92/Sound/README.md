# What the two signal speeds tell the observer

Daniel John Murray · Bounded Observer programme · R92

[Guide](../README.md) · [Derivation of the inputs](../Ward/README.md) · [Expanding example](../Medium/README.md) · [Lean](Sound.lean) · [Exact checks](check.py) · [Results](results.txt)

**Question.** Can measurements of expansion, wave travel and resistance to shear determine the inertia of the clock making the measurements? In this model they usually can. One precise loss of information survives.

## 1 · A sharp bound

Use the [four-label model and assumptions](../Ward/README.md). Set

$$
x=\sqrt{G/K},\quad z=\sqrt{L/R},\quad m=M/\sqrt{KR},\quad
h=y\sqrt{K/W},\quad j=b\sqrt{R/W},\qquad f=h^2.
$$

The positive quantity $f$ is the clock kinetic coefficient in rate units divided by enthalpy. It can exceed one. Its normalization is invariant under a constant change in the phase unit. The two boost and charge relations and the pressure relation become

$$
(hx)^2+j^2=1,\qquad jm=h(x^2-d),\qquad w=f d^2+j^2 z^2.
$$

Here $d=(1-s)/3$ is set by the measured drift $s=d\log(d\alpha/d\eta)/d\log a$, and $w=c_a^2+4\mu/(3W)$. For positive longitudinal speeds $u\ge v$, the plane-wave equations give the two squared speeds as roots in $q$ of

$$
(q-x^2)(q-z^2)-m^2q=0.
$$

Thus $u^2+v^2=x^2+z^2+m^2$ and $uv=xz$. In particular $(u-v)^2=(z-x)^2+m^2$. Taking the components of $(z-x,m)$ along and perpendicular to the unit vector $(hx,j)$ gives

$$
\boxed{\ (u-v)^2=f(uv-d)^2+[j(z-x)-hxm]^2.\ }
$$

The [expanding construction](../Medium/README.md) attains equality in the resulting lower bound with $f=1$, $u=1$, $v=2/3$, $s=0$.

* Equal speeds $u=v=c$ force $m=0$ and $s=1-3c^2$. If both are light speed, $s=-2$ and $d\alpha/d\eta$ falls by a factor of four for each doubling of the scale factor. If the clock instead tracks conformal time at a fixed rate, equal speeds would be $1/\sqrt3$.
* For a locked clock and a fast mode at light speed, $v\le(1+\sqrt f/3)/(1+\sqrt f)$. If $v\ge0.99$ and $u=1$, then $f\le 9/38809$, about $0.000232$.
* Nonzero mixing makes both poles appear in the local clock response. In the absence of mixing a locked clock propagates at $1/\sqrt3$. If the other speed is one, only the rods carry that fast mode.

The bound concerns the two longitudinal modes of the *same material*. It does not predict a difference in the speeds of photons and gravitational waves.

## 2 · Recovering the clock from what it can measure

Introduce $S=u^2+v^2$, $P=u^2v^2$. The matrix

```math
C=\begin{pmatrix} x&m\\0&z\end{pmatrix}
```

has singular values $u,v$ by trace and determinant. Acting on the unit vector $(hx,-j)$ gives $(hd,-jz)$ whose squared norm is $w$. Hence $v^2\le w\le u^2$. An out-of-range measured $w$ excludes this regular two-mode description regardless of the clock coefficient.

Define $D=wP+d^2(S-w)-2dP$. Direct elimination gives

```math
\begin{aligned}
(w-v^2)(u^2-w)&=f D,\\
D&=x^2[jz^2-d(j+hm)]^2 .
\end{aligned}
```

Act on the perpendicular vector $(j,hx)$ and use $j(j+hm)=1-fd$. This yields $(w-fd^2)(S-w-fP)=P(1-fd)^2$ and the first identity by expansion. [Lean](Sound.lean) checks both identities.

**If $D>0$** the normalized longitudinal symbol follows from $u,v,d,w$.

$$
f=\frac{(w-v^2)(u^2-w)}{D},\qquad
z^2=w+f(P-d^2),\quad x^2=P/z^2,\quad
j=\sqrt{1-fx^2},\quad m=\sqrt f(x^2-d)/j.
$$

Recover $z^2$ by expanding $w=f d^2+(1-fx^2)z^2$. Check positivity and substitute back into the speed and drift equations. This identifies local coefficients up to the units supplied by $W$, $y$ and $b$. Many nonlinear laws can share these coefficients. Small $D$ also makes inversion sensitive to uncertainty.

**If $D=0$** then $w$ is an endpoint, and necessarily $d=w$ since $D=(S-w)(w-d)^2$ at that endpoint. Conversely these conditions make the reconstruction singular. For example take $u=1$, $v=1/\sqrt3$, $d=w=1/3$. Each of $f=1/8,1,2$ gives a regular longitudinal symbol via the last four formulas. The [rational replay](check.py) includes all three. Equal observed wave and shear data leave the clock inertia ambiguous here.

## 3 · Does it describe cold matter?

For a pressureless expansion law, $c_a^2=0$. Exact locking gives $d=1/3$ and $w=f/9+j^2z^2$. The material therefore requires

$$
\frac{\mu}{W}>\frac f{12},\qquad
\frac{\mu}{W}\ge\frac34 v^2.
$$

The strict inequality uses positive longitudinal stiffness. A material clock with these properties cannot be a shear-free, pressureless fluid by itself. These are deductions about proposed matter in a shift-symmetric action. A measured expansion history alone will miss the distinction.

The [formal file](Sound.lean) covers the algebraic speed bound, elastic interval and recovery identity. The [tests](results.txt) evaluate 3,087 exact rational parameter sets including degenerate cases. Neither the fit to a material nor a cosmological application follows from algebra alone.
