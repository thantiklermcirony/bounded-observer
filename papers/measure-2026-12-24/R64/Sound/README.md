# Which materials can carry this motion?

**R64 · Local sound propagation test**  
[Return calculation](../Return.md) · [Principal axes](../Stiffness/README.md) · [Moment and arithmetic checks](check.py) · [Transcript](results.txt)

**The illustrative interaction is unstable in a natural local implementation.** The homogeneous Hamiltonian ignores short-wavelength disturbances. If used in a simple relativistic elastic medium, an oblique wave has negative squared speed near doubling. Reducing the amplitude alone can repair the principal-axis test while leaving this problem.

Two more endpoint zeros, a smaller amplitude and a small common stiffness repair this defect. The new material passes a local sound test in every direction through doubling. The packet theorem works with recalibrated constants. We have not propagated nonuniform quantum disturbances.

## 1. A specified extension and its local test

Use three material labels $Y^A$ with positive Gram matrix $B^{AB}=g^{\mu\nu}\partial_\mu Y^A\partial_\nu Y^B$. Set $V=(\det B)^{-1/2}$, $X=\mathrm{dev}(-\tfrac12\log B)$, taking the trace-free part relative to the relaxed material metric. The diagonal entries coincide with the $x_i$ of [Return](../Return.md) on diagonal stretches. At each fixed level assume action density $-E/V$ per proper four-volume, using

```math
 E=M+LF(1+\tfrac32\|X\|_F^2)
       +\tfrac32\beta\epsilon^4 F(V-1)^2 X_{11}
       +C_j(V,\mathrm{diag}\,X)/V . \tag{1}
```

The norm is Frobenius. This off-diagonal response is an additional assumption. Homogeneous comoving labels solve the label equations since their spatial currents are constant in space and their time components vanish. Metric variation gives the earlier homogeneous density and pressures.

In an orthonormal rest frame write the background spatial label derivative as $D=V^{-1/3}\mathrm{diag}(e^{-x_i})$. Use unit propagation direction $n$ and unit polarization $v$. For a spatial derivative of the label perturbation of strength $t$ along $n$ with polarization $-Dv$, set
$$
 B(t)=D(I-tvn^\top)(I-tnv^\top)D,\quad d=v\cdot n,\quad V(t)=V/(1-td).
$$
Write $X',X''$ for the derivatives at zero. Multiplying the spatial stiffness by the original volume gives the second derivative of $(1-td)E(V(t),X(t))$,

```math
 \mathcal K=V^2 E_{VV}d^2+2Vd\,E_{VX}:X'
  +E_{XX}[X',X']+E_X:(X''-2d X'). \tag{2}
```

For a time derivative use $B_t=D(I-t^2 vv^\top)D$, $V_t=V/\sqrt{1-t^2}$. If $X_t=X+t^2 X_T/2+O(t^4)$ the kinetic form is $\mathcal M= E-VE_V-E_X:X_T$. There is no mixed space-time derivative at rest. These formulas follow by differentiating the action twice. Positive $\mathcal K<\mathcal M$ for all unit pairs gives positive subluminal squared speeds by the generalized Rayleigh quotient.

At the unforced isotropic state $`X'=\mathrm{dev}\,\mathrm{sym}(vn^\top)`$ has squared norm $1/2+d^2/6$. With $\delta=2-V$, $C_j=0$ and $\beta=0$,
$$
 \mathcal K_0=6LV^2\delta d^2+3L\delta^3(1/2+d^2/6),
 \qquad \mathcal M_0=M+LF+3LV\delta^2 .
$$
Thus $\mathcal K_0<0.57$ and $\mathcal M_0\ge15/16$.

For background on the relativistic elastic variational formulation see [Beig and Schmidt, *Relativistic Elasticity*](https://arxiv.org/abs/gr-qc/0211054). The particular material and the following directional tests are constructed here.

## 2. Why testing only principal directions can miss an unstable wave

In the original example $`z=(1-c_*)\delta^4+O(\delta^5)`$. Put $`A=1-c_*`$, $R_e=R_\epsilon(2)$, $N_j=\mathrm{diag}(n_j)$. On the flat unbiased reference path the imposed force gives
$$
 C_x=-12 A R_e^2 n_j\delta^2+O(\delta^3),\qquad
 C_{Vx}=24 A R_e^2 n_j\delta+O(\delta^2),\qquad C_{xx}=O(\delta^4).
$$
Here $C$ denotes the added radicand potential. The identity $`C_V=U_V(V,0)-U_V(V,x_*)`$ at the path follows by differentiating $C^0$ and subtracting $`C^1\cdot dx_*/dV`$. In particular $C_{VV}=o(\delta)$ there. Applying (2) gives

```math
 \mathcal K/\delta=24L d^2+48 A R_e^2 d\,v^\top N_j n+O(\delta).
```

For $a=1/32$ even a principal longitudinal direction fails as [Stiffness](../Stiffness/README.md) shows. Now choose two distinct entries of $N_j$, let $n=(e_i+e_k)/\sqrt2$ and $v_0=(e_i-e_k)/\sqrt2$. Then $v_0^\top N_j n\ne0$. With $v=\sqrt{1-d^2}v_0+d n$, choose a fixed sufficiently small $d$ of opposite sign. The linear term beats the quadratic term. For all sufficiently small positive $\delta$, $\mathcal K<0$ while the kinetic form tends to $M I$. This defeats every nonzero amplitude of this quartic endpoint design **in (1)**, even if all the axial speeds test positive.

## 3. Rebuild the interaction with a gentler endpoint

Use $a=1/4096$ and $H_s=s^4(1-s)^6$ everywhere, including the definition of $`c_*`$. We test two choices of a small common stiffness $\eta=0,1/256$. Add

```math
 \eta\left[s^2+\tfrac32\|X\|_F^2\right]
```

to (1). Rebuild the interaction in [Return](../Return.md), including the calibration and the Hessian. In $U_\epsilon$ add $V\eta(s^2+3|x|^2/2)$, in $A_\epsilon$ add $3V\eta$, and recompute $D_\epsilon,R_\epsilon$ and all integrals. This term stays on when the memory coupling ends. The three levels share it. Initial energy and first derivatives are unchanged at the isotropic launch.

The sixth-order profile ensures $C^1=O(\delta^4)$ and $C^2=O(\delta^6)$. The derivative in the dangerous mixed term now decays faster. On the full inner region at fixed $x$ the potential and its first two volume derivatives also vanish at doubling. Use the same cutoff and bounds on the reference curve as [Stiffness §3](../Stiffness/README.md).

| Permanent stiffness | $`c_*`$ | $1/\gamma$ approximately | Frozen sound condition |
|---|---:|---:|---|
| 0 | 0.407467100919 | 13,294,651,581 | Strict before doubling, zero speeds at doubling |
| $1/256$ | 0.407443822537 | 13,310,441,242 | Strict throughout, including doubling |

The [calibration replay](results.txt) checks the roots and the return-phase spacing with the new parameters. The asymptotic theorem in Return carries over, since the proof uses no special polynomial beyond smoothness, these moment inequalities and endpoint zeros. The coefficient of the volume cost for the second variant is about **834 times** the illustrative value. The old numerical error coefficients are specific to the first example.

## 4. All directions and all polarizations

Take $|\beta|\le1,\ 0\le\epsilon\le1/8$ and $`\max_i|x_i-x_{*,i}|\le10^{-4}`$ at a diagonal background. The allowed shape norm is below $0.0002$. We test nondiagonal perturbations. First hold the permanent term aside from differentiating the energy but include it in the design of $C$. Let $`E_*`$ be (1) with this updated $C$ and set $`W=E_*-M-L\delta^3`$. The [six interval bounds](check.py) are

| Quantity | Upper bound |
|---|---:|
| $|W|$ | $10^{-8}$ |
| $|V W_V|$ | $10^{-7}$ |
| $|V^2 W_{VV}|$ | $`0.00002\,\delta`$ |
| $`\|(E_*)_X\|`$ | $`0.008\,\delta^3`$ |
| $`\|V(E_*)_{VX}\|`$ | $`0.03\,\delta^2`$ |
| $`\|(E_*)_{XX}-3L\delta^3 I\|`$ | $10^{-7}\delta^3$ |

The last norm is the operator norm on trace-free symmetric matrices. Only the diagonal subspace has a correction. The replay uses the sum of absolute component bounds for a gradient, and the sum of the diagonal and rank-one bounds for the correction to the Hessian. It works on 1,024 volume boxes simultaneously over the stated ranges. In the last box a quotient by $\delta^k$ is enclosed by the absolute series coefficient at order $k$ over that box. Taylor's theorem permits this because the lower orders vanish at two for all fixed shapes in the expression. The polynomial in $y$ may be continued for that estimate. The actual cutoff equals one at the tested points. The bias coordinate and every cyclic permutation are enclosed. The proof uses the displayed norm bounds, not a sample of directions.

To bound the log derivatives remove the irrelevant scalar volume factor from $B(t)$, so the remaining diagonal matrix in place of $D$ is $e^{-X}$. Its distance to identity is below $0.00021$ in operator norm. The constant argument of the logarithm has distance below $0.0005$ from identity. In Frobenius norm, the first and second derivatives of that argument have sizes at most $2(1.00021)^2$. The series for $\log(I+Z)$ at $`\|Z\|\le\rho<1`$ gives first and second Fréchet derivative norm bounds $1/(1-\rho)$ and $1/(1-\rho)^2$ by summing the differentiated products. The first derivative differs from identity by at most $\rho/(1-\rho)$. Using the factor $1/2$ and the trace-free projection gives

```math
 \|X'-\mathrm{dev}\,\mathrm{sym}(vn^\top)\|_F<0.002,\quad
 0.70<\|X'\|_F<1.01,\quad \|X''\|_F<3.02,\quad
 \|X_T\|_F<1.01 .
```

In (2) the mixed term is bounded by $0.0606\delta^2|d|\le0.031(\delta^3+\delta d^2)$. The shape Hessian term differs from its isotropic value by less than $0.001\delta^3$. The last term costs at most $`0.008\cdot5.1\,\delta^3`$. Thus

```math
 |\mathcal K_*-\mathcal K_0|\le0.032\delta d^2+0.075\delta^3,\qquad
 |\mathcal M_*-\mathcal M_0|<0.009 .
```

Consequently $`0.018\delta^3\le\mathcal K_*<0.68`$ and $`\mathcal M_*>0.92`$.

Restoring the permanent term adds

```math
 \eta\big[2V^2d^2+3\|X'\|_F^2+3X:(X''-2dX')\big]
```

to the stiffness. The bracket is strictly between 1.4 and 12. The kinetic change has magnitude below $5\eta$ by its formula above. At $\eta=1/256$ this gives $\mathcal K>1.4/256$, $\mathcal K<0.73$ and $\mathcal M>0.90$ uniformly, including the endpoint. This proves the claimed frozen speed bounds.

### Which histories does the tube cover?

The argument of [Stiffness §3](../Stiffness/README.md) holds also at $\eta=1/256$. The permanent term is nonnegative. The energy is still above $0.937$ by the first interval row, the same bounds on the reference speed, acceleration and correction Hessian are checked again, and the flat Hessian bound becomes $3/16+6/256+2(2.53)/64+0.1<0.4$. The variation proof uses these bounds, with the reference for the actual value of $\eta$. Thus the specified classical shape and momentum deviations are below $0.27\epsilon^4$ for positive $\epsilon$, and zero at $\epsilon=0$.

This is a local principal-symbol check at each fixed memory level. It does not control an entangled medium with arbitrarily many material modes, exclude growth of long waves, establish a microscopic material with these properties, or quantify quantum packet tails in a field theory. It does remove a concrete instability that the homogeneous dynamics by itself could not reveal.
