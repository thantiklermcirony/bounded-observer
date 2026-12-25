# A three-register test of the energy law

**Daniel John Murray · Bounded Observer · R187 · Predictions in a homogeneous model**

[Guide](README.md) · [Control and ordering bounds](Budget.md) · [Rational certificate](phase.py) · [Transcript](phase.txt)

A shared clock can produce a quadratic phase. An ordinary propagating field can do so too. How would an observer distinguish them? We look first for a phase involving three registers, then ask whether it depends on how the observer populated the probe.

The two tests together distinguish a specified square-root prescription from a common-rate prescription and from a class of linear mediators. They do not identify the physical origin of a general nonlinear interaction.

## 1. One physical cell and three labels

Use a conserved fluid of number density $n$. Put $`x=(n_*/n)^{1/3}`$ with fixed reference density $`n_*`$. Use three density windows built from the R186 profile

```math
 b(t)=[4t(1-t)]^3\quad (0\le t\le1),\quad b=0\ \text{elsewhere},\qquad
 B_j=\int_0^1 b^j\,dt=\frac{4^{3j}[(3j)!]^2}{(6j+1)!}.
```

Use three distinguishable internal species $A,B,C$ of equal locked number fraction $1/3$ carried by the same current. Give A a pointer as well as a data bit. The B and C bits stay in chosen eigenstates of $Z$, with values $u,v=\pm1$. Our convention is $Z|0\rangle=|0\rangle$. The signs are selected in advance of the experiment. Their energies and the pointer coupling enter the constraint.

A classical precursor uses the action

```math
 \int d^4y\left[J^\mu\left(\partial_\mu\varphi+
 \frac{i\hbar}3\sum_j z_j^\dagger\partial_\mu z_j\right)
 -\sqrt{-g}\,\frac{nE}{x}
 \left(1+\frac13\sum_j z_j^\dagger R_j(x)z_j\right)\right],
```

where $`J^\mu=\sqrt{-g}\,n U^\mu`$ is the timelike flux density, $U^\mu U_\mu=-1$ and $z_j$ are normalized internal vectors. Variation of $\varphi$ conserves the flux. At fixed internal vectors the pressure is $p=n\partial_n\rho-\rho$. Write $r_{\rm mat}=\sum_j z_j^\dagger R_j z_j/3$. Then

```math
 p=\frac{nE}{3x}(1+r_{\rm mat}-x r_{\rm mat}'),\quad
 \left.\frac{\partial p}{\partial\rho}\right|_z=
 \frac{4(1+r_{\rm mat})-4xr_{\rm mat}'+x^2r_{\rm mat}''}
 {3[4(1+r_{\rm mat})-xr_{\rm mat}']}.
```

Quantize the homogeneous internal modes in the sector with one constituent of each species. This means one copy of each internal space. A continuum fluid of only three literal particles has no established hydrodynamic regime here. A microscopic realization of the uniform modes and action is an additional physical question.

Take $N=3$, physical volume $`Nx^3/n_*`$ and $\kappa=8\pi G/3$. For window width $w$ starting at $x_0$, put $t=(x-x_0)/w$ and $\sum R_j=s b(t)O$ with identities on inactive factors. Use the flat homogeneous constraint

```math
 -\frac{\kappa n_*}{4Nx}p_x^2+\frac{NE}{x}(I+s b(t)O/N)=0,\qquad
 \lambda=\frac2{\hbar}\sqrt{\frac{E}{\kappa n_*}}=768768 .
```

On the expanding branch the dimensionless reduced generator is the positive square root of the term in parentheses times $N\lambda$. The common-rate generator is its tangent at the actual mean of $O$, up to a scalar. Populations in the pulse basis are constant during each pulse under either law.

| $x$ interval | Operator $O$ | Amplitude $s$ |
|---|---|---|
| $[1/2,1]$ | $Y_A$ | $4\theta/(\lambda B_1)$ |
| $[1,3]$ | $Z_A+Z_B+Z_C$ | $\eta=1/36$ |
| $[3,4]$ | $(I-M_A)Y_{\rm pointer}/2$ | $\pi/(\lambda B_1)$ |

Start A in zero and the pointer blank. Choose $\theta=\arccos(r)/2$ to give mean $Z_A=r$, where $r=0,\pm1/43$. Choose $M=X$ or $Y$ before launch. The intended first pulse is $e^{-i\theta Y_A}$ and the last copies the negative sign of $M_A$ by a pointer flip. No external time signal is required inside the run. All couplings turn off beyond the last window. The [bounds](Budget.md) include the actual controls and the classical pressure test.

## 2. Two independent questions

For each preparation reconstruct the complex coherence
$$
 z_{uv}(r)=\langle X_A\rangle-i\langle Y_A\rangle
$$
from the two pointer settings on separate trials. Define
$$
 T=z_{++}(0)z_{--}(0)\overline{z_{+-}(0)z_{-+}(0)},\qquad
 L=z_{+-}(1/43)\overline{z_{+-}(-1/43)} .
$$
A common phase offset cancels. In $T$ so do separate offsets depending on just $u$ or just $v$. We use the products directly, without dividing by a small visibility.

In the reduced model define

```math
 \phi(m)=-2N\lambda\int_0^1\left(\sqrt{1+\eta b(t)m/N}-1\right)\,dt,\qquad
 d(s)=\phi(s+1)-\phi(s-1).
```

Up to small control errors the coherence is $`\sqrt{1-r^2}\,e^{i d(u+v)}`$. The phase of $T$ is the third finite difference
$$
 \phi(3)-3\phi(1)+3\phi(-1)-\phi(-3).
$$
It cancels every polynomial phase of degree at most two. The coherence angle is independent of the probe population, so $L$ is positive.

In the mean rule the probe contributes $r$ to a single expansion rate. The phase difference is

```math
 g(u+v+r)=2\phi'(u+v+r)
 =-2\lambda\eta\int_0^1 b(t)[1+\eta b(t)(u+v+r)/N]^{-1/2}\,dt.
```

The first phase test can be almost identical. The second uses different slopes.

| Model at nominal calibration | Angle in $T$ in radians | Angle in $L$ in radians |
|---|---:|---:|
| Reduced branch | −3.11814361 | 0 |
| Mean source for each selected preparation | −3.11783672 | 3.13599394 |
| Fixed linear field with additive forces as below | 0 when visible | 0 when visible |

These are phases for ideal preparation and copying. [The certificate](phase.txt) uses the binomial series through order 18 with the exact moments $B_j$. The absolute binomial coefficients for both exponents are at most one. The unscaled tail is bounded by $\eta^{19}/(1-\eta)$. The large individual rotations cancel analytically in the products.

## 3. What a linear mediator cannot reproduce

Suppose the free interaction preserves all three labels. Allow a field state independent of the preparation, fixed quadratic field evolution and linear drives whose coefficients add contributions from A, B and C separately. Allow arbitrary diagonal phases on individual labels and pairs. Assume the integrated field translations exist. In the interaction picture the drives are linear combinations of canonical field coordinates. Their commutators are scalars on each label sector. The ordered exponential gives a displacement $W(\xi_{auv})$ times a phase $e^{iQ(a,u,v)}$, where $\xi$ is affine in the signs and $Q$ has degree at most two. Equivalently multiply the Weyl translations for successive time slices.

Trace the field without selection. The two A branches have displacement difference independent of $u,v$. Multiplication of the translations contributes a phase affine in $u,v$ because their difference is fixed. The difference of the two values of $Q$ is also affine in $u,v$. Thus

```math
 z_{uv}(r)=\sqrt{1-r^2}\,C\,e^{i(\alpha+\beta u+\gamma v)}
```

with one complex $C$ of modulus at most one. It follows that $T=|C|^4\ge0$. The field need not start Gaussian or return to its initial state. Joint filtering, label-dependent propagation, nonlinear response, noncommuting controls during mediation or initial correlations can evade the bound. The [elastic field](Field.md) provides an explicit comparison.

An engineered three-body interaction can reproduce the third difference. A circuit can reproduce the entire table. [Causal implementation](Network.md) makes the latter ambiguity concrete. A negative $T$ alone is neither a proof of quantized gravity nor a test of all classical descriptions.

## 4. A predeclared finite decision

Estimate each of six coherences using 2,816 fresh trials per axis. Randomize preparation and setting order independently of uncontrolled variations. Project each raw complex estimate onto the closed unit disk before computing the products. Assign missing outcomes a predeclared fixed sign and include resulting biases in the error budget. The design uses **33,792 trials**. No such data are claimed.

Allow systematic complex error at most 0.005 per coherence beyond the stated model bounds. Require independent bounded sign draws about the specified means or corresponding conditional bounds. Each sign mean has two-sided error above 0.08 with probability at most $2e^{-2816(0.08)^2/2}$ by the bounded-variable inequality. The union over twelve settings is below 0.003. Projection cannot increase distance from a point in the disk. With the control allowance, simultaneous complex errors are below $1.415(0.08)+0.005+0.00004<0.12$. A telescoping expansion bounds the errors by 0.48 for $T$ and 0.24 for $L$.

Declare the reduced signature only when

```math
 \mathrm{Re}\,T<-1/2,\qquad \mathrm{Re}\,L>1/2 .
```

Under the fixed calibration allowance in Budget, the reduced predictions have $`\mathrm{Re}\,T<-0.999`$ and $`\mathrm{Re}\,L>0.999`$ before the bounded read errors. The mean prediction has $`\mathrm{Re}\,L<-0.999`$. The additive linear-field class with ideal operations has nonnegative real $T$. Under the specified guarantees the reduced signature is missed with probability below 0.003, and each named rival falsely passes with probability below 0.003. Arbitrary preparation-dependent timing errors or interactions during measurement invalidate this comparison.

## 5. Closing a loophole from unobserved drift

There is a stronger version for which the alternative linear medium can even change at random between runs. The hidden choice must be independent of the six preparations and the read axis. Otherwise each setting could see a different apparatus. Denote the four random complex coherences at $r=0$ by $a,b,c,d$ in order $++,+-,-+,--$. Each has modulus at most one. Conditional on the shared nuisance variable, §3 gives $ad=bc$. Their means need not satisfy this equality.

Put $A=\mathbb E a$, $B=\mathbb E b$, $C=\mathbb E c$, $D=\mathbb E d$, $P=AD$, $Q=BC$. Subtract the two mean products from the conditional identity and use Cauchy–Schwarz on the centered variables. This gives
$$
 |P-Q|\le\sqrt{(1-|A|^2)(1-|D|^2)}
        +\sqrt{(1-|B|^2)(1-|C|^2)}
        \le 2-|P|-|Q|.
$$
The last step uses $(1-xy)^2-(1-x^2)(1-y^2)=(x-y)^2$. Thus
$$
 R=\tfrac12(|P-Q|+|P|+|Q|)\le1 .
$$
This bound survives arbitrary common mixtures of those linear-field responses. Requiring $`\mathrm{Re}\,T\ge0`$ would have failed. For an equal mixture indexed by $\sigma=\pm1$, take $a=d=e^{i\sigma\pi/4}$ and $b=c=i e^{-i\sigma\pi/4}$. Then $ad=bc$ pointwise but $P=1/2$, $Q=-1/2$, $`\mathrm{Re}\,T=-1/4`$. The latter is the most negative possible. For $s=|P|+|Q|\le1$ use $`\mathrm{Re}\,T\ge-s^2/4`$. For $1\le s\le2$ use

```math
 2\mathrm{Re}\,T=|P|^2+|Q|^2-|P-Q|^2\ge s^2/2-(2-s)^2\ge-1/2 .
```

**Preferred joint decision.** In the same twelve-setting design, preselect $R>1.5$ and $`\mathrm{Re}\,L>0.5`$ as the rule. The original signs remain useful diagnostics. Under a complex error below 0.12 per setting, each product changes by less than 0.24, so $R$ changes by less than 0.48. A reduced target with $`\mathrm{Re}\,T<-0.999`$ has $|P||Q|>0.999$ and $|P-Q|^2>3.996$. Hence $R>1.998$ before measurement errors. The same joint probability guarantee applies. This rule protects against the linear-medium mixture and the stated fixed-offset common-rate model, not an arbitrary mixture of nonlinear mean rules. On the latter the second comparison must still be calibrated.

These conclusions use identically sampled hidden settings, or fixed conditional coherence means satisfying the inequalities above. If the hidden choice is correlated with preparation selection or the read axis, the proof no longer applies. The [pointer replay](read.py) evolves both controls and the free interval in each conserved sector, and [shows the two signs and a failure](read.txt).
