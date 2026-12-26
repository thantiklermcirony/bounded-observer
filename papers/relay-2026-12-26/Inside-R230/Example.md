# Uniform markers and uniform volume give different answers

**Daniel John Murray · The Bounded Observer · R230 · Worked example**

[Overview](README.md) · [General theorem](Motion.md) · [Geodesic integration](example.py) · [Numerical output](example.txt)

Prepare freely falling markers uniformly at rest in a flat region. A smooth, small pulse gives them a small velocity. A later pulse supplies the geometry in which the markers record the metric variation of $R^2$. Compare them with a reader averaging uniformly over space.

**The marker average tends to negative infinity while the spatial average tends to zero.** The geometry converges to flat spacetime through two derivatives. On the later reading interval even the third derivatives converge. The markers remain close to their starting positions and no caustic is needed. Their small change in density is correlated with a large fourth derivative.

These are prescribed smooth metrics, with test geodesics. The quantity averaged is a gravitational field-equation term. No positive-energy matter model sourcing these metrics, detector for this quantity or observed signal is assumed.

## 1 · The two pulses

Use signature $+---$, one periodic direction $x$ of period $2\pi$ and two spectator directions of unit transverse area. In dimensionless coordinates let

```math
 ds^2=f\,dt^2-dx^2-dy^2-dz^2,\qquad N=\sqrt f,
```

$$
 f=1+[2a n^{-9/4}\chi(t)+b n^{-7/2}\rho(t)]\cos(nx).
$$

Here $n$ is a large positive integer. Use $a=1,b=-1$ for the main example. The sign of $b$ controls the sign of the leading result.

To specify the entire metric let $H(t)$ be zero for $t\le1/8$, one for $t\ge7/8$ and, between those values,

$$
 H(t)=\left(1+\exp[1/z-1/(1-z)]\right)^{-1},
 \qquad z=(t-1/8)/(3/4).
$$

Set $\chi=H'$ and $\rho=H(2t-2)H(8-2t)$. Both functions are smooth. The initial pulse has integral one and first moment $1/2$ by symmetry. It ends before $t=1$. The second turns on later, equals one for $23/16\le t\le57/16$, then turns off. The metric equals the flat metric near $t=0$. All geodesics start there with four-velocity $(1,0,0,0)$, labelled by their initial position $x_0$.

Globally $f-1=O(n^{-1/4})$ in the $C^2$ norm. On the reading plateau $f-1=O(n^{-1/2})$ even in $C^3$. Global convergence in $C^3$ fails during the first pulse.

## 2 · Carry the labels with the geodesics

Write $\tau$ for proper time and $w=dx/d\tau$. The initial label phase is $\phi=nx_0$ modulo $2\pi$. The exact equations are

$$
 \frac{dt}{d\tau}=\frac{\sqrt{1+w^2}}{N},\qquad
 \frac{dw}{d\tau}=-\frac{f_x}{2f}(1+w^2).
$$

For example, with $`v=\mathrm{arsinh}\,w`$ the same equations give $dv/dt=-N_x$ and $dx/dt=N\tanh v$. On $0\le t\le4$ integration gives $v=O(n^{-5/4})$. Hence $t-\tau=O(n^{-9/4})$ and the **fixed proper-time window $2\le\tau\le3$** lies on the plateau for all sufficiently large $n$.

For the numerical range $n\ge256$, $|a|,|b|\le1$, the step formula gives $0\le\chi\le32/3$. On $z\le1/2$ use $H(1-H)\le\exp(2-1/z)$ and $(1-z)^{-2}\le z^{-2}$, then reflect about $1/2$. Thus $|f-1|<10^{-4}$. On $[0,4]$ the integral of $\sup_x|N_x|$ is bounded by $n^{-5/4}(1+2n^{-5/4})/\sqrt{0.9999}<0.001$. This ensures that $`1.99<t<3.01`$ throughout the read.

Put $\eta=n^{-1/4}$ and $u=nx$, with $u(0)=\phi$ on a lifted period. Uniformly on this time interval the equations imply

$$
 \frac{d^2u}{d\tau^2}=a\eta\chi(\tau)\sin u+O(\eta^6).
$$

The second pulse supplies the $O(\eta^6)$ acceleration in this equation. The time shift and the factors from $f$ and $w$ give smaller errors. Define $`Jq(\tau)=\int_0^\tau(\tau-s)\chi(s)q(s)\,ds`$, $S=J1$, $T=JS$. Successive substitution on the bounded interval gives

$$
 u=\phi+a\eta S\sin\phi+a^2\eta^2 T\sin\phi\cos\phi+O(\eta^3).
$$

On the plateau $S=\tau-1/2$. Averaging over initial labels, equivalently over a uniform $\phi$, gives

$$
 \langle\cos u\rangle_{\rm labels}
 =-\tfrac12 a\eta(\tau-1/2)+O(\eta^3).
$$

Both second-order terms integrate to zero since they are proportional to $\sin^2\phi\cos\phi$. The label density thus retains the earlier pulse in spite of the vanishing displacement.

**No crossing.** In proper time the rescaled variables $d=(u-\phi)/\eta$, $p=n^{5/4}w$, $D=n^{9/4}(t-\tau)$ have bounded first derivatives with respect to $\phi$ on this fixed interval. This follows by differentiating the regular equations in section 5 with zero initial derivatives and integrating the resulting linear system with bounded coefficients. Consequently $\partial x/\partial x_0=1+O(\eta)$ at fixed $\tau$, positive for all sufficiently large $n$.

## 3 · Which response is recorded?

Use the inverse-metric variation of $\int\sqrt{|g|}R^2$,

```math
 \mathcal E_{ab}=2R\,\mathrm{Ric}_{ab}-g_{ab}R^2/2
               +2g_{ab}\Box R-2\nabla_a\nabla_b R.
```

On the plateau put $\delta=b n^{-7/2}$, $c=\cos u$ and $s=\sin u$. The only curved factor is the $(t,x)$ plane where $`\mathrm{Ric}_{ab}=Rg_{ab}/2`$. With $R=2N_{xx}/N$ the derivatives are

```math
 \begin{aligned}
 R&=\frac{n^2}{2}\left(\frac{1-\delta^2}{f^2}-1\right),\\
 R_x&=(1-\delta^2)\delta n^3 s/f^3,\\
 R_{xx}&=(1-\delta^2)\delta n^4(c/f^3+3\delta s^2/f^4).
 \end{aligned}
```

For the actual unit tangent $U=(\sqrt{1+w^2}/N,w,0,0)$ the contraction is

$$
 \boxed{\mathcal E(U,U)=R^2/2-2R_{xx}
          +2w^2[(N_x/N)R_x-R_{xx}].}
$$

Indeed $\Box R=-(N_x/N)R_x-R_{xx}$ and the covariant Hessian on $U,U$ equals $-(1+w^2)(N_x/N)R_x+w^2 R_{xx}$. The velocity term is $O(n^{-2})$ uniformly. The first two terms together equal $-2b n^{1/2}\cos u+O(n^{-3})$.

The uniform average per initial marker over the unit window therefore satisfies

```math
 \begin{aligned}
 A_n&=\frac1{2\pi}\int_0^{2\pi}\int_2^3
       \mathcal E(U,U)(\tau,x_0)\,d\tau\,dx_0\\
 &=ab n^{1/4}\int_2^3(\tau-1/2)\,d\tau+O(n^{-1/4})\\
 &=2ab n^{1/4}+O(n^{-1/4}).
 \end{aligned}
```

The same argument works for a fixed smooth weight supported inside this window. Its first moment about $1/2$ replaces the integral in the second line.

## 4 · Average the same region by volume

For the static unit frame $e_0=N^{-1}\partial_t$ define $E_0=\mathcal E(e_0,e_0)$. Brackets below denote the uniform spatial mean over $x$ at fixed $t$ on the plateau. Periodicity gives the two exact identities

$$
 \langle E_0\rangle_x=\tfrac12\langle R^2\rangle_x,\qquad
 \frac{\langle N E_0\rangle_x}{\langle N\rangle_x}
 =-\frac{\langle N R^2\rangle_x}{2\langle N\rangle_x}.
$$

The second uses $`\int N R_{xx}\,dx=\int N_{xx}R\,dx=\int NR^2\,dx/2`$. The two means use the induced spatial measure and the spacetime volume measure respectively. Their leading values are $+b^2n^{-3}/4$ and $-b^2n^{-3}/4$. Both tend to zero. A fixed smooth spatial weight also gives convergence to zero, since one integration by parts against $\cos(nx)$ gains $1/n$.

One can even keep **the same geodesic tangents and the same proper-time slices**. On a constant-$`\tau`$ surface, the separation of neighbouring markers is orthogonal to $U$. This follows by differentiating the inner product along a geodesic using the commuting coordinate variations, unit speed and initial orthogonality. Hence $dt/dx=w/(N\sqrt{1+w^2})$ there, and the induced length is $dx/\sqrt{1+w^2}$. On this slice the static part $E_0$ still depends only on $x$. The velocity correction to the response is $O(n^{-2})$ and the relative measure correction is $O(n^{-5/2})$ against an integrand $O(n^{1/2})$. Thus the normalized proper-volume mean of $\mathcal E(U,U)$ is $O(n^{-2})$. Replacing volume by the number of initial markers is enough to create the divergence.

## 5 · Numerical check

Set $L=n^{1/4}$. In the variables of section 2 the script integrates the exact equations. With $A=2a\chi(t)+b L^{-5}\rho(t)$, $f=1+L^{-9}A\cos u$ and $w=L^{-5}p$ they read

```math
 \begin{aligned}
 d'&=p,\\
 p'&=\tfrac12 A\sin u\,(1+w^2)/f,\\
 D'&=\frac{L^{-1}p^2-A\cos u}
 {N(\sqrt{1+w^2}+N)}.
 \end{aligned}
```

Here $u=\phi+d/L$, $t=\tau+D/L^9$ and the prime denotes proper time. The last equation rationalizes the small clock difference. The phase motion on a path stays slow even for large $n$. One spatial period in $\phi$ covers the entire label average exactly by periodicity.

The script uses fourth-order Runge–Kutta, integrating the full contraction at all stages within the read window. It computes $R$ in the algebraically equivalent form $-\delta n^2[c+\delta(1+c^2)/2]/f^2$ to avoid cancellation. The two static volume tests use the exact integral identities, since direct subtraction would lose the small mean. No asymptotic geodesic expansion is used in computing $A_n$.

| $n$ | Per initial marker $A_n$ | $A_n/n^{1/4}$ | Spatial mean times $n^3$ | Spacetime mean times $n^3$ |
| ---: | ---: | ---: | ---: | ---: |
| 256 | −7.7514800 | −1.9378700 | 0.2500000 | −0.2500000 |
| 4,096 | −15.8752984 | −1.9844123 | 0.2500000 | −0.2500000 |
| 65,536 | −31.9375571 | −1.9960973 | 0.2500000 | −0.2500000 |
| 1,048,576 | −63.9687644 | −1.9990239 | 0.2500000 | −0.2500000 |
| 4,294,967,296 | −511.9960949 | −1.9999847 | 0.2500000 | −0.2500000 |

Doubling 24 uniformly spaced label phases and 128 time steps per unit to 48 phases and 256 steps changes each normalized material result by less than $10^{-7}$ in the replay. At $n=65536$ reversing $b$ gives $+1.9960981$. Switching off the initial pulse instead gives about $0.000000393$. These are floating-point consistency checks. The limit follows from the estimates above.

## 6 · Four fixed test markers on an odd-frequency sequence

The calculation has a finite sampling variant. Replace the rectangular gate by the fixed smooth weight $\chi(\tau-2)$. Its integral is one and its first moment is $5/2$, preserving the coefficient $2ab$. Place four ideal point markers at $x_0=0,\pi/2,\pi,3\pi/2$ once, and let $n$ tend to infinity along odd integers. Their initial phases modulo $2\pi$ are a permutation of these same four angles. The arithmetic means of $\cos\phi$, $\sin^2\phi$ and $\sin^2\phi\cos\phi$ are exactly $0,1/2,0$. Those three identities are all that section 2 used for its second-order expansion. Thus four fixed labels have the same leading divergence with $O(n^{-1/4})$ absolute remainder.

| Odd frequency $n$ | Four fixed labels divided by $n^{1/4}$ | 48-phase quadrature divided by $n^{1/4}$ |
| ---: | ---: | ---: |
| 625 | −1.9460775 | −1.9621409 |
| 83,521 | −1.9953079 | −1.9967152 |
| 17,850,625 | −1.9996788 | −1.9997752 |
| 4,362,470,401 | −1.9999795 | −1.9999856 |

This agreement is specific to the frequencies and phases. On multiples of four the same four labels all sit at $\cos\phi=1$. They stay at rest and their leading average becomes $-2b n^{1/2}$, of opposite sign to the continuum result for $a=1$.

**Resolution cost.** On the odd sequence a common spatial translation preserves the three identities. Independent position errors of magnitude at most $d_n$ can change the mean of $\cos\phi$ by order $n d_n$ for $n d_n\ll1$. For instance, displace only the label with phase $\pi/2$. The resulting error in the normalized reading can be of order $n^{5/4}d_n$. Thus $d_n=o(n^{-5/4})$ suffices and is necessary for convergence uniformly over independent bounded errors, since when this fails a displacement of a fixed small multiple of $n^{-5/4}$ is allowed along a subsequence. The four-marker result saves on the number of labels at a cost in relative positioning. A finite set of ideal point evaluations does not model the spatial response of a finite-size detector.

Run **python -B example.py** with the standard library. Realizing the measurement with gravitating matter, including its stress and spatial resolution, would require additional physics.
