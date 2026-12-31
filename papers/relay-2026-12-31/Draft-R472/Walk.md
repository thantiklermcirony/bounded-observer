# A finite reversible step with a rest energy

**R472 · [Guide](README.md) · [Full simulation](walk.py) · [Spectra](walk.txt) · [Algebra](Motion.lean)**

[The sign experiment](Order.md) asks when a second observation can reveal hidden parity. Here take its four active exchanges, using the smallest spin dimension four. The probe is replaced with a transport register. We construct one complete dynamics, including the states outside the return channel. The step keeps no success flag and discards no trial.

## From a return to a generator

Choose $\chi=\Gamma_1\Gamma_2\Gamma_3\Gamma_4$, so $\chi$ reverses each generator. For any four register unitaries $T_j$, define
$$
 P_j^\pm=(I\pm\Gamma_j)/2,\quad
 D_j=P_j^+\otimes T_j+P_j^-\otimes T_j^\dagger,\quad
 D(a)=aI-\sum_jD_j .
$$
Suppress identity factors. Each $D_j$ is unitary and $\chi D_j\chi=D_j^\dagger$. The [R471](../Draft-R471/Choice.md) return is $A=-D(3)/7$. Its zero-command calibration at all $T_j=I$ is $I/7$. The signed difference from that reference gives
$$
 H=\chi(I-7A)/8=\chi D(4)/8 .
$$
The choice of a difference, the orientation and the rule for advancing time are additional inputs. The denominator is sharp for a contraction uniform over settings since all $T_j=-I$ gives norm eight before scaling.

For translational phases $q=(k_1,k_2,k_3,\mu)$ let $T_j=e^{iq_j}$, $\alpha_j=-i\chi\Gamma_j$, $x_j=1-\cos q_j$. The four $\alpha_j$ and $\chi$ anticommute in pairs and square to identity. Thus

```math
 8H=\chi\sum_j x_j+\sum_j\alpha_j\sin q_j,\qquad
 64H^2=r^2 I,\qquad r^2=2\sum_j x_j+2\sum_{i<j}x_i x_j .
```

The scalar follows by $\sin^2 q_j=2x_j-x_j^2$. The Wilson term $\chi\sum x_j$ comes from keeping the even part of the reference difference. Removing it creates zero modes at every corner. Compare [Wilson's mechanism reviewed by Creutz and Horváth](https://arxiv.org/pdf/hep-lat/9402013#page=6) and [the earlier repair in this project](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/records-2026-12-22/collection/The-Ninth-Tick/Repair.md).

### Why an internal exchange looks like mass

Let the fourth control advance a finite register at each spatial site, with eigenvalue $e^{i\mu}$. Keeping one eigenspace fixed makes its phase a rest parameter. In a scalar mode set $m=2|\sin(\mu/2)|$, $B=\sum_{j=1}^3 x_j$, $`r_s^2=2B+2\sum_{i<j\le3}x_i x_j`$. Then
$$
 \boxed{r^2=r_s^2+m^2(1+B).}
$$
The minimum is exactly at spatial rest. Three nonzero small spatial phases contribute through their squares. At small $|q|$ the generator has linear part $(\sum_{j\le3}\alpha_j k_j+\alpha_4\mu)/8$. Its square is $(|k|^2+\mu^2)I/64$. This gives the Dirac algebra, including a rest term anticommuting with the three motion terms. No independent mass matrix was chosen. The internal exchange, the separation of its role from the other three and the occupation of its modes still require explanation.

The same squared identity survives noncommuting spatial links when the internal phase is common. In the formula replace $B$ by $`\sum_{j\le3}(I-\mathrm{Re}\,T_j)`$ and $r_s^2 I$ by $64H_0^2$ with $T_4=I$. Write $8H=8H_0+\chi(1-\cos\mu)+\alpha_4\sin\mu$. Use $`\{8H_0,\chi\}=2B`$ and $`\{H_0,\alpha_4\}=0`$. This gives $64H^2=64H_0^2+m^2(I+B)$, an operator identity and a lower bound $m^2 I$. No joint spatial momentum basis is needed. A register commuting with the spatial links admits this calculation on each of its eigenspaces.

## Implementing one period

An isometry $V$ appends a route label with amplitudes $(2,1,1,1,1)/\sqrt8$. Write $P=VV^\dagger$ and
$$
 S=\mathrm{diag}(\chi,-\chi D_1,-\chi D_2,-\chi D_3,-\chi D_4),\qquad
 R=2P-I.
$$
Both $S,R$ are Hermitian involutions. The compression $V^\dagger S V=H$ uses the same four transports as the original apparatus. The extra reference contribution combines with the parked branch. With $x,\beta$ between zero and $\pi/2$ choose
$$
 U=e^{-i\theta_0}e^{-ixR}e^{i\beta S},\qquad
 \theta(h)=\arccos(\cos x\cos\beta+h\sin x\sin\beta),\quad
 \theta_0=\theta(0).
$$
This is unitary at every setting. Since $`e^{i\beta S}=\cos\beta\,I+i\sin\beta\, S`$, its range is at most one exchange. For spatial shifts this is a finite-range step with twenty components per internal register state. It uses an extra route register compared with a four-component Dirac walk.

For a unit eigenvector $w$ of $H$ with eigenvalue $h$ strictly between $-1$ and $1$, use the orthonormal pair $Vw,(SVw-hVw)/\sqrt{1-h^2}$. On this pair $R$ has diagonal $1,-1$, and $S$ has diagonal $h,-h$ with off-diagonal $\sqrt{1-h^2}$. The unshifted product has determinant one and trace $2\cos\theta(h)$. The two phases are $\pm\theta(h)-\theta_0$. Unused vectors have $R=-I$ and the two $S$ signs, giving phases $x\pm\beta-\theta_0$. This two-dimensional reduction belongs to the framework of [Low and Chuang's qubitization](https://arxiv.org/abs/1610.06546).

For register dimension $d$ there are $4d$ pairs and $6d$ unused copies of each sign at generic settings. Indeed $S$ has trace zero since $`\mathrm{Tr}\,\chi=\mathrm{Tr}\,\chi\Gamma_j=0`$. At $h=\pm1$ the pair construction loses a vector, but the same eigenvalue multiset formula holds by continuity. To justify the limit, the analytic function $\det(I-H^2)$ on the connected product of unitary groups is nonzero at the identity and hence its nonzero set is dense. In the free case $h=\pm r/8$ twice each.

## Why these two turn angles?

Impose an unshifted spectral arc of length at most $\pi$ centred at one over the whole control menu. It limits how far a phase difference can wrap in one tick. The extremal values $h=\pm1$ are reached, so the condition is $x+\beta\le\pi/2$. This is a design requirement. Free clocks in nature have not been shown to impose it.

For $a=\cos x\cos\beta$, $b=\sin x\sin\beta$, we have $0\le b\le a$ and $a+b\le1$. The response speed at zero is $b/\sqrt{1-a^2}$ in units of $h$, with the identity walk assigned speed zero. Since $3b^2\le 1-a^2$, speed is maximized at $a=b=1/2$ only. That requires $x=\beta=\pi/4$. This optimum is within the two-angle family. It does not optimize over arbitrary quantum walks.

Henceforth
$$
 U=e^{-i\pi/3}e^{-i\pi R/4}(I+iS)/\sqrt2,\qquad
 \theta(h)=\arccos((1+h)/2).
$$

## Which energies are actually present?

All eigenphases lie in $[-5\pi/6,\pi/6]$. At the specified tick, zero phase requires $h=0$, and no phase reaches $\pi$. For free transport this means the only zero is $q=0$ modulo full turns. For arbitrary links, $H\psi=0$ implies

```math
 0=\mathrm{Re}\langle\psi,D(4)\psi\rangle
 =\tfrac12\sum_j\|(I-D_j)\psi\|^2 .
```

Thus the exact zero modes are spin times the common fixed vectors of the $T_j$. Each controlled $D_j$ fixes precisely the tensor product with the $T_j$ fixed space. On a connected network of unitary links, transport of a chosen value from one base site is consistent precisely when every closed path fixes that value.

At fixed $\mu$ the nearest phase to zero over all spatial momenta has absolute value

```math
 g(\mu)=\arccos\!\left(\tfrac12-\tfrac{m}{16}\right)-\pi/3 .
```

Indeed the positive and negative low-branch phase departures from zero both grow with $r$, and concavity of $\theta$ makes the departure on the negative $h$ side smaller. Its maximum over $0\le r\le8$ is $\pi/6$, the distance to the nearest flat band. At rest $m\le2$, so the minimum is unique in spatial momentum and comes from a dispersing band. The two signs of the low energy are asymmetric at finite steps. For $m\ne0$ their absolute energies have different derivatives with respect to $|k|^2$ at rest,
$$
 \frac{1+m^2/2}{16m\sqrt{4-(1\pm m/8)^2}} .
$$
A rest reading and the sign of the branch thus predict a second measurable quantity. The measured phase $\phi$ gives $h=2\cos(\phi+\pi/3)-1$ on a dispersing band. The inferred $64 h^2$ obeys the boxed law.

**Failure under a different clock.** A second cone is centred at $-2\pi/3$ at $q=0$. Sampling only every third period folds it to zero, and the $-\pi/3$ flat band to $\pi$. Higher-energy crossings and flat bands remain. Our zero and zone-edge statements are about a particular anchored tick. They do not settle the stability of an interacting many-body vacuum. See the related [doubling analysis in Dirac quantum walks](https://arxiv.org/abs/2601.15885).

## Propagation without postselection

Let $S_0=S(0)$ and $U_0=U(0)$ in the free model. Write

```math
 b_0=(\sqrt2\,e^{7\pi i/12}-1)/i,\qquad
 E=(V+b_0 S_0V)/\sqrt{1+|b_0|^2}.
```

This fixed onsite encoder obeys $E^\dagger E=I$, $U_0E=E$ by the two-by-two block at $h=0$. Put $t=|q|$, $v=1/(8\sqrt3)$ and $`A_*=-iv\sum\alpha_j q_j`$. Then for all integer $N\ge0$,

```math
 \boxed{\|U(q)^N E-E\exp(NA_*)\|_{\rm op}\le
                \tfrac65 t+\tfrac58 N t^2 .}
```

Here are details of the bound. Write $D=U'(0)[q]$. Differentiating the two-by-two phases, or substituting the encoder, gives $`E^\dagger DE=A_*`$. For direct substitution, on moving rail $j$ the encoder is $(I-b_0\chi)/\sqrt{8(1+|b_0|^2)}$ and the derivative of $S$ is $\alpha_j q_j$. The left action of $e^{-i\pi R/4}$ in $E^\dagger D$ can be replaced using $E^\dagger U_0=E^\dagger$. In particular each moving rail of $E$ has squared operator norm $(1+1/\sqrt3)/8$, from the real part of $b_0$. These formulas give, with $a_0=\sqrt{1+1/\sqrt3}/4$,

```math
 \|DE\|\le a_0t,\quad
 \|(U-U_0-D)E\|\le a_0t^2/2,\quad
 \|U-U_0\|\le t/\sqrt2 .
```

For the second estimate apply the exponential remainder $q_j^2/2$ on each moving rail and use $\sum q_j^4\le t^4$.

On $Q=I-EE^\dagger$ the gap from one is $g_0=2\sin(\pi/12)$. Use a proof correction $`F=(I-U_0)^{-1}_{Q}QDE`$. Since $`A_*^\dagger A_*=v^2t^2I`$, orthogonality gives $`\|F\|\le ft`$ with $f=\sqrt{a_0^2-v^2}/g_0<0.6$. The first-order terms in $`U(E+F)-(E+F)e^{A_*}`$ cancel. The remainder is bounded by
$$
 [a_0/2+v^2/2+f(1/\sqrt2+v)]t^2 < 5t^2/8
$$
using $f<0.591$. Telescope for $N$ steps between unitaries and pay $`2\|F\|`$ at the endpoints. No momentum-dependent correction is used in the experiment. The same bound holds for packets by taking the supremum over their support.

As $q=p/N$, this proves convergence to the massive Dirac evolution with the fourth component of $p$ held as the scaled rest parameter. A shrinking nonzero clock angle requires a family of clocks, twists or increasing periods. It cannot be assumed for a fixed finite cyclic register. The [numerical example](walk.txt) uses the same encoding and all output components at each of seven time scales. [The clock analysis](Clock.md) explains which aspects of that internal motion can actually be read.
