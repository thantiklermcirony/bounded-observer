# The gravitational signal survives one write

With the unit winding mark, subtract the known contribution $(t^2-1)/4$ from $A$. The remaining linear growth still distinguishes the two charge-balanced preparations after the receiver has physically written the record.

* The limiting slopes move by less than $0.000011$ each. Their separation remains above $0.000162$.
* At every point of every slice $t\ge100000$, the reading $[A-(t^2-1)/4]/t$ remains on the correct side of $0.34592$ even with absolute error $0.00004$.
* A fixed station can instead average over $[8,9]$. An explicit read uses 8192 samples. It requires accurate area information and access to a much smaller rate than in the original experiment.

This is a comparison with the [original slope certificate](../../R57/Late/README.md). Sections 1–4 concern the wound marker and a **single gate**. Section 5 gives a separate estimate for the Cartesian pair, with a rate above $0.000015$ over the finite read. A subsequent write requires its own error budget. The [local field equations](README.md) are exact throughout.

## 1. Inputs from the gate

Compare each branch with the same wound apparatus at $\epsilon=0$. Write $\delta$ for coupled minus uncoupled and use these [first-gate bounds](../Gate/check.py).

* The interaction is confined to $t\in[t_a,T]=[1.23,1.27]$, $|x-1/4|<0.02$, with permanent free exit. Thus differences are supported on length at most $L=0.12$ through exit by finite propagation.
* Throughout that interval each null derivative $(\partial_t\pm\partial_x)\delta Y_i$ is bounded in magnitude by $b_i$, where $Y=(U,\eta,v,w)$, $\eta=r-x$, and $(b_U,b_\eta,b_v,b_w)=(10^{-5},10^{-5},0.00116,0.000032)$. Let $d=T-t_a$. The field differences are bounded by $d b_i$.
* $|F-1|\le0.04(0.00002304)$, since $|v|\le0.00002304$, $g(v)=v$ there and $|f\chi|\le1$.

The null bounds imply $(\delta Y_{i,t})^2+(\delta Y_{i,x})^2\le b_i^2$. For the original free $w$ the null bounds are $4$ by the scalar characteristic comparison. For free $U,r$ the corresponding bounds are $1$. Thus the difference in the local reduced energy $E$ during the interaction is bounded by

$$
B_0=2b_U+4b_w+\tfrac12\sum_i b_i^2+
\tfrac12(0.04)(0.00002304)(4+b_w)^2.
$$

Integrating the metric evolution gives $|\delta\bar A(T)|\le d_0=(T^2-t_a^2)LB_0/2<10^{-6}$.

## 2. Motion after exit

For each free continuation let $q=t\bar Y_t$, $u=\sqrt t(Y-\bar Y)$ and

$$
\mathcal U=\int |u|^2,\qquad
\mathcal E=\int(|u_t|^2+|u_x|^2)+\mathcal U/(4t^2),\qquad
\beta=|q|^2/2-1/4 .
$$

Here and below integrals without limits are spatial integrals over the unit circle. We have $u_{tt}-u_{xx}=-u/(4t^2)$ and $\mathcal E'=-\mathcal U/(2t^3)$. Since $\mathcal U\le\mathcal E/(4\pi^2)$,

$$
0\le\mathcal E(t)-\mathcal E(\infty)\le \mathcal E(T)/(16\pi^2t^2).
$$

The charges $q_U,q_\eta,q_v$ differ from their free references by at most $TLb_i$. The charge $q_w$ agrees **exactly** by conservation of $\int t F w_t$ and free exit. Hence, with $\mu=256/1575$ and $\beta_0=1/4+\mu^2/2$,

$$
|\delta\beta|\le d_\beta=TL b_U+(TL)^2(2b_U^2+b_v^2)/2<0.00000155 .
$$

Put $J(t)=(t^2-1)/4$. The exact identity

$$
\bar A(t)-J(t)=
C+\beta\ln(t/T)+t\mathcal E(t)/2-\mathcal U(t)/(4t)
$$

holds with $C$ fixed by evaluation at exit. Indeed the winding cross term integrates to zero, and differentiating the right side gives $\beta/t+\mathcal E/2-\mathcal U'/(4t)$ as required by the energy equation for $A$. This identity uses the mean over the same coordinate period in both preparations.

The energy of each difference $\delta u_i$ is nonincreasing from $T$. At exit its square root is at most $m b_i$, where

$$
m^2=LT\left(1+d/T+d^2/(2T^2)\right).
$$

To verify, use $u_t=\sqrt T[(Y_t-\bar Y_t)+(Y-\bar Y)/(2T)]$ at exit, drop the mean subtractions in the squared norms, and use the null and field bounds on their support. The mixed term costs at most $Ld b_i^2$.

In the uncoupled continuation **only $w$** has nonzero mean-free transformed energy. Its energy is at most $e=393216/546975-\mu^2$. By expanding the squared norm, for all $t\ge T$,

```math
|\delta\mathcal E|\le d_E=2\sqrt e\,m b_w+m^2\sum_i b_i^2,\qquad
|\delta\mathcal U|\le d_U=d_E/(4\pi^2).
```

The second bound uses the same expansion and the mean-free derivative inequality term by term. In particular $\mathcal E\le0.70$, $|q|^2<1.04$ and $|\beta|<0.27$. This calculation avoids charging the new blank-field excitation a spurious linear cross term with the original wave.

## 3. Pointwise slope and precision

Let $\mathcal I$ be the periodic primitive with zero mean of the mean-subtracted input. Its kernel is a centered sawtooth with magnitude bounded by $1/2$, so $`\|\mathcal I h\|_\infty\le\|h\|_1/2`$. The exact momentum equation gives

$$
A-\bar A=\mathcal I(t\eta_t+tY_t\cdot Y_x).
$$

For any subset of the free components with corresponding charge and energy, writing $K(t)=1+1/(4\pi t)$ gives

$$
t\int(|Y_t|^2+|Y_x|^2)
=\frac{|q|^2}t+\mathcal E-\frac1t\int u_t\cdot u
\le\frac{|q|^2}t+K(t)\mathcal E .
$$

Cauchy and the zero-mean bound give the last step. The constant part of $t\eta_t$ drops out. Applying the same estimate to the fluctuating part of $\eta$ bounds its contribution by $m b_\eta\sqrt{tK(t)}/2$. Thus $A-\bar A=O(\sqrt t)$ uniformly, and the pointwise limiting slope of $(A-J)/t$ is $S=\mathcal E(\infty)/2$. The error from its uncoupled value is bounded by $d_E/2<0.000011$. The original two slopes have clearance greater than $0.000092$ about $0.34592$. The receiver leaves clearance greater than $0.000081$ on both sides.

For an explicit convergence time, $|C|<0.51$ follows from the two winding mean bounds in [section 3](README.md), the exit identity, $\mathcal E(T)<0.70$ and $\mathcal U(T)\le\mathcal E(T)/(4\pi^2)$. Combining the terms gives

$$
\left|\frac{A-J}{t}-S\right|
\le \frac{0.51+0.27\ln(t/T)+0.70/(16\pi^2t)
+(1.04/t+0.70K(t))/4}{t}
+\frac{m b_\eta}{2}\sqrt{\frac{K(t)}t}.
$$

This is below $0.00004$ from $t=100000$ onward. It is a bound for a logarithmic observable. The raw rate decays at least as fast as the winding lower bound for $A$ entails.

## 4. A finite read at the same station

Let $u_0=8$, $z=9$ and $K=K(u_0)$ in this section. The exact mean identity gives the following bound throughout $[8,9]$.

$$
|\delta\bar A|\le d_0+(z+T)d_E/2+(1/T+1/u_0)d_U/4
+d_\beta\ln(z/T)<0.000114 .
$$

For the spatial comparison expand $t\delta(Y_t\cdot Y_x)$ around the free solution. The two cross terms with the free $w$ combine by Cauchy into a single product of space-time derivative norms. The free $U$ contributes a single cross term and the other free periodic fields vanish. The quadratic term costs at most half the summed derivative energy of the differences. Together with the winding primitive,

```math
\|\delta A-\delta\bar A\|_\infty\le\frac12\left[
\sqrt{eK+\mu^2/u_0}\,m b_w\sqrt K+
m b_U/\sqrt{u_0}+
\frac12\left(Km^2\sum_i b_i^2+\frac{(TL)^2(2b_U^2+b_v^2)}{u_0}\right)
+\sqrt{zK}\,m b_\eta\right]<0.000013 .
```

Therefore $|\delta A|<0.000132$ everywhere over this read. The reference metric here is the wound, ungated metric, which equals $A_{\rm original}+J+(\ln t)/2$ exactly.

Let $`\rho_*=2H_\perp=e^{-A}/t`$. Take one sample at an actual time in each of $N=8192$ equal bins of $[8,9]$ along one fixed-$`x`$ worldline. Use estimates $\hat t_j\in[8,9]$ accurate to $0.000005$ in area time (clipping to the known interval is allowed), and $\hat\rho_j$ with relative error at most $0.0001$. Form

$$
\widehat S=\frac1{8.5N}\sum_j\left[
-\ln\hat\rho_j-J(\hat t_j)-(1+\beta_0)\ln\hat t_j+e/2
\right].
$$

With exact data the summand equals the original calibrated reading plus $\delta A$. The [original one-period estimate and variation bound](../../R57/Late/README.md) apply to the original summand, so no control of the variation of $\delta A$ is needed. The original continuous average misses its own slope by at most $0.00004414$, and the true sample placement costs at most $0.703/N$ before division by $8.5$. Errors can be arbitrarily correlated. The total difference from the **original** slope is bounded by

$$
0.00004414+\frac{0.703/N+0.000132+0.0001/(1-0.0001)+
(4.5+1.27/8)(0.000005)}{8.5}<0.000084 .
$$

The same threshold $0.34592$ therefore works for the coupled apparatus. The original rate bound $0.009$ becomes $`\rho_*>0.009\exp(-20-\ln(9)/2-0.000132)>6\times10^{-12}`$. This is a sufficient lower bound on the available rate. The assumed accuracy and sampling are conditions on the readout. Its hardware and any additional backreaction are outside this proof.

## 5. The corresponding test with two real marker fields

Take the Cartesian alternative in [section 5 of the reduction](README.md) with $t_0=5/4$, $k=2\pi$. Use the Cartesian [gate bounds](../Gate/check.py) with the same support and null-error limits as in section 1, now allowing $b_\eta$ **per Cartesian component**. In the uncoupled reference let

```math
J_p(t)=\tfrac12\int_1^t s(a'^2+k^2a^2)\,ds .
```

The reference metric is $A_{\rm original}+J_p+(\ln t)/2$. The pair has mean zero. Its combined transformed energy at $t_0$ is $E_p=t_0+1/(2t_0 k^2)<1.261$ by substitution. Put $z_0=kt_0$. Its uncoupled limiting slope contribution is

$$
S_p=\frac{\pi k t_0^2}4\left[J_1(z_0)^2+Y_1(z_0)^2\right]
=0.62874537245826\ldots .
$$

Indeed $a(t)=(\pi t_0/2)[J_1(z_0)Y_0(kt)-Y_1(z_0)J_0(kt)]$ satisfies both Cauchy data. The same [Wronskian and asymptotics used in the original calculation](../../R57/Late/README.md) give the formula. The two real fields contribute together with $\cos^2(kx)+\sin^2(kx)=1$.

Repeat section 2 with both components, and no winding term in the mean identity. The pair now has nonzero base energy. Its extra cross term gives

```math
d_{E,p}=2m\left(\sqrt e\,b_w+\sqrt{2E_p}\,b_\eta\right)
+m^2(3b_\eta^2+b_v^2+b_w^2).
```

Thus the slope $\lim A/t$ differs from $S_p$ plus the original slope by at most $d_{E,p}/2<0.000018$. The threshold for the **uncorrected limiting slope** is $S_p+0.34592$. The separation remains above $0.000148$.

For the finite read use precisely the estimator of section 4, replacing $J$ with $J_p$. Here are the changes to its error estimate.

1. The free pair derivative norm $(a'^2+k^2a^2)^{1/2}$ stays below $1.03$ in the gate. Indeed its square decreases, and backward from $t_0$ its norm grows by a factor at most $t_0/t$, by the radial equation. Replace the $2b_U$ term of $B_0$ by $`b_U+1.03\sqrt2\, b_\eta`$ and add the second mark component to every error sum of squares. Increase $d_\beta$ by $(TLb_\eta)^2/2$.
2. Use $d_{E,p}$ and $d_{E,p}/(4\pi^2)$ in the mean estimate. In the spatial bound the last term inside the brackets, due to winding, is replaced by $`\sqrt{2E_p}\,m b_\eta K`$ for the pair cross term. Include the second component in the quadratic error and charge sums. Together these bounds give $|\delta A|<0.000194$ on $[8,9]$ relative to the uncoupled pair.
3. The transformed energy gives $J_p'\le E_p K(t)/2<0.64$ on the read. Allow also $0.00001$ absolute error in evaluating each $J_p$ at the estimated time. This function can be evaluated at endpoints alone by the section 2 identity applied to the free pair with zero charge, omitting the vacuum term $-1/(4t)$ and the winding. Explicitly $J_p(t)$ is the change from $1$ to $t$ of $s\mathcal E_p(s)/2-\mathcal U_p(s)/(4s)$.
4. The resulting error about the original slope is below
$$
0.00004414+\frac{0.703/8192+0.000194+0.0001/(1-0.0001)
+(0.64+1.27/8)(0.000005)+0.00001}{8.5}<0.000092 .
$$
Thus the finite estimator, **after subtracting the known pair response**, retains threshold $0.34592$.

Finally, on $[8,9]$,

$$
J_p(t)\le\frac{t_0^2}2\ln t_0+
\frac{E_p}2\left(9-t_0+\frac{\ln(9/t_0)}{4\pi}\right).
$$

The first term uses the backward derivative bound, the second the transformed energy. Substitution gives $`\rho_*>0.000015`$ over this read. This stronger lower bound is a benefit of changing the matter supporting the gate. It does not assert equal initial energy or identical geometry between the two designs.

### Reproduce

Run `python check.py` with Python 3, assertions on, and python-flint 0.9.0. [The script](check.py) uses 160-bit ball arithmetic to check the numerical implications of the quoted first-write and original bounds. [The transcript](results.txt) reports the enclosures. The input bounds and the geometric field equations have separate proofs.
