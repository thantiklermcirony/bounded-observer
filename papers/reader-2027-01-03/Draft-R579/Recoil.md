# Can the fastest carrier radiate an extra record?

**R579 · A closed energy and momentum comparison**  
[Underlying spectral theorem](Neutral.md) · [Finite interference](Edges.md) · [Lean proof steps](Recoil.lean) · [Compiler report](Recoil-log.txt) · [Checks](recoil.py) · [Output](recoil.txt)

An observer need never reach the leading speed to compare wave energies. A carrier in the same medium can provide the recoil. In an affine finite-band model this removes the need to specify a family of moving observers or to prescribe the limiting cone. A strong physical condition still enters. The top energy sheet must be kinematically protected against a particular emission channel.

## 1. One carrier supplies the momentum

Fix a label $u$ and write $E_1(p)\le\cdots\le E_n(p)$ for the energies of the affine Hermitian matrix $H(pu)=M+pL(u)$. Assume the lower $k$ levels are occupied at each momentum, $`1\le k<n`$. The comparison uses additive energies of asymptotic free modes and a transition at fixed total particle number. In an infinite filled medium it uses only the differences associated with the two changed occupations. The rank assumption and access to all these particular modes must be justified separately.

Send an extra upper carrier at momentum $4h$, $h>0$. Move it to $2h$ on the top sheet and simultaneously promote a filled state at $-h$ to an empty state at $h$. Both sides have the same momentum since $4h-h=2h+h$. The final energy minus the initial energy for this transition is

$$
 F_u(h)=E_n(2h)+E_{k+1}(h)-E_n(4h)-E_k(-h).
$$

Neither a constant energy offset nor a common linear drift changes this expression. The numbers $4,2,1,-1$ are ratios of momentum labels. No measured ruler or wave speed enters the comparison. The top sheet means the largest ordered eigenvalue. When crossings exchange particle identities, accessibility on both sides of the crossing is a genuine assumption.

**Result.** Suppose some kinetic direction is nonscalar. For an independent basis modulo scalar drift, their pairwise sums and the negatives of all these directions, require $F_u(h)\ge0$ at every scale on an unbounded doubling sequence $h=h_0,2h_0,4h_0,\ldots$. The same conclusion holds with errors tending to zero. Then the kinetic spectrum splits into two equally numerous signs in each direction, $n=2k$, and after calibration there is one quadratic form for all rest masses,

$$
 (H(p)-(\alpha+\ell(p))I)^2=A^2+q(p+z,p+z)I .
$$

The [definitions](Edges.md) specify the offsets. Conversely the resulting anticommuting normal form at half filling makes every one of these energy costs nonnegative. A positive rest gap makes them strictly positive.

There is a second formulation if momenta are continuous and $E_{k+1}(0)>E_k(0)$. One can replace endpoint nonnegativity by absence of **exact energy-matching** recoil into a particle and a hole with labels $s,-s$, for $`0<s<h`$, keeping the incident label $4h$. Section 3 proves the implication. The condition concerns possible energy and momentum matching. A free Hamiltonian has no scattering by itself. Symmetry, vanishing matrix elements, or a detector with inaccessible bands can suppress a kinematically allowed channel.

## 2. Why the comparison detects the leading speed

For the proof only, let $b=\lambda_{\max}(L(u))$ and put

$$
 c(x)=E_n(x)-bx,\qquad D(h)=E_{k+1}(h)-E_k(-h)-2hb.
$$

The function $c$ is nonincreasing because adding $\Delta L(u)$ raises any ordered eigenvalue by at most $\Delta b$ for $\Delta>0$. It is bounded between the extreme eigenvalues of $M$ for $x\ge0$, by the Rayleigh principle. The same ordered eigenvalue bound gives $D(h+\Delta)\le D(h)$. Direct subtraction now yields

$$
 F_u(h)=D(h)+c(2h)-c(4h).
$$

The last difference tends to zero. Thus the endpoint tests give precisely the limiting premise of the [neutral proof](Neutral.md) without supplying $b$ experimentally. Testing $-u$ gives its reverse comparison. In particular the slope of the violation detects unequal speeds and the nonvanishing limiting intercept detects a spread of the rest generator within an extreme velocity space. The argument also works on any unbounded sequence of tested scales.

**A finite budget.** On a doubling sequence $h_j=2^j h_0$ the positive correction telescopes. Write $W=\lambda_{\max}(M)-\lambda_{\min}(M)$. If $F_u(h_j)\ge-\epsilon_j$ for $`0\le j<N`$, then

$$
 D(h_0)\ \ge\ \frac{\sum_{j=0}^{N-1} F_u(h_j)-W}{N}
 \ \ge\ -\frac{W+\sum_j\epsilon_j}{N}.
$$

This requires no lower bound on the spacing of kinetic levels. If $D(h_0)=-a<0$, among the first $N$ comparisons at most $W/a$ can have nonnegative cost, since each successful one spends at least $a$ of the total drop in $c$. If the labels are integer momenta on a periodic continuum, the discrete endpoint test still makes sense along integer doubling sequences. A fixed highest frequency limits the inference.

[Recoil.lean](Recoil.lean) checks the finite bound with zero tolerances and the implication from a negative initial margin to failure at a finite scale. The spectral input is a written argument.

## 3. A strict violation has an exact channel

For fixed $h$ with $F_u(h)<0$ define

$$
 R_h(s)=E_n(4h-2s)+E_{k+1}(s)-E_n(4h)-E_k(-s).
$$

At $s=0$ this is the positive rest gap. At $s=h$ it is negative. Ordered eigenvalues of the pencil are continuous even through crossings. Therefore some $`0<s<h`$ gives $R_h(s)=0$. Momentum is conserved, $4h-s=(4h-2s)+s$, and the outgoing carrier lies strictly between the promoted particle and the incident carrier in momentum. All four participating momentum labels are distinct. This avoids double occupancy at the same final mode. The [intermediate value lemma](Recoil.lean) verifies the scalar crossing and separation given continuity and endpoint signs.

Conversely in the normal form the top sheet is the common drift plus an offset and $\sqrt{m_{\max}^2+q(p+z,p+z)}$. Its energy loss over $2su$ cannot exceed $2s b$, by the triangle inequality. The neutral excitation cost is at least $2s b$ and is strictly greater when the smallest mass is positive. Thus there is no such matching in that gapped model. With zero rest gap, endpoint nonnegativity remains a valid sufficient test and the strict crossing argument needs an additional positive starting margin.

## 4. A concrete emission and its limits

In the [eight-state countermodel](Neutral.md) with $m=13,d=3,\eta=4$, take $h=22$. The endpoint cost is about $-0.116362$. A carrier at 88 can cross into a carrier near 45.419592335, with a transfer from $-21.290203833$ to $+21.290203833$. The [arithmetic check](recoil.py) brackets a root using rigorous rational bounds for square roots. The bracket width is below $10^{-11}$. The calculation also checks the telescoping inequality in 400 directed random pencils and the strict sign in 400 gapped, shifted controls.

The test says what the observers could compare and which transition would become kinematically possible. It neither proves such a sector exists in nature nor derives a universal prohibition on carrier emission. A useful next discriminator would be a specified interaction with a nonzero matrix element at the displayed crossing and a calibrated spectral measurement. Inferring stability from an absent signal alone would confuse dynamics, geometry and access.
