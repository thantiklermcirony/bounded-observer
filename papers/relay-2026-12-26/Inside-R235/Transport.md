# How many light relays reveal a hidden wave?

**Daniel John Murray · The Bounded Observer · R235 · Mathematical research draft**

[Guide](README.md) · [Numerical checks](transport.py) · [Saved results](transport.txt)

An observer sends a light signal through a chain of freely falling relays. Each relay immediately emits toward its next neighbour at the frequency it just received, measured by its own clock. In the two geometries below one can arrange **exactly the same emission and reception events at every relay**. Yet the final frequencies can differ by a fixed fraction. There is a price. The required number of relays grows at least linearly with the wave frequency under these controls.

The calculation separates three observables. Along bounded causal geodesic segments the complete parallel-transport map differs by at most order $N^{-1/2}$, and this rate is sharp even for shared endpoints. The directly observed photon frequency ratio, direction and screen polarization differ by at most order $1/N$ in the stated frames. A chain of order $N$ coherent frequency relays can accumulate a finite discrepancy. The endpoints in the example agree in both worlds even before any averaging. These are geometrical-optics and test-instrument results. The instruments' stress and physical feasibility remain open.

## 1 · Frames and paths

Use signature $+---$, $0\le u\le1$ and two transverse coordinates $x$. Put

```math
 ds^2=2du\,dv-dx^T H dx,\qquad H=a^2 M,\qquad a=\cos u,
```

```math
 M=rI+\delta Q,\quad Q(u)=
 \begin{pmatrix}\cos(2Nu)&\sin(2Nu)\\ \sin(2Nu)&-\cos(2Nu)\end{pmatrix},
 \quad \delta=c/N,\quad r=\sqrt{1+\delta^2},\quad 0<c\le1,\ N\ge1.
```

The comparator has $M=I$ and the same $a$. Subscript 0 will denote this comparator. Use the positive matrix square root $S=\alpha I+\beta Q$, with $\alpha=\sqrt{(r+1)/2}$ and $\beta=\delta/(2\alpha)$. Then $S^{-1}=\alpha I-\beta Q$, $M^{-1}=rI-\delta Q$. For vectors use frame components $`(U,V,Y)=(du,dv,aS\,dx)`$ with squared norm $2UV-|Y|^2$. The observers fixed in $x$ and $z=(v-u)/\sqrt2$ have unit tangent $E=(1,1,0)/\sqrt2$ and are geodesic since the metric coefficients with a $u$ or $v$ index are constant. Their proper time is $t=(u+v)/\sqrt2$. The transverse frames are a specified convention. The frequency comparison does not depend on their orientation.

Take a segment from $s$ to $t_1=s+\ell$ in the $u$ coordinate, with $\ell>0$. On an affinely parameterized geodesic $U$ and $`H\,dx/d\lambda`$ are constant by translation symmetry. Write $`p=H\,dx/du`$. The transverse frame slope $\eta(u)=Y/U=(aS)^{-1}p$ then obeys

$$
 \eta(t_1)=L\eta(s),\qquad L=h S_{t_1}^{-1}S_s,\qquad h=a_s/a_{t_1}.
$$

Causality gives $dv/du\ge|\eta(u)|^2/2$ with equality on a null segment. A future causal path with $U=0$ has $dx=0$ and follows the parallel null direction $\partial_v$, giving identity transport and unchanged frequency.

For common transverse displacement and common $u$ endpoints define

```math
 I_*=\int_s^{t_1}a^{-2}du,\quad
 \overline Q=I_*^{-1}\int_s^{t_1}a^{-2} Q\,du,\quad
 C=rI-\delta\overline Q .
```

The endpoint equation is $`\Delta x=I_* C p`$ in the wave and $`\Delta x=I_*p_0`$ in the comparator. Thus $p=C^{-1}p_0$. A null join requires $`\Delta v=I_*p_0^T C^{-1}p_0/2`$ in the wave and $`\Delta v_0=I_*|p_0|^2/2`$ in the comparator. The end values of $v$ may in general differ. The construction in section 4 makes them coincide.

## 2 · Exact transport and the nearly parallel limit

Let $J$ denote a positive quarter-turn in the transverse plane. A transported vector with zero $u$ component has coordinate transverse part obeying $y'=-H^{-1}H'y/2$, by $`\Gamma^i{}_{uj}=(H^{-1}H')^i{}_j/2`$. Primes mean $u$ derivatives. In frame coordinates the generator is the skew part of $(aS)'(aS)^{-1}$. Since $Q'=2NJQ$ and $JQ$ is symmetric, that skew part equals $-2N\beta^2J$. Hence

$$
 P=\exp[-N(r-1)\ell J],\qquad b=\eta(t_1)-P\eta(s).
$$

Subtracting a constant multiple of the geodesic tangent sets the transported vector's $u$ component to zero. Restoring it and preserving the metric gives the entire parallel map

$$
 (B,W,Z)\ \mapsto\
 \left(B,\ W+b\cdot PZ+B|b|^2/2,\ PZ+B b\right).
$$

In the comparator $P_0=I$ and $b_0=(h-1)\eta_0(s)$.

Here are estimates including rays arbitrarily close to $\partial_v$. All norms are Euclidean component norms in the stated frames. Suppose $`\Delta v\le V_*`$ in the wave. Let $m=\min(\ell,1/N)$. Since $1\le h<2$, $h-1\le4\ell$, $`\|S^{\pm1}\|=\sqrt{r+\delta}<2`$, one has

```math
 \|P-I\|\le c^2\ell/(2N),\qquad
 \|L-hI\|\le4c m,\qquad
 \ell|\eta(s)|^2\le18 V_*.
```

The middle bound uses $S_{t_1}^{-1}(S_s-S_{t_1})$, $`\|Q_s-Q_{t_1}\|\le2\min(1,N\ell)`$ and $\beta\le\delta/2$. The last follows from $|\eta(u)|\ge|\eta(s)|/(r+\delta)>|\eta(s)|/3$ throughout. For the same initial slope,

```math
 |b-b_0|\le 5cm|\eta(s)|\le5c\sqrt{18V_*/N}.
```

For common transverse displacement instead, $\eta_0(s)=C S_s\eta(s)$. Since $`\|C-I\|\le2\delta`$, $`\|S_s-I\|\le\delta`$, the slope difference is at most $5\delta|\eta(s)|$. This adds at most $20\ell\delta|\eta(s)|$ to the first bound, so $`25c\sqrt{18V_*/N}`$ suffices for common endpoints. The same estimates bound $|b|,|b_0|$ uniformly for fixed $`V_*`$. The formula for the map therefore gives $`O_{V_*}(c/\sqrt N)`$ in operator norm. For bounded initial slopes it improves to $O(c/N)$.

Transport through successive geodesic segments with no extra frame rotations composes by $(P_2,b_2)(P_1,b_1)=(P_2P_1,b_2+P_2 b_1)$. For $k$ such segments with $\sum \ell_i\le1$ and $`\sum\Delta v_i\le V_*`$, Cauchy–Schwarz gives $`\sum m_i|\eta_i(s_i)|\le\sqrt{18V_* k/N}`$ since $m_i^2/\ell_i\le1/N$. The sum of all individual $|b_i|$ and $|b_{0,i}|$ is bounded by a constant times $`\sqrt{V_*}`$ by the same estimate with $m_i$ replaced by $\ell_i$. Rotations on any tail of the chain differ from identity by at most $c^2/(2N)$. Thus $k=o(N)$ still forces convergence of the whole map.

## 3 · Direct light readings

For a null ray let $q=|\eta|^2$. Its frequency measured by $E$ is $U(1+q/2)/\sqrt2$ up to a common unit. The receiver-to-emitter ratio is

$$
 D=\frac{2+q(t_1)}{2+q(s)}.
$$

Write $`\gamma=\mathrm{arsinh}\,\delta\le\delta`$. Eigenvalues of $M$, $M^{-1}$, $C$, $C^{-1}$ lie between $e^{-\gamma}$ and $e^\gamma$. For matched displacement $q/q_0$ lies between $e^{-3\gamma}$ and $e^{3\gamma}$ at either endpoint if $p_0\ne0$. This gives $|\log(D/D_0)|\le6\delta$. For matched initial slopes only the final value changes and $|\log(D/D_0)|\le2\delta$. Zero slope in both worlds gives $D=D_0=1$. The bound survives arbitrary closeness to the parallel direction.

For completeness, the spatial direction of propagation is

```math
 d(\eta)=\frac{(q/2-1,\sqrt2\,\eta)}{1+q/2},\qquad
 |d(\eta)-d(\zeta)|=\frac{\sqrt2|\eta-\zeta|}{\sqrt{1+|\eta|^2/2}\sqrt{1+|\zeta|^2/2}}.
```

At both endpoints $|\eta-\eta_0|=O(\delta|\eta_0|)$ by the matrix bounds above and $|\eta|,|\eta_0|$ are comparable. Thus the direction difference is $O(\delta/(1+|\eta_0|))$.

A polarization here means a unit spatial vector $(z_p,X)$ orthogonal to $d$ in the observer frame. Compare input vectors aligned within $O(\delta)$, for example by the small rotation matching the initial directions. Put $B=-z_p/\sqrt2$ and $\tau=(b\cdot PX+B|b|^2/2)/\sqrt2$. Transport followed by subtracting the time component along the photon gives the output screen vector

$$
 (z_p,PX+B b)+\tau(e_z-d_{\rm out}).
$$

To check uniformity put $R=|\eta_0(s)|$. The input obeys $|z_p|\le|d_\perp|=O(1/(1+R))$ by orthogonality. Also $|e_z-d_{\rm out}|=O(1/(1+R))$, $|\Delta b|=O(\delta R)$ and $`|b|,|b_0|=O_{V_*}(1)`$. It follows that $`|\Delta \tau|=O_{V_*}(\delta(1+R))`$ and the two output screen vectors differ by $`O_{V_*}(\delta)`$. A large difference in transport of an arbitrary timelike vector along a ray is therefore not automatically accessible as a photon polarization difference.

## 4 · A common clock itinerary with a finite frequency difference

Take even integer $N\ge64$. Use $k=N/2$ consecutive intervals of length $\ell=\pi/(2N)$ starting at $u=0$, ending at $u=\pi/4$. On each interval $Q_{t_1}=-Q_s$. In the oriented basis starting with $e_1$ on even intervals and $e_2$ on odd intervals, counting from zero, $Q_s=\mathrm{diag}(1,-1)$. In this basis write

```math
 \overline Q=\begin{pmatrix}z_1&z_2\\z_2&-z_1\end{pmatrix}.
```

We can choose a unit vector $w$ close to that first basis vector such that

$$
 w^T C^{-1}w=1 .
$$

Indeed, the unweighted average gives $(z_1,z_2)=(0,2/\pi)$. Since the logarithmic derivative of $\sec^2u$ has magnitude at most 2 here, either entry of the weighted average differs from its unweighted value by at most $e^{2\ell}-1<1/16$. In particular $|z_1|<1/16$ and $z_2>1/2$. For $w=(\cos\theta,\sin\theta)$ the desired equation is

$$
 z_1\cos(2\theta)+z_2\sin(2\theta)
 =\delta\left(\frac{r}{r+1}-(z_1^2+z_2^2)\right).
$$

This follows by inverting $C$ using $\overline Q^2=(z_1^2+z_2^2)I$. The right side has magnitude at most $\delta$. The left side crosses that range between $-\pi/12$ and $\pi/12$, with derivative bounded below by a positive constant there. The root satisfies $\theta=O(1/N)$ uniformly.

Take $p_0=a_s w$, $`\Delta x=I_*p_0`$ and $`\Delta v=I_* a_s^2/2`$ on each step. The selected equation makes these **same events null joined in both metrics**. Fixed-coordinate observers at these events are geodesic. Total $\Delta v\le1/2$ by summing the integrals. Each successive receiver sends onward with the same locally measured frequency it received and aims at the next receiver. These are identical endpoint instructions. The exact aiming directions can differ between geometries.

Put $`m_*=C^{-1}w=w+d_*`$. Then $`w\cdot d_*=0`$ and $`|d_*|\le2\delta`$. Define $`A=r|m_*|^2`$ and $`B_*=m_*^TQ_s m_*`$. The above bounds give

```math
 1\le A\le1+5\delta^2,\quad
 B_*\ge\sqrt3/2-4\delta-4\delta^2>3/4 .
```

The two endpoint values of $q$ in the wave are $`A-\delta B_*`$ and $`h^2(A+\delta B_*)`$, compared with 1 and $h^2$ in the background. Since $h\ge1$, $`A+\delta B_*\ge1`$ and $`A-\delta B_*\le1`$,

```math
 \frac{D}{D_0}
 =\frac{3[2+h^2(A+\delta B_*)]}{(2+h^2)(2+A-\delta B_*)}
 \ge\frac{2+A+\delta B_*}{2+A-\delta B_*}
 \ge1+\delta/2 .
```

Thus the full ratio of received frequencies for equal initial frequencies obeys

$$
 \mathcal D=\prod_{j=1}^{N/2}D_j/D_{0,j}
 \ \ge\ (1+c/(2N))^{N/2}\ \ge\ 1+c/4,
 \qquad \lim_{N\to\infty}\mathcal D=e^{c/3}.
$$

The limit follows from $h=1+O(1/N)$, $A=1+O(N^{-2})$ and $`B_*=1+O(1/N)`$ uniformly. Each factor is $1+2c/(3N)+O(N^{-2})$. Conversely section 3 gives $|\log\mathcal D|\le6kc/N$ for any $k$ common-endpoint steps of this kind. This establishes the linear count threshold for this class of ideal frequency relays.

### Sharpness for transport of arbitrary vectors

On each of these same steps the difference in null-rotation vectors is

```math
 b-b_0=2\beta Q_s m_*+(h-1)(S_{t_1}^{-1}m_*-w)-(P-I)S_s^{-1}m_* .
```

It equals $\delta e_1+O(N^{-2})$ or $\delta e_2+O(N^{-2})$ on alternating steps. Section 2 bounds the net correction from rotating successive terms by $O(1/N)$. The whole chain's difference therefore tends to $c(e_1+e_2)/4$.

Alternatively take only the first step, multiply $p_0$ and $\Delta x$ by $\sqrt N$ and $\Delta v$ by $N$. The events are still shared null joins and $\Delta v=N\tan(\pi/(2N))/2\to\pi/4$. The entire displayed difference is multiplied by $\sqrt N$, giving $\sqrt N(b-b_0)\to c e_1$. Applying the map to $E$ already detects this transverse order. This is the sharp single-step bound from section 2.

## 5 · What is required to use the discrepancy?

If the accumulated log-frequency error in either model is bounded by $e$, the nominal final readings have disjoint error ranges whenever $2e<\log(1+c/4)$. A worst-case per-step log error $\epsilon$ alone gives $e=k\epsilon$. That comparison uses exact trajectories, events and phase knowledge. An error guarantee for imperfect positioning, finite relay delays or unknown wave phase requires additional work.

The comparison presumes geometric optics, local frequency transfer and prescribed receiver positions with no backreaction. In particular, the wavelength and relay response time may have to shrink as $N$ increases. Chaining null paths can be represented by continuous phase transfer in the ideal limit. A real device need not be able to estimate a frequency within one shrinking interval. No material implementation or cost bound is inferred. The construction is a targeted comparison of two known metrics, with positions selected jointly for them. A fixed relay network has no such guarantee. No conclusions about arbitrary accelerated probes, local tidal measurements, direct matter detectors or unbounded readout precision follow.

[The code](transport.py) checks the formulas by numerical quadrature and independently integrates the parallel equations in coordinate components. The crossing and asymptotic estimates above are analytical. Floating-point samples supply regression checks only.
