[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R133/Writer/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# When does a recorder move the momentum that two clocks measure?

**Daniel John Murray · Bounded Observer R133 · Conditional construction and converse**

[Approximation without a velocity table](../Echo/README.md) · [Two clocks](../Clock/README.md) · [Inverse problem](../Bridge/README.md) · [Lean](../../../../papers/signal-2026-12-25/Inside-R133/Writer/Writer.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R133/Writer/Writer-log.txt) · [Calculation](../../../../papers/signal-2026-12-25/Inside-R133/Writer/check.py) · [Results](../../../../papers/signal-2026-12-25/Inside-R133/Writer/check.txt)

Repeat an experiment with the dust clock started one tick ahead, leaving everything else unchanged. How far ahead is it at the end? For a genuine fixed momentum step, a faster exit must **compress the separation between the readings**. The radiation clock must shift too. Under the canonical assumptions below these two tests together characterize a constant momentum step, even when the kinetic law and charge spacing are unknown.

## 1. One cell, two clocks and a finite interaction

Use the expanding regular branch of the [two-fluid constraint](../Clock/README.md). The canonical pairs are $(a,p),(R,q),(Y,d)$, with $a$ the scale. Fix a matter label $f$ for one run. The free equation is

```math
 K(a,p_0)=q+d\,a/s+V(a)+f+(1-f)a/s,\qquad K_p(a,p_0)<0.
```

At the common landmark $a=s>0$, define $C=V(s)+1$, $k(w)=K(s,-w/s)$ and

$$
 W(q,d)=k^{-1}(q+d+C),\qquad v_s(q,d)=k'(W)>0 .
$$

Here $W$ predicts the crossing momentum coordinate $-sp$ **if the charges are carried freely to the landmark**. Away from it, $W$ generally differs from $-sp$. The outgoing speed is the directly relevant clock derivative $v_s=d^2Y/dR^2$ at the free crossing. Work on a smooth patch with a single inverse and room to make each proposed step.

Use increasing $a$ as time. Substitution of $p_0$ in the canonical action gives the free Hamiltonian $H_0=-p_0$. It has $H_{0,q}=-1/K_p$ and $H_{0,d}=-(a/s)/K_p$. Before the crossing introduce a nonnegative pulse profile $\rho$ with unit integral and compact support strictly between launch and $s$. Use the Hamiltonian

$$
 H=H_0-h\rho(a)Yv_s(q,d).
$$

This specifies a new interaction in the constraint $p+H=0$. The original free constraint holds on both sides. During the pulse $p=p_0+h\rho Yv_s$ and imposing the free constraint as well would generally be inconsistent. The scale serves as the time coordinate here even if the pulse disrupts the radiation clock. The coupling uses a calibrated response at the chosen landmark and a physical reference for the clock origin. Its availability is an assumption.

Writing a dot for $d/da$, the equations on the pulse and free intervals are

```math
 \dot q=0,\quad \dot d=h\rho v_s,\quad
 \dot Y=H_{0,d}-h\rho Y\,k''(W)/v_s,\quad
 \dot R=H_{0,q}-h\rho Y\,k''(W)/v_s.
```

Since $W_q=W_d=1/v_s$, we get $\dot W=h\rho$. The shift is **exact for a finite pulse**. In particular at the exit, with $w=W(q,d_{\rm in})$,

$$
 W_{\rm out}=w+h,\qquad d_{\rm out}-d_{\rm in}=k(w+h)-k(w).
$$

At $s$ the kinetic contribution has sign $-k$ in the constraint. Dust and $k$ therefore change in the **same** direction. Calling the dust change alone a payment of opposite sign would be a sign error. With equally weighted settings $h,-h$ the mean dust change is precisely the [symmetric charge change](../Bridge/README.md)

$$
 G_h(w)=\tfrac12[k(w+h)+k(w-h)]-k(w).
$$

Kinematics and the two matter preparations can now inhabit the same model. The pulse changes the charge independently of $f$. With the same launch charges, both preparations reach the same $w+h$, so the free outgoing third derivative contrast still reads $J=(f-g)k''(w+h)$. Derivatives are taken against free radiation time at the landmark, with origins aligned per run. Comparing $f,g$ still requires two preparations.

For two runs differing only by the initial dust-clock reading, the charge histories are identical. Thus $\Delta\dot R=\Delta\dot Y$ and $d(v_s\Delta Y)/da=0$. Denote the no-pulse and pulsed crossing speeds by $v_0,v_+$. The two measured slopes are

$$
 \sigma=\frac{\Delta Y_{\rm out}}{\Delta Y_{\rm in}}=\frac{v_0}{v_+},
 \qquad
 \tau=\frac{\Delta R_{\rm out}}{\Delta Y_{\rm in}}=\sigma-1 .
$$

All free drift terms cancel, even for a long pulse. Changing the initial reading means a physical preparation relative to a fixed coupling reference. Relabelling the displayed time afterward cannot perform this test. The same units of each clock must be used across trials. A common positive rescaling of the speed cancels. If the two clocks use different units, convert the radiation displacement to dust units using the free crossing slope $dY/dR$ before forming $\tau$.

**Branch guard.** Keep the entire swept segment in the regular patch, with all charge and stock bounds satisfied and the free root defined throughout the pulse interval. A smooth cutoff in $W$ multiplying $v_s$, equal to one on the swept region and zero near the ends, gives a reversible flow on the guarded interval. Outside the plateau the shift need not equal $h$. A finite cell cannot provide an unlimited bilateral sequence of these shifts.

## 2. A supply with the opposite sign

One extra species makes the bookkeeping explicit. Replace the single dust population by two continuously variable populations $n,m>0$ with relative masses $1,\beta$ for $0<\beta<1$. Give their conjugate readings the names $A,B$. Define

$$
 d=n+\beta m,\quad E=n+m,\quad
 Y=\frac{A-B}{1-\beta},\qquad T=\frac{B-\beta A}{1-\beta}.
$$

The canonical one-form is unchanged, $`n\,\mathrm dA+m\,\mathrm dB=d\,\mathrm dY+E\,\mathrm dT`$. The old Hamiltonian uses $d,Y$ alone, so $E$ is constant. The coupling depends only on the relative reading $A-B$. The two species can both gravitate. Conversion gives $\dot n=-\dot m=h\rho v_s/(1-\beta)$. At the landmark the positive remaining capacity $L=(1-\beta)m=E-d$ obeys

$$
 k+L=q+E+C,\qquad \Delta L=-\Delta k .
$$

This is a section identity. $L$ counts how much more dust charge can be obtained by converting light constituents to heavy ones. It is **not** a second positive energy term to add to the constraint. The model prescribes a coherent control of conversion and treats populations as continuous. It does not derive a microscopic conversion mechanism. At equal masses count-preserving conversion cannot change $d$.

For $s=1$, $K=p^2/2$, $V=0$, $w=2$, $q=0$, $d=1$, the following numbers are exact. Both settings fit the same stock $E=3,\ \beta=1/32$ since $`\beta E<d_{\rm out}<E`$.

| Step | Exit speed | Exit dust charge | Dust change | Capacity change | Dust slope | Radiation slope |
|---:|---:|---:|---:|---:|---:|---:|
| $+1/2$ | $5/2$ | $17/8$ | $9/8$ | $-9/8$ | $4/5$ | $-1/5$ |
| $-1/2$ | $3/2$ | $1/8$ | $-7/8$ | $7/8$ | $4/3$ | $1/3$ |

The equally weighted mean dust change is $1/8$. A separate numerical integration starts at $a=3/4$, applies a polynomial pulse of class $C^3$ until $a=7/8$, and reads the free clocks at $a=1$. It checks both origin slopes for three different matter labels and three settings.

## 3. Converse without knowing the coupling

The constructive pulse uses the very response the experiment might seek. There is also a test of an **unknown** device. Assume the map from the initial section to the outgoing section is differentiable and canonical on the two clock pairs, with any spectators fixed and decoupled. Assume $q^+=q$ and $d^+=D(q,d)$ independent of the two clock origins, with $D_d>0$. These are substantial requirements. Dissipation into an unobserved controller could break them. Assume a connected open patch. Fix one device setting and one matter label.

For output readings $Y^+,R^+$ let $\sigma=\partial_Y Y^+$ and $\tau=\partial_Y R^+$ at fixed input $R,q,d$. The canonical brackets with $q^+=q$ give $\partial_R R^+=1$ and $\partial_R Y^+=0$. Brackets with $d^+=D$ then give

$$
 \sigma D_d=1,\qquad D_q+\tau D_d=0 .
$$

The slopes are independent of the origins, so finite initial differences measure them exactly. Arbitrary offsets depending on the charges cancel. Define the unknown momentum displacement and the two speeds by

```math
 H_*(q,d)=W(q,D(q,d))-W(q,d),\qquad
 v_+=v_s(q,D(q,d)),\qquad v_0=v_s(q,d).
```

The chain rule gives two identities,

```math
 \partial_d H_*=\frac{1}{\sigma v_+}-\frac{1}{v_0},\qquad
 \partial_q H_*-\partial_d H_*=\frac{\sigma-1-\tau}{\sigma v_+}.
```

Thus throughout the connected patch,

```math
 \boxed{ H_* \text{ is constant}\quad\Longleftrightarrow\quad
         \sigma v_+=v_0\ \text{ and }\ \tau=\sigma-1 . }
```

Neither charge spacing nor a formula for $k$ enters the two tests. A sweep at one fixed $q$ needs only the first equality and gives constancy only along that connected sweep. For an error budget, if the absolute right sides in the two derivative identities are bounded by $a_1,a_2$ on a path, displacement variation is at most $a_1$ times the total variation of $d$ plus $(a_1+a_2)$ times the total variation of $q$. Quantifying this last bound requires charge ranges in the intended units. Finite samples need extra regularity bounds between them.

The result allows a zero step. It also allows a different constant step for each matter label or device setting. Checking equal exit speeds across two labels can certify equal steps on a common interval where $k'$ is injective and the launches agree. At constant speed even an exact clock comparison may fail to distinguish two step sizes.

Three ways to defeat an incomplete test are useful.

* **Shift dust by a fixed amount.** Then $\sigma=1,\tau=0$. The radiation relation passes. The speed relation fails wherever the speed changes.
* **Shift momentum by $tq$.** The dust test passes at every fixed $q$. But $\tau=\sigma-1-tv_0$ exposes the dependence on $q$. Such a map on the charges has a canonical lift by transforming the clocks by its inverse transposed Jacobian. This preserves the one-form $`R\,\mathrm dq+Y\,\mathrm dd`$.
* **Use a nonlinear dial.** A shift $t+t^3$ passes both tests at every setting and reverses exactly under $t\mapsto-t$. Doubling the dial still fails to double the step.

## 4. Reconstruct the shape with one matter label

Suppose the two tests pass for every dial setting $t$ on a common region, and the **charge maps** satisfy the separately testable composition rule

$$
 D_{t+u}(q,d)=D_u(q,D_t(q,d))
$$

for sufficiently small $t,u$ with admissible intermediate states. Only the charge maps need compose. Free clock offsets can differ. The shifts then add. Continuity at zero makes the shift $ct$ for a fixed $c$ on the local interval, by rational subdivision and continuity. To infer nontrivial motion require $c\ne0$.

Sweep the dial from the same initial state. The measured speed $v(t)=k'(w+ct)$ now gives

```math
 k(w+ct)-k(w)=c\int_0^t v(z)\,dz,\qquad \frac{dv}{dt}=c k''(w+ct).
```

Thus a speed sweep recovers the graph up to origins and scale with **one fixed matter preparation**, including regions where the curvature vanishes. This method trades the second preparation in the [inverse theorem](../Bridge/README.md) for stronger control and composition assumptions. With both methods available and the same displacement for both preparations, the ratio

$$
 \frac{J(t)}{dv/dt}=\frac{f-g}{c}
$$

must be constant wherever the denominator is nonzero for a stable transfer. Variation rejects the joint assumptions. Coincident drifts can still conceal errors if the controls change between trials.

## 5. Reduced quantum version

Choose the reduced momentum representation $`L^2(\mathrm dq\,\mathrm dd)`$ with $\hbar=1$. This choice of quantization and measure is an input. For an invertible charge map the transport

$$
 (U\psi)(q,D(q,d))=e^{i\phi(q,d)}\frac{\psi(q,d)}{\sqrt{D_d(q,d)}}
$$

is unitary between the corresponding patches by change of variables, for a real phase $\phi$. A guarded diffeomorphism onto the same region gives a unitary there. For a constant shift $D_d=v_+/v_0$. In the coordinate $W$ the wave function is $\sqrt{v_s}\psi$, and transport on the plateau translates it up to a phase. Symmetric ordering of the pulse generator gives the half-density factor. Indeed $Y=i\partial_d$, and its symmetrized product with $v_s$ contributes $i(v_s\partial_d+\partial_d v_s/2)$, where the last derivative differentiates only the coefficient. The real multiplication term $H_0$ contributes a phase along each characteristic.

A two-state control with the two settings on its orthogonal branches gives the symmetric dust change after ignoring the control, averaged over the input distribution for a packet. The opposite charge shifts do not by themselves ensure inverse **coherent** operations. Free phases must also be reversed or compensated to use a single unitary and its adjoint in a repeated-record argument.

There is a version of the slope test without demanding sharp readings of both $d$ and $Y$. Take smooth normalized packets with compact interior support and smooth transport. Compare $\psi$ with $e^{-i\eta d}\psi$ for fixed nonzero $\eta$. At the output their relative phase is $e^{-i\eta d(q,d^+)}$ using the inverse charge map. Differentiating that phase with $Y=i\partial_{d^+}$ and $R=i\partial_q$ gives

```math
 \Delta\langle Y\rangle=\eta\,\mathbb E[\sigma],\qquad
 \Delta\langle R\rangle=\eta\,\mathbb E[\tau],\qquad
 \Delta\langle (v_+Y+Yv_+)/2\rangle=\eta\,\mathbb E[v_+\sigma].
```

Here $v_+$ in the observable is the multiplication operator at the output, and expectations on the right use the input weights with quantities pulled back to the input. For translations the last expression equals $`\eta\,\mathbb E[v_0]`$ and $\Delta\langle R-Y\rangle=-\eta$. Testing these identities on every localized packet recovers the pointwise tests by continuity. Multiplying two separate packet means generally yields the wrong result.

These identities are quadratic forms on interior test functions. Positive or bounded charge does not automatically give self-adjoint canonical time operators. The readout of those forms, equivalence with a full constraint quantization, physical access to the generator and preparation of an internal control remain open. A continuous population model also leaves the accuracy of discrete conversions unresolved.

[Run the calculation](../../../../papers/signal-2026-12-25/Inside-R133/Writer/check.py) with Python assertions enabled. The [saved output](../../../../papers/signal-2026-12-25/Inside-R133/Writer/check.txt) covers the rational examples and a floating-point trajectory check. The [Lean file](../../../../papers/signal-2026-12-25/Inside-R133/Writer/Writer.lean) addresses algebraic implications. The dynamics, canonical realization and quantum transport arguments here are written mathematics. No physical measurement is reported.
