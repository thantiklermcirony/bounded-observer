# How much can one material line learn?

**Daniel John Murray · The Bounded Observer · R228 · Analytical draft for independent review**

[Guide](README.md) · [Outward interval calculation](labels.py) · [Replay](labels.txt)

In R227 a clock recovered its changing rate from waves written into the clock and twelve neighbouring material lines. Can we discard the neighbours?

**Yes for the relative clock history in that example.** The clock has to satisfy the wave equation of the very field driving it. A second apparent history then requires negative particle density. Including the directional Einstein equation gives the gravity-weighted count as well. Even then the clock cannot determine all the angles between the waves. Below are two different arrangements giving precisely the same records and the same gravitational evolution.

This is an exact-data identification result. It needs high time derivatives, a structured wave experiment and a known form of the local coupling. It gives no assurance that one noisy physical memory has enough precision.

## 1 · What arrives along one line

Use the R227 spatially homogeneous metric $dT^2-h_{ab}(T)dy^ady^b$ with positive spatial matrix $h$ and volume factor $V=\sqrt{\det h}$. Two homogeneous real modes have amplitudes $A_0,A_1$. Six pairs have components $A_j(\cos\psi_j,\sin\psi_j)$ with $\psi_j=k_j\cdot y+\phi_j$, $j=2,\ldots,7$. The six constant spatial covectors are unknown. In **every candidate fit** assume their six dyads $k_jk_j^T$ span the symmetric three by three matrices. The clock cannot verify that condition from two distinct rate histories alone.

Assume the same material coupling $\lambda>0$ for all channels, the counter $dt/dT=\lambda A_0^2$, and the scalar mode equations

```math
 \ddot A_j+(\dot V/V)\dot A_j+
 (\mu^2+\lambda n+k_j^T h^{-1}k_j)A_j=0,\qquad
 nV=n_0V_0,\qquad k_0=k_1=0.
```

A dot is a proper-time derivative. The initial values of the proper density, volume and lapse carry subscript zero. The constant mass, density and coupling need not be supplied. Ideal stored phase rates per counter increment on one line give the squares of the amplitude ratios $f_j=A_j/A_0$ after adding each pair. Work on a nonzero interval with fixed signs and $f_1'\ne0$. A prime is a counter derivative. The directional pairing and homogeneous channels are given. No neighbour, coordinate position or spatial wave number is given to the inverse.

Set $L=dT/dt$, $\ell=L/L_0$, $Q=L^2 h^{-1}$. Subtracting each ratio times the reference equation from its mode equation gives

```math
 F=\frac{f_1'(0)}{f_1'(t)}=\frac{V/V_0}{\ell^2},\qquad
 r_j=-\frac{f_j''-f_1'' f_j'/f_1'}{f_j}=k_j^TQk_j,\qquad
 \ell=F\sqrt{\frac{\det Q}{\det Q(0)}}. \tag{1}
```

The last identity follows by taking the determinant of $Q$ in three spatial dimensions. These quantities use no Einstein equation.

## 2 · A determinant with only three unknown coefficients

In the actual R227 run, permutation symmetry makes three of the $r_j$ identical to $r$ and the remaining three identical to $w$. The two functions are independent. In particular $r(0)=1$ and $w(0)=2$. From the data form

```math
 u=r/r(0),\qquad v=\tfrac12(w/r-w(0)/r(0)).
```

For any fit satisfying the spanning condition, the map from $Q$ to the six $r_j$ is linear and invertible. Hence $Q=u(Q(0)+v Q_1)$ for some constant symmetric matrix $Q_1$. Choose a basis in which $Q(0)=I$ by congruence. This is a choice of coordinates for the proof. No initial distances are needed. Write $A$ for $Q_1$ in that basis. Then

```math
 P(v)=\det(I+vA)=1+av+bv^2+cv^3,\qquad
 \ell=F u^{3/2}\sqrt{P(v)} . \tag{2}
```

There is no requirement yet that the second fit have the permutation symmetry of the first.

**Why the common potential matters.** If the scalar potential can be any function of time, two different lapse histories survive. For the true directions $e_i$ and $e_i+e_j$ the matrix $A$ has zero diagonal and all off-diagonal entries one. Replace $e_1+e_2$ by $e_1-e_2$ and flip the two symmetric entries $A_{12},A_{21}$. All six histories remain the same, while $1-3v^2+2v^3$ becomes $1-3v^2-2v^3$. Both spatial matrices are positive near the start. Given either lapse from (2), set $h=L^2Q^{-1}$, $A_0=(\lambda L)^{-1/2}$ and $A_j=f_j A_0$. Choose the common potential to solve the reference equation. Equation (1) ensures that all other modes follow. Choose the same initial phases at the origin. This ambiguity concerns the wave inverse with unrestricted potential only.

## 3 · Use the wave that moves the counter

The reference amplitude is proportional to $1/s$ where $s=\sqrt\ell$. Substitution in its own equation and use of $n=n_0/(F\ell^2)$ give

```math
 \frac{(Fs')'}s=M F\ell^2+B,\qquad
 M=\mu^2L_0^2,\quad B=\lambda n_0 L_0^2. \tag{3}
```

Put $s_0=F^{1/2}u^{3/4}$, so $s=s_0P^{1/4}$. Define the following from the record alone.

```math
 z=s_0'/s_0,\quad S=(Fz)'+Fz^2,\quad
 J=((Fv')'+2Fzv')/4,\quad K=F(v')^2/4,\quad R=F^3u^3 .
```

With $P_v,P_{vv}$ denoting polynomial derivatives, the product rule turns (3) into

```math
 E=(S-MRP-B)P^2+JPP_v+K(PP_{vv}-3P_v^2/4)=0. \tag{4}
```

Let $X_i$ denote the coefficient of $t^i$ in $X$. In the R227 initial state isotropic initial expansion gives $v_0=v_1=0$. The spatial stress gives $v_2=-4/25$, since the derivative of each off-diagonal expansion entry initially equals $4/25$ and $L_0=1$. Here $R_1\ne0$. These are conditions on the actual data, inherited by every fit.

* For a trial $a$, coefficients zero and one determine $M=(S_1+J_1a)/R_1$ and $B=S_0+J_0a-MR_0$.
* Coefficient two determines $b$. Its multiplier is $3v_2^2$, since $J_0=v_2/2$ and $K_2=v_2^2$. The resulting $b$ is at most quadratic in $a$.
* Coefficient three is at most quadratic in $a$ after that substitution. Indeed $v$ starts at degree two, $K$ at degree two and $M,B$ are affine. No $c$ term can enter before degree four. Find the quadratic by evaluating at zero, one and two.
* Coefficient four determines $c$ with multiplier $15v_2^3/2$. Coefficient five tests the fit independently.

[The script](labels.py) uses the R227 symmetric forward equations with $h(0)=I$, $n_0=1/2$, $\lambda=\mu^2=m=\kappa=1$, fluid energy coefficient $3/10$ and zero cosmological constant. The four initial mode amplitudes by class are $(1,3/5,2/5,2/5)$, with proper-time velocities $(1/4,-9/50,0,1/5)$. The initial expansion is $H I$ with $H^2=61349/60000+2^{-1/3}/20$ from the energy constraint. For symmetric matrices having diagonal $x$ and off-diagonal $y$, multiplication by the matrix with entries $r,s$ gives diagonal $xr+2ys$ and off-diagonal $xs+yr+ys$. This reduces the full evolution to the equations in the script. Only the three ratio series go to the inverse.

The computation encloses the initial radicals and every Taylor coefficient by integer intervals, rounding outwards on a grid of step $10^{-40}$. Both endpoints of each reported interval round to the same value. The proof of existence of the first fit comes from the original solution, whose determinant is $(1+2v)(1-v)^2$. The intervals certify the two distinct quadratic roots and the signs that exclude the other fit.

| Candidate | $a$ | $b$ | $c$ | $M$ | $B$ | $E_5$ |
|---|---:|---:|---:|---:|---:|---:|
| Actual | 0 | −3 | 2 | 1 | 0.5 | 0 |
| Other | 34.505670 | 299.063184 | −521.084017 | −0.812968 | −0.447485 | 35.007150 |

Thus (2) determines the lapse ratio throughout the regular interval. The false candidate fails the positive density requirement. Even allowing both fitted constants to be negative would leave a nonzero residual at the next order.

The coefficient argument needs up to the eighth derivatives of the ratio functions at the initial event for the sign test, and ninth derivatives for the last check. The full lapse history still uses the subsequent functions in (2). The calculation does not produce those derivatives from a handful of binary tag measurements.

## 4 · The material count and a surviving physical ambiguity

The recovered polynomial fixes the eigenvalues of $A$ to be $2,-1,-1$. Call the one-dimensional eigenspace parallel and the two-dimensional one transverse. The shape of $h/L_0^2$ is now known up to constant changes of spatial basis, with eigenvalues

```math
 H_+=\frac{\ell^2}{u(1+2v)},\qquad H_-=\frac{\ell^2}{u(1-v)}.
```

For each wave the observed function $r_j/u=\alpha_j+\beta_j v$ gives its squared parallel projection $p_j=(\alpha_j+\beta_j)/3$ and its total squared transverse projection $q_j=(2\alpha_j-\beta_j)/3$. These follow by solving $p_j+q_j=\alpha_j$ and $2p_j-q_j=\beta_j$ in the initial normalized basis.

**Here add the directional Einstein equation**, with the R227 stresses and no additional anisotropic matter. Put $\tau=T/L_0$, $D=\tfrac12\log(H_+/H_-)$, $C=\kappa/(\lambda L_0)$. Subtract the average of the two transverse spatial equations from the parallel equation. The isotropic terms cancel. Using $A_j^2=f_j^2/(\lambda L_0\ell)$ gives

```math
 D_{\tau\tau}+(\partial_\tau\log V)D_\tau
 =\frac{C}{\ell}\sum_{j=2}^7 f_j^2
 \left(\frac{p_j}{H_+}-\frac{q_j}{2H_-}\right). \tag{5}
```

At the starting event $\ell=1$, $H_+=H_-=1$ and $D_\tau=0$. The left side is $-3v_2=12/25$. The sum is $12/25$ too. Thus $C=1$ and **$CB=\kappa n_0 L_0=1/2$**. This is a gravity-weighted density in the initial counter unit. Inferring an integer number of particles requires additional information, including a physical volume and a gravitational calibration. A change of reference epoch changes these normalizations.

**What the clock still cannot learn.** Keep the three unit directions fixed and rotate only the three pair-sum directions by the half-turn about $(1,1,1)$. This takes $(1,1,0)$ to $(1/3,1/3,4/3)$, and likewise under cyclic permutations. Both choices fit the same torus of coordinate periods $6\pi$. In the second set the vectors of off-diagonal dyad entries are permutations of $(1,4,4)/9$ with the 1 in three different places, hence independent. Together with the axis dyads they span.

The rotation preserves each projected squared length. It commutes with the spatial metric, and the sum of the three pair-sum dyads is invariant. All three have the same amplitude history, so their entire summed directional stress is unchanged. Within each standing pair the spatial dependence of total stress cancels. Consequently the same wave amplitudes, fluid and metric solve the full coupled equations in both cases. Use the same phases at the material origin. Every individual pointer history there agrees, including all finite window integrals. Yet in the first arrangement each axis is orthogonal to one pair-sum direction initially. In the second there are no such cross-family right angles. These arrangements cannot be identified by a common isometry. A local history can determine a geometry and a density while leaving parts of the wave configuration undetermined.

## 5 · Two other ways to remove the neighbour grid

### An extra homogeneous channel

If an additional homogeneous mode has a distinct constant squared mass, let $g$ be its amplitude ratio and $\Delta$ its squared mass minus the reference squared mass. All other potential terms must be shared. Then

```math
 -\frac{g''-f_1''g'/f_1'}{g}=\Delta L^2 .
```

A ratio at two events removes even the unknown constant $\Delta\ne0$. No spatial modes are needed for this variant. The homogeneous mode also contributes its own kinetic and mass terms to the forward stress. This is the mass-difference cancellation of R226 Scale §3 specialized to a single material line with a shared counter. A drifting gap would spoil the identification.

There is a finite-difference version. Take three distinct samples in a counter interval of radius $h$ about $`t_*`$ and order them by $x=f_1(t)$. Let $Y$ be twice the difference between the successive secant slopes of $g(x)$ divided by the full span in $x$. Twice applying Rolle's theorem to $g$ minus the interpolating quadratic gives $Y=g_{xx}$ somewhere inside. Since $g_{xx}=-\Delta L^2 g/(f_1')^2$, bounds $`0<m\le |f_1'|\le M_1`$, $`0<d\le |g|\le D_1`$ and $|(\log L)'|\le H$ on this interval give

```math
 \frac{|Y|m^2e^{-2Hh}}{D_1}
 \le |\Delta|L(t_*)^2 \le
 \frac{|Y|M_1^2e^{2Hh}}{d}.
```

Divide the bounds for two intervals to bracket the squared lapse ratio whenever denominators stay positive. This requires independently justified regularity margins and point samples or enclosures of them. Finite time averages and readout noise would have to be propagated into those enclosures.

### More directions with one common potential

There is a separate algebraic certificate when the six-dimensional temporal span is fully excited. The actual R227 run has rank two, so this alternative does **not** apply to it. Assume the directional rates $r_j$ span six functions over constants. Choose six times $t_i$ giving rank six and represent each mode by $x_j=(r_j(t_1),\ldots,r_j(t_6))$. Then $x_j$ is an invertible linear image of $k_j k_j^T$, since both the six $Q(t_i)$ and the dyads must span. Write $P_x$ for the unknown linear map back to symmetric matrices.

On this six-dimensional space fit a homogeneous cubic $\mathcal D$ by requiring all its first derivatives to vanish at every $x_j$. A nonzero solution always exists, $\det P_x$, since all rank-one matrices have zero cofactors. If the linear system has rank 55 among 56 cubic coefficients, the fitted polynomial is a multiple of that determinant. Ten directions are necessary for this particular rank certificate because each gives six equations. [The script](labels.py) proves ten can suffice algebraically by reducing the design matrix modulo 1009 for the original six directions plus $(1,-1,-1),(1,-1,0),(1,-1,1),(1,1,-1)$. Invertibly changing the six coordinates preserves the rank. The example checks the directional part. A [separate exact calculation](Modes.md) realizes six independent temporal histories in a coupled solution.

To extract the dual determinant, put $`x_*=\sum_j x_j`$ and form the Hessian $G$ of $-\log|\mathcal D|$ at $`x_*`$. The matrix $`P_*=\sum_j k_j k_j^T`$ is positive definite by spanning. Direct differentiation gives $`G(X,Y)=\mathrm{tr}(P_*^{-1}P_X P_*^{-1}P_Y)`$, positive definite on symmetric matrices. At any time solve for the linear functional $q_t$ with $q_t(x_j)=r_j(t)$, then for $Z_t$ such that $G(Z_t,Y)=q_t(Y)$ for every $Y$. Since $q_t(Y)=\mathrm{tr}(Q(t)P_Y)$, this means $`P_{Z_t}=P_*Q(t)P_*`$. Thus

```math
 \frac{\det Q(t)}{\det Q(0)}
 =\frac{\mathcal D(Z_t)}{\mathcal D(Z_0)} .
```

Equation (1) again gives the relative lapse, now without fixing the common scalar potential. Each of the three routes trades spatial information for a specific, stated condition on dynamics or preparation.
