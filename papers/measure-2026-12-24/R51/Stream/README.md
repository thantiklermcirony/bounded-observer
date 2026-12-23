# One fixed line, two signs, no expansion schedule

**R51 · A receiver that keeps the recent signal**  
[Two histories suffice](Two.md) · [Two physical tests](Discriminate.md) · [Common action](../Action.md) · [Three fields](../Beams.md) · [Checks](check.py) · [Results](results.txt)

Let the receiver store the whole recent waveform. A pulse then keeps moving along a short internal line after it passes the receiver. Reading two different parts of that line gives two independent signs. **The same four positions work throughout a family of gravitating histories**, even though the light changes their expansion. The writer has constant impedance and no gates. It needs a density-dependent material clock and one fixed slope of the electromagnetic coupling.

## 1. Which ingredients change

Use the material labels, normalized fields and boundary coupling in [the action](../Action.md). Write $K_g$ for the gravitational coefficient and $K=1/8$ for the line coefficient. Set $w=\omega_i/H_0=26$, $\sigma=H_0\tau$ for proper time in reference units, $ds/d\sigma=w/b$ for light travel, and $z=n/(K_g H_0)=b^{-3}$ on the homogeneous solution. Start with $s=\sigma=0$, $b=1$.

The rest energy density is $12H_0 n+6K_gH_0^2z^2$. Give the clock the additional terms

```math
J^\mu C\partial_\mu\chi-\sqrt{-g}\,H_0 n\,z^{1/3} C^2/2,\qquad
Q(\chi)=1-Kw\chi .
```

Take $C=1,\ \chi(0)=0$. Each of the three fields has $F_{\mu\nu}F^{\mu\nu}=0$, so the clock momentum stays constant. Its equation $D\chi=H_0 z^{1/3} C$ gives $\chi=s/w$ for any history in this family. The clock energy density scales as $b^{-4}$ and its pressure is one third of its energy density.

Keep one vector line per field, with constant coefficient $K$ and length $1/2$ in internal coordinate $y$. The time derivative in its kinetic energy is $D/H_0=\partial_\sigma$ in the fluid frame. The normalized electric field is $E_i=(2\pi)^{3/2} F_{si}$. For each field the boundary and bulk equations become
$$
q_{\sigma\sigma}=q_{yy},\qquad
q_\sigma(\sigma,0)=\frac{w}{b}E,\qquad
P_\sigma=-Kq_y(\sigma,0).
$$
Start with zero line data and $P=0$. Before arrival at the fixed far end the solution is

```math
q(\sigma,y,x)=\int_0^{\max(0,\sigma-y)}
      \frac{w}{b(v)} E(s(v),x)\,dv .
```

This has a weak launch front at $y=\sigma$ when $E(0)\ne0$. The displacement is continuous and the derivative jump travels along a characteristic. Away from the front $q_y=-q_\sigma$, and the formula solves the wave equation distributionally. In particular $`P=K\int_0^{1/2}q_\sigma\,dy`$.

Writing primes for $d/ds$, one obtains
$$
P'=K E,\qquad Q'=-K,\qquad
(QE)'=-Q\nabla\times B-P',\qquad B'=\nabla\times E.
$$
The traveling field equations follow exactly because the two terms proportional to $K$ cancel. The cancellation uses no stored table of $b$ or its derivatives. Transverse inputs preserve the Gauss constraint. Take two opposite unit-polarization beams with phases $s\pm x_1$, and a homogeneous field with parallel $E=B$ along the first axis. Each has $|E|=|B|=V$. The third field requires the magnetic flux sector described in [Beams](../Beams.md). The summed stress is isotropic with zero flux. The first beam carries the two signs.

## 2. Gravity including the cost of storage

The lines carry comoving rest energy. Per field their total proper energy in $H_0$ units increases by $K(w/b)^2 V^2$ per unit $\sigma$, or $KwV^2/b$ per unit $s$. The three electromagnetic fields have total proper energy $3wV^2 Q/b$ in the same units. With $N=K_g H_0 V_i$, define $\lambda=wV^2/(2N)$, and let $u$ be total line energy in units of $6NH_0$. For $0<\lambda\le1$ the closed expanding system is

```math
\begin{aligned}
h^2&=(1+b^{-3})^2+\frac1{12 b^4}+\frac{\lambda Q}{b^4}+\frac u{b^3},
& h&=H/H_0>0,\\
b'&=b^2h/w,& u'&=\lambda K/b,\qquad u(0)=0,\qquad Q=1-Ks .
\end{aligned}
```

The derivative of $\lambda Q/b+u$ equals $-\lambda Q b'/b^2$, the pressure work of the remaining light. This verifies conservation with the clock and rest fluid separately conserved. In particular $(\lambda Q+bu)'=b'u$.

Through $s=\pi$, $Q>0.6$. The $Q'$ and $u'$ terms cancel in the derivative of $h^2$, leaving only decreasing powers of the growing $b$ with positive coefficients. Hence $h\le\sqrt{4+1/12+1}<2.26$. Because $(1/b)'=-h/w$, we have $1/b>0.72$ and $\sigma(\pi)<0.17$. These bounds continue the solution through the readout and keep the front far from $y=1/2$. At $s=\pi$ the light has transferred a fraction $K\pi$ of its initial **conformal** energy. The stored proper energy uses the factor $1/b$ at the time of each transfer.

## 3. Two bits at one material point

Read while $0.1100\le\chi\le0.1105$, so $2.86\le s\le2.873$. Two fixed internal intervals suffice.

| Position in the line | Incident signal | Read displacement |
|---|---|---|
| $0.10\le y\le0.11$ | First sign $d$ | $q(\sigma,0.10)-q(\sigma,0.11)$ |
| $0.01\le y\le0.02$ | Second sign $e$ | $q(\sigma,0.01)-q(\sigma,0.02)$ |

To see this, $2.26\chi<1/4$ during the read. For $0\le t\le1$,
$$
b(st)\le(1-t/4)^{-1}\le 1+t/4+t^2/12 .
$$
Thus $`\chi\le\sigma=\chi\int_0^1 b(st)\,dt\le0.1105(1+1/8+1/36)<0.12739`$.
The first interval samples incident times $0\le s(\sigma-y)<0.713$. The second samples $2.34\le s(\sigma-y)\le2.873$, using $ds/d\sigma\le26$. Even for $|x_1|\le0.08$ these lie on the first and second polarization plateaus of the selected beam, after adding $x_1$ to obtain its phase. Only one material point is needed.

For either interval $[l,r]$ the difference times $K$ is precisely the integrated local current over the corresponding past times,

```math
K(q(\sigma,l)-q(\sigma,r))
=\int_{s(\sigma-r)}^{s(\sigma-l)} K E(v,x)\,dv .
```

At the chosen polarization the ordinary displacement contrasts have signs $d,e$ and magnitudes between $0.195 V$ and $0.26 V$ since $3/4<1/b\le1$ up to the read. Every ordinate has magnitude below $3V$. A calibrated uniform **five-bit** quantizer per ordinate spanning $[-3V,3V]$ has step $0.1875V$. Rounding to bin centers changes a difference by at most one step. Comparing the two resulting codes therefore recovers the sign in each slot. This finite precision claim assumes the range set from the amplitude scale and four simultaneous internal taps. The analytic match requires neither a measured amplitude nor a readout circuit.

## 4. Why this clock works across backgrounds

For a linear coupling $1-Kw\chi$ and clock law $D\chi=H_0 f(z)$, the condition $Q'=-K$ becomes $b f(b^{-3})=1$. On the sampled densities this forces $f(z)=z^{1/3}$. A plain proper-time clock gives instead a residual $K(1-b)E$ on the selected light history.

There is a stronger conditional statement. Allow an unknown continuously differentiable $Q(\chi)$ common to all loads, and a positive smooth $f$ with $f(1)=1$, using clock energy $H_0 n f(z) C^2/2$ at $C=1$. Assume common initial conditions and smooth expanding histories through the same interval for a continuum $0<\lambda\le1$ with a continuous limit at zero. Require **exact preservation of the input Maxwell waves** and the same constant line. Then $Q(\chi_\lambda(s))=1-Ks$ is compulsory wherever the electric vector is nonzero. The clock is strictly increasing, and $Q$ has negative derivative along each path. All paths start at zero, so each $s$ has the same $\chi$ for every load. Consequently $b_\lambda(s) f(b_\lambda(s)^{-3})$ is independent of $\lambda$.

At fixed $s>0$ the possible $b_\lambda(s)$ span a nontrivial interval after including the limit. Indeed the zero-load equation has the same clock term $z f(z)/12$ and no radiation or storage term. At any coincidence of scale, the positive-load derivative is strictly larger as $Q>0$ and $u\ge0$. Starting together, the positive-load scale stays strictly ahead. Continuity in the load fills the interval between the two scales. Such intervals overlap for nearby positive times by continuity of both endpoints. Hence $b f(b^{-3})$ is constant across the sampled range, with value one by the limit at launch. The cube-root clock and the linear $Q$ follow together. This argument assumes a family extending to arbitrarily small loads. It makes no uniqueness claim about clocks with other mechanical couplings or about a single expansion history.

For a compact gauge group on the torus, the allowed magnetic fluxes can be discrete. The continuous-load argument allows real closed two-forms. [Two histories suffice](Two.md) even with quantized flux, as the [specific pair](Discriminate.md) shows.

The [replay](results.txt) varies the load across 100 values, checks the energy identity, and compares two numerical resolutions. It also tests the deliberately mismatched proper-time clock. Matching across backgrounds is an algebraic property. It does not imply stability against general perturbations of the action.

The line stores a moving history. Its selected values are available for a finite interval, and later taps would have to move. This construction supplies no permanent memory, microscopic amplifier, proof of detector noise bounds or prescription for continuing a decreasing linear $Q$ indefinitely.
