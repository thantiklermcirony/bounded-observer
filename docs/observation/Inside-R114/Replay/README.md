[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R114/Replay/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# What five derivatives identify, and how the test can fail

[R114](../README.md) · [Field equations](../../Inside-R112/Equations/README.md) · [Material assumptions](../../Inside-R113/Material/README.md) · [Exact calculation](../../../../papers/observation-2026-12-24/Inside-R114/Replay/check.py) · [Transcript](../../../../papers/observation-2026-12-24/Inside-R114/Replay/results.txt)

**Verdict.** In the specified launch range, the first five proper-time derivatives of log volume determine the interaction even if the initial wave energy and wavelengths are hidden. Four derivatives admit an exact ambiguity between $\eta=0$ and $\eta=12$. Five suffice only with restrictions. Removing the bound on the initial expansion shift gives an exact counterexample with all three axes expanding, positive scalar velocity and positive spatial wave excitation. Even inside the range, no universal nonzero error tolerance works for all allowed spectra.

## Inputs and unknowns

Take $s=\log(V/6)$, $V=abc$, $\theta=\dot s=H_a+H_b+H_c$, $H_a=\dot a/a$ and likewise for $b,c$. Dots mean proper time. At launch assume

$$
(a,b,c)=(2,\sqrt3,\sqrt3),\quad
(H_a,H_b,H_c)=(H,h,h+\xi),\quad H=607/1920,\quad h=1/12 .
$$

Use $\kappa=3/2$, $C=1/5$, $q^2=1/96$, $F=e^{-\phi}$ with $F_0=1/3$, and $\dot Y=q/(VF)$. The unknown scalar velocity is $P=\dot\phi$. For the finite sine and cosine pairs with wave numbers $k_j$, all initial displacements $u_j$ vanish. The initial velocities $v_j$ are arbitrary subject to the constraint. Define

$$
K=\sum_j\dot u_j^2,\qquad W=b^{-2}\sum_j k_j^2u_j^2,\qquad
L=a^{-2},\qquad D=\eta LW .
$$

The material energy per coordinate volume, denoted by $u$ without a mode index, is

```math
u=\mu[1+\lambda B(f_1+f_2-2)],\qquad
f_i=(1-s/w_i)_+^2,
```

with $\mu=1/1000$, $B=1/4096$, $(w_1,w_2)=(1/20,23/200)$. Pressure is $-u_s/V$. The unknowns obey $0\le\lambda\le1$, $0\le\eta\le12$, $|\xi|\le1/20000$, $P_0>0$, $W''(0)>0$. The measurements here are exact derivatives at a known launch with a calibrated time standard. The retained clock totals from R113 do not directly supply them.

## Independent reconstruction

In the remainder quantities without time arguments are evaluated at launch unless taking derivatives. The spatial Einstein equations summed over the axes give

$$
S=\frac{\dot\theta+\theta^2}{\kappa}-\frac{3(u+u_s)}{2V}
 =A+(F+\eta E)W,\quad A=(C+Fq^2)L,\quad E=P^2L .
$$

**Orders one through three.** Read $\xi=\theta-H-2h$. Since $W=\dot W=0$, solve

$$
\lambda=\frac{1-4[(\dot\theta+\theta^2)/\kappa-A]/\mu}
{2B(w_1^{-1}+w_2^{-1})},\qquad
P=-\frac{\dot S+2HA}{Fq^2L}.
$$

Here $u(0)=\mu$ for every load. Only its pressure distinguishes the loads at this instant. The Hamiltonian constraint then fixes

$$
R=P^2+FK=247/9000+\tfrac43(H+h)\xi .
$$

Thus $K=(R-P^2)/F$. The six outputs $\xi,\lambda,P,K,W'',\eta$ obey this one constraint, leaving five independent numbers.

**Orders four and five.** Compute a reference with these same $\xi,\lambda,P,K$ and only $k=0$. Write $\delta$ for actual minus reference. Define

$$
U=\delta\ddot S,\qquad T=\delta S^{(3)}-3(P-\theta-2h)U .
$$

Only $s^{(1)},\ldots,s^{(5)}$ enter. The two equations are

```math
\binom{U}{T}=
\begin{pmatrix}
F & E\\
3\dot F & 3\dot E+Fq^2PL^2
\end{pmatrix}
\binom{W''}{\eta W''}.
```

To see the second row, the mode equation at launch gives $\ddot u_j=(P-\theta)v_j$. Hence $W''=2\sum k_j^2v_j^2/b^2$ and $W'''=3(P-\theta-2h)W''$. The reference and actual trajectories agree in $H_a$ through two derivatives and in $L$ through three. The scalar momentum equation is

$$
(1+D)(\dot P+\theta P)+P\dot D
=-\tfrac12F(\dot Y^2+K-q^2L-W).
$$

Its first derivative gives $\delta\ddot P=-\eta PLW''$ since $\dot K=2(P-\theta)K$ in both launches. Consequently $\delta F'''=\eta FPLW''$ and $\delta A'''=\eta Fq^2PL^2W''$. Dropping this last feedback term changes the inversion.

At launch $\dot P=-\theta P-FK/2$ because $\dot Y^2=q^2L$. The matrix determinant reduces to

$$
\Delta=FPL\left[6P(P-\theta-H)-3R+Fq^2L\right].
$$

In the stated shift interval, $`0.027<R<1/36`$, $`0<P\le\sqrt R<1/6`$, $\theta+H>0.79$ and $Fq^2L=1/1152$. Both terms $6P(P-\theta-H)$ and $-3R+Fq^2L$ are strictly negative. Invert the matrix and divide the second result by the positive first. This fixes $\eta$ and $W''$ without a spectral prior beyond the launch assumptions.

## Exact attempts to break the result

**Four derivatives.** Fix $\lambda=1/2$, $\xi=0$, $P=3/20$ and use modes $k=0,1$. In the first launch take $\eta=0$ and give the $k=1$ mode fraction $r$ of $K$. In the second take $\eta=12$ and give that mode fraction $rF/(F+12E)$. Put the rest into $k=0$. The first four derivatives match for every $`0<r\le1`$. The fifth difference, second minus first, is

$$
\delta_{21}s^{(5)}=\frac{12\kappa\Delta}{F+12E}\frac{2Kr}{3}.
$$

This follows by matching the first row and subtracting the second. The gap is about $-0.00184715$ at $r=1/2$ and scales exactly with $r$.

**Five derivatives outside the shift interval.** Use the same two fractions at $r=1/2$, but put

$$
P=1/10000,\qquad
\xi=-147500267/2877330000,\qquad
K=72416922181/172639800000000 .
$$

These numbers satisfy the Hamiltonian constraint and $\Delta=0$. Here $H_c\approx0.03207>0$ and $W''>0$ in each launch. The fifth difference vanishes exactly. The first difference is at order six. Thus expansion alone cannot replace the determinant condition. The numerical shift bound is sufficient and can be relaxed wherever $\Delta\ne0$.

**Other failures.** At $P=0$ the same comparison with $\xi=0$ first differs at order six. With only the zero mode $\eta$ disappears from the background equations at every time. Even in the regular range the five derivatives need not identify the spectrum. At $\eta=5$, $\xi=0$, $P=3/20$, $\lambda=1/2$, put fractions $(15,1)/16$ at $k=(1,3)$ or $(10,6)/16$ at $k=(0,2)$. The two spectra have equal second and fourth moments in $k$. Their first seven volume derivatives agree and their eighth derivatives differ.

## Precision and replay

The four-derivative example makes the fifth gap arbitrarily small at fixed interaction difference 12. This obstruction extends to a noisy record of the entire volume history on a fixed finite regular interval. Write each displacement as its initial velocity times a normalized mode with initial velocity one. The normalized equations remain defined at zero weight. For each fixed interaction the weighted sources change by $O(r)$ at fixed state. The right-hand side is locally Lipschitz through both gate cutoffs. On a compact regular interval around the zero-weight solution the usual integral inequality for continuous dependence bounds the volume change by $C_T r$. At zero weight only $k=0$ gravitates and both volume histories agree. The triangle inequality then gives an $O(r)$ gap between the two interacting histories. No fixed positive absolute precision separates every such pair. A lower bound on the useful wave content would remove this particular failure.

Run **python -B check.py** with the standard library. The generator evolves three scale ratios, three rates, $s,F,P$, and every normalized displacement and velocity as rational Taylor series, checking the Hamiltonian constraint at every right-hand-side order. It never uses the equation for $S$ to generate observations. A separate inverse receives only the log-volume derivatives. Thirty-six launches recover all six quantities exactly, and the script verifies the counterexamples by direct coefficient comparison. Decimal differences in the transcript are rounded for readability. This establishes conditional mathematical identifiability in a specified family of field laws. No physical derivative measurement is claimed.
