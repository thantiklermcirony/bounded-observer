# A finite sector that survives the cutoff exactly

**R258 · What can be preserved when the circuit fails on the full space?**

[Guide](README.md) · [Cyclic transfer](Transfer.md) · [Fermion extension](Extension.md) · [Local tests](Probe.md)

A transfer circuit can lose an entire vector when a finite charge register is cut down. Which vector matters. Here we give a local change to the circuit and an explicit Hamiltonian for which *every* state in the intended sector survives, at a fixed cost per site. We can do this with two systems that disagree on what a charged particle costs. This freedom identifies a missing physical requirement.

## 1 · Set the problem

Use the closed ordered triangulation and conventions (5)–(7) of [Transfer](Transfer.md). The four matter layers have coefficients $a=(-1,-1,-1,3)$ and all four shift by $3b$. The auxiliary clock shifts by $b$. Take $N=27$ for the examples. The general identities work whenever the indicated labels exist and are distinct. Each vertex also has up to four ordinary fermionic orbitals, **neutral** under the bare clock actions. Their occupation states carry the fermion grading. The circuit acts trivially on these labels. We assume these fermions explicitly.

Write $I(x)=\int R(x)\smile dR(x)$. Let $z_j$ have its first $j$ entries from $y$ and the rest from $x$ in vertex order. Define

$$
d_j(x,y)=I(z_j)-I(z_{j-1}),\qquad
\sum_j d_j(x,y)=I(y)-I(x).
$$

Here $d_j$ is an increment. Each changed tetrahedron contains $j$, so it depends only on the star of $j$. The uniform invariance of $I$ on the closed triangulation makes each increment invariant under any common shift of $x,y$. The common shift can change individual tetrahedron values. We use invariance of the summed increment.

Use the replacement $\pi(s)=(s^1,s^1,s^1,s^4)$ on configuration labels. Call its image the locked configurations. It commutes with the shear adding $3\theta$ to each layer. Set

$$
G(s)=\sum_j s^1_j d_j(s^1,s^4),\qquad
G(s+3b)-G(s)=3b[I(s^4)-I(s^1)]=bQ(\pi(s))\pmod N.
$$

This uses no division by three. In particular it works for $N=27$.

## 2 · Correct the phase while keeping the same symmetry

With $s=u+3\theta$ and $F$ the input phase (6), use

$$
F_c(u,\theta)=F(u,\theta)-F(\pi(u),\theta)+G(s),\qquad
W_c|u,\theta\rangle=\zeta^{F_c(u,\theta)}|s,\theta\rangle .
$$

Equation (7) gives the same shift difference $bQ(\pi(s))$ for the two added contributions before subtraction. Thus the correction commutes with uniform auxiliary shifts on the input. The original identity $W_c(I\otimes U_A)W_c^\dagger=U_M\otimes U_A$ holds on the **entire cyclic space**.

In fact each correction gate can commute separately. Replace the fourth layer of $(u^1,u^1,u^1,u^1)$ one vertex at a time by $u^4$. Call the successive changes of $F$ along this list $F_j$. The all-equal phase vanishes by cancellation of the coefficients. Each $F_j$ only uses tetrahedra at $j$. The same list after the shear replaces $s^1$ by $s^4$ in its fourth layer. By (7) the shift of $F_j$ is $`3b\,d_j(s^1,s^4)`$. The input gate with exponent $s^1_jd_j-F_j$ is invariant. Its dependencies are local even though the formula used a global vertex order. These diagonal gates commute. On a family with bounded incidence, colouring intersecting stars gives a volume-independent depth bound.

For comparison, if $3k=1\bmod N$, a matter-only alternative works on the entire cyclic space. Set

```math
G_*(s)=k\sum_j s^1_j\sum_\alpha a_\alpha d_j(s^1,s^\alpha).
```

Its shift is $bQ(s)$ since $\sum a_\alpha=0$. Dressing the bare shift by this diagonal phase gives $U_M$. This alternative depends on the coefficient choice and the finite modulus. The locked construction works also when the inverse is absent.

## 3 · Exactly which states survive?

Give a local occupation word $\lambda$ count $`m=m_\lambda\in\{0,\dots,4\}`$. Take $c_m=m\lfloor N/5\rfloor$. With $\zeta=\exp(2\pi i/N)$ define two local isometries

```math
\begin{aligned}
J_i|\lambda\rangle&=|\lambda\rangle_{\rm neutral}\otimes
 N^{-1/2}\sum_{x\in\mathbb Z_N}\zeta^{-mx}|x,x,x,x+c_m\rangle,\\
J'_i|\lambda\rangle&=J_i|\lambda\rangle\otimes|p=3m\rangle,\qquad
|p\rangle=N^{-1/2}\sum_\theta\zeta^{-p\theta}|\theta\rangle.
\end{aligned}
```

Let $J,J'$ be their graded products, $D_G|s\rangle=\zeta^{G(s)}|s\rangle$ and $\mathcal V=D_GJ$. These are isometries because the neutral words are orthogonal and the clock states normalized. On the image of $\mathcal V$, $U_M(b)$ acts by $\zeta^{3b\sum_i m_i}$ on each word. Indeed its phase exactly advances $G$, and relabelling $x$ after the shift gives the stated Fourier character.

**Exact transfer.** For every logical state $\psi$,

$$
W_c^\dagger(\mathcal V\psi\otimes|p=0\rangle^{\otimes V})=J'\psi .
$$

To check a word, substitute $s=u+3\theta$ in the amplitude. The shear preserves the locked configurations and offsets. There $F_c=G(s)$. The exponent remaining is

$$
G(s)-\sum_i m_i s^1_i-F_c(u,\theta)
=-\sum_i m_i u^1_i-\sum_i 3m_i\theta_i\pmod N .
$$

Each output Fourier label is exactly $3m_i$. Linearity proves the result for arbitrary entangled states, with no dependence on how many vertices are occupied. Any product projection retaining $0,3,6,9,12$ on each clock therefore preserves the image. Both bands $[-12,12]$ and $[-11,12]$ are proper subsets at $N=27$. The full-space obstruction in [Transfer](Transfer.md) persists for either contiguous band by the same geometric sum of roots of unity.

The local dimension is large. At four orbitals with 25 auxiliary levels it is $16\cdot27^4\cdot25=212576400$. The construction is finite and deliberately redundant. The explicit product $J'$ could also be used directly by an engineer. The circuit calculation answers the additional question of compatibility with the specified cyclic matter action and the pre-cutoff auxiliary vacuum.

## 4 · Keep the dynamics and bound every unwanted state

Take any even local Hermitian $H_L=\sum_X h_X$ commuting with total occupation. Let $E_0$ be its ground energy and let

```math
C=\max_i\sum_{X\ni i}\|h_X\|,\qquad \Lambda>C,\qquad \mu>0.
```

The following bounds are uniform for a family with common bounds on incidence, interaction range and $C$, and a common positive lower bound on both $\Lambda-C$ and $\mu$. All operators below are finite. No gap within the logical spectrum is assumed.

1. Lift $h_X$ by $J_X h_XJ_X^\dagger$ on its sites and use the identity elsewhere. Add $\Lambda\sum_i(1-J_iJ_i^\dagger)$. Each local validity projector commutes with the result. In the sector with nonempty invalid set $S$, every term touching $S$ vanishes. Extend the state of the remaining valid sites to the missing logical sites with empty words. The omitted terms cost at most $C|S|$ in norm. Thus the energy including penalties is at least $E_0+(\Lambda-C)|S|$. This argument applies to reduced states as well.
2. Dress by $D_G$, then average the result by conjugation with $U_M(b)$ over the finite group. The dressed code reduces every conjugate and the restriction is always $H_L$ in the same logical coordinates, since it commutes with the character action. Every vector perpendicular to the code retains the lower bound under the average. Each group element is a product of shifts and bounded-depth local phases. This average can be performed term by term with bounded support growth.
3. Add the auxiliary penalty $\mu\sum_i(1-|p=0\rangle_i\langle p=0|)$ **before** applying $W_c^\dagger$. The vacuum code now has complementary floor $E_0+\Delta$, where $\Delta=\min(\Lambda-C,\mu)$. Conjugate the combined operator by $W_c^\dagger$. The exact transfer above gives the new code $J'$. The output Hamiltonian is cyclically invariant under the auxiliary shifts.
4. Compress to the retained product space and regard it as the new Hilbert space. Every vector in it orthogonal to $J'$ was already orthogonal before compression. Its expectation still satisfies the floor. The code itself is retained pointwise, so the Hamiltonian still intertwines $J'$ and $H_L$.
5. Finally, average by $e^{it\sum_i p_i}$ over a full period using the indicated **integer** representatives on the retained bands. The rotations are onsite and preserve the code with generator $3\sum_i m_i$. The same reduction and floor argument applies. This last average is an explicit modification outside the code. Cyclic invariance alone need not imply continuous invariance at $N=27$.

We have constructed a local Hamiltonian $H_{\rm out}$ with

```math
H_{\rm out}J'=J'H_L,\qquad [H_{\rm out},\sum_i p_i]=0,\qquad
H_{\rm out}|_{\mathrm{im}(J')^\perp}\ \ge E_0+\Delta .
```

Every logical energy and time evolution is exact. The interval below the floor contains only logical states. High logical energies may overlap with other sectors. The floor is a penalty for leaving the chosen representation. It does not establish a dynamical gap for an unwanted chiral partner inside $H_L$.

## 5 · What can a bounded instrument see?

For any matter-only operator $O$, the compression $J'^\dagger(O\otimes I)J'$ commutes with **each** occupation count. Distinct patterns have orthogonal auxiliary states. An auxiliary-only operator loses the same coherences by orthogonality of the neutral words. For example, the two signs of a one-particle superposition on two sites have identical reduced records on either entire subsystem. A joint logical hopping observable distinguishes the signs. This is a statement about a snapshot. A specified interaction before readout can convert the phase into populations.

An onsite rotation with independent angles $\alpha_j$ restricts to $\exp(3i\sum_j\alpha_j m_j)$ on the code. A logical hop moves three units. This local rule is stronger than a single conserved total. [Extension](Extension.md) tests whether a true charged creation operator exists on the full retained space. [Probe](Probe.md) tests a calibrated link and the cost of allowing only unit steps.

The chosen charges, phases, triangulation, neutral fermions and Hamiltonian are inputs. The same mechanism carries rival physics. To select a dynamics we need further restrictions on observable couplings, allowed microscopic operations or measured response.
