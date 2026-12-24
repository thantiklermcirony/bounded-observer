[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R115/Shear/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# One directional stretch removes an unknown material law

[R115](../README.md) · [Launch and volume test](../../Inside-R114/Replay/README.md) · [Earlier moment argument](../../Inside-R114/Moments/README.md) · [Field equations](../../Inside-R112/Equations/README.md) · [Exact replay](../../../../papers/observation-2026-12-24/Inside-R115/Shear/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R115/Shear/results.txt)

**Two continuous histories suffice within this model.** Measure log volume and the log stretch along the known winding axis against a common proper time. Isotropic matter can change both histories. Its direct pressure contribution cancels from one combination of their derivatives. This lets us recover the interaction strength, every occupied squared wave number with its total launch weight, and the material energy along the measured trajectory, even if the material law is an unknown smooth function.

| Initial scalar velocity | Highest derivative of both readings sufficient to identify $\eta$ | One fewer |
|---|---:|---|
| $P_0>0$ | 5 | Exact twins with the same material |
| $P_0=0$ | 7 | Exact twins with different materials |

These are worst-case orders for the interaction with unknown spectrum and a nonzero spatial excitation. Reconstructing the full spectrum can require more derivatives. This is an exact inverse problem with a calibrated launch. There is no assumption that real instruments supply arbitrarily precise derivatives.

## 1. What is fixed and what is read

Use the R114 Bianchi I launch in proper time. Let $V=abc$, $s=\log(V/6)$, $h=\log(a/2)$, $\theta=\dot s$, $H_a=\dot h$, with $H_b,H_c$ defined likewise. Initial values are

$$
(a,b,c)=(2,\sqrt3,\sqrt3),\quad
(H_a,H_b,H_c)=(607/1920,1/12,1/12+\xi).
$$

Set $\kappa=3/2$, $C=1/5$, $q^2=1/96$, $F=e^{-\phi}$, $F_0=1/3$, $P=\dot\phi$, $\dot Y=q/(VF)$, $L=a^{-2}$, $B=b^{-2}$. Let $u(s)$ be **any smooth isotropic, separately conserved material energy per coordinate volume** with $u(0)=\mu=1/1000$. Its density and pressure are $u/V,-u_s/V$. Exclude additional directional stresses and direct material couplings to the fields. The metric, field equations, axis identification and initial calibrations remain inputs.

For the finite paired waves put $x_i(0)=0$, $\dot x_i(0)=v_i$, $z_i=k_i^2\ge0$ and

$$
M_n=\sum_i v_i^2 z_i^n,\quad
K=\sum_i\dot x_i^2,\quad W=B\sum_i z_i x_i^2,\quad
D=\eta LW,\quad E=P^2L,\quad T=F+\eta E,\quad A=(C+Fq^2)L.
$$

Assume $\theta_0>0$, $\eta\ge0$, $P_0\ge0$ and $M_1>0$. For the full spectral argument also require $1-\eta E_0/F_0>0$, automatic for $|\xi|\le1/20000$, $\eta\le12$ in R114. All conclusions apply only where the model is regular. In launch formulas below, symbols without time arguments take their initial values.

Write $\mathcal L_i=\dot H_i+\theta H_i$. The Einstein equations give

$$
\kappa^{-1}(\mathcal L_a,\mathcal L_b,\mathcal L_c)
=(A,FW,\eta EW)+\frac{u+u_s}{2V}(1,1,1).
$$

The measured combination is therefore

$$
\boxed{J=\frac{3(\ddot h+\dot s\dot h)-(\ddot s+\dot s^2)}{\kappa}
      =2A-TW.}
$$

The known isotropic density at launch still enters the Hamiltonian constraint. With $Z=Fq^2L$ at launch, $W=\dot W=0$ gives

$$
\xi=\theta-H_a-2H_b,\qquad
P=-\frac{\dot J/2+2H_aA}{Z},\qquad
R=P^2+FK=\frac{247}{9000}+\frac43(H_a+H_b)\xi .
$$

This uses orders one through three and fixes $M_0=K=(R-P^2)/F$.

## 2. Use the measured histories to drive the hidden variables

Hold $s,h$ fixed as inputs, so $L=e^{-2h}/4$, $V=6e^s$. Evolve $d=H_b-H_a$, $m=(1+D)P$ and the other hidden variables by

```math
\begin{aligned}
\dot d&=\kappa(FW-A)-\theta d,&
\dot B&=-2(H_a+d)B,\\
\dot F&=-PF,&
\dot m&=-\theta m-\tfrac12 F(\dot Y^2+K-W-q^2L),\\
P&=m/(1+D),&
\ddot x_i&=(P-\theta)\dot x_i-Gz_i x_i,\qquad G=B(1-\eta E/F).
\end{aligned}
```

This requires no $u$. A reference below is a computation with **the measured inputs**, even if its artificial spectrum would not generate those inputs in a forward solution. At order $j$, the predicted $2A-TW$ needs at most order $j$ of $s,h$. Observed $J$ needs order $j+2$.

## 3. Positive initial velocity

Compute $`A_*`$ from the driven reference with all launch weight at $z=0$ and $\eta=0$. Set

```math
U=2\ddot A_*-\ddot J,\qquad
N=2 A_*^{(3)}-J^{(3)}-3(P-\theta-2H_b)U .
```

Then

```math
\begin{pmatrix}U\\N\end{pmatrix}
=
\begin{pmatrix}
F&E\\
3\dot F&3\dot E-2Fq^2PL^2
\end{pmatrix}
\begin{pmatrix}W''\\ \eta W''\end{pmatrix}.
```

Indeed, $W''=2BM_1$, $W'''=3(P-\theta-2H_b)W''$. Both runs have $\dot K=2(P-\theta)K$ and $\dot P=-\theta P-FK/2$ at launch because $\dot Y^2=q^2L$. Their $m$ agree through order two. For actual minus reference, $\delta\ddot P=-\eta PLW''$, so $\delta F^{(3)}=\eta FPLW''$ and $\delta A^{(3)}=\eta Fq^2PL^2W''$. The factor **minus two** in the second row comes from subtracting $2A$ in this inversion.

The determinant is

$$
\Delta=FPL\big[6P(P-\theta-H_a)-3R-2Z\big]<0 .
$$

This sign needs no small initial shear. With total density $\rho>0$, the constraint gives $\theta^2=\sum_i H_i^2+2\kappa\rho$. Hence $H_i^2+(\theta-H_i)^2/2<\theta^2$, so $`-\theta/3<H_i<\theta`$. Also $P^2\le2\rho\le 2\theta^2/(3\kappa)$ gives $P\le 2\theta/3$. Thus $P-\theta-H_a<0$. Divide the second recovered component by the first to read $\eta$. Even at the R114 volume determinant zero with $P=1/10000$, $\xi=-147500267/2877330000$, this determinant is $-1/46080000$.

**Fourth-order twins.** Set $\xi=0$, $P=3/20$, and $u_A=u_B=\mu(1-s/100+s^2/200)$. Put a fraction $y=1/2$ of $K$ at $z=1$ for $\eta_A=0$, and a fraction $yF/(F+12E)=200/481$ there for $\eta_B=12$. Keep the rest at $z=0$. Both give the same $TW$ through order two, and $A$ also agrees that far. The trace and $a$ equations give equal $s,h$ through order four. The forward calculation gives $J_B^{(3)}-J_A^{(3)}=8562779/6926400000$.

## 4. Even a scalar starting at rest is identifiable

Here $W''=U/F$ already fixes $M_1$. The previous determinant vanishes. Use a fresh driven reference with $`\eta_*=0`$ and weight $K$ at $z=M_1/K$. This comparison frequency need not fit the torus. Write $f_j=[t^j]f$ for ordinary coefficients **in this section**, $\delta$ for actual minus reference, and $\delta M_2=M_2-M_1^2/K$.

At rest, $p=\dot P=-FK/2<0$, $r=\ddot P=-3\theta p+(\theta-H_a)Z$, $W_2=BM_1$, $W_3=-(\theta+2H_b)W_2$. Up to order three $K(t),W(t)$ use only $M_0,M_1$ and agree in the two runs. In particular $P(0)=0$ makes the first change in $G$ from $\eta$ quadratic in $t$. Thus $m$ agrees through order four and

$$
\delta P_3=-\eta pLW_2,\qquad
\delta P_4=\eta LW_2\big[p(\theta+2H_b+2H_a)-r/2\big].
$$

In the normalized wave $x_i=v_iX(t,z_i)$ the first coefficients are $X_1=1$, $X_2=-\theta/2$, $[z]X_3=-B/6$, $[z]X_4=B(\theta+2H_b)/12$. Hence

$$
\delta W_4=-B^2\delta M_2/3,\qquad
\delta W_5=-(\theta+3H_b)\delta W_4 .
$$

Use $\dot F=-PF$, $A=(C+Fq^2)L$, and $\delta T_2=\eta p^2 L$, $\delta T_3=\eta L(pr-2H_ap^2)$. Substitution gives

```math
\begin{aligned}
\delta J_4&=\frac{FB^2}{3}\delta M_2+\eta LW_2 p(Z/2-p),\\
\delta J_5+(\theta+3H_b)\delta J_4
&=\eta LW_2\left[
\frac{Z^2(\theta-H_a)}5
-\frac{pZ(15\theta-7H_b+8H_a)}{10}
+p^2(3\theta+2H_a-H_b)
\right].
\end{aligned}
```

The bracket is strictly positive by the rate bounds above and $p<0$. The second equation therefore identifies $\eta$ without knowing $M_2$. The first then gives $M_2$. This requires at most order seven in $s,h$.

**Sixth-order twins.** Take $\xi=P=0$, $\eta_A=0$ with all weight at $z=1$, and the previous polynomial $u_A$. For $\eta_B=12$ redistribute a fraction

$$
f=-\frac{12LW_2 p(Z/2-p)}{FB^2K}=\frac{335673}{64000000}
$$

to $z=0,4$ in proportions $3/4,1/4$. This preserves $M_1$ and adds $3fK$ to $M_2$, cancelling $\delta J_4$. Use

```math
u_B=u_A+d_5s^5,\qquad
d_5=-\frac{2V_0\,12ZLW_2p}{20\theta^4}.
```

Indeed $\delta A_4=12ZLW_2p/4$, while the isotropic source adds $5d_5\theta^4/(2V_0)$ at precisely that order. Hence the $a$ equation and the trace agree through order four in their forcing, giving identical $s,h$ through order six. The positive bracket separates them at order seven. Both laws have positive energy, small positive pressure and $dp_{\rm mat}/d\rho_{\rm mat}=2/101$ at launch, so this ambiguity holds even with strict local sound-speed bounds.

## 5. Spectral and material recovery

For fixed measured inputs and recovered $\eta$, compare two driven spectra agreeing through $M_{n-1}$. Write $\delta J_{\rm pred}$ for the difference of their predicted $2A-TW$. The first possible difference is

```math
\boxed{\delta J_{\rm pred}^{(2n)}(0)
=-T_0B_0\,2^{2n-1}(-G_0)^{n-1}\delta M_n .}
```

For verification, at fixed background the normalized wave coefficients obey

```math
(j+2)(j+1)X_{j+2}
=\sum_{\ell=0}^j\big[(P-\theta)_\ell(j-\ell+1)X_{j-\ell+1}-G_\ell z X_{j-\ell}\big].
```

For $j\ge1$, $\deg_z X_j\le\lfloor(j-1)/2\rfloor$ and $[z^m]X_{2m+1}=(-G_0)^m/(2m+1)!$. Both $K_j,W_j$ use at most $M_{\lfloor j/2\rfloor}$ and background coefficients of orders below $j$ for $j>0$, since $X_0=0$. Induct up to $j=2n-1$. The driven differential equations advance $d,B,F,m$ one order at a time and $P=m/(1+\eta LW)$ can then be formed at the current order. Thus $P$ agrees below $2n$, and $F,A$ agree through $2n$. At $2n$ any direct change in $T$ multiplies $W_0=0$. In $W$ the coefficient of $M_n$ comes solely from pairs of odd powers of $X$. Summing the odd binomial coefficients gives the factor $2^{2n-1}$ above.

Consequently each subsequent moment takes at most two extra derivatives, through order $2n+2$. A computational reference can interpolate all known moments and set $`M_n^*=0`$ on $n+1$ distinct nodes by allowing signed weights. Only the recovered distribution must be physical.

No prior number of atoms is needed. At the first singular matrix $`(M_{i+j})_{0\le i,j\le r}`$, a nonzero kernel polynomial has zero weighted mean square, so vanishes at every occupied node. Positivity and nonsingularity one size earlier force exactly $r$ distinct nodes. Solve for their weights by the Vandermonde equations. This uses at most order $4r+2$ together with the interaction test. A known zero node or a fixed list can reduce the requirement. Equal-frequency splits, signs and orientations of the wave pairs are not determined.

Finally integrate the driven equations with the recovered spectrum. Along the actual trajectory,

$$
u+u_s=2V\big[(\ddot h+\theta\dot h)/\kappa-A\big].
$$

Multiply the implied $u_s$ by $\theta$ and integrate from $u(0)=\mu$. Equivalently subtract the known field density from $(H_aH_b+H_bH_c+H_cH_a)/\kappa$ and multiply by $V$, where $H_c=\theta-H_a-H_b$. The replay checks agreement. Neither calculation divides by $\theta$. Repeated values of $s$ must yield consistent $u$ and $u_s$. A smooth law outside the observed range remains undetermined, and its launch Taylor coefficients alone need not determine even its nearby values.

**Limits.** With $M_1=0$ every excited mode is spatially constant, so $W=0$ for all time and $\eta$ drops out exactly. As $M_1$ tends to zero there is no uniform error margin. The fifth-order inversion also becomes poorly conditioned near $P=0$. Additional directional stresses would contaminate $J$. This argument does not address an uncalibrated axis, negative launch velocity, unpaired initial data, or infinitely many frequencies. The [standard-library script](../../../../papers/observation-2026-12-24/Inside-R115/Shear/check.py) uses rational forward evolution, then reconstructs from just the two recorded series. Run `python check.py` and compare with [the transcript](../../../../papers/observation-2026-12-24/Inside-R115/Shear/results.txt).
