# How many clock settings when the wavelengths are unknown?

**Daniel John Murray · Bounded Observer · R178 · Mathematical research in progress**  
[Guide](README.md) · [Calibrated scan](OneScan.md) · [Finite plateau test](Short.md) · [Exact comparisons](blind.py) · [Output](blind.txt)

The same pulse can excite a slow field in a short room or a faster field in a longer one. A single scan can confuse the two even with exact work measurements at **every** duration. There are two ways out. Move the clock setting by an amount chosen after seeing the first spectrum, or compare three settings chosen in advance.

| Information available | Sufficient settings in the ideal weak-work experiment |
|---|---|
| Known common list of modes | One, by the moment test in [OneScan](OneScan.md) |
| Unknown common list | Any two different settings detect a spread of speeds |
| Arbitrary fixed lists, complete exact frequency information from each curve | Two, if the second can be chosen after the first |
| Arbitrary fixed lists, settings fixed in advance | Three always suffice to distinguish one speed from several. Any two can fail |
| Arbitrary fixed lists, separate unknown gain and duration scale on each scan | Three, using only the shape of each curve in §6 |

A setting is a value of the **squared** clock rate. A scan here is a whole response curve at that setting. These counts concern exact curves or their specified integrals. The [finite plateau experiment](Short.md) instead uses a common work calibration and an upper frequency bound to control finite-time errors.

## 1. What the work curve actually measures

Use the finite oscillator model and the work-meter correction of [OneScan §§1–2](OneScan.md). Index individual active real modes by $i$, with $k_i>0$ and coupling $b_i>0$. Both are fixed across settings. A field may have many different $k_i$ with the same $b_i$. Zero couplings are undetectable by this protocol. Assume a positive signal. Define

```math
 u_i(h)=\frac{k_i^2}{1+b_i h},\qquad
 c_i(h)=\frac{b_i}{1+b_i h},\qquad
 \mu_h=\sum_i c_i(h)^2\,\delta_{u_i(h)}.
```

Here $u_i$ is frequency **squared**. Modes at the same $u$ give a single atom with the sum of their weights. For the smooth pulse $p(t)^2=h+\epsilon f(t/L)$ with $f(x)=\sin^4(\pi x)$ on $[0,1]$ and zero outside, the coefficient of $\epsilon^2$ in the corrected mean work is

```math
 W_h(L)=\frac{\hbar L^2}{4}\int u^{3/2}|F(2\sqrt u L)|^2\,d\mu_h(u),
 \qquad F(z)=\int_0^1 f(x)e^{-izx}\,dx.
 \tag{1}
```

Two finite models have exactly the same curve if and only if their measures agree. Sufficiency follows immediately. For necessity, write the modulus squared as the double integral of $f(x)f(y)\cos(2\sqrt u L(x-y))$. Every even Taylor coefficient of $W_h(L)/L^2$ is a known nonzero factor times $\int u^{j+3/2}d\mu_h(u)$, $j=0,1,\ldots$, since $`\int\int f(x)f(y)(x-y)^{2j}\,dx\,dy>0`$. On the finite union of the supports these moments determine the weights by polynomial interpolation. Exact agreement on any open interval suffices by real analyticity. Reconstruction from noisy Taylor coefficients can be very unstable.

We will also use the integrals **without** normalization by the spatial list. For $0\le j\le8$ let $`C_j=\int_0^\infty z^j|F(z)|^2\,dz`$ and define

```math
 Q_j(h)=\frac{2^{j+3}}{\hbar C_j}\int_0^\infty L^{j-2} W_h(L)\,dL
       =\sum_i c_i(h)^2 u_i(h)^{(2-j)/2}.
 \tag{2}
```

The substitution is $z=2\sqrt u L$. These integrals exist because $F(z)=O(|z|^{-5})$ at infinity by integration by parts on the pulse. Across a single scan a constant work gain $g$ and recording durations as $\alpha L$ change $Q_j$ by $g\alpha^{j-1}$.

## 2. Exact imitation at one setting

At $h=1$ take the example from [OneScan §7](OneScan.md), $b=1,3$ each with $k=1,2$. A **single speed** reproduces its full curve. Use $`b_*=1/3`$ with the following real modes.

| Wave numbers | Multiplicity of each |
|---|---:|
| $\sqrt{2/3}$ and $2\sqrt{2/3}$ | 4 |
| $1/\sqrt3$ and $2/\sqrt3$ | 9 |

Each alternative mode contributes weight $1/16$. Both models give exactly

```math
 (u,\mu_1\{u\})=(1/4,9/16),\ (1/2,1/4),\ (1,9/16),\ (2,1/4).
```

Thus four modes and twenty-six modes agree for all $L$. This construction uses the freedom to change the spatial list. It makes no claim that both lists occur in one fixed material cavity. The equality is for the entire **weak coefficient**, with no assertion of identical nonlinear response, finite-amplitude echo or scattering data.

In fact, with arbitrary positive wave numbers, one common speed can imitate a finite measure exactly at a single setting if and only if the positive atom weights have rational ratios. Necessity follows from integer multiplicities times one weight. Conversely write the weights as integer multiples of $`c_*^2`$, reducing that unit by another integer factor until $`0<c_*<1/h`$. Choose $`b_*=c_* /(1-hc_*)`$ and $`k^2=u(1+b_*h)`$ for each atom. Exact rationality has no stable finite-precision test.

## 3. Two settings if a common spatial list exists

Put $R=Q_3^2/(Q_0Q_6)$. If the list is common to all fields, define $K_j=\sum_\ell k_\ell^j$ and $m_j=\sum_b b^2 v_b^j$ with one entry per field and $v_b=(1+bh)^{-1/2}$. Then

$$
 R=\frac{K_{-1}^2}{K_2 K_{-4}}\frac{m_3^2}{m_0 m_6},\qquad
 \frac{d}{dh}\log R=\frac{3}{h}
        \left(\frac{m_5}{m_3}-\frac{m_8}{m_6}\right).
$$

Indeed $m_j'=j(m_{j+2}-m_j)/(2h)$. The derivative is negative for distinct active speeds, and zero for a common speed. To see the strict sign, weight by $b^2 v_b^3$ and observe that $v_b^2$ and $v_b^3$ have strictly positive covariance when the values differ. Expand the covariance as a sum of products of pairwise differences.

For the original example $R$ decreases from $0.3485689119$ at $h=1$ to $0.3080499700$ at $h=2$. Its one-speed copy stays at $0.3485689119$. The comparison cancels constant gain and duration scale independently at each setting. Even with different mode lists a **change** in $R$ excludes a single speed. The converse requires the common-list assumption.

## 4. Why any two preassigned settings can fail

Now allow different fixed lists for different fields. For $h=1,2$ take the following two finite models.

| Model | $b$ | $k^2$ | Real multiplicity |
|---|---:|---:|---:|
| Two speeds | $1/23$ | $24/23$ | 900 |
| Two speeds | $1$ | $12/5$ | 9 |
| One speed | $1/3$ | $4/3$ | 25 |
| One speed | $1/3$ | $8/5$ | 36 |

At $h=1$ both have atoms $(1,25/16),(6/5,9/4)$. At $h=2$ both have $(4/5,1),(24/25,36/25)$. In the two-speed model the two frequencies exchanged their order. The meter sees a sum, with no label telling which atom moved where.

**Construction for any prescribed $`0<h_1<h_2`$.** Put $\Delta=h_2-h_1$. A mode moving by a squared-frequency ratio $r=u(h_2)/u(h_1)$ changes its weight by $r^2$ and has

```math
 \frac{h_1}{h_2}<r<1,\qquad
 b=\frac{1-r}{r h_2-h_1},\qquad c(h_1)=\frac{1-r}{r\Delta}.
 \tag{3}
```

Choose rational $r,z$ with $`h_1/h_2<r/z<r<zr<1`$. Start with two atoms at $u=1,z$ with weights $W,Wz^2$. In the one-speed model move both by ratio $r$. In the two-speed model move the first by $zr$ and the second by $r/z$. Both finish with atoms $(r,Wr^2)$ and $(zr,Wz^2r^2)$.

Each input multiplicity is the chosen atom weight divided by the corresponding $c(h_1)^2$. Since $r,z$ are rational, take $W$ to be a sufficiently divisible integer times $\Delta^{-2}$ to make all four multiplicities positive integers. Set each $k^2=u(h_1)(1+b h_1)$. The mode lists are fixed and the equality is exact at both settings. This argument requires no rationality of the prescribed settings. It allows arbitrarily large finite multiplicities and arbitrarily close initial frequencies.

## 5. Two settings suffice if the first determines the second

The preceding failure is avoidable without knowing any spatial wave number. Resolve the distinct squared frequencies $`u_1<\cdots<u_m`$ of the first curve. For the next setting choose

```math
 1<\frac{h_2}{h_1}<\min_{j<m}\frac{u_{j+1}}{u_j},
 \tag{4}
```

with no upper restriction when $m=1$. By (3) every component of the atom at $u_j$ must move into the interval $((h_1/h_2)u_j,u_j)$. These intervals are disjoint. Hence **every second-scan atom has a unique parent**. A first-scan atom containing several speeds can split. Different parents cannot merge or exchange order.

For each descendant $v$ of $u$ put $r=v/u$. Equation (3) gives $b$ and then $k^2=u(1+b h_1)$. With absolute work calibration its multiplicity is the weight at $v$ divided by $c(h_2)^2$. The first weight must equal the sum of descendant weights divided individually by their $r^2$. This recovers the active **pairs** $(b,k^2)$ with multiplicities, even from collisions on the first scan. It does not tell how modes at one coupling should be grouped into fields. That requires more spatial information.

Matching in physical units needs a common duration scale across scans, and recovering numerical values requires the appropriate calibrations. For the binary one-speed question even an unknown constant dilation on each scan is harmless. The first frequency ratios in (4) are invariant. An increase in the number of distinct atoms proves a split. Otherwise match by sorted order and test whether all ratios are equal, a comparison unaffected by a common multiplier on those ratios.

The gain in information costs exact resolution of the full first support. A missing weak neighbor can invalidate (4), and an extremely close second setting can make the shift unresolvable. The theorem does not supply a finite-noise certificate that every first-scan atom was seen.

## 6. Three fixed settings without identifying any frequency

**One integral per setting with stable relative calibration.** Equation (2) at $j=2$ eliminates every wave number individually. Write $x_i=1/b_i$ and $S_j=\sum_i(h+x_i)^{-j}$. Then

$$
 Q_2=S_2,\qquad
 \frac{d^2}{dh^2}Q_2^{-1/2}
 =\frac{3(S_3^2-S_2S_4)}{S_2^{5/2}}\le0.
 \tag{5}
$$

Cauchy–Schwarz is strict for distinct positive couplings. The same proof works for fixed positive weights in all $S_j$. At any three ordered settings the middle transformed reading lies strictly above its linear interpolation from the two outer ones for several speeds. For one speed the three values are collinear. The example in §4 gives $Q_2=61/16,61/25$ in both models, then $5121/2704$ for the two speeds and $61/36$ for one at $h=3$.

A common unknown gain or unit of duration does not affect collinearity. If duration units are stable but gain changes by scan, use $Q_2/Q_6$ in place of $Q_2$ because $Q_6=\sum_i b_i^2/k_i^4$ is independent of $h$. The [finite plateau calculation](Short.md) reaches an inverse-square-root test by a different measurement with a finite-time error bound.

**Three integrals per setting when both gain and duration scale can change.** Form

```math
 T(h)=\frac{Q_4 Q_8}{Q_6^2}
 =\frac{25}{34}\,
   \frac{\left(\int L^2 W_h\,dL\right)\left(\int L^6 W_h\,dL\right)}
        {\left(\int L^4 W_h\,dL\right)^2}.
 \tag{6}
```

The second expression uses $C_4=4\pi^5$, $C_6=40\pi^7$ and $C_8=544\pi^9$, obtained by Parseval from the second, third and fourth derivatives of the pulse. Its first three derivatives and its value vanish at both endpoints. In particular the fourth weak derivative is still square-integrable. Both nuisance scales cancel within each setting.

To see why this works, use the fixed positive weights $a_i=b_i^2/k_i^4$ normalized to sum one, denoting their mean by angle brackets. Put $z_i=1/u_i=A_i+h B_i$ with $A_i=1/k_i^2$ and $B_i=b_i/k_i^2$. Then $T=\langle z\rangle\langle1/z\rangle$. Set

$$
 \lambda=\frac{h\langle B\rangle}{\langle A\rangle+h\langle B\rangle},\qquad
 T=\left\langle\left(
 (1-\lambda)\frac{A_i}{\langle A\rangle}
     +\lambda\frac{B_i}{\langle B\rangle}
 \right)^{-1}\right\rangle .
$$

The parameter $\lambda$ increases strictly with $h$. The reciprocal of a positive affine function is strictly convex unless constant. Thus $T$ is strictly convex **in $\lambda$** unless $B_i/A_i$ is the same for every active component, precisely the one-speed case. A strictly convex function cannot have the same value at three ordered points. Hence **equality of the three shapes is equivalent to one speed**. This uses only distinct ordered settings and no knowledge of $\lambda$. It does not assert convexity in $h$.

For §4, the one-speed shape is always $121/120$. The two-speed shape is $121/120$ at both $h=1,2$ and $1089/1040$ at $h=3$. Their ratio across the first and third scans is $27/26$. If each of the three positive integrals in (6) is bounded between $1-e$ and $1+e$ times its nominal reading, the shape is bounded by the nominal shape times $(1+e)^2/(1-e)^2$ and its reciprocal factor. For readings centered on the two-speed example the first and third intervals are disjoint even at $e=0.004$, since $(251/249)^4<27/26$. This is a requirement on the integrated data, including their unmeasured tails.

The late-weighted integral in (6) is especially sensitive to missing slow modes. The $j=8$ high-argument tail from the pulse envelope falls only as the inverse upper limit. No common finite duration window suffices uniformly over arbitrarily small positive $k_i$.

## 7. What can transfer to other measurements?

The exponent of the transformation matters. Dropping the spatial normalization from the coincident-rate limit of [Pulse §3](Pulse.md) gives $Q_0=\sum_i(k_i^2/b_i)(h+x_i)^{-3}$. Its **inverse cube root** is the concave observable. With a fixed plateau and varying reference rate that paper instead has a first power in the denominator. In general for $Y_j=\sum_i w_i(h+x_i)^{-j}$ with fixed positive weights,

$$
 (Y_j^{-1/j})''=(j+1)Y_j^{-2-1/j}(Y_{j+1}^2-Y_jY_{j+2}).
$$

Thus the reciprocal is appropriate for the fixed-plateau first-power response. The exponents differ even when the underlying couplings are the same.

No result here rules out changing spectral access, mode-dependent gains that vary with the clock setting, background-dependent couplings, unknown initial excitation, losses in the controller or extra interactions. These failures can imitate a speed spread. A nonconstant shape outside experimental errors rejects one common speed under the stated controls. Agreement within errors cannot establish exact equality or detect a field that never couples.

**Replay.** Run `python blind.py` with standard Python 3 and assertions enabled. The [transcript](blind.txt) checks both exact spectral imitations, six additional prescribed pairs, the adaptive inversion including an initially merged atom, the curvature signs and the gain-independent shapes. The ratios in §3 use decimal square roots. The atom equalities and rational shape comparisons are exact. These checks concern the mathematical model and contain no experimental data.
