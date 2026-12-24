[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R108/Dynamics.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Let the devices gravitate in the same equations

[R108](README.md) · [Two guides](Coupled.md) · [Travelling register](Journey/Energy.md)

The following is a theorem about a specified homogeneous semiclassical dynamics. It takes the stress of the quantum device in expectation. There is one classical scale for the whole state. It makes no assumption that a randomly selected measurement outcome determines a different metric. A fully local source for gravity is a separate question.

## 1. Initial data and equations

In units $6\pi G_{\rm N}=c=\hbar=1$, write $t=\tau/A$, $V=(32 A)^3 R^3$. Let $p$ be conjugate to $V$. Use
$$
g_E(p)=p^2,\qquad g_B(p)=\sin^2(\lambda p)/\lambda^2,\quad \lambda=2A/v .
$$
The generator for the apparatus in $t$ is $\mathcal H=K/R+U(R)$ with $h=\langle\mathcal H\rangle$. Impose
$$
0=-Vg(p)+D/V+3d^2(32 A)^3/(2R)+h/A .
$$
Use $d=0$ for [the guide system](Coupled.md) and $d=b\kappa/A$ for [the carrier](Journey/Energy.md). The parameters $D,d$ are constant. The three positive or zero densities on the right after moving $Vg$ and dividing by $V$ are stiff matter, flux and apparatus. Write $\rho$ for their sum, $P$ for the sum of their pressures. The latter are respectively the stiff density, one third the flux density and
$$
P_{\rm app}=\frac{\langle K/R - R\partial_R U\rangle}{3AV}.
$$
The canonical equations in proper time and quantum equation in rescaled time are
$$
\dot V=-Vg'(p),\qquad \dot p=g+P,\qquad i\partial_t\psi=\mathcal H\psi .
$$
In a finite truncation $h'=\langle\partial_R\mathcal H\rangle R'$ since the instantaneous generator commutes with itself. The constraint is preserved by cancellation of the two canonical derivatives. Section 3 passes to all field modes.

Compare to the unloaded solutions
$$
R_E^3=1+ut,\qquad
R_B^3=\sqrt{(1+(w+v(t-1))^2)/(1+(w-v)^2)}
$$
for $1\le u\le4,\ |w|\le3,\ 2\le v\le3$. Start at $t_i=-1/16$ with the corresponding template scale. In E take $p<0$ with $Z=-1/(Ap)=2/u+2t_i$. In B take $-\pi<\lambda p<0$ with $Y=-\cot(\lambda p)=w+v(t_i-1)$. Give the scalar the residual energy in the constraint. This is positive by the estimates below. These data fix a model comparison, with the same apparatus preparation in both cases.

## 2. A scale bound with backreaction

Both chapters give $h>0$, $|P_{\rm app}|\le c_0\rho_{\rm app}/3$ with $c_0=1$ for the carrier and 2 for the guides, whenever $1/2\le R\le3$. Work first up to a possible first exit. Then
$$
0\le e=1-\frac{\rho+P}{2\rho}\le f=(\rho_{\rm flux}+\rho_{\rm app})/\rho .
$$
The equations give $Z'=2(1-e)$ in E and $Y'=v(1-e)$ in B. Both variables remain finite and monotone. In E the scale increases, and in B it turns at most once. Indeed
$$
H=(\log R)'=\frac{2}{3Z}\quad\text{or}\quad
\frac{vY}{3(1+Y^2)} .
$$
The total log variation is at most $2\log6$. Hence $h\le 6^{2c_0} h_i$ by the work identity. These claims use only pressure and positivity, prior to assuming a small apparatus fraction.

Initially $A^2\rho_i R_i^6$ is $u^2/4$ or $v^2/(4[1+(w-v)^2])$, at least $1/37$. In either construction, including its stated budget,
$$
A^2(\rho_{\rm flux}+\rho_{\rm app})R^6
=\tfrac32 A^2 d^2R^2+hR^3/(32^3 A^2)<6\cdot10^{-9}.
$$
Use the initial bound first to choose $D>0$, then the evolving bound. The conserved stiff contribution exceeds $1/40$ in this normalization. Thus $f<3\cdot10^{-7}$.

For duration at most six, $Z$ and $Y$ differ from the linear template coordinates by at most $3.6\cdot10^{-6}$ and $5.4\cdot10^{-6}$ respectively. The density is proportional to $Z^{-2}$ with $Z\ge3/8$ or $(1+Y^2)^{-1}$ with absolute log slope at most one. The absolute log density error is at most $0.0000192$. Since $\rho(1-f)R^6$ is constant and the change in $\log(1-f)$ is below $10^{-6}$ in modulus,
$$
|\log(R/R_{\rm template})|<10^{-5}.
$$
Both templates lie between 0.54 and 2.95 through $t_i+6$ by direct substitution of the parameter bounds. This prevents a first exit. Also $|H|\le2$ and $|H'|\le10$ using the two formulas and the bounds on $Z',Y'$. Consequently $|R'|\le6$ and $|R''|\le42$. In particular the loaded scale is smooth enough for the echo measurement even across a B minimum.

## 3. Why a joint solution exists

There are finitely many apparatus coordinates apart from bosonic occupations and, for the guides, the infinitely many wave modes. $K\ge0$ has finite-rank spectral cutoffs because there is a positive lowest frequency, finite multiplicity below each frequency and finitely many registers and clock states. The guide point couplings in $U$ are linear field forms with bounded apparatus coefficients. The carrier uses bounded $U(R)$ with two bounded derivatives on the trial interval.

Project the **energy forms** to $K\le n$ and evolve the coupled finite equations. The vacuum input lies in every cutoff, with unchanged expected initial energy. The previous bounds are uniform, including $\langle K\rangle\le C$ for a finite constant independent of cutoff. The finite ODE continues through the required interval. Let $\mathcal V$ be the form domain of $1+K$, with dual $`\mathcal V^*`$ relative to the state Hilbert space. The uniform energy bound controls the states in $\mathcal V$ and the equation controls time derivatives in $`\mathcal V^*`$. The inequality $`\|x\|^2\le\|x\|_{\mathcal V}\|x\|_{\mathcal V^*}`$ gives equicontinuity in norm. Compactness of the energy ball in the state norm and the bounded classical velocities give a subsequence converging uniformly in state norm and classical coordinates.

For the guide forms the coefficients satisfy $|c_j|\le C/\sqrt{j+1}$ and frequencies grow linearly, with modes numbered from zero here. Split at index $n$. The high annihilation tail is bounded by $`C\|K^{1/2}\psi\|/\sqrt n`$ by weighted Cauchy–Schwarz. Move the creation tail to the other side. At low modes both operators acting on a bounded energy ball have norm $O(1+\sqrt{\log(1+n)})$ by the commutator. Thus the expectation of $U$ converges uniformly in the chosen subsequence, by taking a fixed split and then increasing it. For the carrier this follows directly from norm continuity.

The finite constraint now gives a continuous uniform limit $`k_*(t)`$ of $\langle K\rangle$ through

```math
k_*/R=AV(g-\rho_{\rm stiff}-\rho_{\rm flux})-\langle U\rangle .
```

This step alone could miss energy in high modes. Pass first to the classical equations with $`k_*`$, which give $R\in C^2$, and to the weak quantum equation against fixed finite spectral tests. For the latter use the same tail estimate and then form density. The limiting state is bounded in $\mathcal V$ with derivative in $`\mathcal V^*`$. For this fixed scale the forms have common domain, are twice continuously differentiable there and have equivalent shifted norms uniformly, by the half-energy bounds in the two chapters. The common-domain evolution theorem gives the form-continuous solution, strong for operator-domain data. See [Balmaseda, Lonigro and Pérez-Pardo, Theorem 3.10](https://arxiv.org/pdf/2112.11063#page=13). The weak limit agrees with it since the squared norm of the difference has zero derivative in the dual pairing. This product identity follows also by time smoothing in the form domain and its dual.

To check the energy, multiply the work identity by $R$ and use the product rule. In each cutoff,
$$
(Rh)'=R'\langle U+R\partial_R U\rangle .
$$
The right side converges uniformly. The true fixed-scale solution obeys the same integrated identity. For strong data, difference the energy forms at adjacent times, using the operator at each end on its own state for the two state-variation terms. Their real parts cancel in the limit by the Schrödinger equation. Approximate initial form data by operator-domain data and use continuity of the propagator on the common form domain on the compact time interval. The initial energies agree. Subtract the two integrated identities to obtain $`k_*=\langle K\rangle`$ everywhere. No unobserved energy defect enters the pressure.

## 4. Uniqueness despite the singular contact

This step matters when asking whether two messages give the same expansion. Change the independent variable along each candidate solution to $ds=dt/R$. Both quantum generators are now $K+R U(R)$ with the **same** unbounded free term. Work locally on the common conformal interval. Let $x$ be the norm difference of the two states, $y$ the Euclidean norm of the coordinate differences $(V,p)$ in fixed units, and $q=x^2+y^2$. This coordinate norm is only a device for estimates.

For a guide contact $L$ with a bounded clock and register factor, any two states on the energy ball and their difference $\delta$ satisfy
$$
|\langle\delta,L\psi\rangle|\le
 C\left[x(1+\sqrt{\log(1+n)})+1/\sqrt n\right].
$$
This is the split just proved, moving the low modes onto $\psi$ and distributing high annihilations between the two vectors. The adjoint has the same bound. For $`0<q<1/2`$ take $n=\lceil 1/q\rceil$ to get $C\sqrt q(1+\sqrt{\log(2/q)})$. Bounded terms satisfy the simpler norm estimate. The constraint expresses $\langle K/R\rangle$ through the continuous interaction expectation and the classical coordinates. Thus the difference of classical velocities is bounded by the same expression, including the pressure. In the derivative of $x^2$ the common self-adjoint generator cancels. The residual is a mixed matrix element of $R_1 U(R_1)-R_2 U(R_2)$ against $\delta$ and the second state. In the guide system $U$ is independent of $R$, so this adds a factor at most $C y$. In the carrier system the operator difference is norm Lipschitz. In both cases
$$
q'\le C q(1+\sqrt{\log(2/q)}).
$$
The reciprocal on the right has divergent integral at zero. A first rise from zero to any fixed small positive level would require infinite time, by integrating from the last crossing of a smaller positive level and sending it to zero. This proves uniqueness. Returning to proper time is unique too. All constants may depend on the device size. This is a qualitative argument, with no claim of uniform stability in a microscopic limit.
