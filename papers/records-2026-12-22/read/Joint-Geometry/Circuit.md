[All studies](../../ORDER.md) · [Original source](../../collection/Joint-Geometry/Circuit.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A clock around a closed circuit

**[D] Conditional alternative for review · 21 December 2026**  
[Guide](README.md) · [Different clock and rods](Blank.md) · [Same species](Four.md) · [Calculations](../../collection/Joint-Geometry/transport.py)

When clock and rods have different response laws, a surviving local counterexample has $E_r(0,W)>0$ for every positive $W$. It can keep adjusting the lapse along the residual current. Can a **single-valued** lapse do so after a complete circuit?

## 1. A different quantifier

Assume the [gravity result](Curvature.md) on the accessible data and a regular spatially constant clock field whose momentum can fill the remaining energy. Allow tubes $S^1\times(-d,d)^2$ of initial data with a regular reference frame locally everywhere. Assume for each such preparation used below that **one smooth lapse around the whole tube** preserves the scalar constraint and runs at a marked point of the central loop. This is stronger than the point-local requirement. Rod values need not be global one-to-one labels. A periodic spatial parameter is permitted. All field values in this construction are single valued, including the rods.

Suppose the weak-load range contains no zero of $E_r(0,W)$ at positive $W$. Since $E_r(0,0)=0$, the mean value theorem supplies an arbitrarily small $`W_*>0`$ at which $`E_* = E_r(0,W_*)\ne0`$ and $`\partial_W E_r(0,W_*)\ne0`$. Otherwise a loaded calibration already exists and [the calibrated construction](Blank.md) applies where its paths are accessible.

## 2. Put the residual on a loop

Use arclength $s$ modulo $2\pi$ along the central loop, transverse coordinates $x,z$, and a metric equal to the identity there with first derivatives zero. Choose three periodic derivatives $p_i=a\cos(s+2\pi i/3)$, $i=0,1,2$, for small $a>0$. Then $\sum p_i=0$, each has zero integral, and $\sum p_i^2=3a^2/2$. With small constant $\delta>0$ solve

```math
E_i=E_*+\delta p_i=E_r(0,W_i)
```

by local inversion. Pick transverse vectors $v_i$ with lengths $\sqrt{2W_i-p_i^2}$ and $\sum_i E_i v_i=0$. This is a triangle with side lengths $|E_i|\sqrt{2W_i-p_i^2}$, close to equilateral. The lengths are positive and obey strict triangle inequalities. Place the first weighted vector on a fixed ray, the second in the upper half-plane and the last by subtraction. This gives smooth periodic vectors by the cosine rule.

Define $r=(x,z)$, and set
$$\phi_i=a\sin(s+2\pi i/3)+v_i(s)\cdot r+\tfrac12 r^T H_i(s)r.$$
On the loop the gradients have rows $(p_i,v_i)$. The two transverse columns have rank two with shared left null vector $(E_i)$, and $\sum E_i p_i=3\delta a^2/2=L>0$. Thus the three rods are independent on the loop and on a thin tube by compactness. At zero rod momenta on the loop we have exactly $\mathcal L=L\partial_s$. The clock field is spatially constant.

## 3. Stay on both constraints

A flat tube suffices where the energy can be filled. More generally, at an allowed gravitational point diagonalize $Y$ and choose
$$h_{ss}=1-K_{sx}x^2-K_{sz}z^2,\quad h_{xx}=1,\quad
h_{zz}=1-K_{xz}x^2$$
with no cross terms. On the loop the three diagonal entries of $Y$ are $-K_{xz},-K_{sz},-K_{sx}$ in order $s,x,z$ by the metric second derivatives. Use a constant value of $X$ on the loop with zero first derivatives. Then $`\mathrm{div}\,X=0`$ there. Adjust its second transverse derivatives so both transverse derivatives of $`\mathrm{div}\,X`$ vanish. Indeed adding
$$X^{xx}\mathrel{+}=a_1 x^2/2+a_2 xz,\quad X^{zz}\mathrel{+}=a_3 xz+a_4 z^2/2,\quad
X^{xs}=X^{sx}\ \text{incremented by }a_5 x^2/2+a_6 xz$$
changes the divergence components in order $x,z,s$ by $a_1x+a_2z,a_3x+a_4z,a_5x+a_6z$ to first order. This cancels the connection derivatives.

Solve for the three momenta throughout the tube by $`\sum q_i \nabla\phi_i=2\mathrm{div}\,X`$. The $q_i$ and their first derivatives vanish on the loop. Solve the scalar constraint for the clock momentum. Regularity at zero loads and the smallness of all the loads on the loop suffice, after reducing tube width. Nonzero clock rate and rod independence give local reference readings everywhere. The global lapse requirement is an extra premise about the evolution.

## 4. Change only the return condition

Compare $H_i=0$ with a change of $H_0$ to the transverse orthogonal projector perpendicular to $v_0$ divided by $E_0$ (index 0 here labels the **first rod**). This is smooth and periodic. On the central loop the residual vector is unchanged. The change of its divergence is exactly one. The Laplacian contribution is $E_0\mathrm{tr}(H_0)=1$, the gradient-norm derivative contributes zero since $H_0v_0=0$, and the momentum derivatives vanish in both preparations.

Along the loop the lapse satisfies a linear equation $`2L\,\partial_sN+N\mathrm{div}\,\mathcal L=0`$. If nonzero anywhere, it cannot vanish anywhere on that loop. Integration gives

```math
\log\frac{|N(2\pi)|}{|N(0)|}=-\frac{1}{2L}\int_0^{2\pi}\mathrm{div}\,\mathcal L\,ds.
```

The left side must vanish for each preparation separately. The right sides differ by $-\pi/L$. At least one preparation therefore has no admissible lapse. The contradiction forces a positive-gradient calibration arbitrarily near zero, if all sufficiently weak tubes of this family are accessible. Apply [the path result](Blank.md) to extend it to independent rods at other loads and to a different clock. This conclusion uses both the loop and the path hypotheses. Local clocks on separate segments evade the obstruction.

## 5. A finite two-point alternative

One can avoid a complete circuit by assuming **bounded relative clock rates** on a common segment. Fix an accessible rod load $(q,W)$ with $W>0$. In $dx^2+b(x)^2(dy^2+dz^2)$ take three gradients $(g(x),m u_i)$, where $u_i$ are unit vectors at 120 degrees in the coordinate transverse plane, and $m>0$. These are exact gradients. Choose a smooth $`0<g<\sqrt{2W}`$ and
$$b=m/\sqrt{2W-g^2}.$$
All rods stay independent, have exactly the same fixed load, and give $\mathcal L=3gE_r(q,W)\partial_x$. Keep a spatially constant clock at a fixed regular momentum per volume. For mixed momentum $X=\mathrm{diag}(p,z,z)$ choose $p\ne0$. With total material energy $H$ the two constraints reduce to
$$z=p/4+\gamma(-\gamma R+c+H)/(2\beta p),\qquad
p'=\tfrac32 qg-2(b'/b)(p-z).$$
This follows from $Q=p^2/2-2pz$. The system has a regular local solution. Require access to the segment and to this gravitational region.

If $E_r\ne0$, preservation forces $b^2N^2g$ constant along the line. The clock field changes at rate $N h_{0,q}$ with the same factor $h_{0,q}$ at the two endpoints. Therefore
$$\left|\frac{\dot\phi_0(0)}{\dot\phi_0(1)}\right|^2
=\frac{g_1(2W-g_0^2)}{g_0(2W-g_1^2)}.$$
The labels 0 and 1 denote the two endpoints. For $2W=1$, $g_0=0.01$, $g_1=0.25$ the ratio of rates must be $\sqrt{26.664}\approx5.164$. A preparation preserving the constraint across that segment with a strictly smaller ratio would force $E_r=0$ at that load in the exact model. The ratio is independent of the magnitude of a nonzero residual. With approximate preservation the implication is a bound requiring an error model. Spatially synchronized comparisons in a common evolution parameter must be justified physically. This is a conditional discrimination, not a measured clock effect.
