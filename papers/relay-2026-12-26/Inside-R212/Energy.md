# Reading the assumptions as propagation and stability

[Guide](README.md) · [Classification proof](Dynamics.md)

There are two energy questions. Can a small, very short disturbance have negative quadratic energy for the proposed motion? Can the full local energy run to minus infinity on a family of backgrounds? They impose different restrictions. Confusing them would remove a real input from the argument.

## 1 · The moving disturbance

Freeze the principal coefficients of the field equations at a background. Use the time form $\tau$ and the time vector $e_i=u_i/\tau(u_i)$ for the moving observer. Decompose a high-frequency wave covector as $p+\lambda\tau$ with $p(u_i)=0$. For any polarization $a$ its projected quadratic polynomial has coefficients

$$
A=Q(\tau,\tau)[a,a],\quad B=Q(\tau,p)[a,a],\quad C=Q(p,p)[a,a].
$$

The sign $A>0$ for nonzero $a$ is positive kinetic energy. In the quadratic Legendre energy the mixed velocity and spatial term cancels, leaving the velocity block and minus the spatial block. For a spatial Fourier disturbance of wave covector $p$, that block of the energy is $-Q(p,p)$. In a frozen periodic box one sees the same result by taking one spatial sinusoid with zero time derivative. Thus nonnegative leading energy on such modes requires $C\le0$. A negative value of the energy would scale with the squared frequency at fixed displacement amplitude in the linearized problem. Freezing coefficients and testing linearized waves is an assumption about allowed local states.

For an ordinary reference time vector $e$ with $\tau(e)=1$, a directional front form has the decomposition $\ell=q+\lambda_0\tau$, $q(e)=0$. If all real roots of $\det Q(q+\lambda\tau,q+\lambda\tau)=0$ lie at or below $\lambda_0$, then $Q(\ell,\ell)\ge0$. Otherwise an eigenvalue negative at $\lambda_0$ would cross zero above it, since $Q(\tau,\tau)>0$. This is one sufficient interpretation of the front condition. Positivity of a symbol at a single value does not by itself bound all roots. Hyperbolicity and reach by actual signals require physical justification.

In (1) of [Dynamics](Dynamics.md) the chosen covector $\ell_i$ also lies in $p(u_i)=0$. Consequently the two tests make **all polarizations** vanish on that covector, including any that a particular detector cannot see. This is where the matching of clocks and fronts enters the theory. A bounded observer need not have this property.

## 2 · A finite rank reduction at one background

For fixed background take a basis of the three-dimensional hyperplane annihilating $u_i$ with first member $\ell_i$. Each field polarization tests a three by three real quadratic form. For the **exact derivation** one needs just the zero at $\ell_i$ and the two mixed entries between $\ell_i$ and the other basis members to vanish. They follow from the full signs by tangency. They can also be checked directly by polarization. An arbitrary symmetric matrix on $m$ field components is fixed by evaluating on $m$ unit labels and $m(m-1)/2$ pairwise sums. The algebra thus uses $12m(m+1)/2$ scalar equalities across four directions per background. The two mixed entries each require differences of symbol readings. The full sign and background assumptions remain stronger than a finite set of readings.

With finite tolerance suppose for one normalized probe $|Q(\ell,\ell)|\le\epsilon$ and $Q(\ell\pm h p,\ell\pm h p)\le\epsilon$ for a tangent displacement $p$, with $|Q(p,p)|\le M$. Then

$$
|Q(\ell,p)|\le\epsilon/h+Mh/2.
$$

This is obtained by expanding both inequalities. If both offsets are available the optimal $h=\sqrt{2\epsilon/M}$ gives $\sqrt{2M\epsilon}$ for positive $M,\epsilon$. This bounds the local contact error for one polarization. It gives no global stability estimate for the nonlinear action over unobserved gradients.

## 3 · Two ways to break the conclusion

**Drop one contact.** Consider two fields with the usual quadratic kinetic terms except that the second has spatial coefficients $(1,1,c^2)$ for $c>1$. Give them the bounded-below potential $\lambda X^2 Y^2/2$ with $\lambda>0$. All directions $u=(1,n_1,n_2,0)$ for a unit two-vector $n$ still have a common front $\ell=(1,-n_1,-n_2,0)$. For $p(u)=0$ the time frequency has magnitude at most the length of the first two spatial components. Both symbols are nonpositive there. Each flux is bounded below by the same square completion as in [the converse](Dynamics.md), with an extra nonnegative gradient cost. Three independent contacts survive. The fourth fails. Along axis three the faster field has speed $c$ while motion at that speed makes the slow wave's energy unbounded below at high momentum.

This system permits energy exchange. At a spatially homogeneous instant with $X=Y=\dot X=1$ and $\dot Y=0$, the kinetic energy of $X$ decreases at rate $\lambda$ and the potential increases at that rate. A later state can transfer potential energy to $Y$. In particular a local nonlinear coupling and bounded canonical energy in the laboratory do not force the missing direction. Whether a stable material memory or additional observers impose more constraints is still open.

**Drop the full flux requirement.** Add $`b\,\partial_t\phi`$ to the free scalar Lagrangian. All second derivatives of this term with respect to the gradient vanish. Under $u=(1,n)$ and $\tau=dt$, its flux is $`b\,\partial_n\phi`$, unbounded below along gradients with $\partial_t\phi=-\partial_n\phi$ and zero transverse components, where the free null flux vanishes. Here the addition is a total derivative and the bulk equation is unchanged. Thus the local criterion can distinguish representatives of the same action. A field-dependent linear coefficient with several fields can also change the equation, for example $\phi^1\partial_t\phi^2$ has nonzero antisymmetric variation in the two components. Dropping the criterion changes which theories are included even after boundary terms are identified.

On a restricted gradient range any continuous flux can have a finite lower bound. The use of unbounded lines in the proof therefore carries real weight. A cutoff effective theory would need a separate quantitative statement.
