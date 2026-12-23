# Which parts of a signed clock response are observable?

**R77 · Daniel John Murray · Bounded Observer programme**  
[Guide](../README.md) · [Signed response](../../R75/Orientation/README.md) · [Moving clock](../../R75/Geometry/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Gauge.lean) · [Compiler](Lean-log.txt)

A clock that records only its own positions cannot identify the common sign of the R75 phase coefficient by repeating experiments at different fixed classical settings. Even a coherent switch between **two** settings can fail. A third setting permits a directional test. In a six-state model the probability of going from setting 1 to setting 0 is 9.948%, against 5.062% from 0 to 1 in the same time. An alternative agrees with every two-setting restriction and predicts zero directional difference.

There is an important catch. The third setting can identify the phase of the *switch itself*. An additional comparison is needed to test whether it matches the phase of the clock. The constructions below distinguish the two. They are model predictions.

## 1. What counts as an observable difference?

Take a finite configuration graph, Hermitian $H$, and jointly complete classical labels. Preparations are diagonal in these labels and readout uses their probabilities. A unitary preserving each rank-one label is diagonal. Thus two generators are related by such a unitary if and only if their diagonal entries, support and moduli agree and the ratios of their directed matrix entries multiply to one on every closed walk. An overall shift of energy is also invisible. Necessity follows by cancellation. For sufficiency choose a root in each connected component, multiply the ratios along a path to each vertex and use the resulting unit phases as the diagonal unitary. Return by a reversed path to prove independence of the chosen path.

This characterizes **removal by rephasing**. More general probability equivalences are possible. A nontrivial loop by itself need not make a particular measurement sensitive. Coherences prepared or read against an independent reference, or unobserved degeneracies allowing more than scalar phases per label, change the question. For a nonzero block between accessible subspaces the phase criterion is still sufficient if the block ratio is scalar. Our finite countertests use explicit position probabilities.

## 2. A classical field of independent settings

In [R75](../../R75/Geometry/README.md), $Z_e=d_{i+1}-d_i=\pm1$ is the slope on edge $e=(i,i+1)$ and $A_e$ is the positive share of the generator. Each clock hop contributes half its generator on each incident edge. A conventional unsigned lapse multiplies $A_e$ by a positive weight $w_e$. It contains no proposed phase. To test the **signed** response, additionally assume the finite operation
$$
H(s)=\sum_e w_e R_e^\dagger A_e R_e,\qquad
R_e=\exp[(s_e+i\delta_e)Z_e/2],\qquad \delta_e=\lambda_e s_e .
$$
This is positive. At fixed $w_e=1$, the derivative with respect to $s_e$ at zero is $J_{Z_e}^{\lambda_e}(A_e)$ of R75. The finite operation is an extra choice. The derivative alone does not determine second and higher orders. The $\lambda_e$ are allowed to differ to test calibration.

Let a forward hop at site $i$ increase $d_i$ by two. The left sign flips from minus to plus and the right from plus to minus. Relative to the original full hop, the multiplier is
$$
K_i=\tfrac12(w_L e^{-i\delta_L}+w_R e^{i\delta_R}),\quad
4|K_i|^2=w_L^2+w_R^2+2w_Lw_R\cos(\delta_L+\delta_R).
$$
For $w_L=w_R=1$ it is $e^{-i(\delta_L-\delta_R)/2}\cos[(\delta_L+\delta_R)/2]$. **The sum and difference play different roles.** The reverse hop has conjugate multiplier. An idle hop with fixed opposite signs $a,-a$ gets the positive real factor $(w_L e^{a s_L}+w_R e^{-a s_R})/2$. Diagonal energies change by real weights only. These formulae apply also to the two idle flag changes and the middle active hop of the [R76 relay](../../R76/Relay/README.md).

For any fields and fixed weights the phase of every $K_i$ is removable simultaneously. Write
$$
U(x)=\exp\left(\frac i2\sum_i d_i(x)\arg K_i\right).
$$
Choose any argument at a zero. The generator with $K_i$ replaced by $|K_i|$ is carried to the original by conjugation with $U$. An active step contributes exactly the required argument. An idle step contributes none. This includes negative cosines, arbitrary net phase around the spatial ring and complex phases already present in the unperturbed gates. The ring of sites is different from the graph of clock configurations. No wraparound of a physical height is allowed here.

For a given setting two phase fields are therefore rephasing-equivalent precisely when the displayed moduli agree at every enabled active site, assuming the other terms are unchanged. A difference in modulus can already appear as a different coefficient of $t^2$ in the probability of a transition between the two prepared labels. At weak fields the entire phase-dependent part of the first variation is a commutator with a diagonal operator. No fixed-setting position probability changes to first order *from that part*.

Suppose each marked transition can be prepared and resolved and all $s_e$ can be varied independently near zero. The quadratic data yield $(\lambda_L s_L+\lambda_R s_R)^2$ by expansion of the cosine. The two squares and their mixed product follow from three directions. Hence the gains on a connected chain of nonzero gains linked by enabled active sites are determined up to one common sign. A zero gain separates chains. An edge on no active pair is untested. This classification concerns an entire family of **separate static trials** of this particular finite deformation. For example two opposite equal settings suppress the weight change at equal gains, while equal settings suppress the phase and retain the weight change.

### Accounting convention

An external lapse changes how a generator is interrogated. The perturbed summands need not themselves satisfy the original zero signed period. In particular, requiring the two independently deformed shares still to be equal on an active hop with equal bare weights enforces $e^{-i\delta_L}=e^{i\delta_R}$. For independent settings in a neighborhood that would exclude nonzero gains on that pair. We do not assume such variations are solutions of the unforced web. For the isolated examples below the resulting positive local generator can instead be assigned equally to two opposite slots. This restores the equal-share loop law since $J_{-Z}=-J_Z$. It is an explicit reassignment. The independent perturbations still need a physical implementation.

## 3. Externally switching the setting

Take equal weights and a smooth interval with no zeros of $K_i$. If $H=U H_{\rm reduced} U^\dagger$ with $U=e^{i\theta(x,t)}$ as above, the generator in the rotating frame is
$$
H_{\rm reduced}+\partial_t\theta(x,t).
$$
The extra diagonal term follows from $-iU^\dagger\dot U$. Thus removal at each instant suffices for the entire history with unchanged diagonal energies only when the time derivative is constant across each connected component with fixed support. An independently added compensating diagonal potential can restore equivalence. At an abrupt switch the rotating-frame state jumps by $U_{\rm after}^\dagger U_{\rm before}$. These statements assume a common fixed reference across settings.

Here is a two-pulse test with position readout only. Use one isolated active pair $A,B$ and two equal shares of the generator $2C I+gX$, with $2C>g>0$. The left direction in the ordered basis is $(-1,+1)$, the right its negative. Apply settings $(s,-s)$ and a common gain $\lambda$. After subtracting a scalar the generator is

```math
H_s=\begin{pmatrix}-d&a+ib\\a-ib&d\end{pmatrix},\qquad
d=2C\sinh s,\quad a-ib=g e^{-i\lambda s}.
```

Start at $A$. One pulse is $H_0$ for $\pi/(4g)$. The other is $H_s$ for $t$. Put $\Omega^2=a^2+b^2+d^2$, $c=\cos(\Omega t)$ and $u=\sin(\Omega t)/\Omega$. Since $H_s^2=\Omega^2 I$, multiplying the two propagators gives
$$
P_{0,s}(B)=\tfrac12[(u(b+d))^2+(c+ua)^2],\qquad
P_{s,0}(B)=\tfrac12[(u(b-d))^2+(c+ua)^2].
$$
Their difference is $2dbu^2$. At $d=g$ and $\Omega t=\pi/2$, this reads $\sin(\lambda s)$ directly. With $C=g=1$ choose $s=\mathrm{arsinh}(1/2)$, which gives **0.731426859 and 0.268573141** for gain one. The two exchange at gain minus one. A symmetric rule gives one half each.

The pulse-order difference also works at weak strength. Take the second duration $\pi/(2g)$ and keep only $d'(0)=2C$, $b'(0)=g\lambda$, $a(0)=g$, $d(0)=b(0)=0$. The difference divided by $s^2$ tends to $4C\lambda/g$. This limit does not need the full finite exponential prescription. It assumes no unknown impulse when switching and access to both schedules. It would be incorrect to read it as an autonomous internal measurement.

## 4. Make the switch part of the system

Give the pair a control with basis $j$, initial bare generator
$$
2CI+gX_{\rm pair}+rT_{\rm control}
$$
and equal shares on the two slots. $T$ is the adjacency matrix of a real, undirected control graph. Choose $2C$ large enough for positivity. In each $R_e$ replace the scalar setting by a diagonal control operator, retaining the controller hops in the price that is conjugated. This is a hypothesis for **noncommuting controls**. The external pulse experiment does not uniquely specify this extension.

Let the settings at $j$ be $(u_j+d_j,u_j-d_j)$ and use a common gain $\lambda$. Write $\sigma=-1,+1$ for $A,B$. The pair hop at $j$ has factor $e^{-i\lambda d_j}\cos(\lambda u_j)$. A control hop from $k$ to $j$ at fixed $\sigma$ has factor

```math
e^{\sigma(d_j+d_k)/2-i\lambda\sigma(d_j-d_k)/2}
\cosh\!\left(\frac{u_j+u_k-i\lambda(u_j-u_k)}{2}\right).
```

This follows by adding the two transformed halves. The same hyperbolic cosine occurs on both levels. The phase $-\lambda\sigma d_j/2$ on each vertex removes the first exponential's phase and also the pair hop's exponential. What remains is a real clock and a single set of complex controller edges copied on each level. Every controller tree admits a rephasing making these edges real. The pair cosines need not be positive. Reversing $\lambda$ preserves their signed values. In particular **one or two control states cannot discriminate the two signs** in this autonomous model, at any observation time, with diagonal input and output. This cancellation would be missed by pricing the pair and leaving the controller undressed.

### A triangle discriminates the signs

Use three control states in a triangle with $d_j=0$ and $u_j=jh$, $j=0,1,2$. The controller hop in the last formula is $w_{jk}$ times $r$. Its loop product is $\Lambda=r^3w_{10}w_{21}w_{02}$. The hyperbolic product identity gives

```math
\mathrm{Im}\,\Lambda=\tfrac{r^3}{2}\sinh h\,\sin(\lambda h)
                 [\cosh h-\cos(\lambda h)] .
```

For example the three complex arguments of the coshes are $(1-i\lambda)h/2,(3-i\lambda)h/2,(1+i\lambda)h$. Expand the product as the sum of four coshes divided by four. The imaginary part is $r^3[\sinh(2h)\sin(\lambda h)-\sinh h\sin(2\lambda h)]/4$.

The pair $X$ commutes with this generator. Its two sectors give $3\times3$ matrices $H_\pm$ with the specified controller edges and diagonals $2C\cosh(jh)\pm g\cos(\lambda jh)$. Start the pair at $A$ and read only the controller. The measured probabilities average the two sectors equally. In one sector let the ordered eigenvalue gaps be $x,y>0$. Then

```math
D(t)=P(1\to0)-P(0\to1)
=16\mathrm{Im}\,\Lambda
  \prod_{z\in\{x,y,x+y\}_{\rm list}}\frac{\sin(zt/2)}{z}.
```

The product contains three factors including multiplicity. For a proof write the propagator as $c_0 I+c_1 H+c_2 H^2$ by interpolation at the eigenvalues $\mu_j$. Let $b_j=1/\prod_{k\ne j}(\mu_j-\mu_k)$. Then $c_2=\sum_j b_j e^{-it\mu_j}$ and $`c_1=\sum_j(\mu_j-\mathrm{tr}\,H)b_j e^{-it\mu_j}`$. Subtracting the two squared amplitudes gives $`-4\mathrm{Im}(\bar c_1 c_2)\mathrm{Im}\,\Lambda`$. The first imaginary part is $[\sin((x+y)t)-\sin(xt)-\sin(yt)]/[xy(x+y)]$. Factoring the sines proves the claim. Degenerate cases follow by continuity.

Take $2C=1.6,g=0.3,r=1,h=1,t=1/2$. The bare minimum eigenvalue is 0.3. Both deformed sectors are positive by congruence and summation. Each spectral width is at most its trace, bounded by $1.6(1+\cosh 1+\cosh 2)+0.9<4\pi$. Thus all sine factors have positive limiting or actual ratios. **For $|\lambda|<\pi$ the sign of $D$ is the sign of $\lambda$.** At gain one the [interval check](results.txt) gives

```math
0.09947<P(1\to0)<0.09949,\quad
0.05061<P(0\to1)<0.05063,\quad
0.04886<D<0.04887 .
```

These are unconditional controller transitions. Moreover $|w_{10}|^2=(\cosh h+\cos(\lambda h))/2$. The coefficient of the short-time $0\to1$ probability is $r^2|w_{10}|^2$. With calibrated $r,h$ this gives the magnitude on the same open range. Positive-time direction and setting labels must be fixed.

**An exact rival on every smaller test.** Replace the three controller-edge entries by their moduli. Every two-setting restriction is related to its old version by rephasing, so all their position probabilities agree. This rival remains positive. In each sector the order-one and order-two principal minors are unchanged, and the determinant increases by $`2(|\Lambda|-\mathrm{Re}\,\Lambda)`$. The full matrix is real symmetric and gives $D=0$. This shows that all two-setting position tests can agree while a specific three-setting test separates the candidates.

## 5. A check that the clock shares the sign

The triangle would retain its asymmetry even at $g=0$. It is sensitive to the **controller's** phase rule. The next comparison can test whether an active hop carries the same gain. Use the binary control again, with $u_0=u_1=0$, $d_0=0,d_1=s$. Give the control transitions their calibrated gain $\eta$ and the active transition an independent gain $\lambda$. This is a rival prescription specified directly in matrix entries. In the order $A0,B0,A1,B1$ the diagonal is $2C(1,1,e^{-s},e^s)$. The two paths from $A0$ to $B1$ have hop products
$$
a=gr e^{s/2-i\eta s/2},\qquad
b=gr e^{-s/2+i\eta s/2-i\lambda s}.
$$
The diagonal congruence with entries $1,1,e^{-s/2},e^{s/2}$ reduces the positivity question to an undressed square with diagonal $2C$ and absolute off-diagonal row sum $g+r$. Thus $2C>g+r$ suffices for positive $g,r$ at every pair of gains.

Write $P_\to$ for the forward probability and $P_\leftarrow$ for its reverse. Let $\alpha=(\eta-\lambda)s$. Then
$$
\lim_{t\downarrow0}\frac{4P_\to}{t^4}
=g^2r^2[2\cosh s+2\cos\alpha],\qquad
\lim_{t\downarrow0}\frac{3(P_\to-P_\leftarrow)}{t^5}
=2C(e^{-s}-1)g^2r^2\sin\alpha .
$$
Indeed the second-order matrix entry of $H^2$ is $a+b$. The entry of $H^3$ weights each path by the diagonal energies on its three vertices. The two common endpoint energies drop out of the imaginary cross term. This gives the signed fifth-order difference by expanding $e^{-itH}$ through its cubic term. For $s\ne0$, the two limits recover $\alpha$ modulo $2\pi$. Small enough settings or a continuity condition can remove that alias. Equal gains close the loop, while independent gains can open it. Inverting very small third-, fourth- or fifth-order signals requires precision not demonstrated here.

### A finite alternative to measuring derivatives

For three specific alternatives, a single forward setting suffices. After fixing $\eta=1$ take $s=3/4$, $t=3/2$, $2C=1.6$, $r=1$, $g=0.3$. Read the probability of reaching $B1$ from $A0$.

| Active gain $\lambda$ | Forward | Reverse |
|---:|---:|---:|
| −1 | 0.039676 | 0.083072 |
| 0 | 0.069241 | 0.099011 |
| +1 | 0.093440 | 0.093440 |

The [interval calculation](results.txt) checks the forward gaps. The candidates remain separated for total absolute errors below 0.01 per forward probability. For example, suppose the generator error in operator norm is at most 0.002, the timing error at most 0.0002 and all preparation, sampling and readout errors combined at most 0.005 in probability. The nominal positive generator has trace below 8. Compare evolutions first at the nominal time, then shift the perturbed duration. Integrating the unitary difference bounds the state-vector error by $1.5(0.002)+8.002(0.0002)<0.00461$. For unit vectors the probability difference of a projection is bounded by that norm via the pure-state trace distance. The total is below 0.00961. This example assumes such precision. A continuous gain outside the three candidates needs additional settings.

This distinction survives a change in how the law is described. Any apparatus which produces these same entry phases gives the same tests, whatever its microscopic origin. Establishing a relation to a gravitational scale requires a separate calibration tying the physical variation to that scale. The finite probes here require selected launch states and gains. We have not embedded the whole actuator in the original 64-site autonomous schedule or established preparation and measurement costs in nature.

## Reproduction

[Lean](Gauge.lean) checks the path criterion for a group, the local phase and sign algebra, order-of-pulse formula, loop and spectral identities, square interference coefficients and positivity steps. The mapping to the graph, time-dependent frame change, interpolation and the physical implementation also use written proofs. [Python](check.py) assembles the full signed deformations, evolves the small systems, compares each restriction with its competitor and uses 200-bit interval arithmetic for the finite triangle prediction. The [transcript](results.txt) contains synthetic calculations only.
