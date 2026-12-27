# Can one crossing select a whole material law?

**Daniel John Murray · The Bounded Observer · R244 · Inverse problem**

[Guide](README.md) · [Gravitating rods](Rods.md) · [Exact tests](pressure.py) · [Output](pressure.txt) · [Formal steps](Record.lean)

A speed measured on an undisturbed background constrains only the quadratic part of the action. Even several different measurements can miss a distribution of nonlinear tensions. Here is a case in which a finite moving pattern can decide the issue using pressure and density. It needs no externally driven pulse, no scattering limit and no propagation-speed measurement.

## 1 · What enters the inference

Use the labels, clock and doublet of [Rods §§1–2](Rods.md) with the control switched off. Calibration of the rod action, clock, signal units and $\kappa$ is assumed. Suppose an observer can read the lengths, their first two proper-time derivatives and the signal and clock velocities. The Einstein equations then give $\rho,P_i$. For example write $D_i=(\dot H_i+\vartheta H_i)/\kappa$. Then $\sum D_i=(3\rho-\sum P_i)/2$ and $P_i=D_i+\rho-\sum D_j$. Subtract the blank stress **at the measured lengths and clock velocity**, meaning the matter expressions with $q=\dot q=0$. No second history with the same expansion and different density is required.

At any event, let $E_s,Z_s,Y_s$ denote the excess density, $z$ pressure and $y$ pressure respectively. With no drive, the measurements give

$$
 Z_s=F,\qquad E_s=2K F_K-F,\qquad Y_s=F-bF_b,\qquad
 P_x-P_y-a(r_x-r_y)=-2L F_L .
$$

At nonzero $K,L$ they recover all three partial derivatives on this ansatz. A single trajectory does not sample an open set of those arguments.

Assume the positive finite mixtures studied in R242, with arbitrary positive tensions $D_j$, nonnegative coefficients $\lambda_j,\mu_j$, positive $w_j=\lambda_j+\mu_j$, $\sum w_j=1$, $\sum\mu_jD_j\le T$, and $0<\sum\lambda_j<1$. At general gradients their signal part is

$$
 F=\sum_j[\lambda_j V_{D_j}(C)+b\mu_j V_{D_j}(C_\parallel)],
 \qquad V_D(C)=D-\sqrt{\det(DI-C)}.
$$

This choice of $V_D$ includes the vacuum subtraction. Keep the regular positive branch. The meaning of unit density and the normalization of $K$ are fixed independently. The number of terms and the split between the two sorts of response are unknown.

## 2 · A single finite test

Choose an event at which $b=1$, $q=0$ and $`0<K=\dot q^2<\min D_j`$. This is an allowed initial surface. One can choose $R_i=1$, $H_x=H_y>0$ and solve the temporal constraint for $H_z$ including the extra density. The regular equations admit a local solution through the surface. This crossing has nonzero **velocity** and differs from the quiescent endpoint of the return protocol.

Define the measured numbers $m=Z_s/K$, $E=E_s/K$, $y=Y_s/K$. Let $r_j=\sqrt{1-K/D_j}$, $x_j=1/(1+r_j)$ and $e_j=x_j/r_j$. Substituting $L=0$ gives

```math
 m=\sum_j w_j x_j,\qquad E=\sum_j w_j e_j,\qquad
 y=\sum_j\lambda_j x_j,\qquad \tfrac12<m<1 .
```

Indeed each contribution to $F$ at unit density is $D(1-r)=K/(1+r)$ per unit weight. Its energy density is $D(1/r-1)$. The projected term drops out of $Y_s$.

**The observable gap is a sum of squares.** Expanding with $(1+r_j)x_j=1$ and $r_j e_j=x_j$ gives

$$
 \boxed{(1-m)[(1-m)E-m^2]=
 \sum_j w_j(1+1/r_j)(x_j-m)^2.}
$$

Thus $`(1-m)E<m^2`$ excludes the entire class if measurement errors have been bounded. A positive gap rules out a single common tension. At equality every active $x_j=m$ and every tension has the same value. Conversely one common tension gives equality. This recovers

```math
 \boxed{D_*=\frac{K m^2}{2m-1},\qquad
 \alpha=\frac{y}{m},\qquad
 F=\alpha V_{D_*}(C)+(1-\alpha)b V_{D_*}(C_\parallel).}
```

The last equality holds throughout the common positive domain, including configurations genuinely different from the measured one. All individual functions in each sum are now identical. One must still test $0<\alpha<1$ and $`(1-\alpha)D_*\le T`$. The particular contact material of [Rods](Rods.md) additionally requires $`D_*=T`$.

The equality test, identification of each tension, fraction and recombination of both functions are formalized as **gap_sum**, **one_scale**, **recover_fraction** and **full_function** in [Lean](Record.lean). Those theorems take the local stress formulas as inputs.

## 3 · A check at finite precision

Set $J=(1-m)[(1-m)E-m^2]$. Since $1+1/r_j>2$,

$$
 \sum_{|x_j-m|\ge u} w_j \le \frac{J}{2u^2}\quad(u>0).
$$

Also $|y-\alpha m|\le\sqrt{J/2}$ by weighted Cauchy–Schwarz. These use the true means. For bounded inputs one can maximize the right sides over all admissible readings. A small gap limits the weight carried far from the mean response. It need not bound the largest tension. Near $m=1/2$ even a small error in the response can give a large change in the inferred tension.

In a single-tension example set $`T=D_*=1/2`$, $\alpha=1/2$ and $K=3/8$. Then $r=1/2$, $m=2/3$, $E=4/3$ and $y=1/3$. The gap vanishes. For a second example divide the weight equally between $r=1/4$ and $r=3/4$, taking the same fraction on each. Both laws have the same undisturbed calibration. The second has a positive gap. The [exact script](pressure.py) tests the equality, a mixture and bounds across a finite grid. A positive gap does not in general identify the distribution. The script includes two distinct positive distributions with exactly the same four local stress readings.

## 4 · A way to defeat the entire rod experiment

The preceding conclusion depends on the specified action family. Add to a regular action a multiple of

```math
 \|C C_\parallel-C_\parallel C\|_F^2,
```

the sum of squared entries, invariant under internal orthogonal changes of basis. The two matrices commute on the standing pattern. The added term and **every first variation** vanish there, for all histories and even when the geometry reacts. This change is invisible in all the experiments restricted to that pattern, including the common pulse.

For a local time gradient $(u,0)$ and a single transverse gradient $(v,w)$ in an adapted orthonormal frame, $C_\parallel$ is the time outer product and $C$ subtracts the transverse outer product. The new invariant equals $2u^4v^2w^2$. For $u,w\ne0$ the second derivative in $v$ at zero is $4u^4w^2$. A perturbation that mixes the polarizations can therefore test the missing response. This is a smooth local variation outside the selected class. Its global stability has not been shown. An unrestricted uniqueness claim would need additional physical restrictions or new observations.

The crossing singles out a nonlinear signal action within a defined family. It does not select the gravitational law, prove that nature uses that family or supply the preparations.
