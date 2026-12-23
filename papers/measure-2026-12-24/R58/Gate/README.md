# A receiver that reacts to the sign and gravitates

**R58 · First interaction**  
[Overview](../README.md) · [Einstein constraints](../Gravity/README.md) · [Retention](../Retention/README.md) · [Exact arithmetic](check.py) · [Results](results.txt)

## 1. The initial question

Two waves arrive at a station. For one input, their velocities reinforce. For the other, their gradients reinforce. Could a physical receiver store that difference without an external experimenter switching the interaction or a test particle of negligible mass?

Use the [charge-balanced pulses of R57, section 4](../../R57/Load/README.md). In signature $(-+++)$ with $8\pi G=1$ the shift from the earlier model is to add a clock $U$, a material label $r$ and a memory field $v$ to the signal $w$. The label is either circle-valued with period one or a pair of real scalars described in section 5. The fields have a positive metric in their space of values,

```math
 d\ell^2=dU^2+|dr|^2+dv^2+F\,dw^2,\qquad
 F=1+2\epsilon f(U)\chi(r)g(v),\qquad \epsilon=0.02 .
```

The spacetime action per invariant volume is $(R-G_{AB}\partial_\mu\Phi^A\partial^\mu\Phi^B)/2$ with this target metric $G$. The same $G$ applies to both signs. These are selected couplings. The field dependence, including which sign controls the later operation, is a physical design assumption.

Take a unit-period three-torus, fields independent of $y,z$ and
$$
 ds^2=e^{2A}(-dt^2+dx^2)+t(dy^2+dz^2).
$$
Here $t$ is the area of the transverse symmetry orbits in launch units. The clock used by the device is a different variable $U$. The equations determining $A$ and the complete local stress are given in [Gravity](../Gravity/README.md). In this symmetry the field equations decouple from $A$ in area time, but proper time, distances and gravity depend on the fields. This is a special reduction of a generally covariant action.

At $t=1$ set $A=U=w=v=0$, $U_t=1$, $v_t=0$ and, for the winding version, $r=x$ modulo one and $r_t=0$. Write $`H(x)=(1-25x^2)_+^4`$ on the centered unit period and $`H_c(x)=(1-400d(x,3/4)^2)_+^4`$, with $d$ circle distance. Supply

```math
 w_t(1,x)=H(x)+\sigma\,[H(x-1/2)-4H_c(x)],\qquad \sigma=\pm1 .
```

The unshifted bump and its translate are continued periodically. The supports have disjoint interiors. Both signs give the same initial spatial metric, expansion tensor, total stress everywhere and integrated signal charge, and identical data near the receiving station at $x=1/4$. They differ at two remote patches. The data specify available preparations. This construction does not supply the work of preparing either initial state from a common past.

## 2. Specify the interaction once

For $`0<p<q`$ write $L_{p,q}(z)$ for a plateau: one for $|z|\le p$, zero for $|z|\ge q$, and $1-B((|z|-p)/(q-p))$ between them. Use
$$
 B(u)=35u^4-84u^5+70u^6-20u^7,\qquad B'(u)=140u^3(1-u)^3 .
$$
The joins have three continuous derivatives and bounded piecewise fourth derivatives. A smoother step obeying the same derivative bounds also suffices. Use
$$
 f(U)=L_{0.0085,0.015}(U-\ln(5/4)),\qquad
 \chi(r)=L_{0.0105,0.0195}(d(r,1/4)).
$$
Here $|f'|\le360$ and $|\chi'|\le244$ in the circle coordinate. Set $`g(v)=\int_0^v L_{1,2}(z)\,dz`$. Thus $g$ is the identity on $[-1,1]$, $|g|\le2$ and $F\ge0.92$ globally. The initial values and local scalar couplings supply both the timing and location. No coefficient in the action is a function of a coordinate location or a scheduled coordinate time.

Put $D=\partial_t^2+t^{-1}\partial_t-\partial_x^2$, $N=w_t^2-w_x^2$. With $i$ ranging over the clock, label components and memory, the equations are
$$
 D\Phi^i=\tfrac12 F_i N,\qquad
 Dw=-(F_t w_t-F_x w_x)/F .
$$
In the operating range the memory source is $S=\epsilon f(U)\chi(r)N$. In physical units $-e^{-2A}N=\partial_\mu w\partial^\mu w$ is a local Lorentz scalar. The memory does not read the sign of a single amplitude. It responds to the **relative sign** after the two waves meet. If the marker and clock are retained but the coupling is removed, $v=0$ forever for both preparations.

## 3. Bound the disturbance caused by writing

Let $a=1.23$, $b=1.27$, $\Delta=0.04$, $\partial_\pm=\partial_t\pm\partial_x$. The uncoupled solution is $U^0=\ln t$, $r^0=x$, $v^0=0$ and $w^0$ the free balanced wave. In the following estimates use the larger of the two null derivative norms, and Euclidean norm for a label pair. Only the short gate interval needs a nonlinear comparison.

For $Dy=J$, along the two characteristic families
$$
 \partial_\mp(\partial_\pm y)=J-\frac{\partial_\pm y+\partial_\mp y}{2t}.
$$
At a maximum of the two lengths the damping term contributes a nonpositive outward derivative by Cauchy–Schwarz. Equivalently integrate each equation with the diagonal term on the left and use comparison with the same increasing bound on both families. The maximum increases by at most the time integral of $\sup|J|$. The statement holds also on a backward cone. For the uncoupled $w^0$ in the interaction region $|x-1/4|\le0.02$ the launch data on every backward cone through $b$ have magnitude at most one. The compressed balancing packet is outside those cones.

The clock is below the gate before $a$. Starting there, propose the strict bounds
$$
 |\partial_\pm(U-U^0)|,\quad |\partial_\pm(r-r^0)| <10^{-5},\qquad
 |\partial_\pm(w-w^0)|<0.000032,\qquad |v|<1 .
$$
Then the clock and label position errors are at most $4\times10^{-7}$. The label support lies within $0.02$ of the station. Throughout the active region $|\partial_\pm w|<1.2=:L$, so $|N|\le L^2$. The memory equations give
$$
 |\partial_\pm v|\le \Delta\epsilon L^2=0.001152=:v_1,\qquad
 |v|\le \tfrac12\Delta v_1=0.00002304=:v_0.
$$
The second estimate integrates the growing derivative bound. Write $c$ for a bound on the marker derivative of $\chi$ and $R$ for a bound on $|\partial_\pm r|$. Take $(c,R)=(265,1.00001)$ or $(250,1.03)$ for section 5. Then

```math
 |\partial_\pm(U-U^0)|\le\Delta\epsilon\,360 v_0 L^2<9.56\,10^{-6},
 \qquad
 |\partial_\pm(r-r^0)|\le\Delta\epsilon\,c v_0 L^2<7.04\,10^{-6}.
```

Also $|\partial_\pm F|\le2\epsilon[v_1+v_0(360\cdot1.00001+cR)]$. Write the numerator of $Dw$ as half the sum of the two opposite null products. The resulting bound
$$
 |\partial_\pm(w-w^0)|\le
 \frac{2\Delta L\epsilon[v_1+v_0(360\cdot1.00001+cR)]}{1-2\epsilon v_0}<0.000030
$$
improves the proposed bounds in both cases. A first exit is impossible. The [arithmetic](results.txt) uses the declared decimal constants as exact fractions.

At $b$, $U$ is already above the gate. Continue $U$ freely. The spatial mean advances by $b\overline{U_t}(b)\log(t/b)$, with positive coefficient. For the difference from $\ln t$ the spatial integral of squared time and space derivatives is initially at most $10^{-10}$ by the two null bounds and decreases by the damped wave identity. Spatial oscillation is thus at most $10^{-5}$ by integration along a period. Since $\ln(b/1.25)\ge(b-1.25)/b>0.015+0.0000104$, this continuation never re-enters. Uniqueness makes it the actual evolution. The subsequent [second interaction](../Use/README.md) preserves clearance by a separate argument.

## 4. The signed output is bounded away from zero

The [wave integral estimate](../../R57/Load/README.md) applies throughout the active rectangle with $`D_*=b-1`$, $`M=D_*/(1-D_*^2/8)`$, $`e=D_*M/4`$, $B=e+M/2$. The two ends of each backward interval are within 0.04 of the respective initial peaks. Their magnitudes lie in $[p,1]$, $p=(1-25(0.04)^2)^4$, with relative sign $\sigma$. Thus the free values of $\sigma N$ are bounded below respectively by
$$
 \frac{(p-B)^2-((1-p)/2+e)^2}{b},\qquad
 \frac{(p-e)^2-((1-p)/2+B)^2}{b}.
$$
The null product changes by at most $2d+d^2$ for $d=0.000032$ because both free factors have magnitude at most one. After subtraction the two margins exceed 0.373 and 0.501. Consequently **$\sigma S\ge0$ throughout spacetime** for the writer. On $1.24\le t\le1.26$, $|x-1/4|\le0.01$ both plateaus equal one including the clock and marker errors. There $\sigma S\ge0.0068$. Therefore

```math
 \int |S|\,dt\,dx\ge2.72\,10^{-6},\qquad
 \sigma Q_v\ge3.3456\,10^{-6},\qquad Q_v=\int t v_t\,dx\quad(t\ge b).
```

Here $`(\int t v_t dx)'=\int tS\,dx`$ by periodicity. The charge is generated during the window, then conserved in the free phase. Dependence on $g(v)$ explicitly breaks the $v$ shift during writing. The [retention theorem](../Retention/README.md) uses the weaker safe margins $`2.0\,10^{-6}`$ and $`2.46\,10^{-6}`$.

A real energy cost is already visible. At exit the term $`\frac b2\int(v_t^2+v_x^2)\,dx`$ is at least $`Q_v^2/(2b)>4.4\,10^{-12}`$ by Cauchy–Schwarz. It enters the spatial mean of $A_t$. This is one positive contribution to the local equations. The change in total energy relative to the ungated solution also depends on the other fields. There need be no conserved global energy in an expanding geometry.

## 5. A location mark without permanent winding energy

Alternatively use two real fields with uncoupled solution

```math
 r^0(t,x)=a_*(t)(\cos(2\pi x),\sin(2\pi x)),\quad
 a_*''+a_*'/t+4\pi^2a_*=0,\quad
 a_*(1.25)=1/(2\pi),\quad a_*'(1.25)=0 .
```

Use its values and velocities at launch. Its initial momentum flux is zero by orthogonality. Its energy is uniform in $x$ and independent of the sign. Use $\chi$ of the angular fraction $\arg(r)/(2\pi)$ multiplied by a smooth radial factor in $[0,1]$ that is zero up to radius 0.10 and one at radii at least 0.15. Extend by zero near the origin.

Throughout the short window the length $`\sqrt{(a_*')^2+4\pi^2a_*^2}`$ is at most $1.25/1.23$, by its derivative and the value one at the center. Thus $`|a_*''|\le(2\pi+1/1.23)(1.25/1.23)`$. Taylor expansion from the center and the marker error bound of section 3 keep the perturbed radius above 0.157. Along the segment between actual and unperturbed values the angular fraction therefore has gradient at most $1/(2\pi\cdot0.157)$. Its error is below $`5\,10^{-7}`$ and the full marker derivative is below 250. Also $|\partial_\pm r|<1.03$. These are the constants used in section 3. The first exit argument applies unchanged.

After the window the real fields can pass through zero and forget the label. The memory no longer needs it. The circle marker instead has a unit winding which persists. The [consequences for a late observer](../Reach/README.md) differ even when the two classical writes both succeed.
