[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R115/Twins/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A second preparation removes a shared unknown elastic law

[R115](../README.md) · [One-path ambiguity](../Elastic/README.md) · [Scalar equations](../../Inside-R114/Replay/README.md) · [Exact computation](../../../../papers/observation-2026-12-24/Inside-R115/Twins/check.py) · [Transcript](../../../../papers/observation-2026-12-24/Inside-R115/Twins/results.txt)

**Change the wavelengths, keep the launch energy fixed, measure the three axes again.** Even a material with an unknown, direction-dependent stored energy cannot generally hide the change in the gravitational response. The same material must act on both histories.

| Initial scalar velocity | Additional information | First sufficient derivative order of the log stretches for $\eta$ |
|---|---|---|
| Known $P>0$ | The weighted spectral moment changes | 4 |
| Unknown $P>0$ | Same condition, common unknown initial wave energy | 5 |
| Known $P=0$ | Same condition, known initial wave energy, nonzero pivot below | 7 |

The orders are sharp for unrestricted smooth stored energies with unknown spectra. In the stopped case a known second spectral moment change can lower the order to six. These results concern ideal proper-time records.

## Two launches

Write $x_i=\log(a_i/a_i(0))$ for $i=a,b,c$, $H_i=\dot x_i$, $\theta=\sum_i H_i$ and $V=6\exp(\sum_i x_i)$. Dots are proper-time derivatives. Use the R114 normalization

```math
 (a,b,c)_0=(2,\sqrt3,\sqrt3),\quad (H_a,H_b,H_c)_0=(607/1920,1/12,1/12+\xi),\quad |\xi|\le1/20000,
```

$$
 \kappa=3/2,\quad C=1/5,\quad q^2=1/96,\quad L=a^{-2},\quad B=b^{-2},\quad
 F=e^{-\phi},\quad F_0=1/3,\quad P=\dot\phi,\quad \dot Y=q/(VF).
$$

With finitely many wave pairs of zero initial displacement and initial velocity $v_k$, put

$$
 K=\sum_k\dot u_k^2,\quad W=B\sum_k k^2u_k^2,\quad
 M_j=\sum_k k^{2j}v_k^2,\quad m=(1+\eta LW)P .
$$

The field equations used here are

$$
 \ddot u_k=(P-\theta)\dot u_k-(1-\eta LP^2/F)B k^2 u_k,\qquad
 \dot m=-\theta m-\tfrac12 F(\dot Y^2+K-W-q^2L).
$$

On the diagonal the shared material has energy $U(x)$ per coordinate cell, density $U/V$, pressures $-U_i/V$ with $U_i=\partial_iU$. It may include common passive reader stresses. It must have the same orientation and strain reference, with no extra dependence on fields, strain rates or unrecorded memory. The Einstein equations give

$$
 R_i=\frac{\dot H_i+\theta H_i}{\kappa}=S_i+N_i,\quad
 S=((C+Fq^2)L,FW,\eta LP^2W),\quad
 N_i=\frac{U+\sum_j U_j-2U_i}{2V}.
$$

Hold the launch geometry, scalar data, $K_0=M_0$, $\eta$ and $U$ fixed between runs. Change the spectrum so $\delta M_1\ne0$, with $\delta$ denoting second minus first. All undated coefficients below are at launch. If $U(0)=\mu=1/1000$ is calibrated, the constraint gives

$$
 P^2+FK=247/9000+4(H_a+H_b)\xi/3 .
$$

The positive-velocity decoder does not need this calibration.

## What cancels through order five

Since $W=\dot W=0$, all three $x_i$ agree through third order. Thus $N$ cancels through its third derivative. Put $X=\delta\ddot W=2B\delta M_1$ and $Z=Fq^2 L$. The mode equation gives $\delta W^{(3)}=3(P-\theta-2H_b)X$. Differentiating the momentum equation gives $\delta\ddot P=-\eta LPX$, since $\dot K=2(P-\theta)K$ agrees initially. Hence $\delta F^{(3)}=\eta FLPX$. In particular,

$$
 \delta x^{(4)}=\kappa X(0,F,\eta LP^2).
$$

Write $b_j=\delta R_b^{(j)}$, and likewise for $a,c$. At positive velocity,

$$
 b_2=FX,\quad c_2=\eta LP^2X,\quad
 a_3=Z\eta LPX,\quad b_3=-3(\theta+2H_b)b_2,
$$

$$
 c_3=3c_2(P-\theta-2H_b+2\dot P/P-2H_a).
$$

The $b_3$ channel checks consistency but loses the velocity. In the $a_3$ channel the feedback on $F$ retains it. For known $P>0$ read $\eta=Fc_2/(LP^2 b_2)$. For unknown $P>0$ and $c_2\ne0$, use $\dot P=-\theta P-FK/2$ to obtain

$$
 P=\frac{Zc_2}{a_3},\qquad
 \eta=\frac{F c_2}{LP^2 b_2},\qquad
 K=-\frac P F\left(\frac{c_3}{3c_2}-P+3\theta+2H_b+2H_a\right).
$$

If $P>0$ and $c_2=0$, then $\eta=0$ and these ratios cannot return $P,K$. If the velocity class itself is unknown, $c_2=0$ also allows a stopped launch. Apply the next test only with independent knowledge of the stop.

**Lower orders.** With fixed positive $P$ even a single run has no dependence on $\eta$ in $x$ through order three. With hidden positive $P,K$, consider rival launches at $\xi=0$ with $(P,\eta)=(3/20,4)$ or $(3/25,25/4)$. The products $\eta P^2$ agree. Choose each $K$ from the calibrated constraint. Use only the zero mode in run one, then transfer $1/200$ of absolute velocity-squared weight to $k=1$ in run two. Both budgets allow this. Each rival uses its material twice. Across rivals choose the second law by the [conserved stress construction](../Elastic/README.md) to reproduce the first zero-mode history locally. Both non-material energy densities agree at launch, their stresses are separately conserved and the reference path is regular. The explicit fourth derivative difference above now makes the second histories agree through order four too. This example imposes no acoustic bound.

## When the scalar starts at rest

Suppose $P=0$ is known and $K>0$ is supplied or fixed by the constraint. Put

$$
 p=\dot P=-FK/2,\qquad p_2=\ddot P=-3\theta p+Z(\theta-H_a).
$$

By order six in the metric the material can respond to the separation between trajectories. Its stresses come from a **single potential**. This supplies one further observable.

For any three-component history $T$ on each path let

$$
 G_i(T)=V^2\sum_{j\ne i}T_j,\qquad
 \mathcal D T=\frac{H_{[1]}\cdot\delta G(T)-\delta x\cdot\frac{d}{dt}G_{[1]}(T)}{V_{[1]}^2},
$$

where $[1]$ selects the first path. Indeed $G(N)=\nabla_x(VU)$. Taylor expand the gradient about path one. Its linear term contracted with $H_{[1]}$ cancels the second term by symmetry of the Hessian. Thus $\mathcal D N=O(|\delta x|^2)=O(t^8)$.

Compute $`S^*`$ by driving the scalar equations at $`\eta^*=0`$ on each **measured** metric. Put $d=X/(2B)$, read from $b_2/F=X$. Give the reference first path weight $K$ at $k=0$ and the second path weights $(K-d,d)$ at $k=0,1$. Signed weights are allowed in this formal subtraction. They reproduce the first moment difference. Define ordinary Taylor coefficients $`o_j=[t^j]\mathcal D(R-S^*)`$ for $j=4,5$ and set $\omega_i=\theta_{[1]}-H_{i,[1]}$. Let

$$
 A_4=Zp/4,\quad C_4=p^2,\qquad
 A_5=Z\left(\frac{p_2/2-p(\theta+2H_b+2H_a)}5-\frac{H_a p}2\right),\quad
 C_5=p p_2-p^2(\theta+2H_b+2H_a),
$$

$$
 I_4=\omega_a A_4+\omega_c C_4,\quad
 I_5=\dot\omega_a A_4+\dot\omega_c C_4+\omega_a A_5+\omega_c C_5,\qquad
 \rho=\dot\omega_b/\omega_b-\theta-3H_b .
$$

Then for $J=-FB^2(\delta M_2-d)/3$,

$$
 o_4=\eta LX I_4/2+J\omega_b,\qquad
 o_5=\eta LX I_5/2+J\omega_b\rho .
$$

Thus when $I_5-\rho I_4\ne0$ the seventh-order decoder is

$$
 \boxed{\eta=\frac{2(o_5-\rho o_4)}{LX(I_5-\rho I_4)}} .
$$

The first equation then gives $\delta M_2$. Independently known $\delta M_2$ and $I_4\ne0$ suffice at order six.

### Derivation of the two coefficients

For $z=k^2$, a unit initial velocity gives the expansion

$$
 u_k=t-\theta t^2/2+(\alpha-Bz/6)t^3+
 (\beta+(\theta+2H_b)Bz/12)t^4+O(t^5).
$$

Here $\alpha,\beta$ are common to the four calculations because $p,p_2$ and the metric through third order agree. Squaring and multiplying by $FBz$ shows that the residual in $`\delta(S_b-S_b^*)`$ is $Jt^4[1-(\theta+3H_b)t]+O(t^6)$. Through cubic order $K,W$ depend on the spectrum only through $M_0,M_1$ linearly. In the momentum equation the terms depending on $M_1$ through that order have common coefficients. Geometry terms involving the third derivative of $\theta$ agree within each driven pair. Therefore $`\delta(m-m^*)=O(t^5)`$. Since $\delta W=(X/2)t^2[1-(\theta+2H_b)t]+O(t^4)$, division by $1+\eta LW$ gives

```math
 \delta(P-P^*)=-\eta LX\left[p t^3+(p_2/2-p(\theta+2H_b+2H_a))t^4\right]/2+O(t^5).
```

Integrate $\dot F=-PF$ and multiply by $q^2L$ to obtain the $A_j$ terms. Direct multiplication in $\eta LP^2W$ gives the $C_j$ terms. In $`\delta G(S-S^*)`$ the change in $V^2$ only contributes from sixth order because $`S-S^*=O(t^2)`$. In the other contraction in $\mathcal D$, $\delta x$ starts at fourth order along $b$ while $`S-S^*`$ starts at order two only along $b$. Since $G_b$ omits that component, the contraction vanishes through order five. The displayed equations for $o_j$ follow.

### A pivot guarantee

With calibrated $\mu$ and launch dominant energy inequalities $|U_i|\le\mu$, one has $|N_i|\le1/3000$. Write $T_i=\sum_{j\ne i}R_j$, so $\dot\omega_i/\omega_i=-\theta+\kappa T_i/\omega_i$. Then $|T_a|<0.001$, $|T_b|,|T_c|<0.052$, $0.16<\omega_a<0.17$, $\omega_b,\omega_c>0.39$ and $0.0135<|p|<0.014$. The $c$ contribution to $I_5-\rho I_4$ is

$$
 \omega_c p^2\left[p_2/p+H_b-2H_a+\kappa(T_c/\omega_c-T_b/\omega_b)\right].
$$

The bracket is less than $-1.44-0.54+0.4=-1.58$. The absolute $a$ contribution is bounded by $0.17(10^{-5}+1.1\times0.0000031)$ using $A_5,A_4$ above. Together these give $I_5-\rho I_4<-10^{-4}$. Only this sufficient margin uses the energy inequalities.

### Why order six can fail

Take $\xi=0$, $\eta=0$, first spectrum entirely at zero and second weights $K/3$ each at $k=0,1,2$. In a rival with small $\eta>0$ change only the second spectrum by adding $\tau(3,-4,1)$ where

$$
 \tau=\frac{\eta LX I_4}{8FB^2\omega_b}.
$$

This keeps $M_0,M_1$ and shifts $M_2$ by $12\tau$. The first path is independent of $\eta$. The second path's change in $S$ at degree four is

$$
 v=(\eta LX A_4/2,-4FB^2\tau,\eta LX C_4/2).
$$

Put $g_i=-36\sum_{j\ne i}v_j$. By construction $H\cdot g=0$. Write $x_b=y(x_a),x_c=z(x_a)$ on the first path, $r=x_b-y(x_a)$ and $l=x_c-z(x_a)$. Add to $VU$ the potential

$$
 \Phi=\frac{g_b r^2/2+g_c r l}{\kappa FX/24}.
$$

Its gradient vanishes on the first path. On the second, $r=(\kappa FX/24)t^4+O(t^5)$ and $l=O(t^5)$, so its gradient starts with $g t^4$, including the $a$ component by orthogonality. Since $G(N)$ is the gradient and the map summing the other two components is invertible, this cancels $v$ exactly through fourth order in stress. Both observed metric histories therefore agree through order six. The check uses Taylor polynomials for $y,z$ through degree six and verifies the separation at order seven with $\eta=1/100$.

## Precision and scope

For known positive $P$, absolute errors $e_b<|b_2|$ and $e_c$ on $b_2,c_2$ imply

$$
 |\widehat\eta-\eta|\le\frac{F}{LP^2}\frac{e_c+|c_2/b_2|e_b}{|b_2|-e_b}.
$$

There is no uniform tolerance as $X$ shrinks. The fifth-order reconstruction also divides by a signal proportional to $\eta P X$. The stopped test requires high derivatives even with a protected pivot. Differentiation from finitely many noisy marks needs regularity and calibration bounds. The result cannot be applied to unaligned axes, different material laws, uncontrolled internal states or arbitrary dissipative matter without additional arguments.

Run **python -B check.py** for rational Taylor integrations, constraint checks, recovery in both velocity classes and the sixth-order ambiguity. These calculations test the algebra on explicit laws. They do not certify a microscopic realization of those laws.
